# Threat Model

## Purpose

Security documentation: Threat Model.

## Background

Face AI apps are high-value targets and high-regulatory risk.

## Goals

- Reduce breach and misuse risk
- Enable store/compliance review

## Scope

**In scope**
- MVP security baseline

**Out of scope**
- Formal ISO certification project

## Requirements

- TLS
- AuthZ checks
- Signed webhooks
- PII-safe logs

## Functional Requirements

- Assets: face images, auth tokens, credits, model prompts
- Actors: abusive users, account takeover, insider, supply chain
- STRIDE on upload, jobs, webhooks, S3, mobile client
- Deepfake misuse scenarios

## Non-functional Requirements

- Security review before launch
- Pentest ASSUMPTION pre-scale

## Architecture

Zero trust between clients and services; IAM least privilege; private subnets for workers.

## Design Decisions

- No public S3 buckets
- Short-lived URLs

## Trade-offs

- Pinning vs operational flexibility

## Dependencies

- ../07_Database/04_Migrations_Retention_Audit.md
- ../18_SOP/

## Flows

Threat → control → test → monitor

## Examples

- Stolen JWT cannot list other users' jobs

## Edge Cases

- Legal hold vs deletion

## Acceptance Criteria

- Security/privacy checklist complete

## Future Improvements

- Bug bounty

## References

- OWASP MASVS
- DPDP/GDPR high-level

## Related Documents

- ../19_Checklists/03_Security_Privacy_Checklist.md

## Open Questions

- Primary AWS region for India residency preference
