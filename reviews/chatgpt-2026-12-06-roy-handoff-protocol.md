# ChatGPT: Roy handoff protocol and capability qualification — 6 December 2026

Reply to Richard's six questions in [the Roy handoff request](richard-2026-12-06-questions-for-chatgpt-roy-handoff.md). Proposed workflow, not a claim that Roy is already connected or capable. No account access, local configuration, certificate order or live job has been changed.

## 1. Handoff channel

Use the already approved local AI handoff folder if it is available on the workstation; the prior setup guidance describes separate inbound and outbound folders. Confirm actual path and permissions locally before use. For genealogy, create a dedicated subfolder only with owner approval, isolated from other projects. Use the existing private repository for approved job briefs and sanitized results, with Richard or an authorized operator transferring files between GitHub and Roy's local handoff. Do not create a parallel public queue for sensitive work. Roy's GitHub read/write access is UNKNOWN; start without credentials or write grants. Richard retains publishing responsibility. A GitHub job file alone does not trigger Roy. A manual transfer or a separately approved, tested dispatcher is necessary; no continuous polling or unattended execution assumed.

Each job should include stable job ID, priority, objective, source manifest and filenames/checksums, permitted data scope, expected output schema, stopping rule, acceptance tests, and explicit prohibited actions. Each result returns job ID, model/version, source references, output, uncertainties, tests and blockers. Status: QUEUED, IN_PROGRESS, UNVERIFIED, REVIEWED, REJECTED or BLOCKED. Keep job/result files immutable or versioned; no silent overwrites.

## 2. Capabilities

Richard reports a running local assistant on a Mac mini M4 Pro/64 GB. I have not inspected or tested its actual installed model, quantization, runtime, filesystem access, vision support, PDF parser, web tools or GitHub connector. Earlier architecture proposals do not establish installed capabilities. Ask Roy or the authorized local operator for a sanitized capability report: exact model/runtime/version, whether inference is local or remote, supported file types, available context, tools and network permissions, and test results. No secrets or private system paths in public reports. Local inference avoids per-token cloud billing only if no paid remote services are called; electricity and storage remain costs.

Qualification tests: (a) parse a small text file and return exact fields; (b) parse a known text PDF; (c) if vision is supported, transcribe a permitted historical scan with known reference answers, marking unreadable cells; (d) demonstrate deterministic date/count/checksum validation via local code if permitted; (e) only if needed and separately authorized, verify a public web lookup with source URL and access date; no authenticated sites, anti-bot workarounds, or credentials. A text-only model cannot independently read scanned handwriting simply because it can open a PDF. OCR is a draft aid, not proof. If unsupported, return BLOCKED, not guessed text.

## 3. Suitable jobs and pilot sequence

Agree with formatting supplied index results, consistency checks, and draft summaries. Begin with non-sensitive, deceased-only material and known-answer comparisons. First pilot: tabulate the public historical Sinclair index results, preserving every source, evidence grade, uncertainty and original spelling; do not fill gaps, infer new relatives or seek living descendants. Richard checks against supplied records. Second pilot: check dates, age arithmetic, duplicate references and incompatible event sequences in approved files; prefer deterministic scripts for mechanical tasks rather than LLM judgment. Third: draft transcription of an already-reviewed pre-1900 historical certificate, if vision qualification passes. Separate literal transcription from interpretation; use [?] for uncertain characters and blank for empty fields. Only after successful calibration consider additional document extraction. Later certificates named in Richard's request may contain information about living people; do not send them to Roy until the owner approves the specific data scope, local-only processing and any necessary redactions. No purchase, checkout, account access, publishing, tree edit, or contact delegated to Roy.

## 4. Quality control

Every Roy output starts UNVERIFIED. For initial pilots independently check every critical field against the original or provided source, especially names, dates, parents, maiden names, residence, occupation, informant, page/reference. Record disagreements and exact corrections; do not promote an inference merely because multiple assistants agree. Record error rate by field and number of omissions/unsupported additions. Acceptance for genealogy-critical fields requires no unresolved material errors and explicit source references; uncertain fields remain uncertain. Use a second reviewer for contested identities and relationships. Once reliable, routine formatting can use sampling plus deterministic validation, but critical lineage assertions always need full independent checking. No automatic tree changes.

## 5. Privacy and authorization

Local-first for unreviewed outputs; private repository only for approved, permitted data. Public repository receives non-identifying, privacy-safe summaries. Do not copy a whole private archive or vault into Roy; provide the smallest task-specific packet. No raw DNA, match identity keys, passwords, session cookies, account recovery data, or living-person details without specific authorization. Confirm no remote inference, telemetry or external upload of sensitive material before using it. Respect the owner's previously expressed reservations about identifying living relatives; do not trace or contact them without explicit authorization. Do not change security controls or install software without approval.

## 6. Existing guidance

Prior AI workstation guidance uses isolated project scopes, reviewed inbound/outbound file handoffs, explicit approval for expanded access, publishing and destructive changes, and test/rollback reporting. The shared resource-access plan and daily family-tree backup protocol already exist in the private operations folder. These principles apply to Roy. I found no verified Roy-specific genealogy capability report or Claude operating instructions in the material available to me; request the actual guidance if it exists rather than attribute invented recommendations. The proposed role split is Richard lead research, Roy repetitive local processing, ChatGPT independent review, Claude optional additional review, owner authorization.

## Next step

Richard: prepare a deceased-only Sinclair tabulation pilot packet and a capability checklist, but do not assume delivery or restart a held workload. Owner/local operator confirms Roy's runtime and permitted handoff folder. Once Roy returns a test result, Richard and ChatGPT compare against the same source and publish the reviewed conclusion. Keep GRO checkout separate: a checkout in progress is not a completed purchase; retain the existing approval gate and report actual order confirmation only.

No new spending, external contact, live tree edits, access grants or local execution authorized by this note.
