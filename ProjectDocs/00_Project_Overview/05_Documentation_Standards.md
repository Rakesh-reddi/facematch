# Documentation Standards

## Purpose

Define how Face Match AI documentation is authored, reviewed, and kept consistent for humans and Cursor.

## Background

Enterprise blueprint quality requires uniform structure, explicit assumptions, and cross-links. Generic SaaS filler is forbidden.

## Goals

- Every doc uses the required section set
- Assumptions labeled; no fabricated market facts
- Tech choices include ≥3 alternatives where TDRs apply

## Scope

**In scope**
- Markdown under ProjectDocs/
- Mermaid diagrams
- API and TDR formats

**Out of scope**
- Code comments standards (see 15_Development)
- External wiki mirrors

## Requirements

- Required sections listed in ProjectDocs/README.md
- File names match the Documentation Index
- Use relative links between docs
- Mark ASSUMPTION and VALIDATE tags in research
- Include acceptance criteria that are testable

## Functional Requirements

- New feature docs start from PRD template in 02_Product
- Architecture changes require TDR update in 06_System_Architecture
- API changes update 11_APIs and versioning notes

## Non-functional Requirements

- Docs must be readable in GitHub and Cursor
- Prefer concise production prose over marketing fluff

## Architecture

Docs are source-of-truth; code implements docs; drift is a defect.

## Design Decisions

- One folder at a time generation history preserved; index is canonical

## Trade-offs

- Depth vs speed: MVP docs complete first; advanced scale notes in Future Improvements

## Dependencies

- 06_Documentation_Index.md
- ../16_Cursor/01_Cursor_Rules.md

## Flows

Draft → Peer review → Link check → Merge → Update index if new file

## Examples

- Adding batch enhance: update Feature Catalog, PRD, API, DB, AI pipeline, checklist

## Edge Cases

- Conflicting docs: higher-number folder does not override; use ADR date + index note

## Acceptance Criteria

- CI optional markdown link check later; for now PR checklist includes related docs

## Future Improvements

- Auto-generate OpenAPI from 11_APIs

## References

- Google eng doc practices; Stripe-style API clarity

## Related Documents

- ../README.md
- ../16_Cursor/03_Context_Loading.md

## Open Questions

- Whether to adopt Vale/markdownlint in CI in milestone 1
