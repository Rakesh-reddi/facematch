# Context Loading

## Purpose

Tell agents which docs to load for each task type.

## Background

Context windows are limited; load the minimum sufficient set.

## Goals

- Reduce hallucinations
- Speed implementation

## Scope

**In scope**
- Context packs by task

**Out of scope**
- Embedding the entire ProjectDocs always

## Requirements

- Always include glossary + non-goals for product tasks

## Functional Requirements

- Pack Mobile Feature: 09_Frontend + relevant PRD + UX flow + API
- Pack API Feature: 08_Backend + 11_APIs + 07_Database
- Pack AI Pipeline: 10_AI + architecture inference flow + eval
- Pack Billing: monetization PRD + billing backend + APIs + DB ledger
- Pack Security: 12_Security + retention + checklists
- Pack Launch: roadmap + SOPs + checklists

## Non-functional Requirements

- Prefer @-linking files over paste

## Architecture

Documentation index is the router for context packs.

## Design Decisions

- Start from folder 00 README then drill down

## Trade-offs

- Missing a doc vs overloading context

## Dependencies

- ../00_Project_Overview/06_Documentation_Index.md

## Flows

Task → pack → implement → update docs if contract changed

## Examples

- Beautify intensity slider: PRD Beautify + UX + Flutter feature module

## Edge Cases

- Cross-cutting change updates multiple packs

## Acceptance Criteria

- Agent PRs list context docs read

## Future Improvements

- Automated context pack tool

## References

- Documentation standards

## Related Documents

- 01_Cursor_Rules.md
- 02_Workflows_Prompt_Templates.md

## Open Questions

- Max files per pack guideline number
