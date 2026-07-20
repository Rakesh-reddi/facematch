# Folder Structure

## Purpose

Recommended monorepo layout for Face Match AI implementation.

## Background

Docs live in ProjectDocs/; code will be added later per this structure.

## Goals

- Cursor-friendly discovery
- Clear AI/worker separation

## Scope

**In scope**
- Target structure

**Out of scope**
- Implementing code now

## Requirements

- Match feature-based architecture

## Functional Requirements

- /ProjectDocs — this blueprint
- /apps/mobile — Flutter
- /apps/api — NestJS
- /apps/worker-gpu — Python
- /apps/worker-cpu — Python/Node thumbnails
- /packages/shared-types — OpenAPI types
- /infra/terraform
- /.github/workflows
- /.cursor/rules

## Non-functional Requirements

- Deep nesting avoided

## Architecture

Apps + packages monorepo.

## Design Decisions

- Keep docs at ProjectDocs/ root for blueprint primacy

## Trade-offs

- Monorepo vs polyrepo — monorepo for early team

## Dependencies

- 01_Engineering_Standards.md

## Flows

Generate code into apps/* following docs

## Examples

- apps/mobile/lib/features/enhance/

## Edge Cases

- Do not commit model weights large files — use artifact store

## Acceptance Criteria

- README pointers after scaffold

## Future Improvements

- packages/ui_kit

## References

- Melos/pnpm workspaces

## Related Documents

- ../09_Frontend/01_Flutter_Architecture.md
- ../08_Backend/01_Backend_Architecture.md

## Open Questions

- Exact package manager set
