# Migrations Retention Audit

## Purpose

Migration strategy, soft deletes, audit, retention for face media.

## Background

Biometric/face media requires short retention and reliable purge.

## Goals

- Zero-downtime migrations practice
- Hard-delete sweeper

## Scope

**In scope**
- Flyway/prisma migrate
- Retention jobs

**Out of scope**
- Legal hold tooling v1 advanced

## Requirements

- Soft delete then hard purge
- Audit who deleted

## Functional Requirements

- ASSUMPTION default purge_after = created_at + 30 days for originals/results
- User delete project → soft delete → purge ASAP
- Sweeper worker deletes S3 objects then DB rows
- Ledger retained longer for finance (PII-minimized)
- Expandable audit_log for admin actions

## Non-functional Requirements

- Purge job idempotent
- Migration rollback plan

## Architecture

Forward-only migrations; expand/contract pattern for breaking changes.

## Design Decisions

- Prefer short retention default over infinite history

## Trade-offs

- UX redo convenience vs privacy

## Dependencies

- ../12_Security/03_Biometric_Media_Handling.md

## Flows

Nightly sweeper → list due media → delete S3 → delete row

## Examples

- Account deletion erases media within SLA ASSUMPTION 72h

## Edge Cases

- In-flight job during delete → cancel job

## Acceptance Criteria

- Privacy checklist verifies purge

## Future Improvements

- User-selectable retention for paid tier

## References

- DPDP/GDPR minimization principles

## Related Documents

- ../18_SOP/01_Incident_Response.md

## Open Questions

- Exact retention days product decision
