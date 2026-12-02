---
name: launch
description: Turn a model design spec into reviewed code and, when requested, submit a verified machine-learning training run. Coordinate named Codex workers through Herdr and route codex-monitor events back to the originating Codex session.
---

# Launch

Run from the main Codex session. Use the installed `herdr` skill for worker startup, messages, waits, and recovery. Use `codex-monitor` in the main session for submitted work. The four Herdr templates specify model, effort, and initial role instructions.

- Implementation only ends at approval. Read [implementation](references/implementation.md).
- Implementation and submission run both stages. For submission of existing code, verify or obtain approval for the exact source before proceeding. Read [execution](references/execution.md) when entering execution.
- Submission ends after job acceptance and monitor attachment are verified. When asked to follow through completion, keep ownership through terminal status and output validation.
- Honor an explicit hold or pause. Ask for decisions that change the model spec or execution scope. Use the project runner and authorized resources for routine choices.

## Run ownership

Use one run ID, one source worktree, and one run directory for the artifacts. Use a writable project run directory outside the committed source where supported, or put it under the worktree and stage source files explicitly. Keep the worktree and receipts available while jobs still depend on them. Check repository instructions first.

The main session owns `sessions.json` with the run ID, worktree, absolute artifact paths, and each worker's returned Herdr address. Record the worker Codex session ID when available, and record the **originating** Codex thread ID for monitor routing. The Herdr address and Codex thread ID refer to different systems.

Use `hc run --bg --name <short-run-role> --cwd <worktree> <template> "<task>"`. Include absolute artifact paths, authorized scope, run/review round, and an explicit `hc send <main-address>` reporting instruction when the main session is reachable through Herdr. If the main session is outside Herdr, collect durable artifacts through Herdr waits and reads. Verify initial message delivery and use the same terminal for each role throughout the run. Use `hc send` for subsequent turns. Inspect the previous turn and pending messages before retrying an ambiguous send or start.

Keep messages short. Report status, code version, and artifact path. Read the referenced files and verify the evidence before advancing. Keep a Herdr wait active while workers are running, using the host's background mechanism where available. When resuming, reconcile worker addresses, approval, submission receipts, and scheduler state before starting anything again.
