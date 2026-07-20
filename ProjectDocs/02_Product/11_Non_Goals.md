# Non-Goals

## Purpose

Explicitly list what Face Match AI will not build in MVP / near term.

## Background

Brand name includes 'Match' but product focus is consumer edit/gen. Non-goals prevent scope hijack.

## Goals

- Protect MVP timeline
- Document deferred ideas

## Scope

**In scope**
- Non-goals for MVP and Phase 2 boundary

**Out of scope**
- Never-ever absolute bans without legal review

## Requirements

- Non-goals reviewed each roadmap quarter

## Functional Requirements

- No face search / people matching database
- No B2B KYC / biometric auth product
- No social network feed in MVP
- No unrestricted deepfake of arbitrary people without reference consent UX
- No desktop-first suite
- No training-your-own-LoRA consumer studio in MVP
- No ads-heavy free tier in MVP

## Non-functional Requirements

- Changes to non-goals require product principle review

## Architecture

Architecture omits vector face search at web scale by design for MVP.

## Design Decisions

- Defer F-MATCH indefinitely until separate ethical/legal review

## Trade-offs

- Leaving match out may confuse brand; consider rename

## Dependencies

- 04_Feature_Catalog.md
- ../00_Project_Overview/03_Product_Principles.md

## Flows

Feature request → non-goals check → reject/defer

## Examples

- Police/gov face lookup requests are out of product scope

## Edge Cases

- Enterprise inbound interest → separate product line discussion

## Acceptance Criteria

- Engineering can cite this doc to refuse scope creep

## Future Improvements

- Revisit match only with explicit re-charter

## References

- Phase 1 explicit out-of-MVP list

## Related Documents

- 05_MVP_Scope.md
- ../12_Security/01_Threat_Model.md

## Open Questions

- Brand rename to reduce match confusion
