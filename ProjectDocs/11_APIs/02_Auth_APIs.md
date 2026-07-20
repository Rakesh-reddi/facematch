# Auth APIs

## Purpose

Specify Auth APIs for Face Match AI.

## Background

Mobile app depends on these contracts.

## Goals

- Implementable request/response schemas

## Scope

**In scope**
- Auth APIs

**Out of scope**
- Unrelated domains

## Requirements

- AuthN/Z as noted per endpoint
- Validation with class-validator/zod

## Functional Requirements

- Purpose: exchange auth provider token / session
- POST /v1/auth/session — create app session from Auth0/Clerk token
- POST /v1/auth/logout — revoke refresh
- GET /v1/me — profile
- DELETE /v1/me — account deletion request
- Headers: Authorization Bearer
- Errors: 401/403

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

- Purpose: exchange auth provider token / session
- POST /v1/auth/session — create app session from Auth0/Clerk token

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
