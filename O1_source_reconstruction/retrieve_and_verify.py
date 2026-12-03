#!/usr/bin/env python3
"""Retrieve verified Ethereum sources and reconstruct hash-matched research inputs."""
import argparse, collections, getpass, hashlib, json, os, time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

HERE=Path(__file__).resolve().parent

def sha(b): return hashlib.sha256(b).hexdigest()

def source_entries(record):
    s=record.get('SourceCode','')
    if not isinstance(s,str) or not s.strip(): return []
    # Etherscan supports flattened text, standard JSON, and a double-braced JSON wrapper.
    candidates=[s]
    if s.strip().startswith('{{') and s.strip().endswith('}}'):
        candidates.insert(0,s.strip()[1:-1])
    for t in candidates:
        try: obj=json.loads(t)
        except ValueError: continue
        if not isinstance(obj,dict): continue
        entries=obj.get('sources',obj)
        if isinstance(entries,dict):
            files=[(name,v if isinstance(v,str) else v['content']) for name,v in entries.items() if isinstance(v,str) or (isinstance(v,dict) and isinstance(v.get('content'),str))]
            if files: return files
    return [(record.get('ContractFileName') or record.get('ContractName') or 'flattened',s)]

def variants(s):
    seen=set()
    for text in (s,s.replace('\r\n','\n'),s.replace('\r\n','\n').replace('\n','\r\n')):
        for v in (text,text.rstrip('\r\n'),text.rstrip('\r\n')+'\n',text.rstrip('\r\n')+'\r\n'):
            b=v.encode('utf-8'); h=sha(b)
            if h not in seen:
                seen.add(h); yield b

def extract(raw,row):
    s=row['source']; lines=raw.splitlines(keepends=True)
    if s['end']>len(lines): return None
    b=b''.join(lines[s['start']-1:s['end']])
    if s['method']=='normalise_CRLF': b=b.replace(b'\r\n',b'\n')
    elif s['method']!='exact': raise ValueError('Unknown extraction method')
    return b if len(b)==row['size'] and sha(b)==row['sha256'] else None

def locate(raw,row):
    s=row['source']
    original=extract(raw,row)
    if original is not None:
        return original, {'excerpt':row['excerpt'],'start':s['start'],'end':s['end'],'method':s['method'],'shifted':False}
    # Some verified bundles differ in leading comments or blank lines.
    # Search only for a byte-for-byte, size- and SHA-256-matched excerpt.
    lines=raw.splitlines(keepends=True)
    count=s['end']-s['start']+1
    matches=[]
    for i in range(len(lines)-count+1):
        b=b''.join(lines[i:i+count])
        if s['method']=='normalise_CRLF': b=b.replace(b'\r\n',b'\n')
        if len(b)==row['size'] and sha(b)==row['sha256']:
            matches.append((i+1,i+count,b))
    if not matches: return None
    a,z,b=matches[0]
    return b, {'excerpt':row['excerpt'],'start':a,'end':z,'method':s['method'],'shifted':True,'other_matching_ranges':[[i,j] for i,j,_ in matches[1:]]}

