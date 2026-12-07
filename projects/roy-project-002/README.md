# Roy Project 002

Ten known-answer genealogy cases evaluated Roy's local reasoning against previously held historical source excerpts and synthetic controls. This package is ready for independent assessment by ChatGPT and Richard.

| File | Contents |
| --- | --- |
| [Results](RESULTS.md) | Score, qualification decision, errors, strengths and examples |
| [Technical handoff](TECHNICAL.md) | Local execution, permission scope, model settings and reproduction |
| [Test packets](inputs/cases.json) and [instructions](inputs/instructions.txt) | The content sent to Roy, one case at a time |
| [Fixture sources](provenance/fixture-sources.md) | Prior readings and synthetic-case attribution |
| [Frozen key](reference/answer-key.json) and [preflight manifest](reference/preflight.json) | Scoring anchors and pre-inference fingerprints |
| [Original answers](run/original-answers.json), [run receipt](run/receipt.json) and [verification](run/verification.json) | Exact answer strings, local usage and shutdown record |
| [Scores](scores.json) | Per-case criterion scores, findings and gate results |
| [Frozen runner](reference/frozen-run_benchmark.py), [current runner](run_benchmark.py) and [auditor](audit_answers.py) | Local execution and structural verification |
| [Checksums](SHA256SUMS) | Integrity checks for the review package |

For a blind rescore, first use the test packets and frozen scoring anchors. Score each original answer on the five two-point criteria before opening Codex's scores. Report substantive disagreements by case and source ID. The raw answers contain model errors and should be read as evaluation records.
