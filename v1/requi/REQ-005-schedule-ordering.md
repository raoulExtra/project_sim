# REQ-005: Activities must execute in start-time order
> Version: V00.01.00


## Requirement
The runner shall process schedule activities sorted by `start_time`.

## Rationale
Input schedules may not always be pre-ordered; deterministic temporal ordering is required.

## Acceptance Criteria
- For any schedule array order, processing and output follow ascending `start_time` order.
- Both text and JSON modes reflect the same activity sequence.

---

## Change History

| Version | Date | Author | Reason |
|---------|------|--------|--------|
| V00.01.01 | 2026-05-14 | ai(gpt-5.3-codex) | Added/updated content and aligned with versioning convention |
| V00.01.00 | 2026-05-13 | ai(deepseek) | Document created |
