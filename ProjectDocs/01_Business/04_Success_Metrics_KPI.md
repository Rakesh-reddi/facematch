# Success Metrics and KPIs

## Purpose

Define product and business KPIs for Face Match AI.

## Background

Creative AI apps die on activation latency, identity complaints, and paywall conversion. Metrics must cover quality, not only growth.

## Goals

- North-star + input metrics + guardrails

## Scope

**In scope**
- Product analytics, AI quality, unit economics signals

**Out of scope**
- Full financial accounting system

## Requirements

- Instrument events in mobile + API
- Weekly KPI review

## Functional Requirements

- North-star: Weekly Successful Exports (WSE)
- Activation: % new users completing first enhance ≤ 24h
- Latency: enhance p50 < 8s, p95 < 20s (cloud path)
- Identity: % jobs passing identity threshold
- Safety: block rate + false positive sample review
- Monetization: trial→paid, credit attach rate, ARPU
- Retention: D1/D7/D30
- Reliability: job success rate, crash-free sessions
- Cost: GPU$ / successful export

## Non-functional Requirements

- Event schema versioned
- PII minimized in analytics

## Architecture

Flutter events + backend job metrics → PostHog/Amplitude + Grafana.

## Design Decisions

- Optimize for export completion over raw generations started

## Trade-offs

- Vanity DAU without export is insufficient

## Dependencies

- ../13_DevOps/03_Observability.md
- ../14_Testing/02_AI_Eval_Harness.md

## Flows

Event emit → warehouse/analytics → dashboard → roadmap decisions

## Examples

- Drop in identity pass rate triggers model rollback SOP

## Edge Cases

- Users exporting without share still count as WSE

## Acceptance Criteria

- Dashboards exist before open launch

## Future Improvements

- Creator cohort metrics

## References

- Amplitude/PostHog taxonomy best practices

## Related Documents

- 05_Risks_and_Compliance_Business.md
- ../17_Roadmap/02_Milestones_Dependencies.md

## Open Questions

- Exact numeric targets for conversion (VALIDATE)
