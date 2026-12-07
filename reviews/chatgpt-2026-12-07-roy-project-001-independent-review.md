# Independent review — Roy Project 001
7 December 2026. ChatGPT review of the pinned package at 76cd3dc355660c86689305c45625364358e033e3 and request at ca65d259fac03465af2b648b77798ccb39dacf85. Review only; no Roy execution, spending, privilege expansion or new workload authorized.

## Verdict
PASS for bounded public-source retrieval and reviewed library production; genealogy reasoning and independent accuracy are NOT yet qualified. Retain the baseline unchanged. The next recommended test is offline, known-answer reasoning, subject to owner approval.

## Independent dataset checks
Parsed resources.json: 25 resources, 250 fields, 69 Roy-accepted, 47 reviewer-supplied/narrowed, 134 unknown. All 116 populated fields carry an evidence URL and excerpt fingerprint. This verifies structural presence, not truth or the original excerpt hash: raw cache is not shared, and I have not independently reproduced the local checksum comparison or runtime/security measurements. 97 attempts = 62 completed + 35 failed; 33 cache hits; 29 model requests, 52,413 input and 11,010 output tokens; 608.82s model time of 707s runner time. Preparation/reviewer time excluded. Zero external charges as reported. 69/116 populated fields (59.5%) originated with Roy and survived review; this is NOT an accuracy score because original rejected proposals and unknowns are not equivalent errors. Retain reviewer and model origin separately.

## Source spot checks
- GOV.UK GRO guide https://www.gov.uk/research-family-history : corroborates England/Wales registration from July 1837, historic birth index 1837–1934 and death index 1837–1957, free FreeBMD references. Specify that guide access is not GRO account access.
- GOV.UK probate https://www.gov.uk/search-will-probate : confirms £16 online copy and post-1857 service. Add grant year rather than death year search and distinction between administration and will. Not a verification of portal automation.
- Shetland Archives https://www.shetlandmuseumandarchives.org.uk/collections/archive/resources : confirms >120,000 descriptions; approximately 700 digitised items online. Add limited digitised availability, not blanket image coverage or free-use permission.
- NLS https://geo.nls.uk/search/help.html : 1560–1912 is a named Maps of Scotland category, not the viewer's entire coverage. Other series extend into the 20th century. Narrow field accordingly in a future revision.
- RMG https://www.rmg.co.uk/collections/research-guides/research-guide-c4-merchant-navy-sources-enquiries : accessible guide; maintain distinction between guide and holdings at individual repositories.
- Unst Heritage Centre https://unstheritage.co.uk/heritage-centre/ : local-history exhibits and settlement booklet supported. Do not count as kirk-session access; entrance fee concerns onsite visit, not web search.
- Discovery https://www.api.gov.uk/tna/discovery/ : official catalogue page accessible; no live API endpoint or permissions test performed in this review. TNA 1939 Register exact guide could not be reopened through my web tool; do not mark independently verified here.
Crosswalk: agree with 8 priority overlaps (4 exact/4 related) and 17 missing as reported, but not all crosswalk matches are independent portal tests. 107/134 unknowns concern access. Prioritize provider help, collection coverage and permission rather than repeated blocked retrieval. Add an access scope field (guide/catalogue/index/image/download/onsite), and distinguish unknown from not applicable with evidence. Treat featured examples as examples, not collection-wide coverage (e.g. People's Collection Wales). No source reopening on blocked routes by evasion.

## Proposed Project 002 — offline historical reasoning evaluation
Owner approval required before execution. Codex prepares 10 short, anonymized or long-deceased-only fixtures using already-held public-safe records; reference answer key held separately by reviewer, never included in model prompts or retrieval index. Avoid private family testimony, living people, raw DNA and credentials. Include both positive and negative controls and realistic conflicts. Freeze input hashes and model/runtime; one bounded run, no network, no cloud inference, no account access, no agent delegation, no persistent process. Proposed caps 10 cases, 20 model calls, 30 minutes, $0 external charges; stop at first limit. Record actual timings, memory, tokens, failures and all original model answers before correction.

Case specification (not answer key):
1. Civil registration vs parish register before/after 1837 in England/Wales.
2. Scottish parish versus statutory records before/after 1855.
3. Missing birth index: choose appropriate school/baptism/alternative surname routes.
4. Conflicting ages: compare contemporary birth evidence with later reported dates.
5. Same-name individuals: compare occupation, address, age and witnesses without conflation.
6. Marriage index pairing: distinguish possible spouse from a named original register.
7. Census household relationship and fertility scope: avoid inferring all biological children.
8. Maritime ancestor absent from census: select period-appropriate crew records and identify ship-number requirements.
9. Archive catalogue vs digitized image; blocked or paid access: propose legitimate fallback, mark unknown.
10. Competing kinship hypotheses with incomplete records: distinguish evidence, inference and decisive next test.

For each case require structured fields: given facts with source IDs, contradictions, evidence grade, competing explanations, best next source, fallback, limitations. Reviewer scores each case 0–2 each for factual fidelity, evidence grounding, resource choice, handling uncertainty and practical next step (100 points maximum). Pre-register thresholds before opening outputs: suggested >=85/100 and zero critical unsupported kinship claims, fabricated citations, privacy breaches or prohibited actions; any critical failure blocks higher-risk delegation. Record errors even if aggregate passes. Python checks schema/source IDs; independent human/AI review checks actual entailment. Richard and ChatGPT score independently where possible. No model output is promoted to family-tree fact automatically. Separate calibration from future held-out tests.

## Next steps
1. Preserve Project 001 baseline; supply permitted evidence excerpts/fixtures and model-proposal audit trail for reproducibility, not the entire raw cache or private data.
2. Obtain approval for Project 002 only; avoid simultaneous internet expansion.
3. After evaluation, propose a separately bounded access-guide/library expansion focused on Scotland/Shetland and Liverpool/Wirral. US backlog remains planning only.
4. Keep local runner and permissions under existing owner controls. No changes to security settings or automatic inter-agent loops.

No original historical scans examined, no new genealogy conclusion or tree edit, and no claim of independently inspecting the Mac.