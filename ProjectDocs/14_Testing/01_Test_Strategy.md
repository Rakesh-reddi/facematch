# Test Strategy

## Purpose

Testing: Test Strategy.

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

- Pyramid: unit > integration > e2e
- Contract tests for APIs
- Billing ledger property tests
- Load tests for job enqueue
- Privacy tests for authz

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
