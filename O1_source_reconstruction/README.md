# O1 — Reconstructing source-code inputs

Recover the source excerpts for A, C-LM and C-VLM from verified Ethereum contract sources using Etherscan API V2. This directory contains retrieval code and provenance, not third-party source excerpts.

## Requirements and usage

- Python 3 (standard library only), internet access and an Etherscan API key.
- Use a fresh output directory and keep the key private.

Run from this directory:

```sh
python3 retrieve_and_verify.py --output ./reconstructed
```

Enter your key at the hidden prompt or set `ETHERSCAN_API_KEY` locally. Expected result:

```text
Verified 90/90 unique excerpts; wrote 270 condition files.
```

Files follow the original layout: `A/case_XX/excerpt_N.sol` (or `.vy`), with corresponding C-LM and C-VLM paths. The script refuses to overwrite different bytes. Replace placeholders only in a local working copy. Do not send provenance metadata, addresses or incident labels to models.

## Files

| File | Purpose |
| --- | --- |
| `retrieve_and_verify.py` | V2 retrieval and hash verification |
| `excerpt_manifest.json` | 90 excerpt entries: paths, line ranges, extraction methods, sizes, hashes, declared SPDX values and alternative matches |
| `source_inventory.json` | Address candidates and 37 full-source hashes |
| `O1_public_verification.json` | Author's successful live retrieval report |
| `archive_manifest_check.json`, `archive_excerpt_hashes.csv` | Separate comparison of revised archive and manifest |
| `retrieval_v2_notes.txt` | Historical development notes and two corrected addresses |

## Verification and limitations

The author's live retrieval recorded:

| Check | Result |
| --- | ---: |
| API requests | 28 (no recorded errors) |
| Unique excerpts | 90/90 |
| Condition files | 270/270 |
| Full-source hashes | 33/37 |

Four full-source hashes differ (three Revest files and TheDAO), but their selected excerpts match. All 90 excerpts match the recorded line ranges; 14 use specified CRLF-to-LF normalisation. The script accepts only matching excerpt sizes and SHA-256 hashes. Full-source variant selection accounts for line endings and terminal newlines.

A separate archive check confirms all 270 excerpt hashes without repeating API calls. Retrieval depends on Etherscan access; this verifies source inputs, not model reruns, response completeness or end-to-end package execution.

Declared licence identifiers do not establish redistribution permission. Keep retrieved sources and reconstructed inputs local unless redistribution is permitted.

[Etherscan API documentation](https://docs.etherscan.io/api-reference/endpoint/getsourcecode)
