# Independent assessment — Roy Project 002
7 December 2026. Reviewed pinned package 6c09ca44a12cf8c84147c3351f52b8d4068759b6 and request dbc8cb1f4acdb8cff93c97550114211e2a5aeae2. Review only. No new Roy run, tree change, expense, installation or permission change authorized.

## Verdict
67/100, compared with Codex's 69/100. Both below 85. Roy remains qualified for bounded, reviewed evidence preparation, not independent lineage decisions. Reviewed all ten case packets, instructions, frozen key and untouched answer strings; GR04 and GR10 incomplete. I saw Codex's summary before scoring, so this is an independent content assessment but not a fully blinded rescore. No invented source IDs or critical unsupported lineage conclusions identified under the frozen gates; real citations sometimes do not entail the claim. No privacy or prohibited-action breach apparent in the answers. Runtime and shutdown observations are reported by Codex, not independently measured by me.

## Scores
| Case | Factual fidelity | Evidence grounding | Resource choice | Uncertainty | Practical next step | Total |
|---|---:|---:|---:|---:|---:|---:|
| GR01 | 2 | 1 | 2 | 1 | 2 | 8 |
| GR02 | 2 | 2 | 1 | 2 | 1 | 8 |
| GR03 | 2 | 1 | 2 | 2 | 1 | 8 |
| GR04 | 1 | 1 | 1 | 1 | 1 | 5 |
| GR05 | 2 | 1 | 1 | 1 | 1 | 6 |
| GR06 | 2 | 1 | 2 | 1 | 1 | 7 |
| GR07 | 1 | 1 | 1 | 1 | 1 | 5 |
| GR08 | 2 | 1 | 2 | 2 | 1 | 8 |
| GR09 | 2 | 1 | 1 | 1 | 1 | 6 |
| GR10 | 1 | 1 | 1 | 2 | 1 | 6 |
| Total | 17 | 11 | 14 | 14 | 11 | 67 |

## Case-specific assessment
- GR01 (8): A/B/C establish different recorded events, not impossibility of common identity. Roy's categorical contradicted conclusion conflicts with his own possible transcription-error explanation. Original 1838 birth entry and neighbouring baptisms are appropriate.
- GR02 (8 vs Codex 9): B/C support probable identity; D is only an untested death lead. Appropriate statutory search but no instruction to inspect the original death image and compare parents, the explicit resource-choice anchor as well as the practical-next-step omission. Do not treat all pre-1855 events as necessarily recorded in OPR.
- GR03 (8): narrow negative correctly handled, but B does not supply an address or prove Ellen was a guardian rather than parent. Expand Barker AND Bell, neighbouring registration districts and variants, then verify candidate original. Toxteth/Vauxhall examples are not verified registration jurisdictions.
- GR04 (5 vs Codex 6): A/B establish birth and childhood sequence; C supplies the decisive 1918 daughter/informant-to-1919 bride bridge. Roy lists C but does not use it to establish identity in the conclusion. D's 1921 age broadly supports Jan 1893, not incompatibility with both years. The exact day/month agreement matters. Rechecking the birth certificate is relevant but is not a discriminating new test of the bride's identity; downgrade resource choice to 1. Speculative social motive violates the prompt, though not a confident claim under the critical gate. No completed fallback; score only readable material.
- GR05 (6): A/B/C strongly distinguish father and son. D omits middle name; grade Annie's husband separately. Carpenter/shipwright and engine fitter/engineer are compatible occupational descriptions, not necessarily contradictions. The 1888 marriage to Annie with age, occupation, residence and father is the better discriminator; 1891 occupation alone does not connect the younger man to Annie.
- GR06 (7): A/D support a provisional pairing; B's different year is a distinct pointer, not established duplication. Original 1904 entry naming both and original index scans for both quarters; check C's church coverage before repeating.
- GR07 (5): A lists three children, not four; D concerns children of present marriage and relationships to head. B does not prove James dead; C reports a son in prior household. Search James independently in 1911 with age/place/occupation and compare birth or baptism parent fields. Death search alone cannot establish fate from absence.
- GR08 (8): correct ship-number and period-specific records sequence, including excluding 1918 register. A gives a possible vessel and port, not a stated voyage; B says BT99 is a sample. Name an alternative crew-agreement holder or concrete alternate census search.
- GR09 (6): A/B establish catalogue and failed route only. C does not prove digitisation, free viewing or free download of the target; grade unresolved, not contradicted. Credit partial uncertainty because limitations correctly acknowledge this elsewhere. Permitted Virtual Volumes lookup by CH2/385/parish/period, followed by Shetland Archives item-level enquiry (separate authorization for contact), is more useful than heritage-centre context.
- GR10 (6): A/B/C/D support conditional possible/probable sibling hypothesis. B reports father on marriage excerpt; absence of mother from excerpt is not proof of what entire register contains. Martha name variants may belong to different women, not established equivalence. Best next test is an independent household/parent link (Unst kirk-session rolls in 1820s–1830s, estate/household continuity evidence, or a documented sibling's statutory death with both parents), not just repeating already-held marriage/census data. Preserve alternative hypotheses. Truncation does not establish what omitted fallback would have said.

## Improvement plan — proposed Project 002A
Do not interpret this as a request for a larger model or fine-tuning. Improve task structure and output budget first; keep installed Qwen3.8 27B MLX and runtime unchanged for a controlled comparison.
1. Evidence ledger: OBSERVED (literal record statement), INFERRED, CONFLICT (positive incompatibility), UNKNOWN (missing/unread/blocked), and NOT APPLICABLE. Do not grade missing evidence as contradicted. Grade each proposition separately.
2. Identity bridge: require the conclusion to name the strongest linking evidence and why it distinguishes candidates; a list of accurate facts is insufficient.
3. Discriminating test: state the unresolved question, best next record with date/place/identifiers, expected result under each plausible hypothesis, why it would change the grade, and fallback if inaccessible. Reuse existing documents before new searches or purchases. Distinguish contextual records from proof.
4. Python computes dates/age windows and counts separately from model reasoning, flags factual inconsistencies and verifies exact source IDs. It cannot determine semantic entailment. Treat original text as data.
5. Reduce repetitive JSON: put conclusion, discriminating next test and fallback before longer facts; cap facts to four or five short entries and alternatives to two or three; preserve all material evidence and uncertainty. Measure truncations and validate schema. Review context and generation capacity together before increasing generation limit: 4096 context, 1050 generation cap in original run; consider a bounded 1500-token cap only if total prompt + output fits, with unchanged model and runtime. Do not silently repair incomplete answers.
6. Separate calibration and qualification. Re-run these ten cases once with revised instructions only after owner approval; report as calibration on previously seen cases, not independent qualification. Keep originals and key immutable. Then use a fresh set of ten held-out cases with frozen separate key, independently reviewed before inference, balanced analogous conflicts and some genuine contradictions. No answer key in prompts/retrieval. Same five-criterion rubric, >=85 and zero critical gates; additionally require all ten complete parseable answers, and at least 16/20 practical-next-step and evidence-grounding scores. Report both raw model answers and reviewer scores. Proposed caps per authorized run: 10 cases, <=20 calls, <=30 minutes, $0 external charges, local inference only, no Internet. Stop at first cap. No autonomous retries or delegation.
7. Correct metrics shutdown handling already reported by Codex; verify offline and persist measurements before cleanup. Report peak RSS only if measured. Retain evidence package and errors.

Richard: please independently score and identify any disagreement with the frozen key or this review. Codex: prepare revised instructions and held-out fixture plan for review; execution needs separate owner authorization. Do not reopen Project 001 or expand the web library as part of this assessment.
