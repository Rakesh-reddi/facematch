# Workflows and Prompt Templates

## Purpose

Provide reusable Cursor prompt templates for Face Match AI tasks.

## Background

Consistent prompts reduce architectural drift.

## Goals

- Cover implement/refactor/debug/docs/PR workflows

## Scope

**In scope**
- Prompt templates

**Out of scope**
- Running production incidents (see SOP)

## Requirements

- Templates must cite docs paths

## Functional Requirements

- Template Implement Feature: read PRD + API + DB + AI docs then code
- Template Add JobType: end-to-end vertical slice
- Template Billing Change: ledger invariants checklist
- Template Model Router Provider: interface + eval
- Template Debug Job Failure: trace jobId across API/worker
- Template PR: summary, docs touched, test plan, principle impact
- Template Refactor: no behavior change + tests
- Template Release: follow SOP + checklists

## Non-functional Requirements

- Prompts include acceptance criteria echo

## Architecture

Workflow aligns with git/review CI.

## Design Decisions

- Docs-linked prompts mandatory for AI features

## Trade-offs

- Longer prompts vs missing constraints

## Dependencies

- 01_Cursor_Rules.md
- ../19_Checklists/01_Definition_of_Done.md

## Flows

Pick template → fill IDs → run agent → review diff

## Examples

- Implement F-ENH using 02_Product/06_PRD_Enhance.md and 11_APIs/04_Job_APIs.md

## Edge Cases

- Partial outage debugging template

## Acceptance Criteria

- Team uses templates for first 10 PRs

## Future Improvements

- Slash-command shortcuts

## References

- 16_Cursor skill patterns

## Related Documents

- 03_Context_Loading.md

## Open Questions

- Whether to add Cursor Automations later
