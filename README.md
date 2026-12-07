# Evaluating Evidence Representations for AI-Based Ethereum Smart Contract Vulnerability Analysis

This repository accompanies a KTH master's thesis on how three AI models analyse 20 historical Ethereum smart-contract exploits under five evidence conditions. The study evaluates 300 responses for vulnerability classification, root-cause explanation, and evidence localisation.

## Revised primary results (v0.2.0)

The revised thesis uses 300 scored responses: 180 original responses from A, B-VLM and C-VLM, and 120 regenerated responses from B-LM and C-LM after removal of incident-identifying trace headers.

| Evidence condition | Correct classifications |
| --- | ---: |
| A | 39/60 (65.0%) |
| B-VLM | 16/60 (26.7%) |
| B-LM | 25/60 (41.7%) |
| C-VLM | 44/60 (73.3%) |
| C-LM | 46/60 (76.7%) |
| **Total** | **170/300 (56.7%)** |

Under the corrected MetaPool label, 132/170 correctly classified responses (77.6%) receive full credit for root-cause explanation and applicable evidence localisation. Requiring full execution localisation as well in combined conditions yields 125/170 (73.5%). Under the original MetaPool label the revised classification total is 162/300.

### Revised replication archive

See [GitHub Releases](https://github.com/Tedabayo/vlm-smart-contract-trace-replication/releases) for `v0.2.0-revised-results` and its asset `Thesis_Replication_v0.2.0-complete.zip`. Until that asset is published, the public release contains only the original experimental response and scoring records.

The revised archive contains the complete 300-response primary-analysis dataset (180 retained original responses and 120 regenerated responses), neutral trace inputs, final numerical scoring records, the retrospective B1 contamination audit, permitted request records, and the O1 source reconstruction procedure. All 300 response files are unchanged from the supplied local research archive and match the final score records by SHA-256. The original v0.1.0 release remains available for historical sensitivity-analysis records. Third-party source excerpts and full C-LM request bodies are reconstructed locally rather than redistributed.

Extract the revised archive and run:

```sh
python3 verify_revised.py
```

For source-input and reconstructed request verification, run:

```sh
python3 O1_source_reconstruction/retrieve_and_verify.py --output ./reconstructed
python3 verify_revised.py ./reconstructed
```

The revised archive was tested against the author's previously retrieved source files: 270/270 source files matched, along with all 180 non-source inputs and all 300 primary-response hashes. The score CSV and JSON agree for all 300 records. Historical Table 7.2 values are transcribed from the thesis; revised values are recomputed from recorded scores.

### Header sensitivity analysis

Using the corrected MetaPool label in both datasets, B-LM classification decreased from 35/60 (58.3%) to 25/60 (41.7%); C-LM increased from 45/60 (75.0%) to 46/60 (76.7%). The aggregate classification result changed from 179/300 to 170/300. Changes in invocation controls, run-to-run variation and the Harvest source-input deviation prevent attribution exclusively to header removal. The visual and structured-text representations are not information-matched.

The original v0.1.0 release below remains unchanged and is retained for inspection of the original experiment and sensitivity analysis.

## Original experimental results

In the original experimental runs, the models correctly classified **179 of 300 responses (59.7%)** under the corrected MetaPool reference label. Among those 179 responses, **157 (87.7%)** received full credit for both root-cause explanation and applicable evidence localisation. For the combined source-and-trace conditions, this localisation measure uses the source-localisation score.

The correction changes the reference class for MetaPool (`case_09`) from Improper Input Validation to Business Logic Flaw. Seven existing responses receive classification credit under the corrected label. Both analyses use the same 300 responses and the same researcher-assigned root-cause and localisation scores.

## Original research archive (v0.1.0)

Download the research archive from the [v0.1.0 release](https://github.com/Tedabayo/vlm-smart-contract-trace-replication/releases/tag/v0.1.0-results-audit). The ZIP contains a partial replication and results-audit package.

- **Experimental evidence.** The archive contains 100 case-and-condition prompts, 20 distinct Perfetto visualisations, and 20 distinct structured-text traces. The combined conditions reuse the corresponding trace files.
- **Provenance.** The archive includes public-chain transaction identifiers for all 20 incidents, source-selection notes, retrieval guidance, and SHA-256 records for 270 withheld source-excerpt positions.
- **Responses and scoring.** The archive contains 300 model-response records and 41 original scoring files. The researcher scored the original responses. The public copies of 100 responses contain redactions.
- **Verification.** The package includes a checksum manifest, input-coverage checks, an offline aggregation script, historical preparation scripts, and documentation of the publication review and methodological limitations.

## Source-input reconstruction

The [source reconstruction package](O1_source_reconstruction/README.md) provides a retrieval script, historical contract addresses, extraction manifests and SHA-256 verification records for Conditions A, C-LM and C-VLM.

On 3 December 2026, the thesis author successfully reconstructed all 90 unique excerpts (270 condition-specific files) from Etherscan API V2 in a consolidated retrieval test. All reconstructed excerpt hashes matched the revised experimental input manifest, which was also checked against the revised local experimental archive. The procedure requires Python 3, internet access and an Etherscan API key.

Third-party contract source code is not directly redistributed. The original v0.1.0 release remains unchanged. Compatibility with its withheld-file records and end-to-end model reruns have not been independently verified.

## Offline verification of original results (v0.1.0)

Download and extract the v0.1.0 research archive. Run the commands below from the extracted directory containing `reproduce_aggregates.py` and the `scoring/` folder.

### Reproduce the original corrected result (179/300)

Run the following command with Python 3 in a Bash-compatible shell. It first runs the archive's original consistency checks, then applies the corrected MetaPool label in memory. It prints each classification that changes and the two corrected totals. The archived files remain unchanged.

```sh
python3 - <<'PY'
import runpy

audit = runpy.run_path("reproduce_aggregates.py")
correct = set()

for row in audit["cls"]:
    key = (row["case"], row["condition"], row["model"])
    is_correct = row["correct"]

    if row["case"] == "case_09":
        is_correct = row["stated"] == "Business Logic Flaw"
        if is_correct != row["correct"]:
            print("Changed classification:", *key)

    if is_correct:
        correct.add(key)

full_credit = sum(
    (row["case"], row["condition"], row["model"]) in correct
    and row["root_cause"] == "2/2"
    and row["localisation"] == "2/2"
    for row in audit["reason"]
)

assert (len(correct), full_credit) == (179, 157)
print(f"Corrected classifications: {len(correct)}/300")
print(f"Full credit on both measures: {full_credit}/{len(correct)}")
PY
```

Expected final output:

```text
Corrected classifications: 179/300
Full credit on both measures: 157/179
```

### Verify the original v0.1.0 results (172/300)

To check the frozen files, input coverage, and original scoring totals separately, run:

```sh
python3 verify_package.py
python3 verify_input_coverage.py
python3 reproduce_aggregates.py
```

The original aggregation script uses the earlier MetaPool label. It reproduces **172/300** correct classifications, of which **151/172** received full credit for both root-cause explanation and applicable evidence localisation.

## Scope and limitations

The archive supports inspection of the included traces, file-integrity checks, and verification of aggregate results from the recorded scores. The original release withholds third-party Solidity/Vyper source excerpts; the separate reconstruction procedure described above recovers the source inputs of the revised experimental archive. Complete independent reproduction of all commercial model requests remains limited by incomplete per-request invocation metadata and the absence of an end-to-end replication test. The original v0.1.0 public response copies include redactions; the revised archive uses the unredacted primary response files from the local research archive. No blanket redistribution permission is established. Public source reconstruction also depends on continued Etherscan availability and API access. The original GPT and Claude collection runners are unavailable. The aggregate checks reproduce the researcher's recorded judgments and do not independently re-score the responses.

The researcher identified Alchemy Ethereum Mainnet as the RPC provider used with Foundry Anvil for transaction reconstruction, based on locally reviewed shell history. The archive contains no credentials. This attribution does not establish redistribution rights for third-party data.

No blanket licence is asserted for third-party source material, blockchain-derived material, or model-generated content. For the original v0.1.0 archive, see `PUBLICATION_REVIEW.md`, `REPLICATION_SCOPE.md`, and `KNOWN_LIMITATIONS.md`. For the revised v0.2.0 archive, see `publication_review/REVIEW.md` for the publication record and `README.md` for the scope and limitations.
