# Launch

`$launch` takes a model design spec through implementation, independent review, training preflight, submission, and monitoring in the originating Codex session.

## Install

Requires a local Codex CLI, Herdr Core (`hc`), Python 3.9+, and the Codex skills `herdr`, `codex-monitor`, `caveman`, `andrej-karpathy-skill`, and `ponytail`. The project must already have a training entry point and a configured execution backend.

```sh
git clone https://github.com/YoSeop-BHI/launch.git
cd launch
python3 install.py --network
hc templates
```

`--network` enables worker network access for Herdr messaging and remote backends, including access to the Core socket with workspace-write sandboxing. Omit it if your worker environment allows local Herdr messaging without it and no network is needed. For external run/output directories or Git metadata required by linked worktrees, pass `--add-dir /absolute/authorized/path` for each writable path. Installation refuses to replace conflicting files. Keep the clone available because the installed skill is a symlink.

The templates use `gpt-6.1-terra` and `gpt-6.1-sol`. If your account uses different model IDs, adjust the template sources before installation.

## Use

```text
$launch Implement specs/model-v3.md and submit on Slurm after review and preflight.
```

Ask for implementation only to stop after review. Ask to watch through completion to verify the final artifacts. A submission request includes attaching the monitor to the main Codex thread.

| Herdr template | Model | Effort |
|---|---|---|
| `launch-coder` | Terra | Medium |
| `launch-reviewer` | Sol | Medium |
| `launch-bottleneck` | Sol | Low |
| `launch-executor` | Terra | Medium |

The main session reuses the same coder and reviewer through revisions. After approval, worker probes inform GPU packing. Dedicated hosts use their existing controller, and Slurm uses direct submission. Run records carry source approval, measured fit capacity, submission IDs, and monitor state across turns.
