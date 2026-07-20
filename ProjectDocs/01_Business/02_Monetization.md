# Monetization

## Purpose

Specify credit and subscription monetization for face AI jobs.

## Background

Generative face jobs have variable GPU cost. Credits meter usage; subscriptions improve retention and unlock entitlements (HD, no watermark, priority).

## Goals

- Define wallet, packs, subscription perks
- Map JobType → credit cost tiers

## Scope

**In scope**
- Mobile IAP via RevenueCat
- Credit ledger rules

**Out of scope**
- Stripe web checkout in MVP

## Requirements

- Idempotent credit debit/credit
- Show cost before job start
- Failed/safe-blocked jobs refund

## Functional Requirements

- Wallet balance integer credits
- ASSUMPTION starter costs: enhance=1, beautify=1, restyle=3, generate=5 (VALIDATE vs GPU)
- Free daily allowance (ASSUMPTION: 1 enhance/day) with watermark or limited res
- Subscription entitlements: remove watermark, HD export, priority queue, monthly credit stipend
- Credit packs via App Store / Play
- Promo codes / referral credits (post-MVP ok to stub)

## Non-functional Requirements

- Ledger immutable append-only
- Balance never negative
- p99 wallet update < 100ms

## Architecture

RevenueCat webhook → NestJS billing module → Postgres wallet + ledger; jobs check entitlement + reserve credits.

## Design Decisions

- Soft-reserve credits at job create; finalize on success; release on failure
- RevenueCat as source of sub truth

## Trade-offs

- Complex reserve vs simple debit-on-start; reserve chosen for fairness

## Dependencies

- ../08_Backend/04_Billing_Credits.md
- ../11_APIs/05_Credits_Billing_APIs.md

## Flows

```mermaid
sequenceDiagram
  participant U as User
  participant A as API
  participant W as Wallet
  participant Q as Queue
  U->>A: StartJob(restyle)
  A->>W: Reserve(3)
  A->>Q: Enqueue
  Q-->>A: Success
  A->>W: Capture(3)
```

## Examples

- User with 2 credits cannot start generate (5); paywall shown

## Edge Cases

- Duplicate webhook; partial GPU failure; chargeback

## Acceptance Criteria

- No job completes without matching ledger entry or entitlement waiver

## Future Improvements

- Dynamic pricing by model tier
- Regional pricing experiments

## References

- RevenueCat docs
- StoreKit / Play Billing policies

## Related Documents

- 01_Business_Model.md
- ../02_Product/10_PRD_Credits_Paywall.md

## Open Questions

- Final credit costs and pack SKUs
