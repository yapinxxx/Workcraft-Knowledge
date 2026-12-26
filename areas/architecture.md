---
status: current
authority: Manager and Coordinator handoff
source: docs/proposals/manager-leaves-the-code-side.md
verified: 2026-12-25
---

# Manager and Coordinator handoff

A report stored on a disposable code branch can disappear with the checkout. A Coordinator collects evidence in an Outbox. A single Manager reads it from the chosen location.

## Why this approach

Copying reports into each worktree creates competing versions. Keep one report and link to evidence.

## Limits and checks

A merged design describes intended behavior. Verify recovery with a real handoff before retiring any prior entry point.

[Source](https://github.com/yapinxxx/Workcraft/blob/e3d00c17dd21e50ddd5f2eb5e9d69564e8797f4e/docs/proposals/manager-leaves-the-code-side.md) · [#3](https://github.com/yapinxxx/Workcraft/pull/3)
