# Business Risks and Compliance

## Purpose

Document business, legal, and compliance risks for a face AI consumer app.

## Background

Face imagery is sensitive personal data under India DPDP and GDPR. Generative face tools attract deepfake and misuse concerns and strict store policies.

## Goals

- List risks, owners, mitigations
- Link to security/privacy engineering docs

## Scope

**In scope**
- Business/legal/compliance risk register

**Out of scope**
- Detailed threat model (see 12_Security)

## Requirements

- DPDP + GDPR-ready notices and deletion
- Age gate ASSUMPTION 18+ for generative features

## Functional Requirements

- Risk: deepfake misuse → guardrails, abuse reporting, retention limits
- Risk: identity failure → refunds/churn → eval gates
- Risk: GPU cost spike → credits + autoscaling caps
- Risk: store rejection → AI disclosure, labeling
- Risk: privacy regulator inquiry → DPIA-like docs, DPO contact ASSUMPTION
- Risk: payment chargebacks → RevenueCat + ledger audit

## Non-functional Requirements

- Risk register reviewed quarterly

## Architecture

Compliance requirements flow into retention jobs, consent UX, and security controls.

## Design Decisions

- Default short media retention; user can delete project anytime

## Trade-offs

- Longer retention helps redo/export history but increases risk

## Dependencies

- ../12_Security/02_Data_Privacy_DPDP_GDPR.md
- ../18_SOP/03_Content_Abuse.md

## Flows

Incident → severity → legal/eng → user notification if required

## Examples

- User requests account deletion → erase media + anonymize ledger

## Edge Cases

- Lawful preservation holds vs deletion requests

## Acceptance Criteria

- Privacy policy and in-app consents shipped before launch

## Future Improvements

- Formal DPIA with counsel

## References

- India DPDP Act (high-level)
- GDPR biometric guidance (high-level)

## Related Documents

- 04_Success_Metrics_KPI.md
- ../19_Checklists/03_Security_Privacy_Checklist.md

## Open Questions

- Legal entity jurisdiction
- DPO appointment
