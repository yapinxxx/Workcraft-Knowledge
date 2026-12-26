---
status: current
authority: Approved design for device paths
source: Workcraft PR 12
verified: 2026-12-25
---

# Confirm all required values before saving

**Context** — Saving a single choice while other required paths are missing leaves a partial configuration after cancellation.

**Decision** — Read the fixed per-project device file first. Fill missing values from private/device.env in the selected Knowledge checkout. The fixed file can be a link to a local Dotfiles file. Ask before searching permitted folder names. Keep corrections in memory and show the complete selection and destination before writing. Refusal or cancellation leaves both files untouched.

**Alternatives considered**
- Storing settings solely in Leeway prevents recovery after deletion.
- Storing absolute paths in shared records exposes device layout and breaks portability.

**Evidence** — [PR #12](https://github.com/yapinxxx/Workcraft/pull/12) and the [proposal](https://github.com/yapinxxx/Workcraft/blob/e3d00c17dd21e50ddd5f2eb5e9d69564e8797f4e/docs/proposals/leeway.md#find-the-device-paths) define the order. This record describes a design. Test missing values, cancellation and refusal on disposable copies before adopting an implementation.
