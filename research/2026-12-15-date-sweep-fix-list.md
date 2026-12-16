# Date sweep fix list: the 8 impossible flags, the Maria/Mary Shelley 1643 duplicate, and the Lenhart duplication (15 Dec 2026)

Public note: deceased people only. The full version, including people with no recorded death, is in the private repo at analysis/date-sweep-2026-12-15/fix-list.md.

Prepared by Richard. **Research and write-up only.** Nothing was changed on Ancestry. No spending, no outside contact.

## Inputs and method

- Tree: GEDCOM export backups/gedcom/robinson-tree-73996324_20261213T1729Z.ged, SHA-256 eb841696...c4182 (the newest export, same as the sweep used). Sweep: analysis/date-sweep-2026-12-15/date-sweep-report.md.
- For each person I read their GEDCOM facts, family links and attached citations first. Then I checked free sources: Find a Grave memorial pages, FreeREG, and the repo's earlier register readings (collaboration log, Findmypast notes of 12 Dec, the Shelley father addendum).
- Ancestry record pages returned HTTP 403 (login wall) from the box, FamilySearch returned 403, and Findmypast search returned 403. Those views are listed at the end.
- Verdicts: **PROVEN error** means the records show which fact or link is wrong. **NOT ENOUGH EVIDENCE** means the conflict is real but the records do not yet show which fact or link is wrong.
- Branch: worked out from the family links in the GEDCOM. **Glyn's side** = Glyn's mother's Shelley line. **Holly's side** = the Winkler, Roeder and Lenhart families.
- Living rule: people with no recorded death are left out of this public note. They are covered in the private file.

## Summary

| # | Flag | Branch | Verdict | Fix in one line |
|---|---|---|---|---|
| 1 | A daughter born after her mother Augusta (Gussie) Roeder's tree death of 26 May 1910 | Holly's side (collateral, Roeder) | **PROVEN error**: the 1910 death and burial belong to another Augusta Roeder | On 38280715111, remove DEAT 26 May 1910 and BURI 28 May 1910 "Hazelwood" with their citations (Illinois death index 9758::880594, Find a Grave index 2552::417141). The correct death is 11 Mar 1974 (Find a Grave 148129745) |
| 2 | Hannah Shelley bap. 1736, mother Jane Faulkner d. 1730 | Glyn's side (mother's Shelley line) | Conflict PROVEN; **NOT ENOUGH EVIDENCE** which fact is wrong (likely Jane's unsourced 1730 death) | No edit yet. Read the Eccleshall baptism images for 1733 and 1736 |
| 3 | Robert Shelley bap. 1733, mother Jane Faulkner d. 1730 | Glyn's side | Same as #2 | Same as #2 |
| 4 | Robert Shelley b. 1695, mother Maria North d. 1690 (buried 15 Apr 1691) | Disconnected duplicate Shelley island (Glyn's mother's Shelley branch) | **NOT ENOUGH EVIDENCE** which link is wrong. The parent link itself was already graded "closer to WRONG" (12 Dec) | No edit. Leave until the 1695 island is merged or the parentage of Robert (m. 1721) is settled |
| 5 | Henry Winkler buried 6 Dec 1897, died 14 Oct 1936 | Holly's side (Holly's great-grandfather) | **PROVEN error**: the 1897 burial date | On 38280734771, remove the BURI date "6 December 1897". Keep the death. Optionally set the burial to Saint Johns Cemetery, Bellefontaine Neighbors (Find a Grave 177273772) |
| 6 | Maybelle Edith Harbour attached to two parent families | Holly's side (collateral, Roeder by marriage) | **PROVEN**: the parents are duplicated (same 1910 census records) | Keep F145 parents 262679103878 / 262679103880. Merge 262538247151 into 262679103878 and 262538247150 into 262679103880 (sister merge: private file) |
| 7 | William F Lenhart attached to two parent families | Holly's side (Holly's great-great-grandfather) | **PROVEN**: the parents are duplicated (identical records) | Keep F165. Merge each F51 copy into its F165 twin (9 pairs below) |
| 8 | David B. Lenhart abt 1881, mother Rachel d. 1879 | Holly's side (collateral) | **PROVEN error**: he is not a child of Rachel. He is not a duplicate of David B. b. 1855 either | Remove the FAMC link of 262464087678 to F51 (or to F165 after the merge). Do not merge him with 262464085949 |
| 9 | Maria Shelley 38281037343 under William (b.1576) x Dorothy Bowers | Glyn's side (collateral Shelley, above the break) | **PROVEN error**: the parent link | Remove 38281037343 from F105. Merge 38281037343 into 38281035749 (survives), child of F177. Cite the Ashley baptism |
| 10 | Lenhart family duplication in general | Holly's side | **PROVEN** duplicates | Same as #7. The two copies have equal sources, so keep F165 because it does not carry the stray abt 1881 David |

