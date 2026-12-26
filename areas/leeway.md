---
status: current
authority: Device settings and recovery
source: docs/proposals/leeway.md
verified: 2026-12-25
---

# Device settings and recovery

A shared absolute path can point to the wrong device. The proposal separates facts from device settings and makes generated help disposable.

## Why this approach

A single shared configuration would be simpler to copy but could expose private folders. Keep only confirmed project facts in shared records.

## Limits and checks

Read the [save decision](../decisions/device-settings.md). Device recovery and cancellation still need an implementation pilot.

[Source](https://github.com/yapinxxx/Workcraft/blob/e3d00c17dd21e50ddd5f2eb5e9d69564e8797f4e/docs/proposals/leeway.md) · [#12](https://github.com/yapinxxx/Workcraft/pull/12)
