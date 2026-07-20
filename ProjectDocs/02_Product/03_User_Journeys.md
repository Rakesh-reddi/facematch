# User Journeys

## Purpose

Document critical user journeys for Face Match AI.

## Background

Core loop is import → detect face → choose tool → wait → compare → export/share → optional paywall.

## Goals

- Specify happy paths and failure paths for MVP

## Scope

**In scope**
- Enhance, beautify, restyle, generate, purchase credits

**Out of scope**
- Social feed browsing

## Requirements

- Each journey has analytics events
- Error states defined in UX

## Functional Requirements

- J1 First enhance activation
- J2 Beautify adjust intensity
- J3 Restyle pick template
- J4 Portrait generate from selfie + style
- J5 Paywall purchase credits/sub
- J6 Re-open history and re-export
- J7 Delete project / account

## Non-functional Requirements

- J1 completable on mid-tier Android on India 4G

## Architecture

Journeys implemented as Flutter features calling Jobs API.

## Design Decisions

- Before/after slider mandatory on result screen

## Trade-offs

- Fewer adjustable sliders in MVP for speed

## Dependencies

- ../04_UX/03_Flows_Enhance.md
- ../04_UX/04_Flows_Generate.md

## Flows

```mermaid
flowchart TD
  start[OpenApp] --> import[ImportOrCapture]
  import --> detect[OnDeviceFaceDetect]
  detect --> tool[SelectTool]
  tool --> job[CreateJob]
  job --> wait[ProgressUI]
  wait --> result[BeforeAfter]
  result --> export[ExportShare]
  export --> pay{Paywall?}
```

## Examples

- Cold start to first enhance export

## Edge Cases

- No face found
- Multiple faces
- Job timeout
- Insufficient credits

## Acceptance Criteria

- Usability test: 5/5 enhancers complete J1 without help (VALIDATE)

## Future Improvements

- Batch journey for creators

## References

- UX flows folder

## Related Documents

- 04_Feature_Catalog.md
- ../04_UX/01_UX_Principles.md

## Open Questions

- Whether camera capture is MVP or gallery-only