---

## 1. Augusta (Gussie) Roeder's 1910 death: PROVEN error in Augusta's death

**Tree (GEDCOM):**
- Augusta (Gussie) Roeder, pid **38280715111**: b. Jul 1886 St Louis. DEAT **26 May 1910**, Blue Island, Cook, Illinois. BURI 28 May 1910, "Hazelwood".
  - The death and burial are cited only to the Illinois Statewide Death Index pre-1916 (1,9758::880594) and a Find a Grave index entry (1,2552::417141).
  - The same profile also has residences in **1930** (wife, married, as "Augusta L Dingman"), **1940** (mother-in-law) and **1950** (wife), all in St Louis, plus a 1937 St. Louis Globe-Democrat item.
- Husband R Earle Dingman (262679085397), b. abt 1883 Iowa.

**Free evidence:**
- Find a Grave memorial **281317074**, "Augusta Roeder", 1886 - 26 May 1910, born **Illinois**, died Blue Island, Cook County, buried Washington Memory Gardens, **Homewood**, Cook County: https://www.findagrave.com/memorial/281317074/augusta-roeder
  - This matches the tree's death (26 May 1910, Blue Island). The tree's "Hazelwood" is probably a misreading of Homewood.
  - This woman was born in Illinois. Gussie was born in St Louis.
- Find a Grave memorial **148129745**, "Augusta Louise **Roeder** Dingman", 28 Feb 1884 - **11 Mar 1974**, Laurel Hill Memorial Gardens, Pagedale, St Louis County. Spouse **Robert Earle Dingman** (1882-1958): https://www.findagrave.com/memorial/148129745/augusta-louise-dingman
  - This is the Dingman wife who appears in the 1930-1950 censuses.
- The tree's own 1930-1950 census citations show Gussie alive long after 1910.

**Conclusion:** the 26 May 1910 death and the 28 May 1910 burial on 38280715111 belong to a different Augusta Roeder (b. 1886 Illinois). The mother-child link to Augusta is not the error, and neither is the daughter's birth.

**Fix:**
1. On **38280715111**, delete the Death fact "26 May 1910, Blue Island, Cook, Illinois" and the Burial fact "28 May 1910, Hazelwood". Also detach the citations 1,9758::880594 and 1,2552::417141 from this person, and the residence "Harvey, Illinois" if it came from 2552::417141.
2. Optionally add Death **11 Mar 1974**, burial Laurel Hill Memorial Gardens, Pagedale, citing Find a Grave 148129745.
3. Do not create a new person for the Illinois Augusta. She is not family.
4. Leave the daughter and family F107 unchanged.
5. Side note, not a fix: the tree birth "Jul 1886" differs from Find a Grave's "28 Feb 1884". Check against the censuses before changing it.

Undo log: record the deleted facts and citations before deleting.