def retrieve(address,key):
    url='https://api.etherscan.io/v2/api?'+urlencode(dict(chainid=1,module='contract',action='getsourcecode',address=address,apikey=key))
    for attempt in range(3):
        try:
            with urlopen(url,timeout=45) as response: data=json.load(response)
            if data.get('status')=='1' and isinstance(data.get('result'),list): return data['result'],None
            message=str(data.get('result',data.get('message','API error')))[:250].replace(key,'[redacted]')
            if 'rate limit' not in message.lower(): return [],message
        except Exception as e:
            message=type(e).__name__ # never print request URL or API key
        time.sleep(2**attempt)
    return [],message

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,default=Path.home()/'Desktop'/'O1_public_verified')
    p.add_argument('--case',action='append',choices=[f'case_{n:02}' for n in range(1,21)],help='Optional case filter; repeat to select multiple cases')
    a=p.parse_args(); out=a.output
    inv=json.loads((HERE/'source_inventory.json').read_text()); manifest=json.loads((HERE/'excerpt_manifest.json').read_text())
    if a.case: inv={c:inv[c] for c in dict.fromkeys(a.case)}; manifest=[r for r in manifest if r['case'] in inv]
    key=os.environ.get('ETHERSCAN_API_KEY') or getpass.getpass('Etherscan API key (hidden): ')
    if not key.strip(): raise SystemExit('No API key supplied.')
    key=key.strip(); out.mkdir(parents=True,exist_ok=True)
    groups=collections.defaultdict(list)
    for row in manifest: groups[(row['case'],row['source']['path'])].append(row)
    report={'source_files':[],'requests':[],'expected_unique_excerpts':len(manifest)}; verified=[]
    for case,info in inv.items():
        pending=dict(info['source_files']); best={}
        for addr in info['candidate_addresses']:
            if not pending: break
            print(case,'retrieving',addr,flush=True)
            records,error=retrieve(addr,key)
            report['requests'].append({'case':case,'address':addr,'error':error,'records':[{'contract_name':r.get('ContractName'),'implementation':r.get('Implementation'),'file_names':[name for name,_ in source_entries(r)]} for r in records]})
            for record in records:
                for name,content in source_entries(record):
                    for raw in variants(content):
                        h=sha(raw)
                        for path,expected in list(pending.items()):
                            rows=groups[(case,path)]
                            # Full-file hash is preferred. When only excerpts match, record that limitation.
                            if h!=expected and Path(name).name.lower()!=Path(path).name.lower() and len(info['source_files'])!=1:
                                continue
                            located=[locate(raw,r) for r in rows]
                            if any(x is None for x in located): continue
                            pieces=[x[0] for x in located]
                            locations=[x[1] for x in located]
                            meta={'case':case,'path':path,'address':addr,'api_file_name':name,'contract_name':record.get('ContractName'),'expected_source_sha256':expected,'retrieved_source_sha256':h,'full_source_hash_match':h==expected,'excerpts_verified':len(rows),'excerpt_locations':locations}
                            if h==expected:
                                best[path]=(meta,list(zip(rows,pieces))); pending.pop(path); print('  FULL MATCH',path,flush=True)
                            elif path not in best: best[path]=(meta,list(zip(rows,pieces)))
            time.sleep(0.55)
        for path in info['source_files']:
            if path in best:
                meta,pieces=best[path]; report['source_files'].append(meta); verified.extend(pieces)
                if not meta['full_source_hash_match']: print('  EXCERPTS MATCH ONLY',path,flush=True)
            else:
                report['source_files'].append({'case':case,'path':path,'status':'UNRESOLVED','excerpts_verified':0}); print('  UNRESOLVED',path,flush=True)
    # Never overwrite non-identical existing inputs. Metadata remains separate from the model-facing files.
    destinations=[(out/c/r['case']/r['excerpt'],b) for r,b in verified for c in ('A','C-LM','C-VLM')]
    for path,b in destinations:
        if path.exists() and path.read_bytes()!=b: raise SystemExit('Refusing to overwrite differing file: '+str(path))
    for path,b in destinations: path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(b)
    report.update(unique_excerpts_verified=len(verified),condition_files_written=len(destinations),full_source_hash_matches=sum(x.get('full_source_hash_match',False) for x in report['source_files']),source_files_expected=len(groups),complete=len(verified)==len(manifest))
    dest=out/'O1_public_verification.json'; dest.write_text(json.dumps(report,indent=2)+'\n')
    print(f'Verified {len(verified)}/{len(manifest)} unique excerpts; wrote {len(destinations)} condition files.'); print('Report:',dest)
    return 0 if report['complete'] else 1

if __name__=='__main__': raise SystemExit(main())
