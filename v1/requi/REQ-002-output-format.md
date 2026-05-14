# REQ-002: Runner must support text and JSON output formats
> Version: V00.01.00


## Requirement
The runner shall support an output format selector via `--format` with allowed values `text` and `json`.

## Rationale
Users need both human-readable timeline output and machine-readable structured output.

## Acceptance Criteria
- Default format is `text` when `--format` is not provided.
- `--format json` produces valid JSON output.
- Any unsupported format value is rejected by CLI argument validation.

---

## Change History

| Version | Date | Author | Reason |
|---------|------|--------|--------|
| V00.01.01 | 2026-05-14 | ai(gpt-5.3-codex) | Added/updated content and aligned with versioning convention |
| V00.01.00 | 2026-05-13 | ai(deepseek) | Document created |
