# PRD — Credits and Paywall

## Purpose

Requirements for wallet, paywall, and subscription UX/behavior.

## Background

Honest credits are a product principle. Users must see cost before AI jobs.

## Goals

- Maximize fair conversion
- Minimize surprise debit complaints

## Scope

**In scope**
- Paywall UI
- Wallet
- RevenueCat integration requirements

**Out of scope**
- Web payments

## Requirements

- Cost visible pre-job
- Restore purchases
- Manage subscription link

## Functional Requirements

- Display balance in app bar
- Pre-job confirmation sheet with credit cost
- Paywall offers packs + weekly/yearly sub
- Free tier watermark / limited resolution ASSUMPTION
- Insufficient credits hard-block with CTA

## Non-functional Requirements

- IAP purchase success tracked
- Webhook processing idempotent

## Architecture

Flutter RevenueCat SDK ↔ RevenueCat ↔ Billing webhooks ↔ Wallet.

## Design Decisions

- Do not hide credit costs in fine print

## Trade-offs

- Hard paywall may reduce virality; soft watermark chosen for free enhance

## Dependencies

- ../01_Business/02_Monetization.md
- ../08_Backend/04_Billing_Credits.md

## Flows

Job CTA → cost sheet → purchase or continue → job

## Examples

- Restyle costs 3; user has 1 → paywall

## Edge Cases

- Pending purchase
- Offline purchase restore

## Acceptance Criteria

- Store review account can test IAP
- Ledger matches RevenueCat grants

## Future Improvements

- Promotional trials experimentation framework

## References

- Apple/Google IAP guidelines

## Related Documents

- 05_MVP_Scope.md
- ../05_UI/05_Export_Share_UI.md

## Open Questions

- SKU list and regional pricing
