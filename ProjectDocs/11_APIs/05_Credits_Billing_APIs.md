# Credits and Billing APIs

## Purpose

Specify Credits and Billing APIs for Face Match AI.

## Background

Mobile app depends on these contracts.

## Goals

- Implementable request/response schemas

## Scope

**In scope**
- Credits and Billing APIs

**Out of scope**
- Unrelated domains

## Requirements

- AuthN/Z as noted per endpoint
- Validation with class-validator/zod

## Functional Requirements

- GET /v1/wallet
- GET /v1/wallet/ledger?cursor=
- POST /v1/billing/rc-webhook (signature verified)
- GET /v1/entitlements
- GET /v1/style-packs

## Non-functional Requirements

- Rate limits per endpoint class

## Architecture

REST JSON over HTTPS.

## Design Decisions

- Presigned URLs for media bytes

## Trade-offs

- No multipart through API for originals

## Dependencies

- 01_API_Standards.md
- ../08_Backend/

## Flows

See endpoint list below as functional requirements

## Examples

- GET /v1/wallet
- GET /v1/wallet/ledger?cursor=

## Edge Cases

- Expired JWT
- Expired presign
- Insufficient credits

## Acceptance Criteria

- Contract tests

## Future Improvements

- Batch endpoints

## References

- Phase 1 API needs

## Related Documents

- 06_Error_Codes_Rate_Limits.md

## Open Questions

- Webhook signature header names
