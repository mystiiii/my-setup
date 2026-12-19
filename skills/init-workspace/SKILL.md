---
name: init-workspace
description: Bootstrap any new or existing workspace with the Lean Starter AI documentation suite (docs/PROJECT_OVERVIEW.md, docs/PROJECT_STATUS.md, docs/DESIGN_SYSTEM.md, docs/SKILLS_AND_WORKFLOWS.md, root TODO.md, and repo-specific AGENTS.md) and offer Graphify indexing. Use when starting a new repo or standardizing an undocumented workspace.
---

# Initialize Workspace (`init-workspace`)

Scaffold a lean, living AI documentation suite tailored to the current repository—without duplicating global rules already loaded by `my-setup`.

## Step 1: Inspect the Repository First
Before writing any file:
1. Inspect the workspace root for stack signals (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `wrangler.toml`, `README.md`, `src/`, etc.).
2. Check for existing `AGENTS.md`, `TODO.md`, and `docs/*.md`. **Never overwrite existing files without asking**—offer to update or skip them instead.
3. Scan `.agents/skills/` and `skills-lock.json` (if present) so `docs/SKILLS_AND_WORKFLOWS.md` reflects real workspace skills.
4. Check whether `graphify-out/` already exists.

## Step 2: Scaffold the Lean Starter Suite
Create only the missing files from this Lean Starter set, filled with real facts from the repo (use brief `TBD` placeholders only where the user hasn't decided yet):

1. **`AGENTS.md`** (repo root)
   - Keep it **repo-specific only** (do not repeat global rules from `my-setup` or `ponytail`).
   - Sections:
     - **Stack & Commands** (dev, build, test, lint, deploy)
     - **Project Structure** (concise folder map of key entrypoints)
     - **Repo Guardrails** (architecture, persistence, deployment, or safety constraints unique to this project)
     - **Docs Index** (short pointer to `TODO.md` and `docs/`)

2. **`TODO.md`** (repo root)
   - Canonical task list with sections: `## In Progress`, `## Up Next`, `## Backlog`, `## Done`.

3. **`docs/PROJECT_OVERVIEW.md`**
   - Confirmed product/business decisions, the problem this project solves, core capabilities table, and links to any future `docs/domain/*` specs.

4. **`docs/PROJECT_STATUS.md`**
   - Current phase, active branches/environments, completed milestones, and immediate next steps.

5. **`docs/DESIGN_SYSTEM.md`** (Style Bible)
   - For UI projects: brand identity, color/typography tokens, layout patterns, component/copy rules, and motion conventions.
   - For non-UI projects (CLI, library, backend-only): keep it to a short 3-line note stating "No UI surface (CLI/API output conventions live here if needed)."

6. **`docs/SKILLS_AND_WORKFLOWS.md`**
   - **Section 1 — Frequent Global Skills & Tools:** Compact table of always-available tools/skills (`graphify`, `ponytail`, `context7`, `init-workspace`, `handoff`, `pr-helper`, plus any stack-relevant global skills like `cloudflare`/`wrangler`, `hallmark`, `impeccable`, `humanizer`).
   - **Section 2 — Installed Workspace Skills:** Compact index of any skills found in `.agents/skills/` (or note "None installed yet").
   - **Section 3 — Quick Task Recipes:** 2–4 concrete workflows mapping common tasks in this repo to the right skills and verification commands.

## Step 3: Optional Growth Docs & Graphify Offer
After scaffolding:
- Note that additional docs (`docs/TECHNICAL_DOCUMENTATION.md`, `docs/DATABASE_DOCUMENTATION.md`, `docs/DEVELOPMENT_LOG.md`, `docs/SETUP_AND_DEPLOYMENT.md`, `docs/domain/`) can be added later only when the project outgrows the Lean Starter.
- If `graphify-out/` does not exist and the repo has source code, ask if the user wants to initialize a Graphify index now for lower-token navigation in future sessions.
