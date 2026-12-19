---
name: handoff
description: Generate a structured, paste-ready end-of-session handover summarizing what changed, current repo/test status, deferred items/open decisions, and exact next steps. Use when wrapping up a session, switching chats, or pausing a milestone.
---

# Session Handoff (`handoff`)

Produce a crisp, high-signal handover so the next chat (or human) can resume in seconds with zero lost context.

## Step 1: Gather Ground Truth
- Check `git status` and `git diff --stat` (if inside a git repo) so file paths and branch state are verified, not guessed.
- Check whether any affected `docs/` files (`docs/PROJECT_STATUS.md`, etc.) or `TODO.md` need updating before wrapping up.

## Step 2: Output the 4-Part Handover
Format the handover cleanly with these exact sections:

1. **Session Summary** — Bullet list of what was accomplished, with clickable file links to key changed files.
2. **Current Status** — Active git branch, build/test verification state, and which `docs/` files were updated (or still need updating).
3. **Deferred Work & Open Decisions** — Anything skipped, deferred, or blocked. Explicitly ask the user whether to add deferred items to `TODO.md`.
4. **Next Session Instructions** — Concrete first step (or pasteable prompt) to pick up smoothly in a fresh chat.
