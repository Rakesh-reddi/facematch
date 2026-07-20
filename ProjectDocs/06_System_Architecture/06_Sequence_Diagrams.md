# Sequence Diagrams

## Purpose

Document system architecture topic: Sequence Diagrams.

## Background

Face Match AI needs sync product APIs and async GPU jobs with strict media privacy.

## Goals

- Production-ready reference for Cursor implementation
- Scalable hybrid AI

## Scope

**In scope**
- MVP → early scale architecture

**Out of scope**
- Multi-region active-active (future)

## Requirements

- Presigned uploads
- Owner authz
- No images in logs
- Feature flags

## Functional Requirements

- Support enhance/beautify/restyle/generate jobs
- Credits reservations
- Push+poll status

## Non-functional Requirements

- Enhance p50 <8s target
- API p95 <300ms non-AI
- Encrypt in transit/at rest

## Architecture

```mermaid
sequenceDiagram
  participant App
  participant API
  participant S3
  participant Q
  participant GPU
  App->>API: CreateMedia
  API-->>App: presignedUrl
  App->>S3: PUT image
  App->>API: CreateJob enhance
  API->>Q: enqueue
  Q->>GPU: process
  GPU->>S3: put result
  GPU->>API: callback/status
  API-->>App: push/poll completed
```

## Design Decisions

- Modular monolith first
- Hybrid on-device+cloud
- AWS primary

## Trade-offs

- Managed commercial inference early vs GPU CapEx

## Dependencies

- ../07_Database/
- ../08_Backend/
- ../10_AI/
- ../13_DevOps/

## Flows

```mermaid
sequenceDiagram
  participant App
  participant API
  participant S3
  participant Q
  participant GPU
  App->>API: CreateMedia
  API-->>App: presignedUrl
  App->>S3: PUT image
  App->>API: CreateJob enhance
  API->>Q: enqueue
  Q->>GPU: process
  GPU->>S3: put result
  GPU->>API: callback/status
  API-->>App: push/poll completed
```

## Examples

- Restyle job end-to-end across services

## Edge Cases

- Provider outage
- Poison messages
- Thundering herd after outage

## Acceptance Criteria

- Diagrams match deployed terraform modules

## Future Improvements

- Extract jobs service; multi-region

## References

- AWS Well-Architected
- Phase 1 TDR summary

## Related Documents

- 12_Technology_Decision_Records.md
- ../13_DevOps/01_Environments_IaC.md

## Open Questions

- ECS vs EKS for GPU workers (recommend ECS/ASG first)
