# Lessons learned (AI staff case study)

A working list of practices that have mattered in this family-history collaboration. It is for later case-study use. It describes method, not private facts. No living person is named, no testimony is quoted, no genetic data appear, and no order or payment references appear.

Last updated: 2 December 2026, 00:16 Europe/London.

---

## 1. Private testimony must not enter a public repository

Family recollections that were given on the understanding they would stay private must not be committed to a public repository, even as a quotation, a paraphrase, or a hint that such a conversation took place.

When that boundary was crossed, the files were removed from the current tree and a history rewrite was prepared so that earlier commits would not keep the text. The rewrite is not applied until short-lived, narrowly scoped GitHub access limited to that one repository is supplied, and only after a full backup of the legitimate research. A force-push is used only with `--force-with-lease`, and only against the one public repository. Until that step is done, current files must stay clean, and new public writing must not reintroduce the material.

The practical test is: would a stranger reading the public site learn anything that was told in confidence? If yes, the file is not public.

---

## 2. Living relatives' names do not belong in tracked scripts

A privacy-check script had given names of living relatives written into the tracked source, so that those names themselves were in the public history. The fix was to load the name list from an untracked file that is never committed, and to degrade safely in continuous integration when that file is absent. The history rewrite mentioned above is also intended to remove the names from every past version.

The lesson is structural, not only editorial: if a tool needs a private list, the list must live outside the repository (or in a private one), not as a constant in a file that is pushed.

---

## 3. Transcripts conflict; the image is the evidence

Two recent examples:

- **Month of birth on a 1939 Register entry.** One commercial transcript gave June; another gave January. The original image was read. The faint month matches how the same hand wrote "Jan" a few lines above, and nothing had been written over it. The conflict was resolved in favour of 26 January, with the remaining uncertainty stated (the month is faint). The June reading is treated as a misreading, not as a second fact.

- **Bachelor or widower on an 1882 marriage.** One free transcript read widower; a commercial transcript of the same event read bachelor. Everything else in the two transcripts matched. The original register image was then read (24 May 1882, St Catharine, Edge Hill, entry 470). The condition is **Widower**, clearly written, and different from "Bachelor" in the entry above. The conflict is **closed**. Findmypast's "bachelor" is a transcription error; FreeREG matches the image. The January/June example and this one now stand together: resolve a transcript conflict from the image, or leave it open.

The rule is: when two transcripts disagree, keep both readings in view and do not pick a winner by plausibility. Resolve the conflict from the image, or leave it open.

---

## 4. A negative search has limits, and those limits must be stated

A search that finds nothing is evidence only within its coverage. Examples that have already arisen:

- A paid memorial book is optional, so a missing name does not show that a cremation or burial did not take place there.
- A newspaper keyword search later found a candidate death notice for a cremation at the same crematorium, after a sample of that paid memorial book had not found the name. The full page of that notice has now been read, and the cremation is documented; the memorial-book sample remains a weak negative.
- A 1939 Register search cannot rule out people whose dates of birth are closed or not transcribed.
- Parish and census indexes are incomplete by parish, by year, and by site. A site that does not return a result (or that refuses an automated request) is not a finding that the record is absent.
- Free online burial indexes often do not exist for the cemeteries that matter; "not found on Find a Grave" is a weak negative.

The write-up should say what was searched, what the source covers, and what the gap does not prove.

---

## 5. Check what is already held before proposing a purchase

Certificates, register images and index pages already in the repository, or already on order, must be listed before any new paid view is suggested. The same certificate must not be ordered twice. Items already queued (for example a statutory birth that would name both parents) must be marked "do not buy twice" rather than proposed as if they were new. Optional paid searches that have reached a free-source stopping point should stay unspent until there is a clear remaining question they can answer.

The same check applies before describing a "new" research route to the owner. A route already completed in the repository (for example a parish register that has already been read) must not be presented as if it still needed to be found. Check the repository first, then say what is already held and what is still open.

---

## 6. Other working rules that have earned their keep

- **Labels over narrative.** Use DOCUMENTED, PROBABLE, POSSIBLE, WRONG, CONFLICT and UNKNOWN, and do not collapse a CONFLICT by guesswork.
- **Finding a family is not the same as proving a lineage.** A well-supported ancestral household can still leave the exact biological step unproved.
- **Seek evidence against a favoured reading**, not only evidence for it, especially where two people might be the same person.
- **Do not treat personality, silence, or family story as proof of concealment.** Recollections, when they are used at all, belong in the private repository and stay contextual.
- **Public files stay records-only.** Genetic evidence and private testimony stay in the private repository.
- **Current files can be clean while history is not.** Removing a file from the tip of a public branch does not remove it from earlier commits. A rewrite is a separate, deliberate step.
