# Indexes and Constraints

## Purpose

Indexes, FKs, and constraints for performance and integrity.

## Background

Job listing and ledger idempotency dominate access patterns.

## Goals

- Safe concurrency for credits
- Fast job history

## Scope

**In scope**
- Postgres indexes/constraints

**Out of scope**
- Warehouse indexes

## Requirements

- FK cascades documented
- Partial indexes for active rows

## Functional Requirements

- UNIQUE ledger_entries.idempotency_key
- INDEX jobs(user_id, created_at desc)
- INDEX jobs(status) WHERE status IN ('queued','running')
- INDEX media_assets(purge_after) WHERE deleted_at IS NULL
- FK jobs.user_id → users
- CHECK wallets.balance >= 0
- CHECK jobs.type IN (...)

## Non-functional Requirements

- Explain plans for top queries in staging

## Architecture

Use transactions for reserve/capture with row lock on wallets.

## Design Decisions

- Balance check constraint plus transactional updates

## Trade-offs

- Strict CHECK vs app validation—both

## Dependencies

- 02_Table_Definitions.md

## Flows

Begin → lock wallet → insert ledger → update balance → commit

## Examples

- List recent jobs for user uses composite index

## Edge Cases

- Hot wallet row locking under burst — acceptable early

## Acceptance Criteria

- Load test no deadlocks on credit reserve

## Future Improvements

- Shard-ready user_id aware design notes

## References

- Postgres locking docs

## Related Documents

- 04_Migrations_Retention_Audit.md
- ../08_Backend/04_Billing_Credits.md

## Open Questions

- Read replica for history lists timing
