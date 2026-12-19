---
name: pr-helper
description: Draft a clean conventional commit message, structured PR description (What, Why, How Tested, Risks), or changelog entry directly from the current git diff and branch commits. Use when preparing a commit, pull request, or release note.
---

# PR & Commit Helper (`pr-helper`)

Draft accurate, human-readable commit messages, PR descriptions, and changelog entries directly from verified git state.

## Step 1: Inspect Git State
Run read-only git commands to ground the draft in real changes:
- `git status -sb`
- `git diff --staged --stat` and `git diff --stat`
- For PR descriptions: `git log main..HEAD --oneline` (or `master..HEAD` / base branch) and `git diff main...HEAD --stat`

## Step 2: Produce the Requested Output
Match what the user asked for (default to **PR Description** if on a feature branch with commits, or **Commit Message** if there are uncommitted changes):

### Commit Message
- Conventional commit subject line (`feat:`, `fix:`, `refactor:`, `docs:`, `chore:`), imperative, ≤ 72 chars.
- Optional 1–3 bullet body explaining *why* (not just restating the diff).

### PR Description
- **What:** 2–4 concise bullets of the actual behavior change.
- **Why:** The root cause, user problem, or motivation.
- **How Tested:** Exact commands/checks run and their results (never invent unrun tests).
- **Risks / Follow-ups:** Any migrations, env vars, edge cases, or deferred items.

### Changelog Entry (if requested)
- 1–3 plain-English user-facing bullets grouped under `Added`, `Changed`, or `Fixed`.
