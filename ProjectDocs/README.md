# Face Match AI — Engineering Documentation

## Purpose

This repository folder (`ProjectDocs/`) is the **single source of truth** for building Face Match AI: a consumer mobile application for face editing, AI image generation, face enhancement, and computer vision features.

An experienced engineer using Cursor AI should be able to implement the production system from these documents without undocumented assumptions.

## Background

Face Match AI (working name; brand TBD) helps users beautify, restyle, enhance, and generate face-centric photos with high identity fidelity, fast mobile UX, and clear credit/subscription monetization.

Locked engineering defaults (Phase 1):

| Decision | Choice |
|----------|--------|
| Product focus | Consumer face edit / enhance / restyle / portrait generation |
| Cloud | AWS |
| Inference | Hybrid on-device + cloud GPU |
| Compliance | India DPDP + GDPR-ready |
| Launch geo | India-first, English UI, multi-region ready |
| Monetization | Freemium credits + subscription |
| Mobile | Flutter 3.x |
| API | NestJS (TypeScript) on Node 22 |
| AI workers | Python 3.12 + FastAPI |
| Database | PostgreSQL 16 |
| Media | S3 + CloudFront |

## Goals

- Document every product, UX, architecture, AI, security, and ops decision.
- Provide Cursor-ready rules, prompts, and workflows.
- Enable phased delivery from MVP to production scale.

## Scope

**In scope:** Documentation only under `ProjectDocs/`.  
**Out of scope (this blueprint phase):** Application source code, model training runs, store submissions.

## How to Use This Docs System

1. Read [00_Project_Overview/06_Documentation_Index.md](00_Project_Overview/06_Documentation_Index.md).
2. Follow [00_Project_Overview/05_Documentation_Standards.md](00_Project_Overview/05_Documentation_Standards.md).
3. Implement in order: Product → UX/UI → Architecture → Database → Backend → Frontend → AI → APIs → Security → DevOps → Testing.
4. Use [16_Cursor/](16_Cursor/) for agent rules and prompt templates.
5. Gate releases with [19_Checklists/](19_Checklists/).

## Folder Map

| Folder | Contents |
|--------|----------|
| [00_Project_Overview](00_Project_Overview/) | Vision, problem, principles, glossary, standards, index |
| [01_Business](01_Business/) | Model, monetization, GTM, KPIs, business risks |
| [02_Product](02_Product/) | Vision, personas, journeys, PRDs, MVP, non-goals |
| [03_Research](03_Research/) | Market, competitors, pricing, AI research, assumptions backlog |
| [04_UX](04_UX/) | Principles, IA, flows, a11y, safety UX |
| [05_UI](05_UI/) | Design system, screens, components, motion |
| [06_System_Architecture](06_System_Architecture/) | HLA/LLA, services, TDRs, sequences, DR/cost |
| [07_Database](07_Database/) | ER, tables, indexes, migrations, retention |
| [08_Backend](08_Backend/) | NestJS modules, jobs, billing, media |
| [09_Frontend](09_Frontend/) | Flutter architecture, features, on-device ML |
| [10_AI](10_AI/) | Pipelines, models, identity, safety, GPU cost |
| [11_APIs](11_APIs/) | REST standards and endpoint specs |
| [12_Security](12_Security/) | Threat model, DPDP/GDPR, biometric media |
| [13_DevOps](13_DevOps/) | IaC, CI/CD, observability, GPU ops |
| [14_Testing](14_Testing/) | Strategy, AI eval, mobile E2E |
| [15_Development](15_Development/) | Engineering standards, structure, git |
| [16_Cursor](16_Cursor/) | Rules, workflows, context loading |
| [17_Roadmap](17_Roadmap/) | Phased roadmap and milestones |
| [18_SOP](18_SOP/) | Incident, rollback, abuse, release |
| [19_Checklists](19_Checklists/) | DoD, launch, security/privacy |

## Document Template

Every document (except short README indexes) includes:

Purpose · Background · Goals · Scope · Requirements · Functional Requirements · Non-functional Requirements · Architecture · Design Decisions · Trade-offs · Dependencies · Flows · Examples · Edge Cases · Acceptance Criteria · Future Improvements · References · Related Documents · Open Questions

## Questions / Assumptions

See Phase 1 assumptions in [00_Project_Overview/00_README.md](00_Project_Overview/00_README.md) and the validation backlog in [03_Research/12_Assumptions_Validation_Backlog.md](03_Research/12_Assumptions_Validation_Backlog.md). Market figures in research docs are **category patterns to validate**, not proprietary research.

## Related Documents

- [00_Project_Overview/06_Documentation_Index.md](00_Project_Overview/06_Documentation_Index.md)
- [17_Roadmap/01_Phased_Roadmap.md](17_Roadmap/01_Phased_Roadmap.md)

## Open Questions

- Final brand/legal name
- Exact credit pack and subscription prices
- Confirmed languages beyond English for v1
