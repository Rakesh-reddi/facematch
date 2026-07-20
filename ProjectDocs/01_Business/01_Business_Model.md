# Business Model

## Purpose

Describe how Face Match AI creates, delivers, and captures value as a consumer face edit/gen app.

## Background

Category winners monetize via subscriptions and consumable credits around AI photo jobs. Face Match AI sells delightful, identity-preserving face outcomes—not raw GPU access.

## Goals

- Clarify value proposition
- Define cost drivers (GPU, CDN, acquisition)
- Align eng metering with revenue

## Scope

**In scope**
- B2C mobile app business model

**Out of scope**
- B2B API marketplace in MVP

## Requirements

- Model must fund GPU inference sustainably
- Must support App Store / Play billing

## Functional Requirements

- Value prop: fast identity-preserving enhance/beautify/restyle/generate
- Channels: App Store, Play Store, organic social, influencer seeding
- Revenue: IAP credit packs + weekly/yearly subscriptions
- Cost structure: GPU inference, storage/CDN, auth, acquisition, support
- Key resources: Model Router, eval harness, mobile UX, brand trust

## Non-functional Requirements

- Unit economics tracked per successful export
- Gross margin target documented as ASSUMPTION until finance model validated

## Architecture

Client → API → Jobs → GPU → Credits ledger → RevenueCat entitlements.

## Design Decisions

- No ads in MVP (hurts premium creative positioning)
- Credits for variable GPU costs; sub for entitlements

## Trade-offs

- Ads increase short-term revenue but degrade trust for face apps

## Dependencies

- 02_Monetization.md
- ../03_Research/06_Monetization_Modeling.md

## Flows

Acquire → Activate first enhance → Convert to credits/sub → Retain via templates/history → Share loop

## Examples

- Free daily enhance trial → paywall on HD export → weekly sub

## Edge Cases

- Refunds after failed jobs must auto-restore credits

## Acceptance Criteria

- Finance can compute cost-per-job by JobType

## Future Improvements

- Creator tier; web companion later

## References

- Category patterns Remini/FaceApp/Lensa monetization (VALIDATE)

## Related Documents

- 02_Monetization.md
- 04_Success_Metrics_KPI.md

## Open Questions

- Exact price points INR/USD
- Whether lifetime packs are offered
