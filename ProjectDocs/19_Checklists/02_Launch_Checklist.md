# Launch Checklist

## Purpose

Go/no-go checklist for India open launch.

## Background

Launching a face AI app without privacy/safety readiness is unacceptable.

## Goals

- Safe launch

## Scope

**In scope**
- M5 open launch

**Out of scope**
- Marketing launch party logistics

## Requirements

- All critical items yes

## Functional Requirements

- Privacy policy + terms live
- DPDP/GDPR notices + deletion path tested
- Age gate for generative
- Safety blocks validated on sample set
- Retention sweeper verified
- Sentry + dashboards + alerts
- IAP products approved/sandbox verified
- Credit costs confirmed vs GPU$
- Enhance SLO met on staging load
- Store AI disclosures/screenshots
- Incident on-call assigned
- Model rollback dry-run done
- Support email/process ready
- Feature flags defaults reviewed
- Backup/restore RDS tested

## Non-functional Requirements

- Launch owner named

## Architecture

Checklist gates M5.

## Design Decisions

- No launch if deletion SLA untested

## Trade-offs

- Delay launch vs reputational risk

## Dependencies

- ../18_SOP/
- ../12_Security/

## Flows

Walk checklist in launch meeting → go/no-go

## Examples

- Missing abuse report email → no-go

## Edge Cases

- Soft launch to 5% users via store staged rollout

## Acceptance Criteria

- Signed go by PM+Eng+Safety

## Future Improvements

- Localization checklist addendum

## References

- Store guideline checklists

## Related Documents

- 03_Security_Privacy_Checklist.md
- ../17_Roadmap/01_Phased_Roadmap.md

## Open Questions

- Launch date
