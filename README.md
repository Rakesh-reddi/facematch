# Face Match AI

Consumer mobile AI app for **face enhancement, beautify/retouch, restyle, and portrait generation** with identity preservation, hybrid on-device + cloud GPU inference, and freemium credits.

## Documentation (source of truth)

All engineering blueprint documents live in **[ProjectDocs/](ProjectDocs/README.md)**.

Start here:

1. [ProjectDocs/README.md](ProjectDocs/README.md)
2. [ProjectDocs/00_Project_Overview/06_Documentation_Index.md](ProjectDocs/00_Project_Overview/06_Documentation_Index.md)
3. [ProjectDocs/16_Cursor/](ProjectDocs/16_Cursor/) — Cursor rules, workflows, context packs

## Locked defaults

| Area | Choice |
|------|--------|
| Cloud | AWS |
| Inference | Hybrid on-device + cloud GPU |
| Compliance | India DPDP + GDPR-ready |
| Mobile | Flutter 3.x |
| API | NestJS (TypeScript) |
| AI workers | Python 3.12 + FastAPI |
| DB / media | PostgreSQL 16 · S3 · CloudFront |
| Monetization | Freemium credits + subscription (RevenueCat) |

## Repository status

This repository currently contains the **enterprise documentation blueprint** (`ProjectDocs/`). Application scaffolding (`apps/mobile`, `apps/api`, `apps/worker-gpu`, `infra/`) is defined in docs and intentionally not implemented in the blueprint phase.

## License / brand

Working name: Face Match AI (brand TBD). Face search / identity matching is **out of MVP** — see [ProjectDocs/02_Product/11_Non_Goals.md](ProjectDocs/02_Product/11_Non_Goals.md).
