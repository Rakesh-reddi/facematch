# Assumptions Validation Backlog

## Purpose

Track every ASSUMPTION to a validation method and owner.

## Background

Comprehensive proprietary research was not provided. This document captures category knowledge, structured hypotheses, and validation plans. Do not present ASSUMPTION numbers as measured facts.

## Goals

- Inform TDRs and PRDs
- Separate known patterns from unknowns

## Scope

**In scope**
- Face edit/gen consumer apps
- India-first lens where relevant

**Out of scope**
- Fabricated survey statistics
- Confidential competitor financials

## Requirements

- Tag ASSUMPTION and VALIDATE
- Cite public sources where used

## Functional Requirements

- A1 India-first — validate with launch metrics
- A2 Credit costs 1/1/3/5 — validate vs GPU$
- A3 Enhance p50 <8s — validate load test
- A4 English-only v1 — validate support tickets
- A5 Age 18+ generative — validate legal
- A6 Retention window short (e.g. 30 days) — validate UX complaints
- A7 Commercial Model Router first — validate quality/cost
- A8 Flutter stack — validate perf on low-end Android

## Non-functional Requirements

- Update after each research sprint
- No silent overwriting of validated facts

## Architecture

Research → Product principles/PRDs → Architecture TDRs → Roadmap.

## Design Decisions

- Proceed with AWS hybrid freemium defaults while validation pending

## Trade-offs

- Speed to blueprint vs waiting for primary research

## Dependencies

- ../01_Business/
- ../02_Product/
- 12_Assumptions_Validation_Backlog.md

## Flows

Hypothesis → experiment → accept/reject → update PRD/TDR

## Examples

- Validate credit cost by measuring GPU$ for 1000 restyle jobs

## Edge Cases

- Conflicting competitor signals → prefer user review pain themes

## Acceptance Criteria

- Each ASSUMPTION has owner + method in backlog

## Future Improvements

- Replace placeholders with primary research

## References

- Public app store pages
- Public ML papers on face identity (e.g. ArcFace)

## Related Documents

- ../00_Project_Overview/02_Problem_Statement.md
- ../17_Roadmap/01_Phased_Roadmap.md

## Open Questions

- Access to any existing internal research decks
