# Face Detect Align Identity

## Purpose

AI systems documentation for Face Detect Align Identity.

## Background

Identity preservation and safety are existential for face products. Cost control is existential for margins.

## Goals

- Ship quality with eval gates
- Keep Model Router swappable

## Scope

**In scope**
- Inference pipelines MVP→scale

**Out of scope**
- Full foundation model training org in MVP

## Requirements

- Router abstraction
- Eval before promote
- No training on user data by default

## Functional Requirements

- On-device MediaPipe/ML Kit
- Server InsightFace fallback
- ArcFace/CosFace identity distance thresholds
- Multi-face selection

## Non-functional Requirements

- Latency SLOs per JobType
- Trace model_key on every job

## Architecture

Worker pipeline stages with Model Router interface; providers implement Infer(input)->output.

## Design Decisions

- Commercial first
- Hybrid detect
- Identity gate can fail job

## Trade-offs

- Higher reject rate vs shipping uncanny faces

## Dependencies

- ../06_System_Architecture/08_AI_Inference_Flow.md
- ../14_Testing/02_AI_Eval_Harness.md

## Flows

```mermaid
flowchart LR
  in[Input]-->det[DetectAlign]
  det-->saf[Safety]
  saf-->inf[Infer]
  inf-->id[IdentityGate]
  id-->post[Post]
  post-->out[Store]
```

## Examples

- Restyle fails identity → auto retry once → fail + refund

## Edge Cases

- Occlusion
- Children
- Group photo
- Artistic style extreme

## Acceptance Criteria

- Eval harness green on golden set before prod model flag on

## Future Improvements

- LoRA pack pipeline with strict review

## References

- ArcFace
- InsightFace
- Provider docs

## Related Documents

- ../02_Product/06_PRD_Enhance.md
- ../12_Security/03_Biometric_Media_Handling.md

## Open Questions

- Exact identity threshold values
- Provider shortlist finalization
