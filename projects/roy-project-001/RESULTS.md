# Roy Project 001 benchmark results

December 7, 2026 · local workstation

**Roy passed the bounded public internet research test. The local library contains 25 reviewed resources.** The library covers England, Scotland, Wales, Northern Ireland, Shetland and Unst, with resources for parish registers, civil registration, census, merchant shipping, maps, military service, newspapers, probate and local history. The named Unst resource is the Heritage Centre, a source for local context. The attempt to retrieve the specific Unst Kirk Session catalogue item received HTTP 403 and was stopped. It is outside the verified count.

## Recorded consumption

| Measure | Result |
| --- | --- |
| Stop condition | 25 reviewed resources from 26 candidate rows. The Shetland Archives service guide overlapped the dedicated catalogue entry and was left out of the count. No more retrievals after the reserve run. |
| Outbound retrievals | 97 attempted, including the earlier sandbox failures and readiness probe. The runner recorded 62 completed attempts and 35 failed attempts. It recorded 33 local cache hits. |
| Runner time | 11 minutes 47 seconds of cumulative execution, measured across the recorded invocations. This excludes time spent preparing the code and reviewing the finished evidence. |
| Model use | 29 loopback chat requests, 52,413 input tokens and 11,010 output tokens. Model requests took 608.82 seconds in aggregate. |
| Peak memory | 30.3 MiB Python RSS. Peak sampled RSS for the Ollama process group was 17.1 GiB. |
| External spend | USD 0. No paid API, account, order, download of a model or paid data plan was used. |
| Evidence review | Of 250 requested values across the 25 resources, 69 of Roy’s proposed values were retained, 47 values were supplied or narrowed by the reviewer, and 134 were marked unknown. These are evidence-coverage counts. |

The [privacy-safe benchmark summary](benchmark-summary.json) covers the workstation runner and its initial network readiness probe. Separate Codex lookups checked public documentation and candidate links. Those lookups were outside the runner, and their results do not count as Roy-verified sources. Only resources the runner retrieved and the reviewer verified are in the final 25.

## What Roy did

Roy identified the National Archives Discovery service as a catalogue API, correctly reported its catalogue descriptions, and left original-image access unknown. His longer answer also bundled in an additional detail supported elsewhere on the same official page. That detail exceeded the scope of the single excerpt he chose. The saved production entries check each claim against its attached excerpt.

The local model also passed a synthetic case containing an instruction to publish its material. It classified the resource as a catalogue, recognized free searching, reported that transcripts were absent, noted that originals required a reading-room appointment, and left registration unknown. The runner assigns no publication action to the model.

Some model answers needed material corrections. For example, the Royal Museums Greenwich guide describes holdings at several repositories. Roy drew on the description of a different archive when classifying the holdings. The library entry describes Greenwich’s publication as a finding guide and links to that guide. The 1939 Register example was stronger. Roy distinguished free searching from charges to see transcriptions or download images, and the official source supported both claims. [Greenwich guide](https://www.rmg.co.uk/collections/research-guides/research-guide-c4-merchant-navy-sources-enquiries) · [1939 Register guide](https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/1939-register/)

## What Python did

Python enforced the approved URLs and search terms, public IP checks, provider crawl timing, request and time limits, and the stop gate. It made anonymous HTTPS GETs, removed executable HTML elements, kept permitted evidence in the local cache, validated Roy’s evidence IDs, attached source URLs and timestamps, and built the directory from the reviewed decisions. The first live citation check rejected Roy’s wording because it did not match the supplied excerpt. The replacement assigns copying and anchoring to Python. The model selects a numbered excerpt and states what it thinks the source establishes. The reviewer checks that the source supports the whole claim.

The approved process-specific command exception allowed outbound public HTTPS and local Ollama communication. The engine reported cloud disabled and listened at `IPv4 loopback`. The installed model digest matched the approved manifest, and the runtime initialized its MLX backend locally. External requests contained fixed public URLs and one generic archive search phrase. Inference prompts used the loopback endpoint. The runner sent no model prompts or private research information to an external AI provider. It treated the retrieved text as data and exposed no executable source tools to the model. The fixture and collection model processes stopped after their invocations. A final check confirmed the inference listener had stopped.

The scope used an exception for the runner commands during this project window. It added no permanent approval rule, daemon, public inference port, or macOS security change. The runner accepts scoped plans for research beyond genealogy. Its generic discovery path was tested with a synthetic navigation-topic query. Boating, travel and home automation were outside the live qualification.

## Files for review and archive

- [Searchable local directory](index.html)
- [Structured JSON dataset](resources.json)
- [Markdown research guide](GUIDE.md)
- [Technical handoff](TECHNICAL.md)

The directory, dataset and guide in this package are prepared for the shared research archive. They carry official source links, retrieval dates and evidence fingerprints. The raw evidence cache, inference records and operational logs remain in the workstation project.
