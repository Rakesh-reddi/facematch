#!/usr/bin/env python3
"""Generate ProjectDocs folders 01–05."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from generate_projectdocs import doc, write, ROOT  # noqa: E402

# ========== 01_Business ==========
write("01_Business/00_README.md", "Business Documentation Index", """## Purpose
Business model, monetization, GTM, KPIs, and compliance risks for Face Match AI.

## Documents
| File | Topic |
|------|-------|
| 01_Business_Model.md | How the business creates value |
| 02_Monetization.md | Credits, subscriptions, IAP |
| 03_Go_To_Market.md | India-first launch |
| 04_Success_Metrics_KPI.md | North-star and guardrail metrics |
| 05_Risks_and_Compliance_Business.md | Business/legal risks |

## Assumptions
- Freemium + credits + subscription (recommended default)
- India-first; English UI v1
""")

write(
    "01_Business/01_Business_Model.md",
    "Business Model",
    doc(
        purpose="Describe how Face Match AI creates, delivers, and captures value as a consumer face edit/gen app.",
        background="Category winners monetize via subscriptions and consumable credits around AI photo jobs. Face Match AI sells delightful, identity-preserving face outcomes—not raw GPU access.",
        goals=["Clarify value proposition", "Define cost drivers (GPU, CDN, acquisition)", "Align eng metering with revenue"],
        scope_in=["B2C mobile app business model"],
        scope_out=["B2B API marketplace in MVP"],
        requirements=["Model must fund GPU inference sustainably", "Must support App Store / Play billing"],
        functional=[
            "Value prop: fast identity-preserving enhance/beautify/restyle/generate",
            "Channels: App Store, Play Store, organic social, influencer seeding",
            "Revenue: IAP credit packs + weekly/yearly subscriptions",
            "Cost structure: GPU inference, storage/CDN, auth, acquisition, support",
            "Key resources: Model Router, eval harness, mobile UX, brand trust",
        ],
        nfr=["Unit economics tracked per successful export", "Gross margin target documented as ASSUMPTION until finance model validated"],
        architecture="Client → API → Jobs → GPU → Credits ledger → RevenueCat entitlements.",
        decisions=["No ads in MVP (hurts premium creative positioning)", "Credits for variable GPU costs; sub for entitlements"],
        tradeoffs=["Ads increase short-term revenue but degrade trust for face apps"],
        dependencies=["02_Monetization.md", "../03_Research/06_Monetization_Modeling.md"],
        flows="Acquire → Activate first enhance → Convert to credits/sub → Retain via templates/history → Share loop",
        examples=["Free daily enhance trial → paywall on HD export → weekly sub"],
        edge_cases=["Refunds after failed jobs must auto-restore credits"],
        acceptance=["Finance can compute cost-per-job by JobType"],
        future=["Creator tier; web companion later"],
        references=["Category patterns Remini/FaceApp/Lensa monetization (VALIDATE)"],
        related=["02_Monetization.md", "04_Success_Metrics_KPI.md"],
        open_q=["Exact price points INR/USD", "Whether lifetime packs are offered"],
    ),
)

write(
    "01_Business/02_Monetization.md",
    "Monetization",
    doc(
        purpose="Specify credit and subscription monetization for face AI jobs.",
        background="Generative face jobs have variable GPU cost. Credits meter usage; subscriptions improve retention and unlock entitlements (HD, no watermark, priority).",
        goals=["Define wallet, packs, subscription perks", "Map JobType → credit cost tiers"],
        scope_in=["Mobile IAP via RevenueCat", "Credit ledger rules"],
        scope_out=["Stripe web checkout in MVP"],
        requirements=["Idempotent credit debit/credit", "Show cost before job start", "Failed/safe-blocked jobs refund"],
        functional=[
            "Wallet balance integer credits",
            "ASSUMPTION starter costs: enhance=1, beautify=1, restyle=3, generate=5 (VALIDATE vs GPU)",
            "Free daily allowance (ASSUMPTION: 1 enhance/day) with watermark or limited res",
            "Subscription entitlements: remove watermark, HD export, priority queue, monthly credit stipend",
            "Credit packs via App Store / Play",
            "Promo codes / referral credits (post-MVP ok to stub)",
        ],
        nfr=["Ledger immutable append-only", "Balance never negative", "p99 wallet update < 100ms"],
        architecture="RevenueCat webhook → NestJS billing module → Postgres wallet + ledger; jobs check entitlement + reserve credits.",
        decisions=["Soft-reserve credits at job create; finalize on success; release on failure", "RevenueCat as source of sub truth"],
        tradeoffs=["Complex reserve vs simple debit-on-start; reserve chosen for fairness"],
        dependencies=["../08_Backend/04_Billing_Credits.md", "../11_APIs/05_Credits_Billing_APIs.md"],
        flows="```mermaid\nsequenceDiagram\n  participant U as User\n  participant A as API\n  participant W as Wallet\n  participant Q as Queue\n  U->>A: StartJob(restyle)\n  A->>W: Reserve(3)\n  A->>Q: Enqueue\n  Q-->>A: Success\n  A->>W: Capture(3)\n```",
        examples=["User with 2 credits cannot start generate (5); paywall shown"],
        edge_cases=["Duplicate webhook; partial GPU failure; chargeback"],
        acceptance=["No job completes without matching ledger entry or entitlement waiver"],
        future=["Dynamic pricing by model tier", "Regional pricing experiments"],
        references=["RevenueCat docs", "StoreKit / Play Billing policies"],
        related=["01_Business_Model.md", "../02_Product/10_PRD_Credits_Paywall.md"],
        open_q=["Final credit costs and pack SKUs"],
    ),
)

write(
    "01_Business/03_Go_To_Market.md",
    "Go To Market",
    doc(
        purpose="Define India-first GTM for Face Match AI.",
        background="India has large smartphone creative usage and WhatsApp/Instagram sharing culture. ASSUMPTION: English-first UI with India pricing sensitivity.",
        goals=["Launch path to first 10k actives (target ASSUMPTION)", "Position vs Remini/FaceApp-class apps"],
        scope_in=["Soft launch, ASO, influencer, share loops"],
        scope_out=["TV/brand campaigns", "China market"],
        requirements=["ASO screenshots show before/after enhance", "Share sheet with branded watermark for free tier"],
        functional=[
            "Soft launch: internal → closed beta → India Play/App Store",
            "ASO keywords: photo enhancer, face editor, AI portrait (VALIDATE)",
            "Seed creators for restyle packs",
            "Referral: grant credits for installs (post-MVP stub ok)",
            "Positioning: identity-preserving AI face studio",
        ],
        nfr=["Crash-free > 99.5% before open launch", "Privacy policy + DPDP notices live"],
        architecture="Analytics (PostHog/Amplitude) events power GTM funnels.",
        decisions=["Play Store first if Android-heavy cohort confirmed; dual launch preferred"],
        tradeoffs=["Global launch day-one increases support/compliance load"],
        dependencies=["04_Success_Metrics_KPI.md", "../17_Roadmap/01_Phased_Roadmap.md"],
        flows="Beta → Measure enhance completion → Tune credits → Influencer → Paid UA experiments",
        examples=["WhatsApp status share of enhance before/after"],
        edge_cases=["Store rejection for generative labeling → follow SOP"],
        acceptance=["GTM checklist signed in 19_Checklists launch doc"],
        future=["Hinglish localization", "SEA expansion"],
        references=["ASSUMPTION market sizing in 03_Research"],
        related=["../03_Research/01_Market_Analysis.md", "../05_UI/05_Export_Share_UI.md"],
        open_q=["UA budget", "Influencer partners"],
    ),
)

write(
    "01_Business/04_Success_Metrics_KPI.md",
    "Success Metrics and KPIs",
    doc(
        purpose="Define product and business KPIs for Face Match AI.",
        background="Creative AI apps die on activation latency, identity complaints, and paywall conversion. Metrics must cover quality, not only growth.",
        goals=["North-star + input metrics + guardrails"],
        scope_in=["Product analytics, AI quality, unit economics signals"],
        scope_out=["Full financial accounting system"],
        requirements=["Instrument events in mobile + API", "Weekly KPI review"],
        functional=[
            "North-star: Weekly Successful Exports (WSE)",
            "Activation: % new users completing first enhance ≤ 24h",
            "Latency: enhance p50 < 8s, p95 < 20s (cloud path)",
            "Identity: % jobs passing identity threshold",
            "Safety: block rate + false positive sample review",
            "Monetization: trial→paid, credit attach rate, ARPU",
            "Retention: D1/D7/D30",
            "Reliability: job success rate, crash-free sessions",
            "Cost: GPU$ / successful export",
        ],
        nfr=["Event schema versioned", "PII minimized in analytics"],
        architecture="Flutter events + backend job metrics → PostHog/Amplitude + Grafana.",
        decisions=["Optimize for export completion over raw generations started"],
        tradeoffs=["Vanity DAU without export is insufficient"],
        dependencies=["../13_DevOps/03_Observability.md", "../14_Testing/02_AI_Eval_Harness.md"],
        flows="Event emit → warehouse/analytics → dashboard → roadmap decisions",
        examples=["Drop in identity pass rate triggers model rollback SOP"],
        edge_cases=["Users exporting without share still count as WSE"],
        acceptance=["Dashboards exist before open launch"],
        future=["Creator cohort metrics"],
        references=["Amplitude/PostHog taxonomy best practices"],
        related=["05_Risks_and_Compliance_Business.md", "../17_Roadmap/02_Milestones_Dependencies.md"],
        open_q=["Exact numeric targets for conversion (VALIDATE)"],
    ),
)

write(
    "01_Business/05_Risks_and_Compliance_Business.md",
    "Business Risks and Compliance",
    doc(
        purpose="Document business, legal, and compliance risks for a face AI consumer app.",
        background="Face imagery is sensitive personal data under India DPDP and GDPR. Generative face tools attract deepfake and misuse concerns and strict store policies.",
        goals=["List risks, owners, mitigations", "Link to security/privacy engineering docs"],
        scope_in=["Business/legal/compliance risk register"],
        scope_out=["Detailed threat model (see 12_Security)"],
        requirements=["DPDP + GDPR-ready notices and deletion", "Age gate ASSUMPTION 18+ for generative features"],
        functional=[
            "Risk: deepfake misuse → guardrails, abuse reporting, retention limits",
            "Risk: identity failure → refunds/churn → eval gates",
            "Risk: GPU cost spike → credits + autoscaling caps",
            "Risk: store rejection → AI disclosure, labeling",
            "Risk: privacy regulator inquiry → DPIA-like docs, DPO contact ASSUMPTION",
            "Risk: payment chargebacks → RevenueCat + ledger audit",
        ],
        nfr=["Risk register reviewed quarterly"],
        architecture="Compliance requirements flow into retention jobs, consent UX, and security controls.",
        decisions=["Default short media retention; user can delete project anytime"],
        tradeoffs=["Longer retention helps redo/export history but increases risk"],
        dependencies=["../12_Security/02_Data_Privacy_DPDP_GDPR.md", "../18_SOP/03_Content_Abuse.md"],
        flows="Incident → severity → legal/eng → user notification if required",
        examples=["User requests account deletion → erase media + anonymize ledger"],
        edge_cases=["Lawful preservation holds vs deletion requests"],
        acceptance=["Privacy policy and in-app consents shipped before launch"],
        future=["Formal DPIA with counsel"],
        references=["India DPDP Act (high-level)", "GDPR biometric guidance (high-level)"],
        related=["04_Success_Metrics_KPI.md", "../19_Checklists/03_Security_Privacy_Checklist.md"],
        open_q=["Legal entity jurisdiction", "DPO appointment"],
    ),
)

# ========== 02_Product ==========
write("02_Product/00_README.md", "Product Documentation Index", """## Purpose
Product vision, personas, journeys, feature catalog, MVP scope, and PRDs for Face Match AI face edit/gen features.

