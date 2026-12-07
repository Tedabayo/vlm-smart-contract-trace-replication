# Evaluating Evidence Representations for AI-Based Ethereum Smart Contract Vulnerability Analysis

Replication materials for a KTH master's thesis evaluating three AI models across 20 Ethereum smart-contract exploits and five evidence conditions. The study assesses vulnerability classification, root-cause explanation and evidence localisation.

## Revised primary results (v0.2.0)

The primary dataset contains 300 responses: 180 retained original responses (A, B-VLM, C-VLM) and 120 regenerated responses (B-LM, C-LM) using neutral trace headers.

| Condition | Correct classifications |
| --- | ---: |
| A | 39/60 (65.0%) |
| B-VLM | 16/60 (26.7%) |
| B-LM | 25/60 (41.7%) |
| C-VLM | 44/60 (73.3%) |
| C-LM | 46/60 (76.7%) |
| **Total** | **170/300 (56.7%)** |

- Full-credit root cause and applicable localisation: **132/170 (77.6%)**.
- Also requiring full execution localisation in combined conditions: 125/170 (73.5%).
- Classification under the original MetaPool label: 162/300.

### Revised replication archive

[Download the revised replication package (v0.2.0)](https://github.com/Tedabayo/vlm-smart-contract-trace-replication/releases/download/v0.2.0-revised-results/Thesis_Replication_v0.2.0-complete.zip) · [Release notes](https://github.com/Tedabayo/vlm-smart-contract-trace-replication/releases/tag/v0.2.0-revised-results).

The archive includes all 300 unredacted primary responses, neutral trace inputs, final scores, the B1 contamination audit, permitted request records and O1 source reconstruction tools. Third-party excerpts and full C-LM request bodies are reconstructed locally.

From the extracted archive, run:

```sh
python3 verify_revised.py
```

To reconstruct and verify source inputs and requests (requires an Etherscan API key):

```sh
python3 O1_source_reconstruction/retrieve_and_verify.py --output ./reconstructed
python3 verify_revised.py ./reconstructed
```

Recorded checks: 300/300 response hashes, 180/180 non-source inputs and 270/270 source excerpts (using previously retrieved files). All 300 response files match the local research archive and score records by SHA-256; CSV and JSON scores agree. Historical Table 7.2 values are transcribed; revised values are recomputed from scores.

### Header sensitivity analysis

| Condition | Original | Revised |
| --- | ---: | ---: |
| B-LM | 35/60 (58.3%) | 25/60 (41.7%) |
| C-LM | 45/60 (75.0%) | 46/60 (76.7%) |
| Overall | 179/300 | 170/300 |

Both use the corrected MetaPool label. Invocation changes, run-to-run variation and the Harvest source-input deviation prevent attribution solely to header removal. Visual and structured-text traces are not information-matched.

## Original experimental results

| MetaPool reference label | Correct classifications | Full-credit root cause and applicable localisation |
| --- | ---: | ---: |
| Corrected | 179/300 (59.7%) | 157/179 (87.7%) |
| Original | 172/300 | 151/172 |

MetaPool (`case_09`) was corrected from Improper Input Validation to Business Logic Flaw, adding seven correct classifications without changing responses or reasoning scores. For combined conditions, applicable localisation uses the source score.

## Original research archive (v0.1.0)

[Download the original release](https://github.com/Tedabayo/vlm-smart-contract-trace-replication/releases/tag/v0.1.0-results-audit). It remains unchanged for sensitivity analysis and contains:

- 100 prompts, 20 distinct Perfetto visualisations and 20 distinct text traces (reused in combined conditions).
- Transaction identifiers, source-selection notes and hashes for 270 withheld excerpt positions.
- 300 response records (100 with public-copy redactions), 41 original scoring files, preparation scripts, checksums and audit documentation.

## Source-input reconstruction

[O1 instructions and manifests](O1_source_reconstruction/README.md) recover source inputs for A, C-LM and C-VLM without distributing third-party excerpts.

On 3 December 2026, the author retrieved 90/90 unique excerpts via Etherscan API V2, producing 270/270 matching condition files. Python 3, internet access and an API key are required. The revised local archive matches these hashes; compatibility with v0.1.0 has not been independently verified.

## Offline verification of original results (v0.1.0)

From the extracted original archive, run:

```sh
python3 verify_package.py
python3 verify_input_coverage.py
python3 reproduce_aggregates.py
```

Expected original-label totals: 172/300 correct and 151/172 full credit.

For corrected-label totals (179/300 and 157/179), follow the [original corrected-label verification script](https://github.com/Tedabayo/vlm-smart-contract-trace-replication/blob/0065cd6f1b5a8847352cc1450980543390e0d2d4/README.md#reproduce-the-original-corrected-result-179300). It applies the label correction in memory without modifying archived files.

## Scope and limitations

- Verification checks file integrity and reproduces the researcher's recorded scores, not independent rescoring or end-to-end model reruns.
- Original GPT and Claude collection runners are unavailable; per-request invocation metadata is incomplete.
- Original public response copies include redactions. Revised primary responses are unredacted. Third-party redistribution permission is not established.
- Source reconstruction depends on Etherscan availability and API access.
- The author identified Alchemy Ethereum Mainnet as the RPC provider used with Foundry Anvil from local shell history. The archive contains no credentials.

No blanket licence is asserted for third-party code, blockchain-derived material or model outputs. For publication and scope details, see the original archive's `PUBLICATION_REVIEW.md`, `REPLICATION_SCOPE.md` and `KNOWN_LIMITATIONS.md`, or the revised archive's `publication_review/REVIEW.md` and `README.md`.
