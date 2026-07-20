# Definition of Done

## Purpose

Checklist for completing a Face Match AI work item.

## Background

DoD prevents shipping undocumented AI or untested billing.

## Goals

- Consistent quality bar

## Scope

**In scope**
- Features, bugfixes, model changes

**Out of scope**
- Spikes (use spike DoD subset)

## Requirements

- All boxes checked before merge/release as applicable

## Functional Requirements

- Requirements mapped to PRD/API/DB/AI docs
- Code in correct feature module
- Unit/integration tests added
- Billing/authz tests if touched
- Eval note if model_key changed
- No secrets or sample face images committed
- Analytics events added
- Error states handled
- Docs updated if contracts changed
- PR template completed
- CI green

## Non-functional Requirements

- Reviewer verifies DoD

## Architecture

DoD aligns with Cursor PR template.

## Design Decisions

- Model changes always need eval note

## Trade-offs

- Slightly slower PRs vs production incidents

## Dependencies

- ../15_Development/03_Git_Review_CI.md

## Flows

Dev checklist → reviewer checklist → merge

## Examples

- Enhance intensity slider PR DoD

## Edge Cases

- Emergency hotfix: DoD within 24h follow-up

## Acceptance Criteria

- Used on all PRs post-M0

## Future Improvements

- Automate checklist in PR template

## References

- Engineering standards

## Related Documents

- ../16_Cursor/02_Workflows_Prompt_Templates.md

## Open Questions

- None
