# REQ-006: State values must be clamped using JSON-defined entity bounds
> Version: V00.01.00


## Requirement
The runner shall read state-bound definitions from each simulated entity configuration in the input JSON (for example `state_bounds`) and enforce those min/max values for all bounded state attributes after each activity.

## Rationale
State limits must be configurable in data and must support more than one entity type (not only a single person object).

## Acceptance Criteria
- If an entity defines custom state bounds, those limits are applied.
- No reported state value goes below its configured `min` or above its configured `max`.
- Bound enforcement applies consistently in both text and JSON simulation paths.

## Example JSON shape
```json
"entities": {
  "worker_1": {
    "energy": 100,
    "happiness": 70,
    "productivity": 85,
    "state_bounds": {
      "energy": { "min": 0, "max": 100 },
      "happiness": { "min": 0, "max": 100 },
      "productivity": { "min": 0, "max": 100 }
    }
  },
  "vehicle_1": {
    "battery": 80,
    "state_bounds": {
      "battery": { "min": 0, "max": 100 }
    }
  }
}
```

---

## Change History

| Version | Date | Author | Reason |
|---------|------|--------|--------|
| V00.01.01 | 2026-05-14 | ai(gpt-5.3-codex) | Added/updated content and aligned with versioning convention |
| V00.01.00 | 2026-05-13 | ai(deepseek) | Document created |
