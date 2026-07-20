#!/usr/bin/env python3
"""Generate ProjectDocs folders 06–11."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from generate_projectdocs import doc, write  # noqa: E402

# ========== 06_System_Architecture ==========
write("06_System_Architecture/00_README.md", "System Architecture Index", """## Purpose
High/low-level architecture, services, deployment, data/AI flows, TDRs for Face Match AI.

## Stack Locked
Flutter · NestJS · Python GPU workers · Postgres · Redis · S3/CloudFront · AWS · RevenueCat · Model Router
""")

arch_docs = [
    ("01_High_Level_Architecture.md", "High-Level Architecture", """```mermaid
flowchart TB
  subgraph clients [Clients]
    flutter[FlutteriOSAndroid]
  end
  subgraph aws [AWS]
    cf[CloudFront]
    alb[ALB]
    api[NestJS_API]
    redis[Redis]
    pg[(Postgres)]
    s3[(S3)]
    q[JobQueue]
    cpu[CPUWorkers]
    gpu[GPUWorkers]
    mr[ModelRouter]
  end
  flutter --> cf
  flutter --> alb --> api
  api --> pg
  api --> redis
  api --> s3
  api --> q
  q --> cpu
  q --> gpu --> mr
  gpu --> s3
```"""),
    ("02_Low_Level_Architecture.md", "Low-Level Architecture", "Module boundaries: Auth, Users, Media, Projects, Jobs, Billing, Notifications, Admin flags. AI worker pipelines: ingest → detect → safety → infer → post → eval → store."),
    ("03_Service_Architecture.md", "Service Architecture", "Modular monolith NestJS initially; Python inference service(s); optional separate webhook worker. Split only when scaling demands."),
    ("04_Deployment_Architecture.md", "Deployment Architecture", "ECS/Fargate for API; GPU ASG or managed inference for workers; RDS Postgres; ElastiCache Redis; S3; CloudFront; Secrets Manager."),
    ("05_Data_Flow.md", "Data Flow", "Presigned upload → media row → job → worker pull from S3 → write result → update job → push."),
    ("06_Sequence_Diagrams.md", "Sequence Diagrams", """```mermaid
sequenceDiagram\n  participant App\n  participant API\n  participant S3\n  participant Q\n  participant GPU\n  App->>API: CreateMedia\n  API-->>App: presignedUrl\n  App->>S3: PUT image\n  App->>API: CreateJob enhance\n  API->>Q: enqueue\n  Q->>GPU: process\n  GPU->>S3: put result\n  GPU->>API: callback/status\n  API-->>App: push/poll completed
```"""),
    ("07_AuthN_AuthZ_Flows.md", "Authentication and Authorization Flows", "Auth0/Clerk → JWT to API → userId scope; jobs/media must be owner-checked; admin via separate role."),
    ("08_AI_Inference_Flow.md", "AI Inference Flow", "Model Router selects provider by JobType, user tier, feature flag; identity check post-infer; retry/fail."),
    ("09_Event_Driven_Background.md", "Event-Driven and Background Processing", "BullMQ/ARQ jobs; retention sweeper; webhook processor; outbound push."),
    ("10_Error_Logging_Monitoring.md", "Error Handling Logging Monitoring", "OTel traces across API/worker; Sentry mobile/API; structured logs with jobId; no face images in logs."),
    ("11_DR_Scalability_Cost.md", "DR Scalability Cost Optimization", "Multi-AZ RDS; S3 durability; GPU scale-to-zero where possible; resolution ladders; reserved credits caps; RPO/RTO ASSUMPTIONS."),
    ("12_Technology_Decision_Records.md", "Technology Decision Records", "Full TDR set for mobile/backend/DB/AI/cloud/auth/cache/jobs/push/analytics/IaC/CI with ≥3 alternatives each."),
]

for fname, title, arch in arch_docs:
    alts = ""
    if "Technology" in title:
        alts = """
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
"""
    write(
        f"06_System_Architecture/{fname}",
        title,
        doc(
            purpose=f"Document system architecture topic: {title}.",
            background="Face Match AI needs sync product APIs and async GPU jobs with strict media privacy.",
            goals=["Production-ready reference for Cursor implementation", "Scalable hybrid AI"],
            scope_in=["MVP → early scale architecture"],
            scope_out=["Multi-region active-active (future)"],
            requirements=["Presigned uploads", "Owner authz", "No images in logs", "Feature flags"],
            functional=["Support enhance/beautify/restyle/generate jobs", "Credits reservations", "Push+poll status"],
            nfr=["Enhance p50 <8s target", "API p95 <300ms non-AI", "Encrypt in transit/at rest"],
            architecture=arch + alts,
            decisions=["Modular monolith first", "Hybrid on-device+cloud", "AWS primary"],
            tradeoffs=["Managed commercial inference early vs GPU CapEx"],
            dependencies=["../07_Database/", "../08_Backend/", "../10_AI/", "../13_DevOps/"],
            flows=arch if "mermaid" in arch else "See 01_High_Level_Architecture.md and 06_Sequence_Diagrams.md",
            examples=["Restyle job end-to-end across services"],
            edge_cases=["Provider outage", "Poison messages", "Thundering herd after outage"],
            acceptance=["Diagrams match deployed terraform modules"],
            future=["Extract jobs service; multi-region"],
            references=["AWS Well-Architected", "Phase 1 TDR summary"],
            related=["12_Technology_Decision_Records.md", "../13_DevOps/01_Environments_IaC.md"],
            open_q=["ECS vs EKS for GPU workers (recommend ECS/ASG first)"],
        ),
    )

# ========== 07_Database ==========
write("07_Database/00_README.md", "Database Index", """## Purpose
Postgres schema for users, projects, media, jobs, wallet/ledger, styles, feature flags.
""")

write(
    "07_Database/01_ER_Diagram.md",
    "ER Diagram",
    doc(
        purpose="Entity relationship model for Face Match AI.",
        background="Relational model fits credits ledger, job state machine, and ownership.",
        goals=["Canonical ER for implementation"],
        scope_in=["OLTP Postgres schema"],
        scope_out=["Analytics warehouse"],
        requirements=["Soft deletes where needed", "UUID PKs"],
        functional=["Users, projects, media_assets, jobs, wallets, ledger_entries, subscriptions, style_packs, device_tokens"],
        nfr=["3NF where practical", "JSON only for flexible job params"],
        architecture="""```mermaid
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
```""",
        decisions=["UUID primary keys", "Append-only ledger"],
        tradeoffs=["No separate Mongo for media metadata"],
        dependencies=["02_Table_Definitions.md"],
        flows="User creates project → media → job → ledger reserve/capture",
        examples=["Job row links input_media_id and output_media_id"],
        edge_cases=["Orphan media after failed upload → GC job"],
        acceptance=["ER matches migrations"],
        future=["pgvector embeddings table for style search"],
        references=["Postgres 16 docs"],
        related=["02_Table_Definitions.md", "../08_Backend/02_Domain_Modules.md"],
        open_q=["Exact retention TTL columns"],
    ),
)

write(
    "07_Database/02_Table_Definitions.md",
    "Table Definitions",
    doc(
        purpose="Define SQL tables/columns for Face Match AI.",
        background="Tables must support billing auditability and AI job lifecycle.",
        goals=["Implementation-ready definitions"],
        scope_in=["Core OLTP tables"],
        scope_out=["Biometrics templates storage (do not store raw face embeddings long-term unless justified)"],
        requirements=["snake_case", "timestamptz", "created_at/updated_at"],
        functional=[
            "users(id, auth_subject, email, age_verified_at, deleted_at)",
            "projects(id, user_id, title, deleted_at)",
            "media_assets(id, user_id, project_id, kind, s3_key, width, height, sha256, deleted_at, purge_after)",
            "jobs(id, user_id, project_id, type, status, model_key, params_json, credit_reserved, input_media_id, output_media_id, error_code, started_at, completed_at)",
            "wallets(user_id PK, balance, updated_at)",
            "ledger_entries(id, user_id, job_id nullable, type, amount, balance_after, idempotency_key unique)",
            "subscriptions(id, user_id, rc_entitlement, status, expires_at)",
            "style_packs(id, slug, title, credit_cost, active, config_json)",
            "device_tokens(id, user_id, token, platform)",
            "feature_flags(key, enabled, rules_json)",
        ],
        nfr=["PII minimized", "Indexes in companion doc"],
        architecture="NestJS TypeORM/Prisma/Drizzle — recommend Drizzle or Prisma; decision: Prisma for speed (TDR note).",
        decisions=["Do not store long-lived face embedding vectors for users in MVP"],
        tradeoffs=["Params JSON flexibility vs strict columns"],
        dependencies=["03_Indexes_Constraints.md"],
        flows="Migrations evolve tables per roadmap",
        examples=["ledger type: reserve|capture|release|purchase|grant|refund"],
        edge_cases=["Double webhook purchase → idempotency_key"],
        acceptance=["Migration applies clean on empty DB"],
        future=["audit_log table expansion"],
        references=["../06_System_Architecture/12_Technology_Decision_Records.md"],
        related=["01_ER_Diagram.md", "04_Migrations_Retention_Audit.md"],
        open_q=["ORM final choice Prisma vs Drizzle"],
    ),
)

write(
    "07_Database/03_Indexes_Constraints.md",
    "Indexes and Constraints",
    doc(
        purpose="Indexes, FKs, and constraints for performance and integrity.",
        background="Job listing and ledger idempotency dominate access patterns.",
        goals=["Safe concurrency for credits", "Fast job history"],
        scope_in=["Postgres indexes/constraints"],
        scope_out=["Warehouse indexes"],
        requirements=["FK cascades documented", "Partial indexes for active rows"],
        functional=[
            "UNIQUE ledger_entries.idempotency_key",
            "INDEX jobs(user_id, created_at desc)",
            "INDEX jobs(status) WHERE status IN ('queued','running')",
            "INDEX media_assets(purge_after) WHERE deleted_at IS NULL",
            "FK jobs.user_id → users",
            "CHECK wallets.balance >= 0",
            "CHECK jobs.type IN (...)",
        ],
        nfr=["Explain plans for top queries in staging"],
        architecture="Use transactions for reserve/capture with row lock on wallets.",
        decisions=["Balance check constraint plus transactional updates"],
        tradeoffs=["Strict CHECK vs app validation—both"],
        dependencies=["02_Table_Definitions.md"],
        flows="Begin → lock wallet → insert ledger → update balance → commit",
        examples=["List recent jobs for user uses composite index"],
        edge_cases=["Hot wallet row locking under burst — acceptable early"],
        acceptance=["Load test no deadlocks on credit reserve"],
        future=["Shard-ready user_id aware design notes"],
        references=["Postgres locking docs"],
        related=["04_Migrations_Retention_Audit.md", "../08_Backend/04_Billing_Credits.md"],
        open_q=["Read replica for history lists timing"],
    ),
)

write(
    "07_Database/04_Migrations_Retention_Audit.md",
    "Migrations Retention Audit",
    doc(
        purpose="Migration strategy, soft deletes, audit, retention for face media.",
        background="Biometric/face media requires short retention and reliable purge.",
        goals=["Zero-downtime migrations practice", "Hard-delete sweeper"],
        scope_in=["Flyway/prisma migrate", "Retention jobs"],
        scope_out=["Legal hold tooling v1 advanced"],
        requirements=["Soft delete then hard purge", "Audit who deleted"],
        functional=[
            "ASSUMPTION default purge_after = created_at + 30 days for originals/results",
            "User delete project → soft delete → purge ASAP",
            "Sweeper worker deletes S3 objects then DB rows",
            "Ledger retained longer for finance (PII-minimized)",
            "Expandable audit_log for admin actions",
        ],
        nfr=["Purge job idempotent", "Migration rollback plan"],
        architecture="Forward-only migrations; expand/contract pattern for breaking changes.",
        decisions=["Prefer short retention default over infinite history"],
        tradeoffs=["UX redo convenience vs privacy"],
        dependencies=["../12_Security/03_Biometric_Media_Handling.md"],
        flows="Nightly sweeper → list due media → delete S3 → delete row",
        examples=["Account deletion erases media within SLA ASSUMPTION 72h"],
        edge_cases=["In-flight job during delete → cancel job"],
        acceptance=["Privacy checklist verifies purge"],
        future=["User-selectable retention for paid tier"],
        references=["DPDP/GDPR minimization principles"],
        related=["../18_SOP/01_Incident_Response.md"],
        open_q=["Exact retention days product decision"],
    ),
)

# ========== 08_Backend ==========
write("08_Backend/00_README.md", "Backend Index", """## Purpose
NestJS backend architecture for Face Match AI product APIs, jobs, billing, media.
""")

for fname, title, purpose, funcs in [
    ("01_Backend_Architecture.md", "Backend Architecture", "NestJS modular monolith structure.", ["Modules: Auth, Users, Media, Projects, Jobs, Billing, Notifications, Health", "Config via env/secrets", "OTel instrumentation"]),
    ("02_Domain_Modules.md", "Domain Modules", "DDD-ish module boundaries.", ["Project aggregate", "Job state machine queued→running→succeeded|failed|cancelled", "Wallet domain services"]),
    ("03_Job_System.md", "Job System", "Queue orchestration.", ["BullMQ queues per JobType", "Idempotent handlers", "Retries with backoff", "Dead letter", "Priority for subscribers"]),
    ("04_Billing_Credits.md", "Billing and Credits", "Wallet ledger implementation rules.", ["Reserve/capture/release", "RevenueCat webhooks", "Entitlement checks"]),
    ("05_Media_Pipeline.md", "Media Pipeline", "Upload/download paths.", ["Presigned PUT/GET", "Virus/mime sniff ASSUMPTION", "Thumbnail generation CPU worker", "CDN signed URLs"]),
]:
    write(
        f"08_Backend/{fname}",
        title,
        doc(
            purpose=purpose,
            background="Backend must never stream large images through API pods; AI is async.",
            goals=["Safe credits", "Reliable jobs", "Clear module boundaries"],
            scope_in=["NestJS API + queue producers"],
            scope_out=["Python model code (see 10_AI)"],
            requirements=["JWT auth", "Owner checks", "Structured errors"],
            functional=funcs,
            nfr=["Horizontal scale API", "Exactly-once ledger effects via idempotency keys"],
            architecture="NestJS → Redis/BullMQ → workers; Postgres via Prisma/Drizzle.",
            decisions=["Modular monolith", "Presigned S3"],
            tradeoffs=["Not splitting microservices early"],
            dependencies=["../06_System_Architecture/", "../07_Database/", "../11_APIs/"],
            flows="See system sequence diagrams",
            examples=["CreateJob reserves credits then enqueues"],
            edge_cases=["Webhook before user row exists", "Duplicate job submit"],
            acceptance=["Contract tests for billing + jobs"],
            future=["Extract billing service if needed"],
            references=["NestJS docs", "BullMQ docs"],
            related=["../11_APIs/04_Job_APIs.md", "../10_AI/02_Workflows_Pipelines.md"],
            open_q=["Prisma vs Drizzle finalization"],
        ),
    )

# ========== 09_Frontend ==========
write("09_Frontend/00_README.md", "Frontend Index", """## Purpose
Flutter app architecture for Face Match AI.
""")

for fname, title, purpose, funcs in [
    ("01_Flutter_Architecture.md", "Flutter Architecture", "Feature-first Flutter structure with clean separation.", ["features/, core/, design_system/", "riverpod or bloc — recommend riverpod", "go_router navigation"]),
    ("02_Feature_Modules.md", "Feature Modules", "Map catalog features to Flutter modules.", ["auth, media_picker, editor, enhance, beautify, restyle, generate, wallet, history, settings"]),
    ("03_State_Networking_Media.md", "State Networking Media", "API client, caching, image handling.", ["Dio client with auth interceptor", "Job polling + push", "cached_network_image", "Background upload"]),
    ("04_On_Device_ML.md", "On-Device ML", "MediaPipe/ML Kit integration.", ["Face detect/landmarks", "Primary face selection UX", "Optional light enhance path", "Model download/versioning"]),
]:
    write(
        f"09_Frontend/{fname}",
        title,
        doc(
            purpose=purpose,
            background="Mobile UX is the product. Networking must handle India 4G variability.",
            goals=["60fps compare slider", "Reliable uploads", "Clear offline behavior"],
            scope_in=["Flutter iOS/Android"],
            scope_out=["Web Flutter"],
            requirements=["Match UI inventory", "Sentry", "Analytics events"],
            functional=funcs,
            nfr=["Cold start targets ASSUMPTION", "Support recent iOS/Android versions"],
            architecture="Feature modules → domain repos → API/on-device data sources.",
            decisions=["Flutter over RN/native", "Riverpod recommended"],
            tradeoffs=["Single codebase vs peak native perf"],
            dependencies=["../05_UI/", "../11_APIs/", "../10_AI/04_Face_Detect_Align_Identity.md"],
            flows="Pick image → on-device detect → create media/job → poll → result",
            examples=["Enhance feature module owns its providers and screens"],
            edge_cases=["Photo permission denied", "Low disk", "Upload resume"],
            acceptance=["E2E journey J1 passes on CI device farm subset"],
            future=["Impeller-specific tuning notes"],
            references=["Flutter docs", "MediaPipe"],
            related=["../04_UX/03_Flows_Enhance.md", "../14_Testing/03_Mobile_E2E.md"],
            open_q=["Riverpod vs Bloc final choice"],
        ),
    )

# ========== 10_AI ==========
write("10_AI/00_README.md", "AI Index", """## Purpose
AI features, pipelines, model TDRs, identity, safety, GPU/cost for Face Match AI.
""")

ai_docs = [
    ("01_AI_Features.md", "AI Features", ["Enhance", "Beautify", "Restyle", "Portrait generation", "Detect/align", "Safety classifiers"]),
    ("02_Workflows_Pipelines.md", "Workflows and Pipelines", ["Shared preprocess", "Per-JobType graph", "Postprocess + identity gate", "Store + metrics"]),
    ("03_Model_Selection_TDR.md", "Model Selection TDR", ["Commercial APIs first (fal/Replicate/Bedrock)", "OSS SDXL/Flux-class later", "InsightFace server detect", "Compare ≥3 options per capability"]),
    ("04_Face_Detect_Align_Identity.md", "Face Detect Align Identity", ["On-device MediaPipe/ML Kit", "Server InsightFace fallback", "ArcFace/CosFace identity distance thresholds", "Multi-face selection"]),
    ("05_Prompting_PostProcess.md", "Prompting and Post Processing", ["Template prompts for styles", "Color match", "Face blend", "Compression for mobile"]),
    ("06_Safety_Guardrails_Eval.md", "Safety Guardrails and Evaluation", ["NSFW", "Minor detection policy", "Non-consensual abuse reporting", "Golden set eval", "Human review sampling"]),
    ("07_GPU_Cost_Monitoring_Migration.md", "GPU Cost Monitoring Migration", ["Cost per job dashboards", "Spot/reserved", "Migration from commercial to self-host", "Kill switches"]),
]
for fname, title, funcs in ai_docs:
    write(
        f"10_AI/{fname}",
        title,
        doc(
            purpose=f"AI systems documentation for {title}.",
            background="Identity preservation and safety are existential for face products. Cost control is existential for margins.",
            goals=["Ship quality with eval gates", "Keep Model Router swappable"],
            scope_in=["Inference pipelines MVP→scale"],
            scope_out=["Full foundation model training org in MVP"],
            requirements=["Router abstraction", "Eval before promote", "No training on user data by default"],
            functional=funcs,
            nfr=["Latency SLOs per JobType", "Trace model_key on every job"],
            architecture="Worker pipeline stages with Model Router interface; providers implement Infer(input)->output.",
            decisions=["Commercial first", "Hybrid detect", "Identity gate can fail job"],
            tradeoffs=["Higher reject rate vs shipping uncanny faces"],
            dependencies=["../06_System_Architecture/08_AI_Inference_Flow.md", "../14_Testing/02_AI_Eval_Harness.md"],
            flows="```mermaid\nflowchart LR\n  in[Input]-->det[DetectAlign]\n  det-->saf[Safety]\n  saf-->inf[Infer]\n  inf-->id[IdentityGate]\n  id-->post[Post]\n  post-->out[Store]\n```",
            examples=["Restyle fails identity → auto retry once → fail + refund"],
            edge_cases=["Occlusion", "Children", "Group photo", "Artistic style extreme"],
            acceptance=["Eval harness green on golden set before prod model flag on"],
            future=["LoRA pack pipeline with strict review"],
            references=["ArcFace", "InsightFace", "Provider docs"],
            related=["../02_Product/06_PRD_Enhance.md", "../12_Security/03_Biometric_Media_Handling.md"],
            open_q=["Exact identity threshold values", "Provider shortlist finalization"],
        ),
    )

# ========== 11_APIs ==========
write("11_APIs/00_README.md", "API Index", """## Purpose
REST API standards and endpoint specifications for Face Match AI.
""")

write(
    "11_APIs/01_API_Standards.md",
    "API Standards",
    doc(
        purpose="Conventions for Face Match AI HTTP APIs.",
        background="Mobile clients need predictable versioning, errors, and idempotency for jobs/billing.",
        goals=["Consistent /v1 API", "OpenAPI-ready shapes"],
        scope_in=["Public mobile API"],
        scope_out=["Provider webhooks formal OpenAPI (documented separately)"],
        requirements=["JSON", "Bearer JWT", "Idempotency-Key on creates that mint jobs/purchases", "Problem+JSON or standard error envelope"],
        functional=[
            "Base path /v1",
            "UTC timestamps ISO8601",
            "UUID ids",
            "Pagination cursor-based",
            "Rate limit headers",
        ],
        nfr=["TLS only", "Request timeout guidance"],
        architecture="NestJS controllers → application services → repos.",
        decisions=["Cursor pagination over offset for history"],
        tradeoffs=["RPC/GraphQL rejected for MVP simplicity"],
        dependencies=["06_Error_Codes_Rate_Limits.md"],
        flows="Client attaches Authorization + optional Idempotency-Key",
        examples=["POST /v1/jobs with Idempotency-Key"],
        edge_cases=["Replay with same key returns original job"],
        acceptance=["OpenAPI published in repo later"],
        future=["gRPC internal worker protocol"],
        references=["RFC 7807 optional"],
        related=["02_Auth_APIs.md"],
        open_q=["Exact error envelope final schema"],
    ),
)

def api_doc(fname, title, endpoints):
    write(
        f"11_APIs/{fname}",
        title,
        doc(
            purpose=f"Specify {title} for Face Match AI.",
            background="Mobile app depends on these contracts.",
            goals=["Implementable request/response schemas"],
            scope_in=[title],
            scope_out=["Unrelated domains"],
            requirements=["AuthN/Z as noted per endpoint", "Validation with class-validator/zod"],
            functional=endpoints,
            nfr=["Rate limits per endpoint class"],
            architecture="REST JSON over HTTPS.",
            decisions=["Presigned URLs for media bytes"],
            tradeoffs=["No multipart through API for originals"],
            dependencies=["01_API_Standards.md", "../08_Backend/"],
            flows="See endpoint list below as functional requirements",
            examples=endpoints[:2],
            edge_cases=["Expired JWT", "Expired presign", "Insufficient credits"],
            acceptance=["Contract tests"],
            future=["Batch endpoints"],
            references=["Phase 1 API needs"],
            related=["06_Error_Codes_Rate_Limits.md"],
            open_q=["Webhook signature header names"],
        ),
    )

api_doc("02_Auth_APIs.md", "Auth APIs", [
    "Purpose: exchange auth provider token / session",
    "POST /v1/auth/session — create app session from Auth0/Clerk token",
    "POST /v1/auth/logout — revoke refresh",
    "GET /v1/me — profile",
    "DELETE /v1/me — account deletion request",
    "Headers: Authorization Bearer",
    "Errors: 401/403",
])
api_doc("03_Project_Media_APIs.md", "Project and Media APIs", [
    "POST /v1/projects",
    "GET /v1/projects?cursor=",
    "GET /v1/projects/{id}",
    "DELETE /v1/projects/{id}",
    "POST /v1/media/presign {projectId, contentType, byteSize} → uploadUrl, mediaId",
    "POST /v1/media/{id}/complete",
    "GET /v1/media/{id} → signed download",
])
api_doc("04_Job_APIs.md", "Job APIs", [
    "POST /v1/jobs {projectId, type, inputMediaId, stylePackId?, params?} → reserves credits",
    "GET /v1/jobs/{id}",
    "GET /v1/projects/{id}/jobs",
    "POST /v1/jobs/{id}/cancel",
    "Statuses: queued|running|succeeded|failed|cancelled",
    "AuthZ: owner only",
])
api_doc("05_Credits_Billing_APIs.md", "Credits and Billing APIs", [
    "GET /v1/wallet",
    "GET /v1/wallet/ledger?cursor=",
    "POST /v1/billing/rc-webhook (signature verified)",
    "GET /v1/entitlements",
    "GET /v1/style-packs",
])
api_doc("06_Error_Codes_Rate_Limits.md", "Error Codes and Rate Limits", [
    "AUTH_INVALID",
    "FACE_NOT_FOUND",
    "FACE_MULTIPLE_NEED_SELECTION",
    "INSUFFICIENT_CREDITS",
    "JOB_FAILED_MODEL",
    "JOB_FAILED_IDENTITY",
    "JOB_FAILED_SAFETY",
    "RATE_LIMITED",
    "Default: 60 req/min user; job create 10/min; stricter on generate",
    "Pagination: cursor opaque",
    "Versioning: /v1 freeze; breaking → /v2",
])

print("Generated 06-11")