## Documents
See Phase 1 index: vision, personas, journeys, catalog, MVP, PRDs (enhance/beautify/restyle/generate/credits), non-goals.
""")

for fname, title, purpose, feature in [
    ("01_Product_Vision.md", "Product Vision", "Describe the product vision for Face Match AI as a consumer face studio.", "Face enhance, beautify, restyle, portrait generation with identity fidelity."),
    ("02_Personas.md", "Personas", "Define primary personas driving MVP prioritization.", "Everyday enhancer, style seeker, creator/light pro."),
]:
    write(
        f"02_Product/{fname}",
        title,
        doc(
            purpose=purpose,
            background="Personas and vision are ASSUMPTIONS until UX research in 03_Research is validated.",
            goals=["Align roadmap to real user jobs", "Prevent feature sprawl"],
            scope_in=[feature],
            scope_out=["B2B KYC users", "Surveillance operators"],
            requirements=["Each persona maps to journeys and PRDs"],
            functional=[
                "Everyday enhancer: one-tap enhance, fast, cheap credits",
                "Style seeker: restyle packs, social export",
                "Creator: HD, history, batch later",
            ] if "Personas" in title else [
                "Product vision: mobile AI face studio for identity-preserving edit and generation",
                "Differentiate on fidelity, latency, safety, honest credits",
            ],
            nfr=["Vision stable; personas revisable after research"],
            architecture="Vision → personas → journeys → PRDs → eng specs.",
            decisions=["MVP optimizes Everyday enhancer first"],
            tradeoffs=["Creator batch deferred"],
            dependencies=["../00_Project_Overview/01_Vision_and_Mission.md"],
            flows="Persona selects job type → completes export → retention loop",
            examples=["Enhancer restores old photo in <8s p50"],
            edge_cases=["Teen users: age gate for generative"],
            acceptance=["PM sign-off on persona priority"],
            future=["Kids mode non-generative enhance-only"],
            references=["03_Research UX synthesis"],
            related=["03_User_Journeys.md", "05_MVP_Scope.md"],
            open_q=["Persona mix % in India launch"],
        ),
    )

write(
    "02_Product/03_User_Journeys.md",
    "User Journeys",
    doc(
        purpose="Document critical user journeys for Face Match AI.",
        background="Core loop is import → detect face → choose tool → wait → compare → export/share → optional paywall.",
        goals=["Specify happy paths and failure paths for MVP"],
        scope_in=["Enhance, beautify, restyle, generate, purchase credits"],
        scope_out=["Social feed browsing"],
        requirements=["Each journey has analytics events", "Error states defined in UX"],
        functional=[
            "J1 First enhance activation",
            "J2 Beautify adjust intensity",
            "J3 Restyle pick template",
            "J4 Portrait generate from selfie + style",
            "J5 Paywall purchase credits/sub",
            "J6 Re-open history and re-export",
            "J7 Delete project / account",
        ],
        nfr=["J1 completable on mid-tier Android on India 4G"],
        architecture="Journeys implemented as Flutter features calling Jobs API.",
        decisions=["Before/after slider mandatory on result screen"],
        tradeoffs=["Fewer adjustable sliders in MVP for speed"],
        dependencies=["../04_UX/03_Flows_Enhance.md", "../04_UX/04_Flows_Generate.md"],
        flows="```mermaid\nflowchart TD\n  start[OpenApp] --> import[ImportOrCapture]\n  import --> detect[OnDeviceFaceDetect]\n  detect --> tool[SelectTool]\n  tool --> job[CreateJob]\n  job --> wait[ProgressUI]\n  wait --> result[BeforeAfter]\n  result --> export[ExportShare]\n  export --> pay{Paywall?}\n```",
        examples=["Cold start to first enhance export"],
        edge_cases=["No face found", "Multiple faces", "Job timeout", "Insufficient credits"],
        acceptance=["Usability test: 5/5 enhancers complete J1 without help (VALIDATE)"],
        future=["Batch journey for creators"],
        references=["UX flows folder"],
        related=["04_Feature_Catalog.md", "../04_UX/01_UX_Principles.md"],
        open_q=["Whether camera capture is MVP or gallery-only"],
    ),
)

write(
    "02_Product/04_Feature_Catalog.md",
    "Feature Catalog",
    doc(
        purpose="Enumerate Face Match AI features with status and owners.",
        background="Catalog prevents undocumented features and clarifies MVP vs later.",
        goals=["Complete feature inventory", "Traceability to PRDs/APIs"],
        scope_in=["All product features through roadmap horizon"],
        scope_out=["Internal admin tools detail (stub ok)"],
        requirements=["Each feature has ID, status, PRD link"],
        functional=[
            "F-AUTH Auth (email/social/Apple/Google)",
            "F-MED Media import/capture + presigned upload",
            "F-DET On-device face detect/align + primary face select",
            "F-ENH Enhance/restore",
            "F-BEA Beautify/retouch",
            "F-STY Restyle packs",
            "F-GEN Portrait generation",
            "F-JOB Job status, push, poll",
            "F-CMP Before/after compare",
            "F-EXP Export HD/share",
            "F-WAL Credits wallet + paywall",
            "F-SUB Subscriptions via RevenueCat",
            "F-HIS Project history",
            "F-DEL Delete media/account",
            "F-SAF Safety blocks + report",
            "F-SET Settings, privacy, language",
            "F-ONB Onboarding + age gate",
            "Later: F-BAT batch, F-SOC social feed, F-MATCH face match search (explicit non-MVP)",
        ],
        nfr=["Feature flags per risky AI feature"],
        architecture="Features map to Flutter modules + Nest domains + AI pipelines.",
        decisions=["F-MATCH excluded from MVP despite brand name"],
        tradeoffs=["Brand/name tension documented as open question"],
        dependencies=["05_MVP_Scope.md", "PRD files"],
        flows="Catalog → MVP cutline → roadmap phases",
        examples=["F-ENH billed 1 credit ASSUMPTION"],
        edge_cases=["Feature disabled remotely via flag"],
        acceptance=["No shipped UI without catalog ID"],
        future=["Admin moderation console features"],
        references=["Phase 1 feature clusters"],
        related=["05_MVP_Scope.md", "11_Non_Goals.md"],
        open_q=["Camera capture MVP yes/no"],
    ),
)

write(
    "02_Product/05_MVP_Scope.md",
    "MVP Scope",
    doc(
        purpose="Define what ships in Face Match AI MVP.",
        background="MVP must prove enhance delight + monetization + safe generation path without boiling the ocean.",
        goals=["Clear cutline", "Engineering estimable scope"],
        scope_in=[
            "iOS + Android Flutter app",
            "Auth, upload, enhance, beautify, restyle (limited packs), generate (limited styles)",
            "Credits + one sub tier",
            "History, export, basic safety",
            "AWS staging + prod",
        ],
        scope_out=[
            "Face search/match DB",
            "Social network",
            "Web app",
            "Custom model training platform",
            "Batch API",
            "Many languages",
        ],
        requirements=["Meet enhance latency targets on staging", "Privacy policy + deletion"],
        functional=["Must include F-ENH, F-BEA, F-STY(limited), F-GEN(limited), F-WAL, F-EXP"],
        nfr=["Crash-free 99.5%", "Job success ≥ 98% for enhance on golden set"],
        architecture="MVP deploys Nest API, Redis jobs, Python GPU workers (or commercial Model Router), Postgres, S3.",
        decisions=["Start Model Router on commercial APIs; self-host path documented"],
        tradeoffs=["Fewer restyle packs at launch"],
        dependencies=["../17_Roadmap/01_Phased_Roadmap.md"],
        flows="Milestone M0 scaffold → M1 enhance → M2 beautify/restyle → M3 generate/paywall → M4 launch",
        examples=["Beta: enhance + credits only for week 1"],
        edge_cases=["GPU provider outage → degrade to enhance-only message"],
        acceptance=["Launch checklist complete"],
        future=["Post-MVP: batch, more languages, self-host GPUs"],
        references=["Phase 1 MVP clusters"],
        related=["04_Feature_Catalog.md", "11_Non_Goals.md"],
        open_q=["Exact pack count at launch"],
    ),
)

def prd(job: str, fname: str, credits: str, details: list[str]) -> None:
    write(
        f"02_Product/{fname}",
        f"PRD — {job}",
        doc(
            purpose=f"Product requirements for the {job} feature.",
            background=f"{job} is a core Face Match AI job type in the consumer face studio.",
            goals=[f"Ship delightful {job} with identity preservation", "Meter credits fairly"],
            scope_in=[f"{job} mobile UX + API + AI pipeline"],
            scope_out=["Unrelated job types"],
            requirements=["Primary face required", "Safety pre-check", "Before/after result"],
            functional=details + [
                f"Credit cost ASSUMPTION: {credits}",
                "Show ETA and progress",
                "Refund credits on system failure or safety block after reserve",
            ],
            nfr=["Identity pass threshold per AI eval", "Timeout with friendly retry"],
            architecture=f"Flutter → POST /v1/jobs {{type:{job.lower()}}} → queue → Model Router → S3 result → push/poll.",
            decisions=["Async jobs only for cloud path", "On-device preview optional where applicable"],
            tradeoffs=["Quality vs latency resolution ladder"],
            dependencies=["../10_AI/02_Workflows_Pipelines.md", "../11_APIs/04_Job_APIs.md"],
            flows=f"Select {job} → confirm cost → upload if needed → wait → compare → export",
            examples=[f"User runs {job} on selfie and shares"],
            edge_cases=["No face", "Low light", "Multi-face", "NSFW block"],
            acceptance=[f"Golden-set pass rate meets AI eval for {job}", "Paywall when insufficient credits"],
            future=["Advanced controls / intensity sliders"],
            references=["Competitor UX patterns (VALIDATE)"],
            related=["05_MVP_Scope.md", "10_PRD_Credits_Paywall.md"],
            open_q=["Final intensity controls for MVP"],
        ),
    )

prd("Enhance", "06_PRD_Enhance.md", "1 credit", [
    "Restore/denoise/sharpen/upscale face photos",
    "Support old/scanned photos best-effort",
    "Default one-tap; optional strength",
])
prd("Beautify", "07_PRD_Beautify.md", "1 credit", [
    "Skin smooth, teeth whiten, eye brighten, light makeup",
    "Preserve identity and skin texture realism",
    "Intensity slider 0–100",
])
prd("Restyle", "08_PRD_Restyle.md", "3 credits", [
    "Apply curated style packs to face portrait",
    "Packs versioned; kill switch per pack",
    "Reject styles failing identity eval",
])
prd("Portrait Generation", "09_PRD_Portrait_Generation.md", "5 credits", [
    "Generate portrait from face reference + style/prompt",
    "Prompt optional; templates preferred in MVP",
    "Label AI-generated content in export metadata/UI",
])

write(
    "02_Product/10_PRD_Credits_Paywall.md",
    "PRD — Credits and Paywall",
    doc(
        purpose="Requirements for wallet, paywall, and subscription UX/behavior.",
        background="Honest credits are a product principle. Users must see cost before AI jobs.",
        goals=["Maximize fair conversion", "Minimize surprise debit complaints"],
        scope_in=["Paywall UI", "Wallet", "RevenueCat integration requirements"],
        scope_out=["Web payments"],
        requirements=["Cost visible pre-job", "Restore purchases", "Manage subscription link"],
        functional=[
            "Display balance in app bar",
            "Pre-job confirmation sheet with credit cost",
            "Paywall offers packs + weekly/yearly sub",
            "Free tier watermark / limited resolution ASSUMPTION",
            "Insufficient credits hard-block with CTA",
        ],
        nfr=["IAP purchase success tracked", "Webhook processing idempotent"],
        architecture="Flutter RevenueCat SDK ↔ RevenueCat ↔ Billing webhooks ↔ Wallet.",
        decisions=["Do not hide credit costs in fine print"],
        tradeoffs=["Hard paywall may reduce virality; soft watermark chosen for free enhance"],
        dependencies=["../01_Business/02_Monetization.md", "../08_Backend/04_Billing_Credits.md"],
        flows="Job CTA → cost sheet → purchase or continue → job",
        examples=["Restyle costs 3; user has 1 → paywall"],
        edge_cases=["Pending purchase", "Offline purchase restore"],
        acceptance=["Store review account can test IAP", "Ledger matches RevenueCat grants"],
        future=["Promotional trials experimentation framework"],
        references=["Apple/Google IAP guidelines"],
        related=["05_MVP_Scope.md", "../05_UI/05_Export_Share_UI.md"],
        open_q=["SKU list and regional pricing"],
    ),
)

write(
    "02_Product/11_Non_Goals.md",
    "Non-Goals",
    doc(
        purpose="Explicitly list what Face Match AI will not build in MVP / near term.",
        background="Brand name includes 'Match' but product focus is consumer edit/gen. Non-goals prevent scope hijack.",
        goals=["Protect MVP timeline", "Document deferred ideas"],
        scope_in=["Non-goals for MVP and Phase 2 boundary"],
        scope_out=["Never-ever absolute bans without legal review"],
        requirements=["Non-goals reviewed each roadmap quarter"],
        functional=[
            "No face search / people matching database",
            "No B2B KYC / biometric auth product",
            "No social network feed in MVP",
            "No unrestricted deepfake of arbitrary people without reference consent UX",
            "No desktop-first suite",
            "No training-your-own-LoRA consumer studio in MVP",
            "No ads-heavy free tier in MVP",
        ],
        nfr=["Changes to non-goals require product principle review"],
        architecture="Architecture omits vector face search at web scale by design for MVP.",
        decisions=["Defer F-MATCH indefinitely until separate ethical/legal review"],
        tradeoffs=["Leaving match out may confuse brand; consider rename"],
        dependencies=["04_Feature_Catalog.md", "../00_Project_Overview/03_Product_Principles.md"],
        flows="Feature request → non-goals check → reject/defer",
        examples=["Police/gov face lookup requests are out of product scope"],
        edge_cases=["Enterprise inbound interest → separate product line discussion"],
        acceptance=["Engineering can cite this doc to refuse scope creep"],
        future=["Revisit match only with explicit re-charter"],
        references=["Phase 1 explicit out-of-MVP list"],
        related=["05_MVP_Scope.md", "../12_Security/01_Threat_Model.md"],
        open_q=["Brand rename to reduce match confusion"],
    ),
)

# ========== 03_Research ==========
write("03_Research/00_README.md", "Research Index", """## Purpose
Research foundation for Face Match AI. **No fabricated proprietary studies.** Figures marked ASSUMPTION / VALIDATE.

