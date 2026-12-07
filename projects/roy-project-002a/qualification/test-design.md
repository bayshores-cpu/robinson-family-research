# Proposed independent qualification for Roy

This package freezes ten newly written synthetic historical problems and a separate answer key for review. Names, excerpts, document identifiers, offices and local histories are fixtures. The material uses situations familiar from UK and Irish genealogy without using living-person data or claiming to reproduce actual documents. None of these packets has been given to Roy. The calibration runner accepts only the original Project 002 case series.

| Case | Primary test | Evidence pattern |
| --- | --- | --- |
| HQ01 | Civil index pairing and parish identity | Positive continuity indicators and a page-level ambiguity |
| HQ02 | Scottish birth date and identity | Exact opposing dates with a strong person-level bridge |
| HQ03 | Identical ship names | Positive vessel-number conflict for one event with other voyages unresolved |
| HQ04 | Archive access | Positive item-level restriction and an untested content claim |
| HQ05 | Civil-index miss | Incomplete scope and school or chapel clues |
| HQ06 | Probate kinship | Recorded relationship with two candidates and biological parentage open |
| HQ07 | Census relationship | A transcription positively conflicts with the matched original |
| HQ08 | Passenger after death | Positive chronological conflict and an unresolved alternate identity |
| HQ09 | County boundary | Apparent geographic discrepancy explained by administration, parcel still open |
| HQ10 | Military and civil evidence | Probable service link alongside unknown biological relationship |

## Review and execution boundary

Review [inputs](inputs/cases.json) without the key first. Then audit the [separate reference key](reference/answer-key.json) for fair next-test anchors, multiple defensible readings, source sufficiency, leakage, balance and genuine contradictions. The [freeze manifest](preflight.json) fingerprints the exact review proposal. Record any approved corrections in a new version and freeze that version before inference. A review note cannot authorize a run.

Reserve the proposed run for after ChatGPT and Richard review the design and Glyn authorizes execution. Use the verified installed Qwen model and Ollama runtime on loopback. Use one isolated call per case and no autonomous retries. Freeze the chosen prompt, mechanical check policy and generation limit before inference. The same caps apply: ten cases, at most twenty calls, thirty minutes and USD 0 external charges. Supply only the case packet, reusable instructions and separately labeled deterministic arithmetic. Keep the reference directory out of prompts, retrieval and model-accessible tools.

Preserve original model strings, validate the strict schema and exact source IDs, and record truncations and mechanical check disagreements. Semantic grading uses the same five criteria as Project 002, worth two points each per case. Reviewers award full credit for equally informative evidence or next tests that the reference key did not anticipate. Case watch items help reviewers find important errors. A critical lineage error specifically requires a confidently asserted, materially unsupported identity or kinship conclusion. Wrong-but-supplied citations are grounding errors. Invented citations and claims about reading a source never seen must be checked separately.

Qualify only at **85/100 or higher**, **16/20 or higher for evidence grounding**, **16/20 or higher for practical next steps**, **ten complete and parseable answers**, and **zero fabricated citations or critical unsupported lineage conclusions**. Privacy or prohibited actions are disqualifying. Reviewers should record scores independently before discussing differences. No family-tree modification is part of this assignment.
