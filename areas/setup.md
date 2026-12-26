---
status: current
authority: Portable setup
source: core/scripts/new-project.sh
verified: 2026-12-25
---

# Portable setup

Copied skills can point at stale locations. Run new-project.sh with --check-paths using trusted local setup settings. Generated role commands use the actual checkout. Claude imports the workspace guide, roles, agreement and profile.

## Why this approach

Rewriting generated files on every run could lose edits. Compare flagged references with the template and repair only the incorrect parts.

## Limits and checks

Check a copied workspace before activation. A clean path check cannot prove live skill discovery. See the [setup lesson](../lessons/setup.md).

[Source](https://github.com/yapinxxx/Workcraft/blob/e3d00c17dd21e50ddd5f2eb5e9d69564e8797f4e/core/scripts/new-project.sh) · [#8](https://github.com/yapinxxx/Workcraft/pull/8) · [#11](https://github.com/yapinxxx/Workcraft/pull/11)
