# Table Definitions

## Purpose

Define SQL tables/columns for Face Match AI.

## Background

Tables must support billing auditability and AI job lifecycle.

## Goals

- Implementation-ready definitions

## Scope

**In scope**
- Core OLTP tables

**Out of scope**
- Biometrics templates storage (do not store raw face embeddings long-term unless justified)

## Requirements

- snake_case
- timestamptz
- created_at/updated_at

## Functional Requirements

- users(id, auth_subject, email, age_verified_at, deleted_at)
- projects(id, user_id, title, deleted_at)
- media_assets(id, user_id, project_id, kind, s3_key, width, height, sha256, deleted_at, purge_after)
- jobs(id, user_id, project_id, type, status, model_key, params_json, credit_reserved, input_media_id, output_media_id, error_code, started_at, completed_at)
- wallets(user_id PK, balance, updated_at)
- ledger_entries(id, user_id, job_id nullable, type, amount, balance_after, idempotency_key unique)
- subscriptions(id, user_id, rc_entitlement, status, expires_at)
- style_packs(id, slug, title, credit_cost, active, config_json)
- device_tokens(id, user_id, token, platform)
- feature_flags(key, enabled, rules_json)

## Non-functional Requirements

- PII minimized
- Indexes in companion doc

## Architecture

NestJS TypeORM/Prisma/Drizzle — recommend Drizzle or Prisma; decision: Prisma for speed (TDR note).

## Design Decisions

- Do not store long-lived face embedding vectors for users in MVP

## Trade-offs

- Params JSON flexibility vs strict columns

## Dependencies

- 03_Indexes_Constraints.md

## Flows

Migrations evolve tables per roadmap

## Examples

- ledger type: reserve|capture|release|purchase|grant|refund

## Edge Cases

- Double webhook purchase → idempotency_key

## Acceptance Criteria

- Migration applies clean on empty DB

## Future Improvements

- audit_log table expansion

## References

- ../06_System_Architecture/12_Technology_Decision_Records.md

## Related Documents

- 01_ER_Diagram.md
- 04_Migrations_Retention_Audit.md

## Open Questions

- ORM final choice Prisma vs Drizzle
