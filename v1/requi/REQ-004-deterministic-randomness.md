# REQ-004: Simulation randomness must be reproducible
> Version: V00.01.00


## Requirement
The runner shall initialize pseudo-random behavior from `simulation.random_seed` in the input JSON.

## Rationale
Reproducibility is required for debugging and comparing simulation runs.

## Acceptance Criteria
- If the same config (including `random_seed`) is run multiple times, stochastic outputs are identical.
- If `random_seed` is missing, a defined default seed is used.

---

## Change History

| Version | Date | Author | Reason |
|---------|------|--------|--------|
| V00.01.01 | 2026-05-14 | ai(gpt-5.3-codex) | Added/updated content and aligned with versioning convention |
| V00.01.00 | 2026-05-13 | ai(deepseek) | Document created |
