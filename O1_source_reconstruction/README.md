# O1 — Reconstructing source-code inputs

The source-excerpt inputs for Conditions A, C-LM and C-VLM can be reconstructed
from the publicly verified Ethereum contract sources via Etherscan API V2.
This directory distributes retrieval code and provenance metadata, not copies
of the third-party Solidity or Vyper source excerpts.

## Requirements

- Python 3 (standard library only).
- Internet access and a valid Etherscan API key.

From this directory, run:

```sh
python3 retrieve_and_verify.py --output ./reconstructed
```

Enter your own Etherscan API key at the hidden prompt (or set ETHERSCAN_API_KEY
locally). Never commit or share the key. Use a fresh output directory.

Expected final line (followed by the report location):

```text
Verified 90/90 unique excerpts; wrote 270 condition files.
```

The output contains A/case_XX/excerpt_N.sol (or .vy), C-LM and C-VLM with the
same relative condition/case/filename layout as the revised experimental
archive. The script refuses to overwrite a file with different bytes. If
your local copy of the replication data contains placeholders, keep the
reconstruction separate and replace the placeholders only in a local working
copy, using the matching case and condition paths. Do not feed the provenance
metadata, contract addresses, or incident labels to the models.

## Files

- `retrieve_and_verify.py`: the V2 retrieval script used in the successful
  consolidated run.
- `excerpt_manifest.json`: 90 case/excerpt entries, original source paths,
  inclusive line ranges, extraction methods, expected byte sizes and SHA-256
  hashes, declared source SPDX values, and any alternative source matches.
- `source_inventory.json`: historical address candidates and full-source
  hashes for 37 selected source files.
- `O1_public_verification.json`: author-provided consolidated successful
  live retrieval report.
- `archive_manifest_check.json` and `archive_excerpt_hashes.csv`: independent
  comparison of the supplied revised experimental archive to the manifest.

## Verification and limitations

The consolidated report records 28 API requests with no recorded errors,
90/90 unique excerpt matches, and 270 output files across the three conditions.
33 of the 37 original full-source hashes match; the other four (three Revest
files and TheDAO) have matching selected excerpts but differing full-source
hashes. All 90 excerpts match at the recorded line ranges; 14 use CRLF-to-LF
normalisation as specified in the manifest. The extraction script accepts only
bytes matching the expected excerpt size and SHA-256. The full-source variant
selection can account for line endings and terminal newlines.

The separate archive check confirms all 270 source-excerpt files in the
supplied revised archive match the manifest. The recorded live run was
performed by the thesis author; the archive check did not repeat the API calls.
Public retrieval depends on continuing Etherscan availability and API access.
This procedure reconstructs source inputs; it is not a test of model reruns,
response completeness, or the end-to-end execution of the public package.

Licence identifiers are declarations and do not establish redistribution
clearance. Original contract source remains subject to applicable terms.
Keep retrieved source and reconstructed inputs local unless redistribution is
permitted. Do not treat this directory's publication as a licence for the
third-party contract code.

API documentation: https://docs.etherscan.io/api-reference/endpoint/getsourcecode

The original V2 README is retained as `retrieval_v2_notes.txt` for the
development history, including the two corrected historical addresses.
