# Phased Roadmap

## Purpose

Sequence delivery from blueprint to production launch.

## Background

Research suggests enhance delight first, then beautify/restyle, then generation + monetization hardening.

## Goals

- Ship MVP with measurable activation
- De-risk AI quality early

## Scope

**In scope**
- Phases M0–M5

**Out of scope**
- Multi-year speculative platform

## Requirements

- Each phase has exit criteria

## Functional Requirements

- M0: Monorepo scaffold, CI, terraform staging, auth stub
- M1: Media upload + enhance job E2E + on-device detect
- M2: Beautify + restyle packs + identity gate
- M3: Portrait generate + safety + credits/paywall/RevenueCat
- M4: Beta hardening, retention purge, observability, store listing
- M5: India open launch + growth loops
- Post: batch, localization, self-host GPUs, optional brand/match recharter

## Non-functional Requirements

- No open launch without privacy checklist

## Architecture

Phases map to architecture vertical slices.

## Design Decisions

- Commercial Model Router in M1–M3; self-host evaluation in post

## Trade-offs

- Generate earlier increases safety load

## Dependencies

- 02_Milestones_Dependencies.md
- ../02_Product/05_MVP_Scope.md

## Flows

M0→M1→M2→M3→M4→M5

## Examples

- Exit M1: enhance golden set + mobile journey passes

## Edge Cases

- Provider outage delays M2 — keep enhance shippable

## Acceptance Criteria

- Phase exits signed by eng+PM

## Future Improvements

- Creator tier phase

## References

- 03_Research roadmap research

## Related Documents

- ../19_Checklists/02_Launch_Checklist.md

## Open Questions

- Calendar dates / team size
