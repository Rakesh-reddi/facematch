# Technology Decision Records

## Purpose

Document system architecture topic: Technology Decision Records.

## Background

Face Match AI needs sync product APIs and async GPU jobs with strict media privacy.

## Goals

- Production-ready reference for Cursor implementation
- Scalable hybrid AI

## Scope

**In scope**
- MVP → early scale architecture

**Out of scope**
- Multi-region active-active (future)

## Requirements

- Presigned uploads
- Owner authz
- No images in logs
- Feature flags

## Functional Requirements

- Support enhance/beautify/restyle/generate jobs
- Credits reservations
- Push+poll status

## Non-functional Requirements

- Enhance p50 <8s target
- API p95 <300ms non-AI
- Encrypt in transit/at rest

## Architecture

Full TDR set for mobile/backend/DB/AI/cloud/auth/cache/jobs/push/analytics/IaC/CI with ≥3 alternatives each.
### TDR Summary Table

| Layer | Choice | Alternatives considered | Why rejected | Confidence |
|-------|--------|-------------------------|--------------|------------|
| Mobile | Flutter 3.x | RN, Native KMP/Swift | RN image pipeline weaker; native 2× cost | High |
| API | NestJS TS | Go, FastAPI monolith | Go slower product iter; FastAPI weaker typed product API surface | High |
| AI | Python FastAPI workers | All-in Nest, Serverless GPU only | CV ecosystem; cold starts | High |
| DB | Postgres 16 | Mongo, MySQL | Credits/ledger relational; JSON enough in PG | High |
| Cache/Jobs | Redis+BullMQ/ARQ | SQS-only, Kafka | SQS more glue; Kafka overkill early | High |
| Storage | S3+CloudFront | GCS, Azure Blob | AWS primary | High |
| Cloud | AWS | GCP, Azure | GPU+media+hiring fit | High |
| Auth | Auth0/Clerk | Cognito first, Firebase, roll-own | Speed; migrate Cognito if cost | Med-High |
| Payments | RevenueCat | Stripe only, Adapty | Mobile IAP abstraction | High |
| Observability | OTel+Grafana/Datadog | CloudWatch only | Trace UX | Med |
| Crash | Sentry | Crashlytics only | Cross-stack | High |
| Analytics | PostHog/Amplitude | Mixpanel | Cost/flexibility | Med |
| IaC | Terraform | CDK, Pulumi | Portable | High |
| CI | GitHub Actions | Circle, GitLab | Repo fit | High |
| CV on-device | MediaPipe/ML Kit | Always server | Latency/privacy/cost | High |
| Gen | Model Router commercial→selfhost | Single vendor forever | Lock-in | Med |
| Search | PG+pgvector | ES day one | Ops cost | High |

### TDR-001 Mobile — Flutter 3.x

- **Why:** One team ships iOS+Android; strong UI control for before/after slider and editor; adequate FFI/plugins for MediaPipe/ML Kit.
- **Alternatives:** React Native (ecosystem, but weaker deterministic image/ML integration); Native Kotlin+Swift (best perf/camera, ~2× eng cost); Kotlin Multiplatform UI (immature for polished consumer photo UX).
- **Evaluate:** scalability (yes via feature modules), performance (Impeller; validate low-end Android), security (standard mobile), maintainability (one codebase), ecosystem (high), ops complexity (store dual), hiring (good), cost (lower than dual native), lock-in (low), AI compatibility (on-device via plugins).
- **Confidence:** High

### TDR-002 API — NestJS + TypeScript

- **Why:** Typed modular monolith for auth, projects, jobs, billing; fast product iteration; strong Nest ecosystem for queues/auth.
- **Alternatives:** Go (excellent perf/concurrency, slower CRUD/product velocity); Python FastAPI-only monolith (great for AI, weaker long-term typed product surface when mixing GPU code); Rust (overkill hiring/cost).
- **Confidence:** High

### TDR-003 AI Workers — Python 3.12 + FastAPI

- **Why:** CV/ML ecosystem (InsightFace, PyTorch, diffusers); separate scale from API; Model Router lives here.
- **Alternatives:** All inference in Nest (poor CV libs); Serverless GPU only (cold starts, cost unpredictability); Triton-only early (ops heavy).
- **Confidence:** High

### TDR-004 Cloud — AWS + hybrid inference

- **Why:** S3/CloudFront media path, GPU instance families, India-capable regions, hiring depth; on-device detect/light enhance + cloud heavy gen.
- **Alternatives:** GCP (Vertex strong; media/GPU cost curves less preferred); Azure (enterprise identity strength, weaker consumer creative default); single-path on-device only (quality fail); cloud-only (cost/latency/privacy perception fail).
- **Confidence:** High

### TDR-005 Auth — Auth0 or Clerk → Cognito optional later

- **Why:** Speed to secure social/Apple login; migrate to Cognito if unit economics demand.
- **Alternatives:** Cognito first (cheaper at scale, more DIY UX); Firebase Auth (couples Google); roll-your-own (unacceptable risk).
- **Confidence:** Med-High

### TDR-006 Payments — RevenueCat

- **Why:** Unified App Store/Play entitlements and webhooks for credits/subs.
- **Alternatives:** Stripe only (poor mobile IAP); Adapty (viable alt); direct StoreKit/Play Billing only (more platform glue).
- **Confidence:** High

## Design Decisions

- Modular monolith first
- Hybrid on-device+cloud
- AWS primary

## Trade-offs

- Managed commercial inference early vs GPU CapEx

## Dependencies

- ../07_Database/
- ../08_Backend/
- ../10_AI/
- ../13_DevOps/

## Flows

See 01_High_Level_Architecture.md and 06_Sequence_Diagrams.md

## Examples

- Restyle job end-to-end across services

## Edge Cases

- Provider outage
- Poison messages
- Thundering herd after outage

## Acceptance Criteria

- Diagrams match deployed terraform modules

## Future Improvements

- Extract jobs service; multi-region

## References

- AWS Well-Architected
- Phase 1 TDR summary

## Related Documents

- 12_Technology_Decision_Records.md
- ../13_DevOps/01_Environments_IaC.md

## Open Questions

- ECS vs EKS for GPU workers (recommend ECS/ASG first)
