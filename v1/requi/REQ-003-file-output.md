# REQ-003: Runner must support writing output to file
> Version: V00.01.00


## Requirement
The runner shall accept an optional `--out` path and write generated output to that file.

## Rationale
Simulation results must be persistable for sharing, auditing, and downstream processing.

## Acceptance Criteria
- With `--out <path>` in `text` mode, textual output is written to `<path>`.
- With `--out <path>` in `json` mode, JSON output is written to `<path>`.
- On successful write, the runner prints a confirmation message containing the file path.

---

## Change History

| Version | Date | Author | Reason |
|---------|------|--------|--------|
| V00.01.01 | 2026-05-14 | ai(gpt-5.3-codex) | Added/updated content and aligned with versioning convention |
| V00.01.00 | 2026-05-13 | ai(deepseek) | Document created |