## 2 and 3. Hannah (bap. 23 Nov 1736) and Robert (bap. 13 Jul 1733) Shelley, mother Jane Faulkner (d. 1730): NOT ENOUGH EVIDENCE which fact is wrong

**Tree:**
- Jane Faulkner **38281033957**: b. 1690 Eccleshall, d. **1730** Staffordshire. No record citation; only member trees and one "Select Births and Christenings" index entry. Earlier repo work (Q330, 2 Dec) also found the 1730 death unsourced, and no burial of Jane was found.
- Husband Robert Shelley **38281033956**: m. Jane, Trentham, 10 Apr 1721. d. 1736. "27 Bur Robert Shelley", Eccleshall, 27 Feb 1735/6, was image-read earlier; that it is the same Robert is PROBABLE.
- Children in family F147:
  - Mary 1722 (bap. Eccleshall 2 Aug 1722)
  - Elizabeth 1724 (FreeREG Standon, 21 Sep 1724, "Daughter of Robert and Jane Shelley of Chatcull", read this run: https://www.freereg.org.uk/search_records/68550f978655747a976d126c/elizabeth-shelley-baptism-staffordshire-standon-1724-09-21)
  - James 1730 (Eccleshall, 4 Jan, "son of Robert Shelley", Chatcull)
  - **Robert 38281033958**, bap. Eccleshall 13 Jul 1733 (Findmypast gives 14 Jul 1733)
  - **Hannah 38281033959**, bap. Eccleshall 23 Nov 1736
- The 1733 and 1736 baptisms are cited to Ancestry "England & Wales Christening Records" (1351::2544910, 1351::2545168) and "England, Select Births and Christenings" (9841). The GEDCOM does not show the parents named in those entries.

**Free checks this run:** Eccleshall 1721-1780 is a FreeREG gap. FreeREG has no Eccleshall Shelley baptism or burial in 1720-1750. FamilySearch returned 403.

**Reasoning:**
- The conflict is real: if Jane died in 1730 she cannot be the mother of children baptised in 1733 and 1736.
- Three explanations are possible:
  - (a) Jane's unsourced 1730 death is wrong. This is the most likely: the year matches the 1730 baptism of James, and her burial is unknown.
  - (b) Robert remarried and the 1733 and 1736 children are from a second wife.
  - (c) One of the baptisms belongs to another Robert Shelley.
- Hannah was baptised after the Feb 1735/6 burial of a Robert Shelley, which adds doubt about the father too.
- Nothing read names the mother in the 1733 or 1736 entries.

**Fix:** **no tree edit yet.**
- Next step: read the Eccleshall register images for the 13/14 Jul 1733 and 23 Nov 1736 baptisms on Findmypast or Ancestry (URLs below) to see whether the mother is named Jane.
- If both name Jane, Jane's death "1730" is the error. Then remove the Death fact "1730" from 38281033957 (and from the duplicate Jane 38280950400), with an undo log.
- If they name another mother, the FAMC links of 38281033958 and 38281033959 to Jane are the error.

## 4. Robert Shelley b. 1695, mother Maria North d. 1690: NOT ENOUGH EVIDENCE which link is wrong

**Tree:**
- This flag sits in a **disconnected duplicate island**:
  - Robartus Robert Shelley 38280950572 x Maria North **38280950573** (family F89), child Robert **38280950399** (b. 1695 Chatcull, d. 1736).
  - Robert 38280950399 x Jane Faulkner 38280950400, child James 38280950320.
- The connected copies are Robertus 38281034443 x Maria North 38281034444 (F156), with children William (bap. 9 Dec 1686) and Robert **38281033956** (b. **1690**).
- The island Robert (b. 1695, d. 1736) and the connected Robert (b. 1690, d. 1736, m. Jane 1721) look like the same man, duplicated. Names, death year and wife match.

**Evidence:**
- The Ashley register records the burial of "Maria uxor Roberti Shelley de Chatcull" on **15 Apr 1691** (image-read earlier; collaboration log Part 37). So the tree death year 1690 is one year off, and Maria was dead by April 1691.
- No baptism of a Robert, son of Robert and Maria, was found at Ashley for 1685-1702. Their only known child is William, bap. 9 Dec 1686.
- On 12 Dec the link "Robertus x Maria North as parents of the Robert who married in 1721" was graded "not supported... closer to WRONG". Glyn's decision #38 says not to rely on it.

**Reasoning:** a son born in 1695 cannot be Maria's, since she was buried in April 1691. Either the birth year 1695 (unsourced) is wrong and this is the Robert b. 1690, or the mother link is wrong. No record dates Robert's birth or names his mother.

**Fix:** **no edit now.**
- When the disconnected island is cleaned up, merge 38280950399 into 38281033956, 38280950400 into 38281033957, 38280950573 into 38281034444, and 38280950572 into 38281034443. Keep the connected copies.
- Do not "repair" the 1695 birth to make the link work.
- Treat the parent link to Robertus and Maria as unproven (decision #38 stands). Removing it would change an existing ancestral relationship on Glyn's mother's side, so it is Glyn's call, not an automatic fix.

## 5. Henry Winkler buried 6 Dec 1897, died 14 Oct 1936: PROVEN error in the burial date

**Tree:** Henry Winkler **38280734771**:
- b. 11/23/1857 Germany. d. 10/14/1936 St. Louis.
- BURI **6 December 1897**, St. Louis. The burial is cited to "Web: St. Louis, Missouri, Burial Index, Archdiocese of St. Louis" (1,70379::268942). That same index entry is also cited on his death and birth.
- Residences as head of household in **1900, 1910, 1920 and 1930** (widowed from 1910).
- Wife Anna (Annie) Hilleman, d. 29 Nov 1901.

**Free evidence:**
- Find a Grave **177273772**: Henry Winkler, 23 Nov 1857 - 14 Oct 1936, **Saint Johns Cemetery**, Bellefontaine Neighbors, St Louis County, Section B Lot 321. Spouse Anna Winkler 1862-1901; child David Henry Winkler 1901-1901. https://www.findagrave.com/memorial/177273772/henry-winkler
- The censuses from 1900 to 1930 show him alive after 1897.

**Conclusion:** the burial date "6 December 1897" is wrong for this Henry. It probably comes from a mis-indexed or mis-attached burial-index entry. The death date 14 Oct 1936 is supported.

**Fix:** on **38280734771**, delete the burial date "6 December 1897". Keep the burial as a fact only if a place is wanted: "Saint Johns Cemetery, Bellefontaine Neighbors, St. Louis County, Missouri", citing Find a Grave 177273772. Check whether citation 70379::268942 is really his before keeping it on the death and birth. Undo log the removed date.

## 6. Maybelle Edith Harbour with two parent families: PROVEN duplicate parents

**Tree:**
- Maybelle Edith Harbour **38280746268**: b. Oct 1896, d. 15 Nov 1929 Buffalo. Wife of George Frederick Roeder Jr (brother of Holly's grandmother Clara).
- Family **F145**: father Schuyler C Harbour **262679103878**, mother Marie A Harbour **262679103880**. Schuyler and Marie each have the 1900, 1910 and 1920 censuses.
- Family **F166**: father Schuyler C Harbour **262538247151**, mother Mamie A Harbour **262538247150**. These copies have only the 1910 census.
- Both Schuyler copies cite the same 1910 record, 1,7884::15053255. Both mother copies cite the same 1910 record, 1,7884::189979350. "Mamie" is a pet form of Marie. So they are the same couple twice.

**Fix (merges):**
- Schuyler: keep **262679103878**, merge **262538247151** into it.
- Mother: keep **262679103880** (Marie A), merge **262538247150** (Mamie A) into it. Keep the name "Marie A" and add "Mamie" as an alternate name if wanted.
- Sister: the duplicate sister profiles are in the private file.
- Maybelle then has one parent family, F145. Undo log: record each merged profile before merging.

## 7 and 10. William F Lenhart with two parent families, and the Lenhart duplication: PROVEN duplicates

**Tree:**
- William F Lenhart **38283659353** (b. 27 Sep 1848, d. 18 Feb 1905) is a child in both **F165** and **F51**.
- F165: William Lenhart **262464085938** x Rachel Price Rambo **262464085939**, m. 2 Oct 1834 Newton, Muskingum, Ohio.
- F51: William Lenhart **262464087662** x Rachel Price Rambo **262464087664**, same marriage.
- Every copied profile has exactly the same facts. Each cites only one Ancestry member tree (1030:156792427). So the two copies have **equal sources**.
- Find a Grave confirms the family: William 1814-1891 (6399128), Rachel Price Rambo Lenhart 8 Sep 1817 - 26 May 1879 (6399132). Both list the children Margaret, George, Mary Ellen, Susannah, William F, Jane and David B.

**Which copy survives:** F165. The sources are equal, but F51 also carries the stray "David B. Lenhart abt 1881" (see #8). Keeping F165 avoids carrying that error forward.

**Merge list (keep F165 pid; merge the F51 pid into it):**

| Person | Keep (F165) | Merge away (F51) |
|---|---|---|
| William Lenhart (1814-1891) | 262464085938 | 262464087662 |
| Rachel Price Rambo (1817-1879) | 262464085939 | 262464087664 |
| Margaret (1835-1918) | 262464085944 | 262464087669 |
| George (1837-1902) | 262464085940 | 262464087666 |
| Mary Ellen (1840-1905) | 262464085953 | 262464087675 |
| Susan A (1844-1905) | 262464085941 | 262464087667 |
| Maria A (1844-1905) | 262464085954 | 262464087676 |
| Jane (1852-1915) | 262464085947 | 262464087671 |
| David B (1855-1927) | 262464085949 | 262464087672 |

- William F **38283659353** is a single profile linked to both families. After the merges he has one parent family.
- None of the copied children has a spouse or descendants in the tree, so the merges are simple.
- Side note, not in scope: within each copy, Susan A and Maria A share the same birth year (1844) and the same death date (6 Jan 1905). Find a Grave lists Susannah but no Maria. They may be one daughter entered twice. Not checked.

## 8. David B. Lenhart "abt 1881": PROVEN not a child of Rachel; not the same person as David B. b. 1855

**Tree:** David B. Lenhart **262464087678**:
- b. "abt 1881", no place, no death.
- Child only in F51, alongside David B Lenhart **262464087672** (b. 30 Aug 1855, d. 10 Feb 1927).
- It cites the same member tree (1030:156792427) but a different person id in that tree (...974644 vs ...968859 for the 1855 David). So the member tree itself listed him as a separate person.

**Evidence:**
- Rachel died 26 May 1879 (Find a Grave 6399132, "aged 62y 8m 18d"). She cannot have had a child about 1881.
- Find a Grave **6399186**, David B. Lenhart, 30 Aug 1855 - 10 Feb 1927, lists:
  - parents William and Rachel
  - first wife Myrta Allen
  - child **Mabel Rachel Lenhart Marlow, 1881-1950**
  - second wife Mary C Kreider (m. 1899), child Rolland (b. 1903)
  - https://www.findagrave.com/memorial/6399186/david-b-lenhart
- Rachel's and William's memorials list only one David among their children, the one born 1855.

**Conclusion:**
- The link making 262464087678 a child of William and Rachel is wrong.
- He is not a duplicate of the 1855 David, because the member tree carried both.
- The likeliest origin is a mix-up with the 1881 birth of David B.'s daughter Mabel Rachel. That is a hypothesis, not proven.

**Fix:**
- Remove the child link of **262464087678** from family F51. Do this after the Lenhart merges, or before; the result is the same.
- Do **not** merge him with 262464085949.
- Leave him unlinked, with a note, until someone identifies him. Deleting him is optional and should be undo-logged.
- Do not add Mabel; she is not needed.

## 9. Maria/Mary Shelley 1643 duplicate: PROVEN wrong parent link

**Tree:**
- **Maria Shelley 38281037343**: b. 1643. Child in family **F105**, William Shelley **38281035016** (b. 1576, d. 1665) x Dorothy Bowers **38281224769**.
- **Mary SHELLEY 38281035749**: b. 1643 Ashley, d. 1675. Child in family **F177**, William Shelley **38281034831** (b. 1602, d. 1682; of Podmore) x Mary Rutter **38281034832**.

**Evidence:**
- Findmypast Staffordshire Baptisms GBPRS/STAFF/BAP/356055, read earlier today: "Maria filia Gulielmi Shelley **de Podmore** in parochia de Eccleshall, Bapt. apud Ashley... 1 Octob. 1643". See research/2026-12-15-maria-shelley-1643-ashley-addendum.md in the public repo.
- William (b.1576) and Dorothy Bowers married at Eccleshall on 14 Sep 1601. F105's other children are dated 1636-1652, which is impossible for that couple. F105 holds a second copy of the Podmore sibling set.

**Fix:**
1. Remove **38281037343** as a child of F105 (William 1576 x Dorothy Bowers).
2. Merge **38281037343** into **38281035749**. Keep 38281035749, which already sits in F177 under William of Podmore and has more member-tree citations (6 vs 1).
3. Add the baptism **1 Oct 1643, Ashley**, citing Findmypast GBPRS/STAFF/BAP/356055 (D3173/1/1).
4. Keep the name as "Mary" or "Maria"; they are the same name.
5. Leave the d. 1675 on Mary as it is, but flag it: the 1681 will lists a daughter Mary, wife of James Jones, so the 1675 death is suspect (earlier note).
6. Out of scope but related: the other F105 children are duplicate copies of F177 children:
   - Edward 38281037342 = 38281035018
   - Thomas 38281037344 = 38281034836
   - Robert 38281037349 = Robertus 38281034443 (probable)
   - jane 38281037346 = 38281034838
   - John 38281037352 = one of 38281035299 / 38281035020 (unclear which)

   Clean these up in the same session if wanted, each undo-logged.

Colour: BLUE (documented, but the link down to Glyn is unproven; the line breaks above Robert Shelley m. 1721).

---

## Needs a logged-in view

- Hannah bap. 1736, parents named? Ancestry:
  - https://www.ancestry.com/search/collections/1351/records/2545168
  - https://www.ancestry.com/search/collections/9841/records/28280362
- Robert bap. 1733, parents named? Ancestry:
  - https://www.ancestry.com/search/collections/1351/records/2544910
  - https://www.ancestry.com/search/collections/9841/records/7213201
- Or Findmypast Staffordshire baptisms, Eccleshall 1733 and 1736: https://www.findmypast.co.uk/search/results?datasetname=staffordshire+baptisms&firstname=hannah&lastname=shelley
- Henry Winkler burial index entry: https://www.ancestry.com/search/collections/70379/records/268942
- Augusta 1910 death entries:
  - https://www.ancestry.com/search/collections/9758/records/880594
  - https://www.ancestry.com/search/collections/2552/records/417141

## Order of edits (when authorised; each undo-logged and checked on reload)

1. #1 Augusta: remove the wrong death and burial.
2. #5 Henry: remove the 1897 burial date.
3. #9 Maria/Mary: detach from F105 and merge.
4. #7/#10 Lenhart: 9 merges into F165.
5. #8 detach David abt 1881.
6. #6 Harbour: parent merges (sister merge in private file).
7. #2/#3 and #4: no edit until the register images are read.
