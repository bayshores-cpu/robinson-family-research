# Private ChatGPT and Codex handoff pilot

The pilot returned **42 from four synthetic integers**. The assignment originated on an owner-only ChatGPT Page. Codex read the exact Page block, verified its hash and destination, recorded approval separately, and ran one local deterministic routine on the AI Workstation. The result was posted to the same Page, read back, and checked against a separate sum of the Page input. The pilot required no manual transfer of instructions.

| Control | Result |
| --- | --- |
| Assignment | ROY-HANDOFF-001, version 1 |
| Allowed scope | Four small synthetic integers, one local execution, a 600-second time limit and zero retries |
| Destination | The same private Page, verified before execution and after the result was saved |
| Privacy | Personal Page with zero reported collaborator grants, inherited access sources or inherited workspace links |
| Rejections | Changed manifest bytes, changed destination, arbitrary command field and duplicate execution reservation |
| Review | Result retrieval and arithmetic were checked in the current session. A separate ChatGPT review is requested. |
| Charges | USD 0 additional external charges. The execution routine made no network calls. |

The local approval binds the exact manifest and Page block to the result destination. The reservation cannot be reused, and Page text cannot start a second run or grant new permissions. The local runner accepts this one JSON schema and does not execute supplied commands. It ran through the current Codex session, without launching a separate hosted Codex job, setting up a new service or scheduling another task.

The [public verification record](pilot-verification.json) contains anonymous integrity hashes and results. The live Page identifier, sharing response and local approval remain private. Future assignments require a new bounded approval and may reference the private Page by link or job ID.
