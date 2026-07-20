# API Standards

## Purpose

Conventions for Face Match AI HTTP APIs.

## Background

Mobile clients need predictable versioning, errors, and idempotency for jobs/billing.

## Goals

- Consistent /v1 API
- OpenAPI-ready shapes

## Scope

**In scope**
- Public mobile API

**Out of scope**
- Provider webhooks formal OpenAPI (documented separately)

## Requirements

- JSON
- Bearer JWT
- Idempotency-Key on creates that mint jobs/purchases
- Problem+JSON or standard error envelope

## Functional Requirements

- Base path /v1
- UTC timestamps ISO8601
- UUID ids
- Pagination cursor-based
- Rate limit headers

## Non-functional Requirements

- TLS only
- Request timeout guidance

## Architecture

NestJS controllers → application services → repos.

## Design Decisions

- Cursor pagination over offset for history

## Trade-offs

- RPC/GraphQL rejected for MVP simplicity

## Dependencies

- 06_Error_Codes_Rate_Limits.md

## Flows

Client attaches Authorization + optional Idempotency-Key

## Examples

- POST /v1/jobs with Idempotency-Key

## Edge Cases

- Replay with same key returns original job

## Acceptance Criteria

- OpenAPI published in repo later

## Future Improvements

- gRPC internal worker protocol

## References

- RFC 7807 optional

## Related Documents

- 02_Auth_APIs.md

## Open Questions

- Exact error envelope final schema
