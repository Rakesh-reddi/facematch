# Cursor Rules

## Purpose

Define Cursor rules for Face Match AI implementation agents.

## Background

Agents must treat ProjectDocs as source of truth and not invent face-match search features.

## Goals

- Deterministic coding assistance
- Prevent scope creep

## Scope

**In scope**
- .cursor/rules recommendations

**Out of scope**
- Changing user global rules without ask

## Requirements

- Always read relevant ProjectDocs before coding a feature
- Do not implement F-MATCH face search
- Respect hybrid AI architecture
- Never log or commit face images
- Billing changes require tests
- Follow folder structure in 15_Development

## Functional Requirements

- Rule: docs-first
- Rule: identity-and-safety
- Rule: credits-integrity
- Rule: flutter-feature-modules
- Rule: nest-modules
- Rule: python-workers

## Non-functional Requirements

- Rules kept short and enforceable

## Architecture

Rules mirror ProjectDocs principles.

## Design Decisions

- Generate .cursor/rules when scaffolding code phase starts

## Trade-offs

- Too many rules reduce compliance — keep ≤10 core

## Dependencies

- ../00_Project_Overview/03_Product_Principles.md

## Flows

Agent loads rules → loads docs → implements → runs tests

## Examples

- When asked for face search, refuse and cite Non-Goals

## Edge Cases

- Conflicting user request vs docs — ask clarification

## Acceptance Criteria

- Rules files exist before first feature PR

## Future Improvements

- Auto-attach rules by path globs

## References

- Cursor rules skill/docs

## Related Documents

- 02_Workflows_Prompt_Templates.md
- 03_Context_Loading.md

## Open Questions

- Team rule vs project rule split
