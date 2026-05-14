# REQ-008: Text mode must provide readable timeline and summaries
> Version: V00.01.00


## Requirement
In `text` mode, the runner shall output a human-readable day timeline including per-activity and end-of-day summaries.

## Rationale
Operators need quick qualitative understanding of simulation flow without parsing JSON.

## Acceptance Criteria
- Output includes day header with day index and primary entity label/name.
- Each activity line includes time, title, location, and duration.
- Each activity reports state deltas and resulting state.
- Output includes end-of-day summary with final energy, happiness, productivity.

---

## Change History

| Version | Date | Author | Reason |
|---------|------|--------|--------|
| V00.01.01 | 2026-05-14 | ai(gpt-5.3-codex) | Added/updated content and aligned with versioning convention |
| V00.01.00 | 2026-05-13 | ai(deepseek) | Document created |
