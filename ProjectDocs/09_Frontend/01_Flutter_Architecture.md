# Flutter Architecture

## Purpose

Feature-first Flutter structure with clean separation.

## Background

Mobile UX is the product. Networking must handle India 4G variability.

## Goals

- 60fps compare slider
- Reliable uploads
- Clear offline behavior

## Scope

**In scope**
- Flutter iOS/Android

**Out of scope**
- Web Flutter

## Requirements

- Match UI inventory
- Sentry
- Analytics events

## Functional Requirements

- features/, core/, design_system/
- riverpod or bloc — recommend riverpod
- go_router navigation

## Non-functional Requirements

- Cold start targets ASSUMPTION
- Support recent iOS/Android versions

## Architecture

Feature modules → domain repos → API/on-device data sources.

## Design Decisions

- Flutter over RN/native
- Riverpod recommended

## Trade-offs

- Single codebase vs peak native perf

## Dependencies

- ../05_UI/
- ../11_APIs/
- ../10_AI/04_Face_Detect_Align_Identity.md

## Flows

Pick image → on-device detect → create media/job → poll → result

## Examples

- Enhance feature module owns its providers and screens

## Edge Cases

- Photo permission denied
- Low disk
- Upload resume

## Acceptance Criteria

- E2E journey J1 passes on CI device farm subset

## Future Improvements

- Impeller-specific tuning notes

## References

- Flutter docs
- MediaPipe

## Related Documents

- ../04_UX/03_Flows_Enhance.md
- ../14_Testing/03_Mobile_E2E.md

## Open Questions

- Riverpod vs Bloc final choice
