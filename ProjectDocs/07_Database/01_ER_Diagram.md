# ER Diagram

## Purpose

Entity relationship model for Face Match AI.

## Background

Relational model fits credits ledger, job state machine, and ownership.

## Goals

- Canonical ER for implementation

## Scope

**In scope**
- OLTP Postgres schema

**Out of scope**
- Analytics warehouse

## Requirements

- Soft deletes where needed
- UUID PKs

## Functional Requirements

- Users, projects, media_assets, jobs, wallets, ledger_entries, subscriptions, style_packs, device_tokens

## Non-functional Requirements

- 3NF where practical
- JSON only for flexible job params

## Architecture

```mermaid
erDiagram
  USERS ||--o{ PROJECTS : owns
  PROJECTS ||--o{ MEDIA_ASSETS : has
  PROJECTS ||--o{ JOBS : has
  USERS ||--|| WALLETS : has
  WALLETS ||--o{ LEDGER_ENTRIES : records
  USERS ||--o{ SUBSCRIPTIONS : has
  JOBS }o--|| MEDIA_ASSETS : input
  JOBS }o--o| MEDIA_ASSETS : output
  STYLE_PACKS ||--o{ JOBS : optional
```

## Design Decisions

- UUID primary keys
- Append-only ledger

## Trade-offs

- No separate Mongo for media metadata

## Dependencies

- 02_Table_Definitions.md

## Flows

User creates project → media → job → ledger reserve/capture

## Examples

- Job row links input_media_id and output_media_id

## Edge Cases

- Orphan media after failed upload → GC job

## Acceptance Criteria

- ER matches migrations

## Future Improvements

- pgvector embeddings table for style search

## References

- Postgres 16 docs

## Related Documents

- 02_Table_Definitions.md
- ../08_Backend/02_Domain_Modules.md

## Open Questions

- Exact retention TTL columns
