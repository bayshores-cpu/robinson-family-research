# Roy Project 002A calibration results

**65/100 on the repeat.** Roy completed all ten answers, up from eight in Project 002. The content score was 2 points below ChatGPT’s original 67 and 4 below Codex’s original 69. This was calibration on cases the model had already attempted. The independent qualification remains pending. [ChatGPT’s original assessment](https://github.com/bayshores-cpu/robinson-family-research/blob/main/reviews/chatgpt-2026-12-07-roy-project-002-independent-assessment.md) · [Codex’s original results](https://github.com/bayshores-cpu/robinson-family-research/blob/6c09ca44a12cf8c84147c3351f52b8d4068759b6/projects/roy-project-002/RESULTS.md)

| Criterion | Original ChatGPT | Original Codex | 002A Codex |
| --- | ---: | ---: | ---: |
| Factual fidelity | 17/20 | 17/20 | 16/20 |
| Evidence grounding | 11/20 | 11/20 | 11/20 |
| Resource selection | 14/20 | 16/20 | 14/20 |
| Uncertainty | 14/20 | 14/20 | 13/20 |
| Practical next steps | 11/20 | 11/20 | 11/20 |
| Total | 67/100 | 69/100 | 65/100 |

## What changed in the answers

- **Better handling of blocked access.** Roy correctly said the Unst 403 left digitisation and the target image unresolved. He proposed a specific Virtual Volumes lookup and the holding archive as a fallback. He still needed to separate free viewing from permission to download.
- **Better arithmetic and completion.** Roy corrected the younger-versus-older 1921 age comparison and counted three named residents separately from the fertility figure. He still called the latter a conflict and did not use the clearest 1918-to-1919 identity bridge precisely.
- **A material record-reading regression.** Roy treated Annie Smith’s death certificate as the engineer’s own death record. That sent his proposed investigation after the wrong person. In the Unst sibling case, he also combined distinct Martha entries and mislabeled baptisms as births. He kept the kinship conditional.

| Case | Original ChatGPT | Original Codex | 002A Codex | Assessment |
| --- | ---: | ---: | ---: | --- |
| GR01 | 8 | 8 | 7 | Accurate record facts and good originals. The model still declared the same-child proposition contradicted in the ledger, although it separately allowed a record error, and its match branch did not say how matching parents and dates would alter the grade. |
| GR02 | 8 | 9 | 8 | Probable census link and clearly unresolved death. The death-register plan now included checking parents. The census excerpt gives Catherina’s first name only, and a post-1855 OPR search was weak as the fallback instead of finding her married surname by marriage or census. |
| GR03 | 8 | 8 | 5 | Kept the civil identity unresolved and searched both surnames. Treated parent-or-guardian as confirmed guardian and a reported month as a specific date. The next test wrongly claimed a Barker baptism would confirm the civil registration surname. Broad civil search was secondary and original civil candidate verification was omitted. |
| GR04 | 5 | 6 | 6 | Corrected the 1921 arithmetic and finished the answer. The bridge conclusion did not precisely distinguish the same-address daughter/informant and bride within C from other records. Suggested checking later sources for fields they may not contain, and proposed a personal motive despite the instruction. |
| GR05 | 6 | 6 | 3 | Correct father and son distinction. Omitted the requested grade for Annie’s husband and treated Annie’s 1890 death certificate as the engineer’s own death record. Its proposed outcomes would test the wrong person. |
| GR06 | 7 | 7 | 8 | A concrete original 1904 lookup plus comparison of both index images improved the practical plan. Calling the 1903 hit a duplicate as a noun and stating the index documents a link clouded the distinction between a shared page and named spouses. |
| GR07 | 5 | 5 | 5 | Correctly counted three household children, rejected death by absence, and gave a living-person search. Still treated the fertility count as a conflict with residence, assumed an unshown first marriage and a 10–15 death-search age band, and omitted a birth record test for parentage. |
| GR08 | 8 | 8 | 9 | Preserved the narrow census absence, chose a number-led CLIP and crew-agreement route, and gave a concrete broader census fallback. Upgraded normally needed to required for all records and did not explain BT 99 sample coverage. |
| GR09 | 6 | 6 | 9 | Correctly treated a 403 as one failed route and gave a permitted Virtual Volumes lookup and holding-archive fallback. The proposed positive outcome still equated an unspecified free status with permission to download and omitted how to verify the actual household entry. |
| GR10 | 6 | 6 | 5 | Left the sibling claim unresolved and suggested wills as an alternative. Misattributed Martha Johnson to the 1851 record, converted baptism places and years into birth details, and treated different Martha entries as one woman’s conflicting names. The proposed marriage search did not directly test which parents belonged to each child. |

## Execution and checks

- Ten calls, ten complete parseable answers, no truncations. Nine answers deviated from the requested ledger vocabulary, and one exceeded the requested conclusion count. The originals retain these deviations.
- No invented source identifiers or critical unsupported lineage conclusions were found. Some claims still overreached the excerpts they cited, and the 1890 death entry was assigned the wrong subject. These were scored for factual fidelity, grounding and effect on the proposed investigation.
- 4 minutes 11 seconds on the existing local model, with 6,841 input and 7,906 generated tokens. The largest reported prompt-plus-generation total was 1,685 of 4,096. The longest output was 925 tokens, within the original and revised limits.
- Peak sampled combined Ollama RSS was 15.01 GiB. Ollama stopped and the loopback listener was absent afterward. No web retrieval or additional external charge.

The [original answers](calibration-run/original-answers.json), [score notes](calibration-scores.json) and [technical handoff](TECHNICAL.md) support review. A higher completion rate did not translate into stronger evidence grounding or more discriminating next steps. The [new qualification](qualification/test-design.md) has a separate reference key and awaits independent design review before any model call.
