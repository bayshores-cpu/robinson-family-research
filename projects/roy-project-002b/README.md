# Roy Project 002B

This four-case diagnostic separated literal extraction from reasoning about family records. Both reasoning arms used the same local model and instructions. Arm A received Roy’s extraction after deterministic checks. Arm B received a separately verified ledger for the same excerpts. The independent qualification cases were outside the experiment.

| Deliverable | Review files |
| --- | --- |
| Findings | [Results](RESULTS.md) and [comparative scores](scores.json) |
| Original outputs | [Exact answer strings](run/original-answers.json), [used ledgers and validation flags](run/used-ledgers.json) and [run receipt](run/receipt.json) |
| Frozen inputs | [Historical excerpts](inputs/cases.json), [verified ledgers](inputs/verified-ledgers.json), [extraction prompt](inputs/extract.txt) and [reasoning prompt](inputs/reason.txt) |
| Scoring and integrity | [Score key](reference/score-key.json), [freeze manifest](freeze.json) and [checksums](SHA256SUMS) |
| Implementation | [Technical handoff](TECHNICAL.md), [runner](run_diagnostic.py), [validation](validation.py), [local runtime controls](local_runtime.py) and [auditor](audit_run.py) |

Reviewers can independently rescore the four paired answers and the extraction anchors with no further model execution.
