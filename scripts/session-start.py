#!/usr/bin/env python3
"""SessionStart hook for my-setup: detects git branch, graphify-out/, and docs/ + TODO.md."""

import json
import os
import subprocess
import sys


def get_git_branch(workspace: str) -> str | None:
    for cmd in (
        ["git", "-C", workspace, "symbolic-ref", "--short", "HEAD"],
        ["git", "-C", workspace, "rev-parse", "--abbrev-ref", "HEAD"],
    ):
        try:
            res = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=2,
                check=False,
            )
            if res.returncode == 0:
                branch = res.stdout.strip()
                if branch:
                    return branch
        except Exception:
            pass
    return None


def main() -> None:
    try:
        raw = sys.stdin.read().strip()
        payload = json.loads(raw) if raw else {}
    except Exception:
        print("{}")
        return

    workspace_paths = payload.get("workspacePaths") or []
    workspace = None
    for path in workspace_paths:
        if isinstance(path, str) and os.path.isdir(path):
            workspace = path
            break

    # Skip scratch/non-workspace sessions so general chats stay clean.
    if not workspace or "/.gemini/antigravity/brain/" in workspace.replace("\\", "/"):
        print("{}")
        return

    parts: list[str] = []

    branch = get_git_branch(workspace)
    if branch:
        if branch in ("main", "master"):
            parts.append(f"Branch: {branch} (protected — ask before pushing)")
        else:
            parts.append(f"Branch: {branch}")

    if os.path.isdir(os.path.join(workspace, "graphify-out")):
        parts.append("Graphify: active (query Graphify first before grepping/reading large files)")

    has_docs = os.path.isdir(os.path.join(workspace, "docs"))
    has_todo = os.path.isfile(os.path.join(workspace, "TODO.md"))
    if has_docs and has_todo:
        parts.append("Docs: docs/ & TODO.md present (read TODO.md & docs/PROJECT_STATUS.md)")
    else:
        missing = []
        if not has_docs:
            missing.append("docs/")
        if not has_todo:
            missing.append("TODO.md")
        parts.append(
            f"Docs: missing {' & '.join(missing)} (mention init-workspace once if helpful)"
        )

    if not parts:
        print("{}")
        return

    msg = "[my-setup] " + " | ".join(parts)
    print(json.dumps({"injectSteps": [{"systemMessage": {"systemMessage": msg}}]}))


if __name__ == "__main__":
    main()
