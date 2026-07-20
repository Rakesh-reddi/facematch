# Problem Statement

## Purpose

Capture the user and market problems Face Match AI solves.

## Background

Phone cameras and casual photography produce dull, noisy, or poorly lit face photos. Generative apps often distort identity, feel unsafe, or hide costs behind opaque credits and watermarks.

## Goals

- Define problem, who hurts, why existing solutions fail
- Tie problems to measurable outcomes

## Scope

**In scope**
- Consumer face photo quality and generative portrait problems

**Out of scope**
- B2B KYC, surveillance, face search databases

## Requirements

- Problems must map to MVP features: enhance, beautify, restyle, generate, credits UX

## Functional Requirements

- P1: Photos look low quality; users want one-tap restore/enhance
- P2: Beautify tools are either too weak or uncanny
- P3: Style/portrait gen changes who the person is
- P4: Jobs are slow; users abandon before preview
- P5: Credits and paywalls feel unfair or unclear
- P6: Users worry about face photo privacy and misuse

## Non-functional Requirements

- Problem statements remain valid across India-first and later global expansion

## Architecture

Problems → personas → journeys → PRDs → AI eval metrics.

## Design Decisions

- Prioritize enhance/beautify latency before exotic style packs

## Trade-offs

- Solving deepfake/social network problems is deferred

## Dependencies

- 01_Vision_and_Mission.md
- ../02_Product/02_Personas.md

## Flows

```mermaid
flowchart LR
  pain[LowQualityOrBoringFacePhoto] --> want[WantEnhanceOrStyle]
  want --> fail[IdentityLossOrSlowOrOpaqueCredits]
  fail --> opp[FaceMatchAIOpportunity]
```

## Examples

- Old scanned photo enhance; selfie beautify for WhatsApp status; stylized portrait for Instagram

## Edge Cases

- Multi-face group photos; children; heavy occlusion; extreme profile angles

## Acceptance Criteria

- Each MVP PRD maps to at least one problem ID P1–P6

## Future Improvements

- Creator batch workflows as secondary problem set

## References

- Public app-store review themes for Remini/FaceApp/Lensa-class apps

## Related Documents

- ../02_Product/05_MVP_Scope.md
- ../03_Research/03_User_Review_Mining.md

## Open Questions

- Primary launch persona weighting (enhancer vs style seeker)