## Important
Engineering may proceed on recommended defaults, but freeze pricing/TAM claims only after validation backlog items close.
""")

research_files = [
    ("01_Market_Analysis.md", "Market Analysis", "Consumer AI photo/face editing market context for India-first launch."),
    ("02_Competitor_Analysis.md", "Competitor Analysis", "Remini, FaceApp, Lensa, YouCam, PhotoRoom-class comparison focused on face workflows."),
    ("03_User_Review_Mining.md", "User Review Mining", "Synthesize public review themes: quality, identity, credits, latency, privacy."),
    ("04_UX_Research_Synthesis.md", "UX Research Synthesis", "ASSUMED UX insights pending primary research; list methods to validate."),
    ("05_Pricing_Analysis.md", "Pricing Analysis", "Category pricing patterns for subs/credits; no invented exact competitor prices as facts."),
    ("06_Monetization_Modeling.md", "Monetization Modeling", "Unit economics model structure: GPU cost, credits, conversion assumptions."),
    ("07_AI_Architecture_Research.md", "AI Architecture Research", "Hybrid on-device + cloud; Model Router; identity preservation literature pointers."),
    ("08_TAM_SAM_SOM.md", "TAM SAM SOM", "Framework for market sizing with placeholders marked VALIDATE—do not treat as audited finance."),
    ("09_Financial_Modeling.md", "Financial Modeling", "Cost drivers and scenario planning template for face AI jobs."),
    ("10_SWOT.md", "SWOT", "Strengths, weaknesses, opportunities, threats for Face Match AI."),
    ("11_Product_Roadmap_Research.md", "Product Roadmap Research", "Research-backed sequencing: enhance → beautify → restyle → generate."),
    ("12_Assumptions_Validation_Backlog.md", "Assumptions Validation Backlog", "Track every ASSUMPTION to a validation method and owner."),
]

for fname, title, purpose in research_files:
    extra = []
    if "Assumptions" in title:
        extra = [
            "A1 India-first — validate with launch metrics",
            "A2 Credit costs 1/1/3/5 — validate vs GPU$",
            "A3 Enhance p50 <8s — validate load test",
            "A4 English-only v1 — validate support tickets",
            "A5 Age 18+ generative — validate legal",
            "A6 Retention window short (e.g. 30 days) — validate UX complaints",
            "A7 Commercial Model Router first — validate quality/cost",
            "A8 Flutter stack — validate perf on low-end Android",
        ]
    write(
        f"03_Research/{fname}",
        title,
        doc(
            purpose=purpose,
            background="Comprehensive proprietary research was not provided. This document captures category knowledge, structured hypotheses, and validation plans. Do not present ASSUMPTION numbers as measured facts.",
            goals=["Inform TDRs and PRDs", "Separate known patterns from unknowns"],
            scope_in=["Face edit/gen consumer apps", "India-first lens where relevant"],
            scope_out=["Fabricated survey statistics", "Confidential competitor financials"],
            requirements=["Tag ASSUMPTION and VALIDATE", "Cite public sources where used"],
            functional=extra or [
                "Summarize qualitative market/competitor/UX/AI findings",
                "List implications for Face Match AI MVP",
                "List validation experiments",
            ],
            nfr=["Update after each research sprint", "No silent overwriting of validated facts"],
            architecture="Research → Product principles/PRDs → Architecture TDRs → Roadmap.",
            decisions=["Proceed with AWS hybrid freemium defaults while validation pending"],
            tradeoffs=["Speed to blueprint vs waiting for primary research"],
            dependencies=["../01_Business/", "../02_Product/", "12_Assumptions_Validation_Backlog.md"],
            flows="Hypothesis → experiment → accept/reject → update PRD/TDR",
            examples=["Validate credit cost by measuring GPU$ for 1000 restyle jobs"],
            edge_cases=["Conflicting competitor signals → prefer user review pain themes"],
            acceptance=["Each ASSUMPTION has owner + method in backlog"],
            future=["Replace placeholders with primary research"],
            references=["Public app store pages", "Public ML papers on face identity (e.g. ArcFace)"],
            related=["../00_Project_Overview/02_Problem_Statement.md", "../17_Roadmap/01_Phased_Roadmap.md"],
            open_q=["Access to any existing internal research decks"],
        ),
    )

# ========== 04_UX ==========
write("04_UX/00_README.md", "UX Documentation Index", """## Purpose
UX principles, IA, flows, accessibility, and safety UX for Face Match AI.
""")

ux_docs = [
    ("01_UX_Principles.md", "UX Principles", "Face-first preview, honest waiting, honest credits, reversible compares."),
    ("02_Information_Architecture.md", "Information Architecture", "Home tools, project editor, history, wallet, settings."),
    ("03_Flows_Enhance.md", "Enhance Flows", "Gallery/camera → detect → enhance → before/after → export."),
    ("04_Flows_Generate.md", "Generate Flows", "Reference face → style/prompt → generate → safety → export labeling."),
    ("05_Empty_Error_States.md", "Empty and Error States", "No face, multi-face, timeout, safety block, offline cloud."),
    ("06_Accessibility.md", "Accessibility", "Dynamic type, contrast, screen reader labels for editor controls."),
    ("07_Content_Safety_UX.md", "Content Safety UX", "Age gate, blocks, appeals/report, AI-generated labeling."),
]
for fname, title, blurb in ux_docs:
    write(
        f"04_UX/{fname}",
        title,
        doc(
            purpose=f"Specify UX for: {blurb}",
            background="Face AI UX fails when progress is opaque, results uncanny, or safety blocks feel arbitrary.",
            goals=["Reduce time-to-first delight", "Build trust around face data and credits"],
            scope_in=["Mobile UX patterns for MVP"],
            scope_out=["Desktop UX"],
            requirements=["Follow product principles", "Match UI screen inventory"],
            functional=[blurb, "Analytics events on each critical step", "Error copy actionable"],
            nfr=["Usable one-handed on common Android sizes", "WCAG-oriented contrast where feasible"],
            architecture="Flutter screens per IA nodes; shared ResultCompare component.",
            decisions=["Always show credit cost before run", "Always offer before/after"],
            tradeoffs=["Fewer pro controls in MVP"],
            dependencies=["../02_Product/03_User_Journeys.md", "../05_UI/02_Mobile_Screens_Inventory.md"],
            flows="See mermaid in product journeys; this doc details microcopy and states.",
            examples=["No face detected → crop/retry guidance"],
            edge_cases=["Partial connectivity mid-job", "Push disabled → poll fallback"],
            acceptance=["UX review checklist signed"],
            future=["Advanced editor gestures"],
            references=["Platform HIG / Material guidance"],
            related=["../05_UI/01_Design_System.md", "../10_AI/06_Safety_Guardrails_Eval.md"],
            open_q=["Exact microcopy tone"],
        ),
    )

# ========== 05_UI ==========
write("05_UI/00_README.md", "UI Documentation Index", """## Purpose
UI design system, screens, components, motion, and export/share UI for Face Match AI.
""")

ui_docs = [
    ("01_Design_System.md", "Design System", "Visual direction: expressive typography, atmospheric backgrounds, face imagery as hero—not generic purple SaaS. Avoid cream/serif terracotta cliché and purple-glow AI clichés."),
    ("02_Mobile_Screens_Inventory.md", "Mobile Screens Inventory", "Onboarding, home, editor, styles, result, wallet, settings, paywall."),
    ("03_Component_Library.md", "Component Library", "Buttons, credit chip, before/after slider, job progress, style cards as interaction containers."),
    ("04_Motion_Guidelines.md", "Motion Guidelines", "2–3 intentional motions: result reveal, compare slider affordance, job progress pulse—no noisy confetti."),
    ("05_Export_Share_UI.md", "Export and Share UI", "Resolution picker, watermark rules, share sheet, AI label."),
]
for fname, title, blurb in ui_docs:
    write(
        f"05_UI/{fname}",
        title,
        doc(
            purpose=f"UI specification: {blurb}",
            background="UI must make the face result the hero and keep paywall/credits clear without dashboard clutter.",
            goals=["Consistent Flutter implementation", "Brand-first first viewport on marketing surfaces"],
            scope_in=["Mobile app UI MVP"],
            scope_out=["Marketing website full redesign (separate)"],
            requirements=["Map components to Flutter widgets", "Support dark/light only if brand requires—do not default to purple dark glow"],
            functional=[blurb],
            nfr=["60fps interactions on mid-tier devices for slider", "Assets optimized"],
            architecture="Design tokens → Flutter theme → feature widgets.",
            decisions=["Cards only for interactive style selection", "No card soup in hero/result"],
            tradeoffs=["Custom brand fonts vs system—prefer purposeful licensed fonts"],
            dependencies=["../04_UX/", "../09_Frontend/01_Flutter_Architecture.md"],
            flows="Screen inventory → components → build",
            examples=["Result screen: full-bleed face, slider, export CTA, credit balance"],
            edge_cases=["Very long style names", "RTL later"],
            acceptance=["Design QA against inventory"],
            future=["Lottie branded loader tied to face detect"],
            references=["User frontend design rules in project principles"],
            related=["../04_UX/01_UX_Principles.md"],
            open_q=["Final brand colors/fonts"],
        ),
    )

print("Generated 01-05")
