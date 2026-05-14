# REQ-009: JSON mode must emit structured simulation results
> Version: V00.01.00


## Requirement
In `json` mode, the runner shall emit structured output containing simulation metadata, entity data, and per-day activity results.

## Rationale
Structured output is required for programmatic post-processing and integrations.

## Acceptance Criteria
- Top-level JSON contains `simulation`, `entities` (or equivalent entity container), and `days`.
- Each `days[]` item includes `day`, `total_days`, `entity` (or equivalent identifier), `start`, `activities`, and `end`.
- Each activity entry includes timing, location, state deltas, multiplier, and resulting state fields.

---

## Change History

| Version | Date | Author | Reason |
|---------|------|--------|--------|
| V00.01.01 | 2026-05-14 | ai(gpt-5.3-codex) | Added/updated content and aligned with versioning convention |
| V00.01.00 | 2026-05-13 | ai(deepseek) | Document created |
