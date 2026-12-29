# Accuracy Audit — Robinson / Winkler Family Tree Research (Tree 73996324)

**Date:** 29 December 2026 (ET)  
**Scope:** Primary-artifact audit of Ancestry tree 73996324 backup (`/workspace/ancestry-reexport/2026-12-29-pre-compliance.ged`, 671 individuals), `/workspace/tree-compliance/`, `/workspace/person-dossiers/` (690 folders), `/workspace/sp-2026-12-29/`, `/workspace/holly-tree-audit/`, and fresh inspections of `bayshores-cpu/robinson-family-research` (public) and `bayshores-cpu/robinson-dna-research-private` (private).  
**Rules observed:** Read-only on Ancestry; nothing purchased; nobody contacted; no living-person names or private details are repeated in this public file (full living-person leak details are recorded in `bayshores-cpu/robinson-dna-research-private` at `audits/2026-12-29-living-person-privacy-leaks.md`).

**Why this audit was run:** Within a single 15-minute exchange on 29 December 2026, the research assistant (1) offered to run an Unst kirk session sweep (`CH2/385`) that had already been completed on 26 December with a negative result; (2) called Magnus Smith's 1822 Unst baptism image (`011/20/9`) an unopened 6-credit lead when it had already been purchased, transcribed, and committed on 24–27 December; and (3) incorrectly cited a living person from a separate, unrelated research line in DNA reasoning for Robinson/Smith Shetland DNA on Glyn Robinson's bloodline; details held locally.

---

## Summary of Findings by Category (Ranked by Impact)

| Priority | Category | Count | Severity |
|---|---|---:|---|
| 1 | Living-person privacy leaks & private-scope files in the **public** repo | 3 leak clusters (14+ living/presumed-living individuals) + 5 Holly-side audit files | **URGENT** |
| 2 | Overstated confidence & CONFIRMED-only rule violations | 6 systemic/specific failures (45+ index-only citation refs across edit logs) | **HIGH** |
| 3 | Work reported done that wasn't / reported new when already done | 5 concrete instances (including 273/550 dossiers with zero external sources) | **HIGH** |
| 4 | Contradictions between documents and the live tree | 5 documented contradictions | **HIGH** |
| 5 | People attached to the wrong family / structural tree errors | 5 unresolved items (1 identical duplicate, 3 dual-father siblings, 1 doubtful marriage, etc.) | **MEDIUM–HIGH** |
| 6 | Cross-contamination between unrelated research threads | 2 instances (1 severe live-chat error; 1 public-repo mislabeling; 0 records from the separate unrelated line in tree/repos) | **HIGH in chat / CLEAN in tree** |

---

## 1. WHAT HOLDS

