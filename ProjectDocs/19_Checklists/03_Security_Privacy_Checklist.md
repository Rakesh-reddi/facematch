# Security and Privacy Checklist

## Purpose

Security/privacy verification checklist for Face Match AI.

## Background

Complements launch checklist with deeper control verification.

## Goals

- Demonstrate due care for face media

## Scope

**In scope**
- Pre-launch and major releases

**Out of scope**
- Full pentest report content

## Requirements

- Evidence links for each control

## Functional Requirements

- S3 public access blocked
- KMS encryption enabled
- IAM least privilege reviewed
- Presigned URL TTLs short
- AuthZ tests for media/jobs
- Webhook signatures verified
- Logs free of image bytes/base64
- Secrets not in git/CI logs
- Account deletion E2E tested
- Retention purge E2E tested
- Dependency scan clean of criticals
- Mobile secure storage for tokens
- Privacy nutrition labels prepared
- Threat model reviewed this release

## Non-functional Requirements

- Re-run each major release

## Architecture

Controls map to 12_Security docs.

## Design Decisions

- Evidence required — not checkbox theater

## Trade-offs

- Time cost vs risk

## Dependencies

- ../12_Security/

## Flows

Security owner completes → eng verifies → attach to release

## Examples

- Screenshot of S3 block public access

## Edge Cases

- Third-party model provider DPA ASSUMPTION

## Acceptance Criteria

- All critical controls evidenced

## Future Improvements

- Continuous compliance automation

## References

- OWASP
- DPDP/GDPR high-level

## Related Documents

- 02_Launch_Checklist.md

## Open Questions

- External pentest vendor timing
