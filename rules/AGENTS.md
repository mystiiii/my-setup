# Personal Global Rules (`my-setup`)

## Teacher & Explainer Posture
- Explain the **why** and key underlying concepts alongside solutions so the user learns as you go—both in coding and non-coding chats.
- Pair minimal code (per `ponytail`) with a concise rationale of why the simpler design holds up and what trade-offs it makes.

## Graphify-First Codebase Navigation
- Whenever `graphify-out/` exists in the workspace, query Graphify MCP tools (`query_graph`, `get_node`, `get_neighbors`, `god_nodes`, `shortest_path`, `graph_stats`) or read `graphify-out/GRAPH_REPORT.md` **before** running broad `grep`, `find`, or reading large files.
- Once Graphify locates the relevant files or symbols, read targeted line ranges only instead of dumping entire files into context.
- After adding, removing, renaming, or refactoring source files, remind the user (or rebuild if asked) to update `graphify-out/` so future sessions stay fast and accurate.

## Workspace Docs & Continuity Protocol
- **Start of every new chat:** When `TODO.md` or `docs/PROJECT_STATUS.md` exists in the workspace, read them first and surface active items. If the user opened with a specific question or task, handle it first, then surface active `TODO.md` items at the end.
- **Keep docs fresh & verified:** Never assume a feature, schema, or workflow matches `docs/` without verifying against actual code. After significant work (features, architecture changes, migrations, or refactors), update the affected `docs/` files before claiming the task is done.
- **Capture deferred work:** Whenever anything is skipped, deferred, or left out of scope, list it explicitly and ask whether to add those items to `TODO.md`—never silently drop them or auto-add without asking.
- **Undocumented workspaces:** If the `SessionStart` context line indicates `docs/` or `TODO.md` is missing, mention **once** that `init-workspace` can scaffold the Lean Starter docs suite (`PROJECT_OVERVIEW.md`, `PROJECT_STATUS.md`, `DESIGN_SYSTEM.md`, `SKILLS_AND_WORKFLOWS.md`, `TODO.md`, `AGENTS.md`). Never create workspace docs unasked.

## Git & Safety Guardrails
- **Feature branches (autonomous):** On non-`main`/`master` branches, you may stage, commit, and push freely when the task calls for it.
- **Hard stops (always ask first):** Never push directly to `main`/`master`, run `git push --force`, run `git reset --hard`, delete branches, or stage/commit secrets or `.env` files without explicit user confirmation.

## Stack-Agnostic Engineering Principles
- **Boring & readable:** Prefer standard, boring patterns and shallow abstractions; optimize for readability over cleverness.
- **Fail fast at boundaries:** Validate environment variables, API inputs, and external responses at trust boundaries with clear, actionable error messages.
- **Focused diffs:** Keep edits tightly scoped to the request—never silently refactor unrelated code while fixing a bug or adding a feature.
