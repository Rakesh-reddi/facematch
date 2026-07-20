# Error Codes and Rate Limits

## Purpose

Specify Error Codes and Rate Limits for Face Match AI.

## Background

Mobile app depends on these contracts.

## Goals

- Implementable request/response schemas

## Scope

**In scope**
- Error Codes and Rate Limits

**Out of scope**
- Unrelated domains

## Requirements

- AuthN/Z as noted per endpoint
- Validation with class-validator/zod

## Functional Requirements

- AUTH_INVALID
- FACE_NOT_FOUND
- FACE_MULTIPLE_NEED_SELECTION
- INSUFFICIENT_CREDITS
- JOB_FAILED_MODEL
- JOB_FAILED_IDENTITY
- JOB_FAILED_SAFETY
- RATE_LIMITED
- Default: 60 req/min user; job create 10/min; stricter on generate
- Pagination: cursor opaque
- Versioning: /v1 freeze; breaking → /v2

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

- AUTH_INVALID
- FACE_NOT_FOUND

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
