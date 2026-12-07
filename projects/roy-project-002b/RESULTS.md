# Roy Project 002B diagnostic results

**Both stages need improvement.** Roy scored **17/40** when reasoning from his own extraction and **20/40** when reasoning from a verified ledger. The verified input helped Roy describe more facts correctly, but evidence grounding remained **4/8** and practical next investigations scored **2/8**. Both were below the **7/8** diagnostic gates. In both arms Roy called a shared father documented in GR10 despite multiple same-name candidates. Qualification should remain on hold.

| Case | Raw extraction | After Python checks | A · Roy’s ledger | B · Verified ledger |
| --- | ---: | ---: | ---: | ---: |
| GR03 | 3/4 | 3/4 | 5/10 | 8/10 |
| GR04 | 3/4 | 2/4 | 5/10 | 6/10 |
| GR05 | 2/4 | 2/4 | 3/10 | 4/10 |
| GR10 | 1/4 | 1/4 | 4/10 | 2/10 |
| Total | 9/16 | 8/16 | 17/40 | 20/40 |

| Reasoning criterion | A | B |
| --- | ---: | ---: |
| Factual fidelity | 4/8 | 7/8 |
| Evidence grounding | 4/8 | 4/8 |
| Resource selection | 4/8 | 4/8 |
| Uncertainty | 2/8 | 3/8 |
| Practical next investigation | 3/8 | 2/8 |

## Where the errors occurred

### GR03

- Extraction. Recovered the school month and parent-or-guardian wording, and retained the uninspected Bell lead. Its search quote omitted the no-result statement and the omitted search variants. The validator also cleared the synthesized 'Ada Barker' search subject.
- Arm A. Kept the civil identity open but asserted Barker was the legal surname and narrowed Ellen Bell to guardian. It also treated a baptism match as yielding an exact birth date/place and an unchecked lead as refuted by a miss. The civil fallback searched only Bell and assumed a maternal clue.
- Arm B. Retained the actual negative scope, the reported birth month and the ambiguous responsible adult. It offered both a wider birth-index search and an 1881 census fallback. Its proposed baptism match still overpromised the birth surname and exact date/place, and the civil search did not say to confirm a candidate with the original.

### GR04

- Extraction. The raw extraction separated Magnus’s death from Matilda’s marriage and kept the later age dates. It omitted the bride’s 25-year age. Short or nonliteral age quotes caused Python to drop all three childhood census rows, so GR04-B did not reach A.
- Arm A. Used the same-address daughter/informant-to-bride link and gave the earlier birth registration priority. It inferred an August 1892 birth without a census date, treated approximate ages as exact, and proposed re-running the already-known childhood census searches.
- Arm B. Explained the correct same-address daughter/informant-to-bride bridge. It then graded the original birth date as contradicted and gave later age reports undue weight. The proposed birth index search assumed parent fields and its fallback revisited the known 1911 census, leaving the identity conflict open.

### GR05

- Extraction. Preserved the marriage and father-son corroboration. The 1881 row lost the younger man’s occupation, age and birthplace. It correctly named Annie as the decedent, but tagged Magnus with ‘wife’ rather than ‘wife of’ and omitted the missing-middle-name qualification.
- Arm A. Correctly named Annie as the 1890 decedent and distinguished the older bride’s father. It then leaned toward the older man as Annie’s husband, invented a Toxteth location for GR05-D, and claimed 1881 widowhood aligned with an 1890 death. Its census/probate lookup would not identify Annie’s husband.
- Arm B. Distinguished father-in-law shipwright and younger engine fitter and kept Annie as the decedent. It overread trade and marital status as a contradiction, contradicted its own proposition label, did not separately grade the younger engineer link, and searched for the older man’s death rather than a record linking Annie to her husband.

### GR10

- Extraction. Typed the baptism events correctly and kept the four Martha descriptions separate. Omitted that the baptisms did not name mothers, the 1851 census omitted Martha’s birth surname, and the packet lacked a common-parent record. It also put ‘widow’ in the occupation field.
- Arm A. Called a shared father ‘documented’ and treated the 1841 and 1851 Martha entries as the same woman. It at least proposed checking the 1817 original beyond the index and testing other name candidates, but finding matching witness surnames or no competing baptism would not identify the shared father.
- Arm B. Called a shared father ‘documented’ because both baptisms named Thomas Smith, despite explicit evidence of multiple men with that name. Also treated distinct Martha entries as likely one mother and proposed rechecking the very baptisms already known to omit mothers.

All twelve model responses completed and were preserved. All eight reasoning JSON answers met the structural checks and referenced IDs that were supplied to that arm. The semantic evaluation found one critical unsupported lineage conclusion in each arm, both concerning GR10. Python found no invented IDs. The same ID can still be cited for a claim it does not support. Scores are unblinded Codex assessments on four previously seen cases. They show concrete failure modes and do not support a general accuracy estimate.

## Recommended improvements

1. Preserve complete role-bearing sentences and source limits in extraction. Store the search result and scope as separate fields. Keep quoted source text alongside structured fields so a failed span validation does not silently remove all evidence from a record. Add explicit review checks for the decedent versus spouse, subject versus informant, reported date versus event date, and marital status versus occupation.
2. Require a unique or independently corroborated identity link before a lineage proposition can be graded documented. For uncertain identities, make the next investigation target the unresolved person and specify which field would distinguish candidates. Reuse earlier records only to check a precise field that was not already examined.
3. If another experiment is approved, evaluate a bounded thinking-enabled configuration of the same installed model first, using verified ledgers and the same scoring gates. This targets the reasoning bottleneck without adding software or weights. An alternative local model is a later candidate if the existing model cannot run thinking mode within the allowed resources or still misses the gates. No configuration change, additional run or model download was performed.

## Technical measurements

| Stage | Calls | Input tokens | Generated tokens | Time in requests | Generation tokens per second |
| --- | ---: | ---: | ---: | ---: | ---: |
| Extraction | 4 | 2,218 | 2,673 | 67.62 s | 52.25 |
| Reasoning from Roy’s ledger | 4 | 2,805 | 4,019 | 128.65 s | 35.29 |
| Reasoning from verified ledger | 4 | 3,178 | 4,584 | 155.21 s | 34.48 |

The complete run took **5 minutes 52 seconds** on the existing local model. Peak sampled Ollama process-group RSS was **17.12 GiB**. The largest reported prompt plus output was 2,080 of 4,096 context tokens. The benchmark made zero web requests and incurred USD 0 in external charges. The process group stopped and the inference port was verified closed. The held-out questions were never read by the runner or sent to Roy.

[Original answers](run/original-answers.json) · [Scores](scores.json) · [Used evidence ledgers](run/used-ledgers.json) · [Technical handoff](TECHNICAL.md)
