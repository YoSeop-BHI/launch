#!/usr/bin/env python3
"""Install the Launch skill and render portable Herdr role templates."""

import argparse
import os
from pathlib import Path
import shlex


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--add-dir", type=Path, action="append", default=[],
        help="allow workers to write to this additional directory (repeatable)",
    )
    parser.add_argument(
        "--network", action="store_true",
        help="allow worker network access for Herdr messaging and remote execution",
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    home = Path.home()
    codex_home = Path(os.environ.get("CODEX_HOME") or home / ".codex")
    config_home = Path(os.environ.get("XDG_CONFIG_HOME") or home / ".config")
    state_home = Path(os.environ.get("XDG_STATE_HOME") or home / ".local/state")
    runtime_home = Path(os.environ.get("XDG_RUNTIME_DIR") or f"/run/user/{os.getuid()}")

    skill = codex_home / "skills/launch"
    templates = config_home / "herdr-core/templates"
    if skill.exists() or skill.is_symlink():
        if not skill.is_symlink() or skill.resolve() != root / "launch":
            parser.error(f"existing skill at {skill}; move it before installing")

    access = ["-s", "workspace-write"]
    if args.network:
        access += ["-c", "sandbox_workspace_write.network_access=true"]
    writable_paths = [state_home / "herdr-core", runtime_home / "herdr-core"]
    writable_paths.extend(path.expanduser().resolve() for path in args.add_dir)
    for path in writable_paths:
        access += ["--add-dir", str(path)]

    outputs = []
    for source in sorted((root / "herdr/templates").glob("launch-*.md")):
        lines = source.read_text(encoding="utf-8").splitlines(keepends=True)
        for index, line in enumerate(lines):
            if line.startswith("command: "):
                command = line.removeprefix("command: ").rstrip("\n")
                command = command.replace("@LAUNCH_ACCESS@", shlex.join(access))
                lines[index] = f"command: {command}\n"
                break
        target = templates / source.name
        contents = "".join(lines)
        if target.is_symlink() or (target.exists() and target.read_text(encoding="utf-8") != contents):
            parser.error(f"existing template at {target}; move it before installing")
        outputs.append((target, contents))

    skill.parent.mkdir(parents=True, exist_ok=True)
    templates.mkdir(parents=True, exist_ok=True)
    for target, contents in outputs:
        if not target.exists():
            with target.open("x", encoding="utf-8") as file:
                file.write(contents)
    if not skill.is_symlink():
        skill.symlink_to(root / "launch", target_is_directory=True)
    print(f"Installed {skill} and {len(outputs)} templates in {templates}")


if __name__ == "__main__":
    main()
