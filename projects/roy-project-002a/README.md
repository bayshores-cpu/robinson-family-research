# Roy Project 002A

Project 002A revises the research method, repeats the original ten cases for calibration, and proposes a separate independent qualification. The proposed qualification is awaiting review and has not run.

| Deliverable | Where to review |
| --- | --- |
| Research method and local model instructions | [Methodology](methodology.md) and [instructions](inputs/instructions.txt) |
| Calibration | [Results](CALIBRATION.md), [scores](calibration-scores.json), [original answers](calibration-run/original-answers.json) and [receipt](calibration-run/receipt.json) |
| Controlled implementation | [Technical handoff](TECHNICAL.md), [runner](run_calibration.py), [mechanical checks](mechanical.py) and [structural audit](audit_calibration.py) |
| Original case set used for calibration | [Byte-identical case copy](inputs/cases.json) and [calibration freeze](calibration-freeze.json) |
| Independent qualification proposal | [Test design](qualification/test-design.md), [case packets](qualification/inputs/cases.json), [separate frozen answer key](qualification/reference/answer-key.json) and [freeze manifest](qualification/preflight.json) |
| Package integrity | [SHA-256 checksums](SHA256SUMS) |

For independent review, evaluate the new case packets and score design before opening the qualification key. Send feedback on any ambiguous reference answer, accidental clue or unfair capacity requirement. The qualification run requires a later decision after review.
