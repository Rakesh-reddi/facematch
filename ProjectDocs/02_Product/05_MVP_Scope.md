# MVP Scope

## Purpose

Define what ships in Face Match AI MVP.

## Background

MVP must prove enhance delight + monetization + safe generation path without boiling the ocean.

## Goals

- Clear cutline
- Engineering estimable scope

## Scope

**In scope**
- iOS + Android Flutter app
- Auth, upload, enhance, beautify, restyle (limited packs), generate (limited styles)
- Credits + one sub tier
- History, export, basic safety
- AWS staging + prod

**Out of scope**
- Face search/match DB
- Social network
- Web app
- Custom model training platform
- Batch API
- Many languages

## Requirements

- Meet enhance latency targets on staging
- Privacy policy + deletion

## Functional Requirements

- Must include F-ENH, F-BEA, F-STY(limited), F-GEN(limited), F-WAL, F-EXP

## Non-functional Requirements

- Crash-free 99.5%
- Job success ≥ 98% for enhance on golden set

## Architecture

MVP deploys Nest API, Redis jobs, Python GPU workers (or commercial Model Router), Postgres, S3.

## Design Decisions

- Start Model Router on commercial APIs; self-host path documented

## Trade-offs

- Fewer restyle packs at launch

## Dependencies

- ../17_Roadmap/01_Phased_Roadmap.md

## Flows

Milestone M0 scaffold → M1 enhance → M2 beautify/restyle → M3 generate/paywall → M4 launch

## Examples

- Beta: enhance + credits only for week 1

## Edge Cases

- GPU provider outage → degrade to enhance-only message

## Acceptance Criteria

- Launch checklist complete

## Future Improvements

- Post-MVP: batch, more languages, self-host GPUs

## References

- Phase 1 MVP clusters

## Related Documents

- 04_Feature_Catalog.md
- 11_Non_Goals.md

## Open Questions

- Exact pack count at launch
