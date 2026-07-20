# UX Principles

## Purpose

Specify UX for: Face-first preview, honest waiting, honest credits, reversible compares.

## Background

Face AI UX fails when progress is opaque, results uncanny, or safety blocks feel arbitrary.

## Goals

- Reduce time-to-first delight
- Build trust around face data and credits

## Scope

**In scope**
- Mobile UX patterns for MVP

**Out of scope**
- Desktop UX

## Requirements

- Follow product principles
- Match UI screen inventory

## Functional Requirements

- Face-first preview, honest waiting, honest credits, reversible compares.
- Analytics events on each critical step
- Error copy actionable

## Non-functional Requirements

- Usable one-handed on common Android sizes
- WCAG-oriented contrast where feasible

## Architecture

Flutter screens per IA nodes; shared ResultCompare component.

## Design Decisions

- Always show credit cost before run
- Always offer before/after

## Trade-offs

- Fewer pro controls in MVP

## Dependencies

- ../02_Product/03_User_Journeys.md
- ../05_UI/02_Mobile_Screens_Inventory.md

## Flows

See mermaid in product journeys; this doc details microcopy and states.

## Examples

- No face detected → crop/retry guidance

## Edge Cases

- Partial connectivity mid-job
- Push disabled → poll fallback

## Acceptance Criteria

- UX review checklist signed

## Future Improvements

- Advanced editor gestures

## References

- Platform HIG / Material guidance

## Related Documents

- ../05_UI/01_Design_System.md
- ../10_AI/06_Safety_Guardrails_Eval.md

## Open Questions

- Exact microcopy tone
