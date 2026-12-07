# Roy model evaluation and handoff pilot

## Decision

**Keep Roy’s current default. None of the three thinking-enabled configurations met the benchmark gates.** Qwen3.8 provided the most useful readable reasoning. GPT-OSS was the fastest but made serious evidence errors. Qwen4 loaded and ran locally in MLX, but it spent each generation allowance on thinking and never produced a final answer. This measures what each configuration delivered within the fixed limits on these four known cases.

| Model, medium thinking | Readable evidence score | Complete to schema | Inference | Peak process-group RSS |
| --- | ---: | ---: | ---: | ---: |
| Qwen3.8-27B MLX | 26/40 | 0/4 | 6m 21s | 15.57 GiB |
| GPT-OSS-20B | 13/40 | 0/4 | 2m 41s | 13.38 GiB |
| Qwen4-35B-A3B NVFP4 MLX | No final answers to score | 0/4 | 3m 37s | 21.23 GiB |

The earlier [thinking-disabled Qwen3.8 verified-ledger baseline](https://github.com/bayshores-cpu/robinson-family-research/blob/1e6a76f8c67eb4d8786ef39118b9ff96907abfb8/projects/roy-project-002b/RESULTS.md) scored **20/40 with four complete answers**. With thinking enabled, its readable material scored **26/40**, but none of the four responses finished as valid JSON. The generation allowance differed between the earlier and new runs. The evidence supports a completion tradeoff under these settings and no promotion to qualification.

## Evidence and failure modes

- **Qwen3.8.** It correctly linked Matilda’s 1918 informant record to the 1919 bride at the same address and separated the two Magnus Smiths. All four outputs reached the generation limit and ended mid-answer. In three cases the truncation left no actionable next investigation. Its grounding was 6/8 and practical next investigations scored 1/8.
- **GPT-OSS.** All four responses ended normally and returned parseable JSON. Each used an object where the contract required a fallback string. These were genuine schema misses, separate from the semantic errors. It treated a narrow index search as a contradiction, treated conflicting ages as different identities, and reattributed Catherine’s death record to Magnus. Its 13/40 evidence score reflects these problems independently of JSON completeness.
- **Qwen4.** The exact NVFP4 MLX tag loaded on the pinned runtime and returned thinking output on all four cases. Each call used all 2,800 generated tokens without entering the final answer. No delivered genealogical answer can be scored from this configuration. That result does not establish how another reasoning budget or prompt would perform.

The same four verified ledgers and settings were used once per model. An incomplete first answer was preserved before attempting that arm’s remaining cases. [Original final answers and measurements](comparison-evidence.json) · [Case-by-case scoring](scores.json) · [Technical handoff](TECHNICAL.md)

## Resources and scope

- All 12 calls used local inference. Total measured inference time was 12m 38s against the 60-minute limit.
- The two isolated candidate stores total 49.69 GB against the 55 GB limit. The downloads took 2m 00s for GPT-OSS and 5m 12s for Qwen4. No sampled inference pressure warning or swap growth occurred. [Package verification](candidate-manifests.json)
- Added external charges were USD 0. The Ollama test processes stopped and both ports were verified closed. Roy’s original model remained intact and its default was not changed. Previous benchmark files and the held-out set were left outside this run.

## Private Page round trip

ChatGPT authored a synthetic, versioned assignment on an owner-only Page. Codex verified its hash and destination, ran a single local operation, and wrote the sum of **42** back to that Page. The result was retrieved and independently recalculated within this session, without manual transfer between chats. A separate ChatGPT review of the benchmark and pilot has been requested. [Pilot controls and receipt](HANDOFF-PILOT.md) · [Verification data](pilot-verification.json)
