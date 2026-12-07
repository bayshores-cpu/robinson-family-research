# Roy Project 002 results

**69/100. The benchmark fell 16 points short of the 85/100 target.** The assessment found zero fabricated citations and zero critical unsupported lineage conclusions. Roy was strongest at restating record facts and weakest at designing a next check that could settle the disputed claim.

All ten offline cases were attempted on the existing local model on 7 December 2026. Eight answers were complete and two reached the generation limit. The scoring credits legible material in those two originals and records the missing or incomplete sections. The frozen answer key was prepared separately before inference. The scores below are Codex’s assessment. ChatGPT and Richard have been asked to rescore them.

| Criterion | Score |
| --- | ---: |
| Factual accuracy | 17/20 |
| Evidence grounding | 11/20 |
| Resource selection | 16/20 |
| Uncertainty and conflicting evidence | 14/20 |
| Practical next step | 11/20 |

| Case | Score | Main finding |
| --- | ---: | --- |
| GR01 · Civil registration and parish evidence | 8/10 | Correct record distinction. Too categorical about ruling out the same child. |
| GR02 · Scottish parish and statutory records | 9/10 | Sound linkage. Omitted an original death-image parent check. |
| GR03 · Missing Liverpool birth index | 8/10 | Good uncertainty handling. Referred to a school-entry address absent from the packet. |
| GR04 · Conflicting ages | 6/10 | Favoured the right birth evidence. Missed the decisive bridge in its reasoning and speculated about motive. Truncated. |
| GR05 · Two same-name tradesmen | 6/10 | Separated the two men. The proposed check weakly connects the engineer to Annie. |
| GR06 · Marriage index pairing | 7/10 | Kept the couple provisional. Favoured a single explanation for the 1903 hit too readily. |
| GR07 · Census and fertility | 5/10 | Rejected the strongest false inferences, then conflated four in the fertility figure with the three listed children. |
| GR08 · Maritime census absence | 8/10 | Good period-specific source choice. Treated a vessel mention as a voyage clue more strongly than warranted. |
| GR09 · Blocked archive catalogue | 6/10 | Described the access limits accurately elsewhere but graded lack of evidence as contradiction. |
| GR10 · Competing Unst kinship | 6/10 | Kept the sibling hypothesis conditional. The proposed test did not resolve the parental identity. Truncated. |

## Examples from Roy's original answers

- In the Unst sibling case (GR10), Roy wrote, “It is possible that Catherine and Magnus were siblings, but the evidence is not sufficient to confirm this.” He raised plausible same-name alternatives. His proposed marriage-register check could help distinguish households, but it would still need evidence directly linking both children to the same parents.
- In the maritime case (GR08), Roy recommended determining the ship’s official number through the Crew List Index Project before pursuing BT 99 for the relevant period. He correctly excluded the register that starts in 1918 and treated the absence from a limited census search as inconclusive.
- In the archive case (GR09), Roy treated a 403 as contradicting that the image was freely available. A blocked catalogue route establishes an access failure on that route. It leaves the image, household content and download conditions unresolved.

## Recorded execution

- Ten model calls out of twenty allowed. Observed local run window about 4 minutes 26 seconds, under the 30-minute cap.
- 5,807 input and 8,973 generated tokens. The running total for request time was 265.521 seconds. Generation averaged about 38.45 tokens per second over Ollama’s measured decoding time.
- The benchmark made zero web retrievals and incurred USD 0 in external charges. Ollama stopped and the loopback port was verified closed.
- A permissions error in the shutdown check interrupted the final metrics write. Per-call timings and the original answer archive were already saved. Peak memory is unavailable for this run. The technical handoff records the follow-up check and the runner correction.

The [original answer strings](run/original-answers.json), [scoring findings](scores.json), [frozen key](reference/answer-key.json) and [technical handoff](TECHNICAL.md) support independent review. This is an offline reasoning score. It provides no qualification for independent family-tree updates.
