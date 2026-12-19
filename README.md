# My Setup (`my-setup`)

A personal, portable **Google Antigravity** plugin that standardizes AI behavior across every conversation and new workspace.

## What's Inside

- **Always-On Global Rules (`rules/AGENTS.md`)**
  - **Teacher & Explainer Posture:** Explains the *why* and underlying concepts alongside minimal code.
  - **Graphify-First Navigation:** Queries `graphify-out/` before broad `grep`/file reads to save tokens.
  - **Workspace Docs & Continuity Protocol:** Reads `TODO.md` + `docs/PROJECT_STATUS.md` on startup, keeps `docs/` verified against real code, and captures deferred work without silently dropping it.
  - **Git & Safety Guardrails:** Autonomous on feature branches; always asks before pushing to `main`/`master`, force-pushing, hard resets, deleting branches, or committing secrets.
  - **Stack-Agnostic Engineering Principles:** Boring/readable patterns, boundary validation, and tightly focused diffs.
- **`SessionStart` Lifecycle Hook (`hooks.json` + `scripts/session-start.py`)**
  - Runs once at session startup (stdlib Python 3 only, zero external dependencies).
  - Detects the current Git branch (flags `main`/`master`), `graphify-out/`, and whether `docs/` + `TODO.md` exist.
- **Personal Workflow Skills (`skills/`)**
  - `init-workspace` — Scaffolds the Lean Starter AI documentation suite (`docs/PROJECT_OVERVIEW.md`, `docs/PROJECT_STATUS.md`, `docs/DESIGN_SYSTEM.md`, `docs/SKILLS_AND_WORKFLOWS.md`, root `TODO.md`, and repo-specific `AGENTS.md`) and offers Graphify indexing.
  - `handoff` — Generates a 4-part end-of-session handover (Summary, Status, Deferred/Open Decisions, Next Steps).
  - `pr-helper` — Drafts conventional commit messages, structured PR descriptions, and changelog entries from real git diffs.

## Installation (Google Antigravity)

Clone directly into your global Antigravity plugins directory:

```bash
git clone https://github.com/mystiiii/my-setup.git ~/.gemini/config/plugins/my-setup
```

Antigravity automatically discovers and enables plugins placed in `~/.gemini/config/plugins/`.
