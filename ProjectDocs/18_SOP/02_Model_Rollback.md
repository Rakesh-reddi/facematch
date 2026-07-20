# Model Rollback

## Purpose

SOP: Model Rollback.

## Background

Operational discipline protects users of a sensitive face AI product.

## Goals

- Fast mitigation
- Clear ownership

## Scope

**In scope**
- Production operations

**Out of scope**
- Legal opinions (escalate to counsel)

## Requirements

- On-call reachable
- Runbooks linked from alerts

## Functional Requirements

- Disable model_key feature flag
- Route to last known good
- Refund impacted jobs if systemic identity failure
- Eval required before re-enable

## Non-functional Requirements

- SEV1 acknowledge < 15 min ASSUMPTION

## Architecture

Flags + observability enable SOPs.

## Design Decisions

- Prefer flag rollback over hasty redeploy for models

## Trade-offs

- Speed vs perfect RCA during incident

## Dependencies

- ../13_DevOps/03_Observability.md

## Flows

Detect → triage → mitigate → communicate → postmortem

## Examples

- Identity fail spike → disable restyle_v3

## Edge Cases

- Provider-side outage — status page message in-app

## Acceptance Criteria

- Dry-run tabletop before launch

## Future Improvements

- PagerDuty integration

## References

- Incident management best practices

## Related Documents

- ../19_Checklists/02_Launch_Checklist.md

## Open Questions

- On-call rotation
