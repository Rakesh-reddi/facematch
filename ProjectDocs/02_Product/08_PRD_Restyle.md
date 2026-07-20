# PRD — Restyle

## Purpose

Product requirements for the Restyle feature.

## Background

Restyle is a core Face Match AI job type in the consumer face studio.

## Goals

- Ship delightful Restyle with identity preservation
- Meter credits fairly

## Scope

**In scope**
- Restyle mobile UX + API + AI pipeline

**Out of scope**
- Unrelated job types

## Requirements

- Primary face required
- Safety pre-check
- Before/after result

## Functional Requirements

- Apply curated style packs to face portrait
- Packs versioned; kill switch per pack
- Reject styles failing identity eval
- Credit cost ASSUMPTION: 3 credits
- Show ETA and progress
- Refund credits on system failure or safety block after reserve

## Non-functional Requirements

- Identity pass threshold per AI eval
- Timeout with friendly retry

## Architecture

Flutter → POST /v1/jobs {type:restyle} → queue → Model Router → S3 result → push/poll.

## Design Decisions

- Async jobs only for cloud path
- On-device preview optional where applicable

## Trade-offs

- Quality vs latency resolution ladder

## Dependencies

- ../10_AI/02_Workflows_Pipelines.md
- ../11_APIs/04_Job_APIs.md

## Flows

Select Restyle → confirm cost → upload if needed → wait → compare → export

## Examples

- User runs Restyle on selfie and shares

## Edge Cases

- No face
- Low light
- Multi-face
- NSFW block

## Acceptance Criteria

- Golden-set pass rate meets AI eval for Restyle
- Paywall when insufficient credits

## Future Improvements

- Advanced controls / intensity sliders

## References

- Competitor UX patterns (VALIDATE)

## Related Documents

- 05_MVP_Scope.md
- 10_PRD_Credits_Paywall.md

## Open Questions

- Final intensity controls for MVP
