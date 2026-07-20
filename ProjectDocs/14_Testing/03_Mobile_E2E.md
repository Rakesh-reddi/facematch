# Mobile E2E

## Purpose

Testing: Mobile E2E.

## Background

Face quality regressions are product-breaking; credits bugs are trust-breaking.

## Goals

- Prevent bad model ships
- Protect wallet integrity

## Scope

**In scope**
- Automated + eval harness

**Out of scope**
- Full crowd study platform

## Requirements

- CI green required for merge on critical paths

## Functional Requirements

- Patrol/integration_test critical journeys
- Device matrix mid-tier Android + recent iOS
- Mock AI in CI; real AI nightly staging
- IAP sandbox tests

## Non-functional Requirements

- E2E flakiness < 2%
- Eval runtime budget documented

## Architecture

Jest/Vitest for Nest; pytest for workers; Flutter tests; eval package in /ai/eval.

## Design Decisions

- No prod model enable without eval gate

## Trade-offs

- Real GPU tests costly — nightly

## Dependencies

- ../10_AI/06_Safety_Guardrails_Eval.md

## Flows

Model candidate → eval → flag enable → canary → full

## Examples

- Identity fail rate > threshold blocks rollout

## Edge Cases

- Dataset drift
- Flaky device farm

## Acceptance Criteria

- Defined gates in roadmap milestones

## Future Improvements

- Active learning for hard cases

## References

- ML test literature high-level

## Related Documents

- ../15_Development/01_Engineering_Standards.md

## Open Questions

- Golden dataset licensing source
