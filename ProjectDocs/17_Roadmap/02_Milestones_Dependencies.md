# Milestones and Dependencies

## Purpose

Dependency graph across milestones.

## Background

Billing depends on jobs; generate depends on safety; launch depends on purge+legal.

## Goals

- Prevent impossible parallelization mistakes

## Scope

**In scope**
- MVP milestones

**Out of scope**
- Hiring plan detail

## Requirements

- Explicit blockers listed

## Functional Requirements

- Auth before media ownership
- Media before jobs
- Wallet before paid job types in prod
- Eval harness before restyle/generate enable
- Retention sweeper before launch
- Store assets depend on UI freeze

## Non-functional Requirements

- Critical path visible to team

## Architecture

```mermaid
flowchart TD
  M0[M0_Scaffold] --> M1[M1_Enhance]
  M1 --> M2[M2_BeautifyRestyle]
  M1 --> W[Wallet]
  M2 --> M3[M3_GeneratePaywall]
  W --> M3
  M3 --> M4[M4_Beta]
  M4 --> M5[M5_Launch]
```

## Design Decisions

- Wallet can parallelize after M1 starts

## Trade-offs

- Parallelism vs integration risk

## Dependencies

- 01_Phased_Roadmap.md

## Flows

Update dependencies when scope changes

## Examples

- Cannot enable generate flag without safety model

## Edge Cases

- IAP review delay — keep soft launch geo-locked

## Acceptance Criteria

- Milestone board mirrors this graph

## Future Improvements

- Capacity planning sheet

## References

- Phase 1 plan

## Related Documents

- ../14_Testing/02_AI_Eval_Harness.md

## Open Questions

- Team allocation
