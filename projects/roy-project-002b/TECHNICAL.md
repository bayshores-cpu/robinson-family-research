# Roy Project 002B technical handoff

The [independent design review](https://github.com/bayshores-cpu/robinson-family-research/blob/main/reviews/chatgpt-2026-12-07-roy-project-002a-design-review.md) proposed separating record extraction from historical reasoning. The diagnostic selected GR03, GR04, GR05 and GR10 from the original Project 002 packets. It left Projects 001, 002 and 002A in place. The runner accepts only those four fixed case identifiers and never reads the held-out qualification directory or any scoring key.

## Two paths to the same reasoning prompt

For each case, one extraction call gave Roy the four source blocks with instructions to treat each block independently. The extraction schema assigns a source ID, event type, subject, date and precision, place, occupation, relationship pairs, informant and source quote. Some blocks contain multiple historical records, so Roy could provide separate rows for those records. Unknowns can stay null.

Python checked row shape and coverage, allowed event names, literal values and quotes, dates and field precision. It dropped unsupported literal fields or malformed rows and logged each decision. It computed simple conditional calendar-year differences from typed dates. It never filled gaps with facts from the other arm. A literal string can belong to someone else in the same excerpt. The structural validator therefore does not establish role assignment or semantic support.

Arm A reasoned over the resulting validated ledger. Arm B reasoned over a ledger prepared by Codex directly from the same archival excerpts before inference and independently of Roy’s extraction. It contains source statements and typed roles, not the reference conclusions. This review verified fidelity to the supplied excerpts, without retrieving or reexamining original archival images. B and A used the same reasoning prompt, model settings and compact ledger schema. Both saw verbatim excerpts attached to the retained rows. Each call had a fresh context and no tools or history. Reasoning order was A/B for GR03 and GR05 and B/A for GR04 and GR10.

The [frozen score key](reference/score-key.json) separates literal extraction checks from the five prior reasoning criteria. Codex scored both arms after inference. This internal scoring was unblinded. Independent review is requested for citation entailment, subject errors, grades and suggested next tests. Paired results can show where errors propagate but are descriptive for these four known cases.

## Workstation and bounds

The dedicated Mac mini used the existing Ollama 0.40.21 launcher and installed `qwen3.8:27b-mlx` on loopback. The runner verified the pinned model digest before inference. Both stages used a 4,096 context limit, temperature zero, seed 42, JSON output and disabled thinking. Extraction allowed at most 1,900 generated tokens. Both reasoning arms shared a 1,450 generation cap. The runner used an 85-second per-call limit and a run-wide 20-minute limit, with time reserved to stop its process group.

The standard permission denied a loopback bind. A one-time supported approval ran this exact benchmark command. No runtime settings, permissions, applications, models or services were installed or changed. The benchmark had no web path, external AI endpoint, family-tree tool or paid call. Its process group was owned by this run and shut down afterward.

## Verification

The [receipt](run/receipt.json) records startup verification, time, model usage and peak sampled group RSS. Group RSS counts resident process memory and does not measure pressure or all system/GPU memory. The [ledgers](run/used-ledgers.json) hold the data actually passed to each reasoning arm and validation flags. The [answer bundle](run/original-answers.json) preserves the exact model strings. The original HTTP responses and local runtime log remain on the workstation. The [auditor](audit_run.py) reconstructs every request fingerprint from the frozen materials and verifies preservation without restarting Roy.
