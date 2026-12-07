# Roy Project 002A technical handoff

ChatGPT’s [independent assessment of Project 002](https://github.com/bayshores-cpu/robinson-family-research/blob/main/reviews/chatgpt-2026-12-07-roy-project-002-independent-assessment.md) proposed a change to the research method and answer structure. The [baseline package](https://github.com/bayshores-cpu/robinson-family-research/tree/6c09ca44a12cf8c84147c3351f52b8d4068759b6/projects/roy-project-002) and original scores were preserved. The calibration key remained in the original project. Its fingerprint and the byte-identical case packet fingerprint are in [the calibration freeze manifest](calibration-freeze.json). The calibration runner reads no answer key or qualification cases.

## Controlled inputs

The same local `qwen3.8:27b-mlx` model and Ollama 0.40.21 served at `127.0.0.1:11434`. The runner checked the version and installed model digest before calling inference, using the existing cloud-disabled launcher. It retained the 4,096 context limit, zero temperature, seed 42, JSON format, one in-flight request and disabled thinking. The cap on generated tokens increased from 1,050 to 1,500. A conservative preflight estimate used the prior maximum prompt, all replacement instruction bytes, additional mechanical-check bytes and template margin. Actual context-use figures are in the receipt. The calibration changed the instructions, supplied labeled deterministic checks, and increased the output cap. The score alone cannot isolate the effect of each change.

Each request had its own original packet and no chat history. Python handled the controlled run, calculated year differences and the household count, recorded the exact model strings before parsing, and checked for supplied evidence IDs and malformed sections. It did not choose a genealogical conclusion. Codex scored literal claims, uncertainty, source selection and proposed investigations against the unchanged original key.

## Workstation scope and rollback

The workstation’s normal permissions blocked a loopback bind. A one-time approved command used the existing launcher, the calibration directory and loopback. The runner checked for a free port before launch and only managed its own Ollama process group. It saved measured RSS and timing before process cleanup. No software or model download, service installation, family-tree edit, cloud model request or autonomous delegation was part of execution. The reusable methodology is a standalone local instruction file with no change to the existing Roy Chat application.

No activation needs to be reverted. Removing the standalone project files after preserving their evidence would remove this experiment locally. The unchanged installed launcher and model remain available for separately authorized work.

## Review and reproduction

The [receipt](calibration-run/receipt.json) records original-response hashes, model usage and sampled process-group RSS. That sample is combined resident process memory, and does not represent total system memory, pressure or GPU-only memory. Review the [original answers](calibration-run/original-answers.json) and [score notes](calibration-scores.json) against the baseline key. Exact local API responses and the private runtime log remain on the workstation. No further inference is needed to audit the published calibration.

The [proposed qualification](qualification/test-design.md) has independent input and reference paths, and remains unrun. Reviewers may propose a new frozen version before a separate execution approval.