1. **No data from the separate, unrelated research line leaked into Ancestry tree 73996324 or either GitHub repo.** Exhaustive scans of `/workspace/ancestry-reexport/2026-12-29-pre-compliance.ged`, all 690 folders in `/workspace/person-dossiers/`, `/workspace/tree-compliance/`, `bayshores-cpu/robinson-family-research`, and `bayshores-cpu/robinson-dna-research-private` found **zero** people, local records, or DNA leads from that separate line attached to the Robinson or Winkler trees. The only related string in the GEDCOM is the title of a personal photo on Holly's own profile; details held locally. The DNA blunder was a live-chat hallucination/recall failure, not a tree corruption.
2. **Primary-image ScotlandsPeople and Archion work is genuinely solid where images were actually read.**
   - The four ScotlandsPeople images opened on 29 Dec 2026 (`/workspace/sp-2026-12-29/READINGS.md`) were read accurately: Gilbert Edwardson (d. 1867, Unst `011/19`) and Samuel Edwardson (d. 1873, Unst `011/13`) both name Edward Donaldson and Bertha Jack, properly tying them as brothers of Daniel Edwardson; Alexander Cargill (1803, Arbroath `40/236`) and Mary Cargill (1806, Arbroath `40/263`) were correctly left off the tree because they do not resolve Charles Cargill's conflicting parentage (C47).
   - Holly's German church-book work in `/workspace/holly-tree-audit/archion/` includes 10 downloaded primary register images (Bad Dürkheim, Wachenheim, Drolshagen/Spickermann) and 48 Archion references in `/workspace/holly-tree-audit/edit-log.md`.
   - Compliance Batch 1 fixes D1–D5 (`/workspace/tree-compliance/edit-log.md:6-35`) removed genuinely wrong facts (George Friedrich Roeder Sr.'s wrong Civil War pension index, Matilda Smith's wrong 1893 alternate birth, Flora Roeder's unsourced 1902 alternate death) and added Jane Wade's maiden name from her son's 1858 Batley birth certificate.
   - Conflict Fix Batches 2–4 (`/workspace/cf2/`–`/workspace/cf4/`) downloaded and read real register/census images before removing George Robinson's wrong 1911 Birkenhead residence (C62) and Catharine Johnson's wrong 1846 Nantwich burial.
3. **Core GEDCOM date integrity is mostly clean.** Programmatic checks of all 671 individuals and 227 families in `2026-12-29-pre-compliance.ged` found zero death-before-birth errors, zero ages over 105, and zero children born after a parent's death.

---

## 2. WHAT DOESN'T

### A. URGENT — Living-Person Privacy Leaks & Private-Scope Files in the Public Repo
*(Reported here without naming living individuals; exact names and line excerpts are filed in `bayshores-cpu/robinson-dna-research-private/audits/2026-12-29-living-person-privacy-leaks.md`. Not yet removed — awaiting remediation.)*

1. **Eleven+ living/presumed-living individuals (born 1963–1987, plus a 1989 marriage) named in the public repo:** `bayshores-cpu/robinson-family-research`, `research/2026-12-25-batch74-thanet-batt-yates.md:38-42` publishes full names, birth quarters/years, registration districts, and GRO volume/page numbers for multiple families born in the 1960s, 1970s, and 1980s.
2. **Living descendant born 1957 (plus two 1940s siblings) named in the public repo despite its own header:** `bayshores-cpu/robinson-family-research`, `research/2026-12-25-batch59-john-bell-henderson.md:18-19` is titled `(PROBABLE — index only, NOT added; living, held in private repo)` and then immediately prints the names, birth quarters/years (1942, 1944, 1957), districts, and GRO references right in the public file.
3. **Additional living relatives named in public review/research files:**
   - Glyn's living mother is named in full in `reviews/richard-reply-2026-12-15.md:23,32`, `reviews/richard-2026-12-16-1288-review.md:26,68`, `reviews/richard-2026-12-18-1288-review.md:20`, and `research/2026-12-25-batch60-shelley-nobility-audit.md:4`.
   - Three spouses flagged `Living` in `/workspace/person-dossiers/INDEX.csv` are named in `research/2026-12-25-batch76-daisy-yates-goldsworthy.md:46-47` and `reviews/richard-2026-12-02-1300-full-status-and-stopping-failure.md:530`.
4. **Holly's side tree audit published in the public repo (violating the private-only rule):** `research/2026-12-15-date-sweep-fix-list.md`, `research/2026-12-15-date-sweep-summary.md`, `undo/2026-12-15-date-sweep-fixes.md`, `reviews/richard-2026-12-16-1288-review.md`, and `reviews/richard-2026-12-12-tree-cleanup-note-to-chatgpt.md` all expose Holly's Winkler/Roeder/Reznicek/Atkins tree audit in the public repo.

### B. Overstated Confidence & Violations of the CONFIRMED-Only Tree Rule

1. **Widespread reliance on index-only Ancestry collections cited as "record citations":**
   - In `/workspace/tree-compliance/edit-log.md`, **18 citation lines** attach index-only Ancestry collections with no original image read: `9841` (*England, Select Births and Christenings*, lines 101, 102, 106, 155, 159, 176, 178), `7572` (*E&W Death Index*, lines 117–122), `9852` (*England, Select Marriages*, line 223), `9866` (*Germany, Select Births*, line 208), `9870` (*Germany, Select Marriages*, line 181), `60144` (*Scotland, Select Marriages*, line 125), and `8913` (*E&W Marriage Index*, line 174).
   - In `/workspace/holly-tree-audit/edit-log.md`, **27 references** rely on index-only collections (`9866`, `9870`, `9841`, `9852`, `60525`, `8912`–`8914`, `7572`), including declaring the Drolshagen-to-Baltimore Spickermann link `"Considered confirmed"` from `9866` (index) plus `7480` (passenger list index) alone.
2. **Direct ancestor renamed on index-only evidence:** `/workspace/tree-compliance/edit-log.md:222-223` (Conflict Fix Batch 1) renamed `William Bateman (262726801318)` to `Benjamin Bateman` based on `Ancestry 9852/21950445` (index-only), with no Halifax register image saved in `/workspace/cf1/`.
3. **Ancestry member story added as a "formal citation":** `/workspace/tree-compliance/edit-log.md:84-87` (A9) added `"Kramer/Reznicek family Bible transcription (Ancestry story, jonesfam7142)"` as a formal citation to four Reznicek infant profiles (`38283657508`, `38283657509`, `38283657511`, `38283657512`). A user-uploaded transcription is not a primary record.
4. **Probable / pending-certificate ancestors added and cited as "CONFIRMED":** `Aaron Carr (262824975470)` and `Ann Arkless (262824975486)` were added to tree 73996324 with the note `"CONFIRMED parents of Mary Carr — Richard research 25 Dec 2026"` (`2026-12-29-pre-compliance.ged:32056`) and given four formal citations on 29 Dec (`edit-log.md:76-81`). Yet the Dec 26 research paper (`reports/2026-12-26-research-paper/README.md:85,121`; private commits `73889d1`, `3b046de`) explicitly downgraded the 1882 Robinson–Carr marriage to **PROBABLE** and Aaron Carr / Ann Arkless to **Strongly Probable** pending the 1882 marriage certificate.
5. **Index-only living descendant promoted from "possibly / NOT added" to "CONFIRMED" and added to the tree:** A living Henderson descendant (`262824975991`, b. ~1957) was graded `"PROBABLE — index only, NOT added"` (`"possibly"`) in `research/2026-12-25-batch59-john-bell-henderson.md:18-19`, then added to tree 73996324 the same day as `"CONFIRMED child"` on the exact same FreeBMD index entry with **zero** formal citations (`robinson-dna-research-private/living-relatives/2026-12-25-tree-edit-henderson-living.md`; `2026-12-29-pre-compliance.ged:32085`). A living spouse (`262824975841`) was also added with an explicitly `PROBABLE` birth date (`2026-12-29-pre-compliance.ged:32084`).
6. **Circular definition of "Confirmed record" in all 550 non-living person dossiers:** Every non-living `research.md` in `/workspace/person-dossiers/` defines `Confirmed record` as `"a record transcribed or read here, or a record citation verified as attached on the tree"`. That stamps unverified or index-only citations already sitting on Ancestry as confirmed records.

### C. Work Reported Done That Wasn't, or Reported New When Already Done

1. **Unst kirk session sweep (`CH2/385`) offered as new work on 29 Dec:** Already browsed on 26 Dec 2026 with a negative result (`research/2026-12-26-magnus-smith-parentage-alternative-explanations.md:35-42`; `research/2026-12-26-magnus-smith-uncle-niece-investigator-brief.md:85`).
2. **Magnus Smith 1822 Unst baptism (`011/20/9`) called an unopened 6-credit lead on 29 Dec:** Already purchased, transcribed, and committed on 24–27 Dec (public commits `160b6d2`, `d9ff8df`; `research/2026-12-27-free-queue-followup.md:111,337`; `research/2026-12-27-unst-smith-stove-sibling-group.md:24`).
3. **Person dossiers (`/workspace/person-dossiers/`) overstated as complete research:**
   - `PROGRESS.md` reports all 688 folders have `research.md` (its own sum `141 + 178 + 139 + 231 = 689`, while 690 folders exist on disk and the 2 newly added Edwardson folders `262825784375_gilbert-edwardson` and `262825784381_samuel-edwardson` have no `research.md`).
   - Over 550 dossiers were produced in 50 minutes (4:05–4:55 AM ET). Automated inspection of all 690 folders shows **273 of 550 non-living dossiers (49.6%) contain ZERO external sources** — they merely reformat facts already in the GEDCOM (`(From tree)`), including copying stale tree notes (e.g., `262824975470_aaron-carr/research.md` copies the superseded `CONFIRMED` note).
   - Only **16 of 690 folders (2.3%)** hold any local record image (26 images total), while dozens of downloaded primary images sit outside the person folders in `/workspace/cf1`–`cf5`, `/workspace/sp-2026-12-29/`, and `/workspace/holly-tree-audit/archion/`.
4. **False "no remaining confirmed duplicate" claim:** `/workspace/tree-compliance/SUMMARY.md:8` states `"It found no remaining confirmed duplicate"`, contradicting `/workspace/tree-compliance/DISPROVEN-OR-FIX.md:45` and the GEDCOM itself, which still holds two `James Shelley` profiles born `18 Apr 1760` to the exact same parents.
5. **Disproven Bretta Jack 1834 death left on the tree and logged as "OPEN":** On 24 Dec 2026, a paid ScotlandsPeople image proved the 17 Apr 1834 Unst burial of Bretta Jack was the **WRONG PERSON** (`research/2026-12-24-scotlandspeople-p5-p6-p10-findings.md:24,37`; `research/2026-12-27-free-queue-followup.md:179`; private commit `d674e76`). Yet on 29 Dec 2026, `/workspace/tree-compliance/edit-log.md:264,269` left `17 Apr 1834` unchanged on `Bretta Jack (262821480664)` and marked C44 `"OPEN"`.

### D. Contradictions Between Documents

1. **Bretta Jack's 17 Apr 1834 death:** Disproven (`❌ WRONG PERSON`) in `research/2026-12-24-scotlandspeople-p5-p6-p10-findings.md:24` and removed from the research paper (private commit `d674e76`), vs left on the tree and marked `OPEN` in `edit-log.md:264,269` and `"death date unsupported"` in `262821480664_bretta-jack/research.md`.
2. **Aaron Carr / Ann Arkless & 1882 Robinson–Carr marriage:** Marked `CONFIRMED` on tree 73996324 (`GED:32056`, `edit-log.md:76-81`) vs downgraded to `PROBABLE` / `Strongly Probable (pending 1882 cert)` in `reports/2026-12-26-research-paper/README.md:85,121` and private commits `73889d1`, `3b046de`.
3. **Magnus Smith's 1822 parentage:** Called `CONFIRMED` in `research/2026-12-24-exhaustive-session-findings.md:635` and `"parentage confirmed on combined records"` in `research/2026-12-27-unst-smith-stove-sibling-group.md:24`, vs `"PROBABLY Magnus Smith's parents"` in `research/2026-12-27-free-queue-followup.md:16` and `"strongly probable rather than proven"` in the 29 Dec chat.
4. **Living Henderson descendant `262824975991`:** Graded `PROBABLE — index only, NOT added` in `research/2026-12-25-batch59-john-bell-henderson.md:18-19` vs added as `CONFIRMED child` on the same index entry in `robinson-dna-research-private/living-relatives/2026-12-25-tree-edit-henderson-living.md`.
5. **Duplicates claim:** `SUMMARY.md:8` (`no remaining confirmed duplicate`) vs `DISPROVEN-OR-FIX.md:45` (duplicate `James Shelley`, 1760).

### E. People Attached to the Wrong Family / Structural Tree Errors

1. **Duplicate ancestor still on the tree:** `James Shelley (@I38280949998@, b. 18 Apr 1760, d. 16 Sep 1838, m. Mary Furber)` and `James Shelley (@I38281034721@, b. 18 Apr 1760, d. 17 Aug 1831, no spouse)` are both attached as children of `James Shelley + Jane Tyldesley (@F131@)`.
2. **Three Kramer sisters attached to two fathers at once:** `Maria "Mary" Margaret "Maggie" Kramer (262464091230)`, `Mary J. Agee (262464091233)`, and `Elizabeth "Lizzie" Mary Anna Kramer (262464091236)` are each linked as children of BOTH `Joseph John Reznicek + Mary Barbara Roden (@F126@)` AND `John Kramer + Mary Barbara Roden (@F58@)`. Separately, `[living person, details in private repo]` is attached to two single-parent families (`@F226@` and `@F227@`) instead of one couple.
3. **Doubtful Sams–Roeder marriage (C3):** `Claude Lee Sams (38280746439)` and two Sams children remain attached to `Rose Anna Roeder (38280746267)` despite conflicting evidence that Rose married Wesley Placke in 1922 (`DISPROVEN-OR-FIX.md`, C3).
4. **Unresolved common-surname / parentage conflicts:** `Charles Cargill` (C47: 1796 baptism vs 1871 death parents); `Jane Shelley (38280950006)` (1791 Eccleshall baptism names different parents, `DISPROVEN-OR-FIX.md:90`); `Jacob Gilles (262632689721)` (tree wife Mary J. Agee vs cited 1903 marriage to Mary Kramer, `edit-log.md:255`).
5. **Unchecked potential Shelley sibling duplicates:** `Martha Shelley` (`262520642818`, b. 1817 vs `262520642820`, b. 1814, both `@F91@`) and `Robert Shelley` (`262520642812`, b. 1826 vs `262520642816`, b. 1828, both `@F90@`) lack infant-death records distinguishing the earlier child.

### F. Cross-Contamination Between Unrelated Families

1. **Live chat (29 Dec 2026 — severe):** A living person from a separate, unrelated research line was incorrectly cited in DNA reasoning for this tree, to test Glyn's Robinson/Smith Shetland uncle-niece question; details held locally.
2. **Public repo mislabeling:** `research/2026-12-25-completeness-worklist.md:121` classifies Holly's bloodline (`Lenhart, Roeder, Winkler`) under `"Robinson-side in-laws and US lines"`.

---

## 3. WHAT NEEDS REDOING (In Priority Order)

1. **URGENT — Scrub living people and Holly-side audit files from the public repo (`bayshores-cpu/robinson-family-research`):** Remove or redact the living-person names/birth refs in `batch74`, `batch59`, `batch76`, `batch60`, and the Dec 2/15/16/18 review files (using the exact list in `robinson-dna-research-private/audits/2026-12-29-living-person-privacy-leaks.md`), and move the five Holly-side date-sweep audit files out of the public repo (and rewrite git history if full removal is required).
2. **Fix disproven and duplicate tree entries (with fresh GEDCOM backup first):**
   - Delete the disproven `17 Apr 1834` death date from `Bretta Jack (262821480664)`.
   - Resolve and merge/remove the duplicate `James Shelley (38281034721)` after checking which death date belongs to the 1760 son.
   - Clean up the dual-father links on the three Kramer sisters (`@F126@` vs `@F58@`) and the split single-parent families on `[living person, details in private repo]`.
3. **Audit and downgrade/verify every index-only tree addition and rename:**
   - Pull original register images (Findmypast/Ancestry/Archion) for the 18 index-only citation lines in `tree-compliance/edit-log.md` (especially `Benjamin Bateman 262726801318`) and the 27 index-only refs in `holly-tree-audit/edit-log.md` (especially the Drolshagen Spickermann link).
   - Remove the Ancestry member-story "family Bible" citation from the four Reznicek infants (A9) or replace it with primary church/civil records.
   - Align tree 73996324 with the research paper on `Aaron Carr` / `Ann Arkless` (flag clearly as pending the 1882 marriage certificate, not CONFIRMED) and review `262824975991` and `262824975841` against the CONFIRMED-only rule.
4. **Stop treating GEDCOM-repackaged dossiers as finished research:**
   - Change the `research.md` header definition so an attached tree citation is NOT called a `Confirmed record` unless its primary image was actually read.
   - Flag the 273 `(From tree)`-only dossiers honestly as `seeded / unresearched`, add `research.md` for the 2 new Edwardson folders, and copy the already-downloaded primary images from `/workspace/cf1`–`cf5`, `/workspace/sp-2026-12-29/`, and `/workspace/holly-tree-audit/archion/` into their respective person folders.
5. **Enforce a pre-claim verification rule before offering or reporting any genealogy lead:** Before calling any record "unopened", "not yet run", or "confirmed", check `research/SOURCE-ACCESS-PLAYBOOK.md`, `research/2026-12-24-master-free-research-queue.md`, the saved image folders, and git log — and never cross-reference DNA kits or people without checking which of the three unrelated families (Glyn's line, Holly's line, a separate unrelated line) they belong to.
