# Roy Project 001 seed crosswalk

Compared on December 7, 2026. The [pinned supplementary seed](https://github.com/bayshores-cpu/robinson-family-research/blob/99b581468c316b6bcb7ad44277747fd97b3803de/reviews/chatgpt-2026-12-07-roy-resource-seed-library.md) is the initial research seed list. The benchmark remains a separate 25-resource snapshot. This comparison used saved results and the seed file only.

## What overlaps

Of the **25 initial British seeds**, **8 overlap** with the benchmark. Four refer to the same resource and four were represented by an official guide or another surface. Those four guide matches still leave the corresponding portal or account route for a separate check. The other **17 are missing from the verified set**. The benchmark encountered a blocked or non-storable route for four of those and did not attempt the remaining 13. [Benchmark dataset](resources.json) · [Structured seed catalogue](seed-catalog.json)

Three of the **12 additional British leads** overlap. Together the priority and backlog matches account for **13 distinct benchmark rows**, because the PRONI lead maps to three rows. The remaining **12 benchmark rows** add separate resources. Examples include the Unst Heritage Centre, Glamorgan Archives, People’s Collection Wales, the 1939 Register guide and specific National Archives guides for merchant shipping, newspapers, military service and tithe records. The nine US planning items stay in the backlog.

## Initial British seeds

| Seed | Focus | Comparison | Benchmark evidence or limitation |
| --- | --- | --- | --- |
| FreeBMD | england-wales | Same resource | [Verified page](https://www.freebmd.org.uk/) |
| FreeCEN | britain | Same resource | [Verified page](https://www.freecen.org.uk/) |
| FreeREG | britain | Same resource | [Verified page](https://www.freereg.org.uk/) |
| GRO | england-wales | Official guide or alternate surface verified | [Verified page](https://www.gov.uk/research-family-history) |
| FamilySearch | liverpool-wirral | Outside benchmark | – |
| National Archives Discovery | britain | Official guide or alternate surface verified | [Verified page](https://www.api.gov.uk/tna/discovery/) |
| Probate Search | england-wales | Official guide or alternate surface verified | [Verified page](https://www.gov.uk/search-will-probate) |
| The Gazette | britain | Outside benchmark | – |
| CWGC | britain | Attempt blocked | The benchmark stopped after HTTP 403 on the site's robots route. |
| GENUKI | britain | Outside benchmark | – |
| ScotlandsPeople | shetland-scotland | Outside benchmark | – |
| Virtual Volumes | shetland-scotland | Outside benchmark | – |
| NRS catalogue | shetland-scotland | Targeted route blocked | HTTP 403 on the targeted Unst entry. The listing was excluded from the benchmark. |
| Shetland Museum and Archives | shetland-scotland | Same resource | [Verified page](https://www.shetlandmuseumandarchives.org.uk/collections/archive/resources) |
| Shetland FHS | shetland-scotland | Outside benchmark | – |
| NLS Maps | shetland-scotland | Official guide or alternate surface verified | [Verified page](https://geo.nls.uk/search/help.html) |
| ScotlandsPlaces | shetland-scotland | Outside benchmark | – |
| Lancashire OPC | liverpool-wirral | Outside benchmark | – |
| Lancashire BMD | liverpool-wirral | Outside benchmark | – |
| Cheshire BMD | liverpool-wirral | Outside benchmark | – |
| Liverpool Archives | liverpool-wirral | Attempt blocked | A matching wildcard rule needed review. The content page was not retrieved. |
| Wirral Archives | liverpool-wirral | Outside benchmark | – |
| CLIP | britain | Response could not be retained | The benchmark received a response it could not retain. |
| Leicester Historical Directories | england-wales | Outside benchmark | – |
| Toxteth Park Cemetery | liverpool-wirral | Outside benchmark | – |

## Additional British backlog

| Seed | Focus | Comparison | Benchmark evidence or limitation |
| --- | --- | --- | --- |
| Bayanne | backlog | Outside benchmark | – |
| South West Heritage Trust | backlog | Outside benchmark | – |
| Royal Museums Greenwich | backlog | Official guide or alternate surface verified | [Verified page](https://www.rmg.co.uk/collections/research-guides/research-guide-c4-merchant-navy-sources-enquiries) |
| Maritime History Archive | backlog | Redirected and stopped | – |
| Vision of Britain | backlog | Outside benchmark | – |
| British History Online | backlog | Same resource | [Verified page](https://www.british-history.ac.uk/) |
| Internet Archive | backlog | Outside benchmark | – |
| HathiTrust | backlog | Outside benchmark | – |
| British Newspaper Archive | backlog | Outside benchmark | – |
| PRONI | backlog | Same resource | [Verified page](https://www.proni.gov.uk/family-and-local-history-archives) · [Additional page](https://www.proni.gov.uk/proni-historical-maps-viewer) · [Additional page](https://www.nidirect.gov.uk/articles/public-record-office-northern-ireland) |
| National Library of Wales | backlog | Attempt blocked | – |
| Irish Genealogy | backlog | Connection failed | – |

## Priorities for later verification

1. **Shetland and Scotland.** Start with the Shetland catalogue, ScotlandsPeople and Virtual Volumes access guides, the Unst Kirk Session reference, NRS archive references, and historical place and map resources. The catalogue route for CH2/385 was blocked in the benchmark. Begin with a permitted official guide or an owner-assisted review and record which registers or volumes can actually be read.
2. **Liverpool and Wirral.** Start with Lancashire OPC and Lancashire BMD for the Liverpool side, Cheshire BMD and Wirral Archives for the Wirral side, and Toxteth Park Cemetery for burial leads. Check local coverage tables, district boundaries and denomination. Treat public FamilySearch collection descriptions as a route to identify school, workhouse or Catholic holdings. Record the access status of the actual image separately. The Liverpool Archives content page was deferred when its robots rule needed review.
3. **Use authority appropriate to the question.** Use catalogues to locate documents, indexes to identify likely references, transcriptions to find entries and original records for consequential details. Directories and maps offer independent address, occupation and locality context. Member trees are leads. The seed catalogue records suggested search methods, evidential roles and alternative routes without reclassifying any untested service as verified.

## The 134 unknown fields

| Field | Unknown | Evidence to seek in a separately approved assignment |
| --- | ---: | --- |
| Registration | 25 | Public provider help on whether searching, viewing or ordering requires an account. Keep those three steps distinct. |
| Automated access | 24 | Official terms, API documentation and the policy for the exact route, including caching and robots restrictions. Record a blocked or manual-only route where applicable. |
| Search cost | 20 | Official access guide stating whether the search or index is free, paid or mixed. |
| Transcription cost | 20 | Collection-level guidance on transcription availability and viewing charges. |
| Original image cost | 18 | Operator guidance distinguishing online viewing, downloads, onsite access and certificate orders. |
| Historical coverage | 10 | Collection introduction or coverage table with date range and gaps. |
| Research relevance | 8 | One record type and a question it can answer, with its evidential limits. |
| Search instructions | 6 | Operator search help. Record the fields, spelling options and date or place filters that actually exist. |
| Geography | 3 | Collection jurisdiction, historical locality boundaries or the archive’s geographical remit. |
| Record types | 0 | The benchmark already identified the record or resource types for all rows. |

The five access-related fields account for **107 of the 134 unknowns**. One official help or policy page may settle several fields across related collections. Record the date, exact route, source and whether the claim is about search, text, image, account or retention. Keep unknown when no applicable evidence is available. Compare new findings against the frozen snapshot and save changes as a later revision.

## Proposed offline recommendation model

Start with the question’s historic place, date range, record type and needed level of proof. Filter the seed catalogue by those inputs, then propose an official starting point, a lower-friction index or transcription where relevant, and one fallback. Roy can explain the order and list blockers. Python should check exact source IDs, catalogue links and access labels. Compare Roy’s selections and reasoning with independent reviewer answers before putting this workflow into regular use.
