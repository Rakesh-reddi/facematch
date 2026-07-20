# Glossary

## Purpose

Normalize Face Match AI domain language for docs and code.

## Background

Teams confuse enhance vs beautify vs restyle vs generate; credits vs subscription entitlements; jobs vs projects.

## Goals

- Single glossary for PM, eng, AI, support
- Stable names for APIs and DB tables

## Scope

**In scope**
- Product and technical terms for face edit/gen app

**Out of scope**
- General ML textbook definitions beyond product use

## Requirements

- Terms used in APIs must match glossary snake_case/enum names

## Functional Requirements

- **Project** — user session container for an input media + derived outputs
- **Asset / Media** — stored image object (original, mask, result)
- **Job** — async unit of AI work (enhance, beautify, restyle, generate)
- **Enhance** — restore/sharpen/denoise/upscale face photo quality
- **Beautify** — retouch skin/teeth/eyes/makeup-lite without full restyle
- **Restyle** — apply artistic/style transfer while preserving identity
- **Portrait generation** — create new portrait from face reference ± prompt/style
- **Identity score** — embedding similarity between source and result faces
- **Model Router** — service choosing provider/model per job type and tier
- **Credits** — consumable units deducted per billable job
- **Entitlement** — subscription perk (HD export, no watermark, priority queue)
- **Presigned upload** — S3 URL client uses to upload without API body streaming
- **On-device path** — MediaPipe/ML Kit detect/align/light enhance on phone
- **Guardrail** — safety check (NSFW, minor, abuse policy) pre/post inference
- **Retention window** — time before face media hard-delete

## Non-functional Requirements

- Glossary updates are backward compatible or include migration notes

## Architecture

Glossary terms map to DB entities: users, projects, media_assets, jobs, wallets, ledger_entries.

## Design Decisions

- Use JobType enum: enhance | beautify | restyle | generate

## Trade-offs

- Avoid marketing synonyms in API; UI may use friendlier labels

## Dependencies

- ../07_Database/02_Table_Definitions.md
- ../11_APIs/01_API_Standards.md

## Flows

Author writes PRD → check glossary → update glossary if new term.

## Examples

- UI label 'Magic Fix' maps to JobType.enhance

## Edge Cases

- Multi-face: primary face selection required before job

## Acceptance Criteria

- No PR merges introducing undefined domain terms in public APIs

## Future Improvements

- Add creator/batch terms later

## References

- Phase 1 blueprint glossary decisions

## Related Documents

- 05_Documentation_Standards.md
- ../02_Product/04_Feature_Catalog.md

## Open Questions

- Whether 'Face Match' remains consumer brand despite no matching feature
