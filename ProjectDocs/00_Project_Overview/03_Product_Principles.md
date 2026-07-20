# Product Principles

## Purpose

Establish non-negotiable principles for product and engineering decisions.

## Background

Face editing products fail when they optimize novelty over identity, speed, safety, or trust. Principles prevent feature sprawl.

## Goals

- Decision filters for PM/eng/design/AI
- Align Cursor agents on trade-off resolution

## Scope

**In scope**
- Product, UX, AI, privacy, monetization principles

**Out of scope**
- Visual brand tokens (see UI design system)

## Requirements

- Every major TDR must cite which principles it upholds

## Functional Requirements

- Identity first: output must look like the same person
- Time-to-delight: enhance p50 < 8s target
- Honest credits: show cost before run; no surprise drains
- Safety by default: block abusive generations; protect minors
- Data minimization: short retention for face media by default
- Progressive quality: preview fast, upscale as paid/optional
- Kill switches: model/feature flags for bad rollouts
- Offline honesty: on-device features work offline; cloud features say so

## Non-functional Requirements

- Principles reviewed each major release; changes require ADR

## Architecture

Principles constrain Model Router, paywall UX, retention jobs, and eval gates.

## Design Decisions

- Reject features that require building a face search DB in MVP

## Trade-offs

- May ship fewer styles initially to protect identity metrics

## Dependencies

- 01_Vision_and_Mission.md
- ../10_AI/06_Safety_Guardrails_Eval.md

## Flows

Proposal → Principle check → Build / Defer / Reject.

## Examples

- A style that scores high virality but fails identity threshold is rejected or gated

## Edge Cases

- User uploads non-face image; principle: clear empty state, no silent garbage output

## Acceptance Criteria

- PR template requires principle impact note

## Future Improvements

- Creator fairness principles when batch APIs arrive

## References

- Apple/Google generative AI disclosure guidance (high level)

## Related Documents

- ../15_Development/01_Engineering_Standards.md
- ../02_Product/11_Non_Goals.md

## Open Questions

- Exact identity cosine threshold numbers (set in AI eval doc)
