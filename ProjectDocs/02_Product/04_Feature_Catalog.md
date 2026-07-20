# Feature Catalog

## Purpose

Enumerate Face Match AI features with status and owners.

## Background

Catalog prevents undocumented features and clarifies MVP vs later.

## Goals

- Complete feature inventory
- Traceability to PRDs/APIs

## Scope

**In scope**
- All product features through roadmap horizon

**Out of scope**
- Internal admin tools detail (stub ok)

## Requirements

- Each feature has ID, status, PRD link

## Functional Requirements

- F-AUTH Auth (email/social/Apple/Google)
- F-MED Media import/capture + presigned upload
- F-DET On-device face detect/align + primary face select
- F-ENH Enhance/restore
- F-BEA Beautify/retouch
- F-STY Restyle packs
- F-GEN Portrait generation
- F-JOB Job status, push, poll
- F-CMP Before/after compare
- F-EXP Export HD/share
- F-WAL Credits wallet + paywall
- F-SUB Subscriptions via RevenueCat
- F-HIS Project history
- F-DEL Delete media/account
- F-SAF Safety blocks + report
- F-SET Settings, privacy, language
- F-ONB Onboarding + age gate
- Later: F-BAT batch, F-SOC social feed, F-MATCH face match search (explicit non-MVP)

## Non-functional Requirements

- Feature flags per risky AI feature

## Architecture

Features map to Flutter modules + Nest domains + AI pipelines.

## Design Decisions

- F-MATCH excluded from MVP despite brand name

## Trade-offs

- Brand/name tension documented as open question

## Dependencies

- 05_MVP_Scope.md
- PRD files

## Flows

Catalog → MVP cutline → roadmap phases

## Examples

- F-ENH billed 1 credit ASSUMPTION

## Edge Cases

- Feature disabled remotely via flag

## Acceptance Criteria

- No shipped UI without catalog ID

## Future Improvements

- Admin moderation console features

## References

- Phase 1 feature clusters

## Related Documents

- 05_MVP_Scope.md
- 11_Non_Goals.md

## Open Questions

- Camera capture MVP yes/no
