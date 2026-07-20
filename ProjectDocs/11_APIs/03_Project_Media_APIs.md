# Project and Media APIs

## Purpose

Specify Project and Media APIs for Face Match AI.

## Background

Mobile app depends on these contracts.

## Goals

- Implementable request/response schemas

## Scope

**In scope**
- Project and Media APIs

**Out of scope**
- Unrelated domains

## Requirements

- AuthN/Z as noted per endpoint
- Validation with class-validator/zod

## Functional Requirements

- POST /v1/projects
- GET /v1/projects?cursor=
- GET /v1/projects/{id}
- DELETE /v1/projects/{id}
- POST /v1/media/presign {projectId, contentType, byteSize} → uploadUrl, mediaId
- POST /v1/media/{id}/complete
- GET /v1/media/{id} → signed download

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

- POST /v1/projects
- GET /v1/projects?cursor=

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
