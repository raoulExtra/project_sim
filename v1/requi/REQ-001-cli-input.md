# REQ-001: CLI must accept a simulation JSON path
> Version: V00.01.00


## Requirement
The runner shall accept a required positional CLI argument `config` that points to a simulation JSON file.

## Rationale
The tool is intended to be reusable for any compatible simulation file, not hardcoded to one filename.

## Acceptance Criteria
- Running `python simulation_runner.py <file>.json` parses `<file>.json` as the configuration source.
- If the argument is missing, CLI usage/help is shown by argparse.

---

## Change History

| Version | Date | Author | Reason |
|---------|------|--------|--------|
| V00.01.01 | 2026-05-14 | ai(gpt-5.3-codex) | Added/updated content and aligned with versioning convention |
| V00.01.00 | 2026-05-13 | ai(deepseek) | Document created |
