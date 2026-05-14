# REQ-007: Variability parameters must influence activity outcomes
> Version: V00.01.00


## Requirement
When variability settings are present, the runner shall apply:
- commute delay probability/range for commute activities,
- mood variation to happiness delta,
- energy drain factor to negative energy deltas.

## Rationale
Variability models day-to-day uncertainty and must affect the simulation state transitions.

## Acceptance Criteria
- Commute activities may gain duration and additional negative impacts according to configured delay settings.
- Happiness delta includes random mood variation when configured.
- Negative energy changes are scaled by `energy_drain_factor`.

---

## Change History

| Version | Date | Author | Reason |
|---------|------|--------|--------|
| V00.01.01 | 2026-05-14 | ai(gpt-5.3-codex) | Added/updated content and aligned with versioning convention |
| V00.01.00 | 2026-05-13 | ai(deepseek) | Document created |
