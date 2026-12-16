# Undo log: date-sweep fixes, Ancestry tree 73996324

Made by Richard on 15 Dec 2026, about 11:25 PM PT. The original values were recorded before each change. Each change was confirmed on reload. No person was merged or deleted.

Public copy: deceased people only (edits 2–4 of the private log). Edit 1 is logged only in the private repository, robinson-dna-research-private, undo/2026-12-15-date-sweep-fixes.md.

## 2. PID 38280734771 — Henry Winkler (d. 14 Oct 1936)

- **Changed:** burial date "6 December 1897" cleared.
- **Kept:** burial place "St. Louis, Missouri, United States" and citation "Web: St. Louis, Missouri, Burial Index, Archdiocese of St. Louis, 1700-2010".
- **Reason:** he appears in the 1900–1930 censuses, and Find a Grave 177273772 shows him dying in 1936.
- **Undo:** set the burial date back to 6 December 1897.

## 3. PID 262464087678 — David B. Lenhart (b. abt 1881)

- **Removed:** parents William Lenhart (1814–1891) and Rachel Price Rambo (1817–1879), both linked as "Biological".
- **Reason:** Rachel died in 1879, before he was born.
- **Undo:** re-add William Lenhart (1814–1891) and Rachel Price Rambo (1817–1879) as his biological parents.

## 4. PID 38281037343 — Maria Shelley (b. 1643)

- **Removed:** parents WILLIAM SHELLEY (1576–1665) and Dorothy Bowers, both linked as "Biological".
- **Reason:** the Findmypast baptism of 1 Oct 1643 at Ashley names her father as William Shelley of Podmore.
- **Undo:** re-add William (1576) and Dorothy Bowers as her biological parents.

## Duplicate merges (about 11:30 PM PT, 15 Dec 2026)

Each pair was checked afterwards: the merge-away record is gone and each person now exists once. Ancestry merges cannot be undone with one click. To undo one, re-add the removed duplicate and its relationships from the 13 Dec GEDCOM backup in the private repository (backups/gedcom/robinson-tree-73996324_20261213T1729Z.ged).

- **Maria Shelley 1643:** 38281037343 merged into 38281035749. Side effect: Ancestry made "Maria" the main name and "1643" (no place) the main birth; "Mary SHELLEY" and birth "1643 Ashley, Staffordshire" became alternates. Surviving parents: William Shelley (1602–1682) and MARY RUTTER. Before the merge, 38281037343 had been detached from William (1576) and Dorothy Bowers (edit 4 above).
- **Lenhart family** (merge-away -> surviving):
  - William: 262464087662 -> 262464085938
  - Rachel: 262464087664 -> 262464085939
  - Mary Ellen: 262464087675 -> 262464085953
  - Susan A: 262464087667 -> 262464085941
  - Maria A: 262464087676 -> 262464085954
  - Jane: 262464087671 -> 262464085947
  - David B (b. 1855): 262464087672 -> 262464085949
- **Merged the other way** (the copies were identical): Margaret, 262464085944 merged away, surviving 262464087669; George, 262464085940 merged away, surviving 262464087666.
- **Not touched:** David B. Lenhart (abt 1881), 262464087678.
- The Harbour merges are logged only in the private repository.
