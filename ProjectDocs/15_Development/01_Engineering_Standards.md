# Engineering Standards

## Purpose

Coding and engineering standards for Face Match AI.

## Background

Standards keep Flutter/Nest/Python coherent under Cursor-assisted development.

## Goals

- SOLID/DRY/KISS/YAGNI applied pragmatically
- Security and logging defaults

## Scope

**In scope**
- All application code once scaffolding starts

**Out of scope**
- Docs standards (see 00_Project_Overview)

## Requirements

- Feature-based folders
- Clean architecture boundaries
- Repository pattern for persistence
- No secrets in repo
- Structured logging with request/job ids — never image bytes
- Tests for billing and authz mandatory
- Accessibility labels on interactive UI
- Performance budgets for editor interactions

## Functional Requirements

- Naming: camelCase Dart, snake_case Python, camelCase TS vars, PascalCase types

## Non-functional Requirements

- Lint + typecheck enforced in CI

## Architecture

Apply DDD lightly: modules mirror domains Projects/Jobs/Billing/Media.

## Design Decisions

- Prefer boring patterns over frameworks du jour

## Trade-offs

- Some duplication allowed over premature abstractions (YAGNI)

## Dependencies

- 02_Folder_Structure.md
- 03_Git_Review_CI.md

## Flows

Implement from ProjectDocs → PR checklist → review

## Examples

- JobService does not import Flutter; workers do not debit wallet directly without API contract

## Edge Cases

- Hotfixes still require post-facto tests

## Acceptance Criteria

- PR template references standards

## Future Improvements

- API lint via Spectral

## References

- Clean Architecture
- OWASP

## Related Documents

- ../16_Cursor/01_Cursor_Rules.md

## Open Questions

- Monorepo tool: pnpm+melos vs nx
