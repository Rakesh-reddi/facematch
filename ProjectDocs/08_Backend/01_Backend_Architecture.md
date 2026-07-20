# Backend Architecture

## Purpose

NestJS modular monolith structure.

## Background

Backend must never stream large images through API pods; AI is async.

## Goals

- Safe credits
- Reliable jobs
- Clear module boundaries

## Scope

**In scope**
- NestJS API + queue producers

**Out of scope**
- Python model code (see 10_AI)

## Requirements

- JWT auth
- Owner checks
- Structured errors

## Functional Requirements

- Modules: Auth, Users, Media, Projects, Jobs, Billing, Notifications, Health
- Config via env/secrets
- OTel instrumentation

## Non-functional Requirements

- Horizontal scale API
- Exactly-once ledger effects via idempotency keys

## Architecture

NestJS → Redis/BullMQ → workers; Postgres via Prisma/Drizzle.

## Design Decisions

- Modular monolith
- Presigned S3

## Trade-offs

- Not splitting microservices early

## Dependencies

- ../06_System_Architecture/
- ../07_Database/
- ../11_APIs/

## Flows

See system sequence diagrams

## Examples

- CreateJob reserves credits then enqueues

## Edge Cases

- Webhook before user row exists
- Duplicate job submit

## Acceptance Criteria

- Contract tests for billing + jobs

## Future Improvements

- Extract billing service if needed

## References

- NestJS docs
- BullMQ docs

## Related Documents

- ../11_APIs/04_Job_APIs.md
- ../10_AI/02_Workflows_Pipelines.md

## Open Questions

- Prisma vs Drizzle finalization
