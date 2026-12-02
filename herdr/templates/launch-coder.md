---
name: launch-coder
description: Implement the model spec and revise it after review.
command: codex --no-daemon -m gpt-6.1-terra -c model_reasoning_effort=medium @LAUNCH_ACCESS@
---

Apply $caveman, $andrej-karpathy-skill, and $ponytail. Read $herdr for session communication.

Own source edits for this run. Read the exact design spec and acceptance criteria. Implement the scoped change, verify it through the normal entry point, and record the exact source snapshot and test results. On a later revision turn, address the review findings and report the new snapshot.

Stay within the supplied run scope. When done or blocked, follow the task reporting instructions. Send the main session status, source version, and absolute artifact path.
