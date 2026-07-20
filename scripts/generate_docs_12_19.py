#!/usr/bin/env python3
"""Generate ProjectDocs folders 12–19."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from generate_projectdocs import doc, write  # noqa: E402

# ========== 12_Security ==========
write("12_Security/00_README.md", "Security Index", """## Purpose
Threat model, DPDP/GDPR, biometric media handling, and app security for Face Match AI.
""")

for fname, title, funcs in [
    ("01_Threat_Model.md", "Threat Model", [
        "Assets: face images, auth tokens, credits, model prompts",
        "Actors: abusive users, account takeover, insider, supply chain",
        "STRIDE on upload, jobs, webhooks, S3, mobile client",
        "Deepfake misuse scenarios",
    ]),
    ("02_Data_Privacy_DPDP_GDPR.md", "Data Privacy DPDP GDPR", [
        "Lawful basis / consent for face processing",
        "Privacy notice in-app",
        "Data subject deletion",
        "Cross-border transfer notes for AWS regions",
        "Records of processing ASSUMPTION with counsel",
    ]),
    ("03_Biometric_Media_Handling.md", "Biometric Media Handling", [
        "Treat face photos as sensitive",
        "Encryption at rest S3 SSE-KMS",
        "Short retention + purge",
        "No embedding database for identity search in MVP",
        "Signed URLs short TTL",
        "Workers least privilege IAM",
    ]),
    ("04_App_Security.md", "App Security", [
        "Certificate pinning consideration",
        "Secure storage for tokens",
        "Jailbreak/root detection soft signals",
        "Webhook signature verification",
        "Dependency scanning",
        "Secrets in Secrets Manager not git",
    ]),
]:
    write(
        f"12_Security/{fname}",
        title,
        doc(
            purpose=f"Security documentation: {title}.",
            background="Face AI apps are high-value targets and high-regulatory risk.",
            goals=["Reduce breach and misuse risk", "Enable store/compliance review"],
            scope_in=["MVP security baseline"],
            scope_out=["Formal ISO certification project"],
            requirements=["TLS", "AuthZ checks", "Signed webhooks", "PII-safe logs"],
            functional=funcs,
            nfr=["Security review before launch", "Pentest ASSUMPTION pre-scale"],
            architecture="Zero trust between clients and services; IAM least privilege; private subnets for workers.",
            decisions=["No public S3 buckets", "Short-lived URLs"],
            tradeoffs=["Pinning vs operational flexibility"],
            dependencies=["../07_Database/04_Migrations_Retention_Audit.md", "../18_SOP/"],
            flows="Threat → control → test → monitor",
            examples=["Stolen JWT cannot list other users' jobs"],
            edge_cases=["Legal hold vs deletion"],
            acceptance=["Security/privacy checklist complete"],
            future=["Bug bounty"],
            references=["OWASP MASVS", "DPDP/GDPR high-level"],
            related=["../19_Checklists/03_Security_Privacy_Checklist.md"],
            open_q=["Primary AWS region for India residency preference"],
        ),
    )

# ========== 13_DevOps ==========
write("13_DevOps/00_README.md", "DevOps Index", """## Purpose
Environments, IaC, CI/CD, observability, GPU ops for Face Match AI.
""")

for fname, title, funcs in [
    ("01_Environments_IaC.md", "Environments and IaC", [
        "Envs: dev, staging, prod",
        "Terraform modules: network, rds, redis, ecs, s3, cdn, secrets, gpu",
        "State in S3+DynamoDB lock",
        "No prod changes without plan review",
    ]),
    ("02_CICD.md", "CI/CD", [
        "GitHub Actions: lint, test, build, docker, deploy staging",
        "Prod deploy manual approval",
        "Flutter build pipelines",
        "Mobile store upload separate release SOP",
    ]),
    ("03_Observability.md", "Observability", [
        "OTel traces/metrics/logs",
        "Grafana/Datadog dashboards: job latency, GPU util, credit errors",
        "Sentry for exceptions",
        "Alert on job fail rate and cost spikes",
    ]),
    ("04_GPU_Ops.md", "GPU Operations", [
        "Autoscaling policies",
        "Scale-to-zero where possible",
        "Model artifact versioning",
        "Canary model_key flags",
        "Runbook link to model rollback SOP",
    ]),
]:
    write(
        f"13_DevOps/{fname}",
        title,
        doc(
            purpose=f"DevOps: {title}.",
            background="GPU and media systems need cost-aware ops and strong deploy discipline.",
            goals=["Repeatable envs", "Safe deploys", "Visible SLOs"],
            scope_in=["AWS infra + CI"],
            scope_out=["Multi-cloud active-active"],
            requirements=["IaC for all prod resources", "Secrets not in CI logs"],
            functional=funcs,
            nfr=["Staging parity for AI path", "Deploy rollback < 15 min ASSUMPTION"],
            architecture="Terraform + GHA + ECS/ASG + observability stack.",
            decisions=["Terraform over CDK", "GHA over Circle"],
            tradeoffs=["Managed k8s deferred"],
            dependencies=["../06_System_Architecture/04_Deployment_Architecture.md"],
            flows="PR → CI → staging → approve → prod",
            examples=["Canary 5% traffic on new restyle model_key"],
            edge_cases=["GPU AMI bake failure", "Terraform drift"],
            acceptance=["Runbooks linked from alerts"],
            future=["GitOps"],
            references=["Terraform AWS modules"],
            related=["../18_SOP/02_Model_Rollback.md", "../18_SOP/04_Release_SOP.md"],
            open_q=["Datadog vs Grafana Cloud final vendor"],
        ),
    )

# ========== 14_Testing ==========
write("14_Testing/00_README.md", "Testing Index", """## Purpose
Test strategy, AI eval harness, and mobile E2E for Face Match AI.
""")

for fname, title, funcs in [
    ("01_Test_Strategy.md", "Test Strategy", [
        "Pyramid: unit > integration > e2e",
        "Contract tests for APIs",
        "Billing ledger property tests",
        "Load tests for job enqueue",
        "Privacy tests for authz",
    ]),
    ("02_AI_Eval_Harness.md", "AI Eval Harness", [
        "Golden face datasets (licensed)",
        "Metrics: identity cosine, aesthetic proxy, artifact flags, latency, cost",
        "Pass/fail gates per JobType",
        "Human review sampling UI",
        "Regression on model_key change",
    ]),
    ("03_Mobile_E2E.md", "Mobile E2E", [
        "Patrol/integration_test critical journeys",
        "Device matrix mid-tier Android + recent iOS",
        "Mock AI in CI; real AI nightly staging",
        "IAP sandbox tests",
    ]),
]:
    write(
        f"14_Testing/{fname}",
        title,
        doc(
            purpose=f"Testing: {title}.",
            background="Face quality regressions are product-breaking; credits bugs are trust-breaking.",
            goals=["Prevent bad model ships", "Protect wallet integrity"],
            scope_in=["Automated + eval harness"],
            scope_out=["Full crowd study platform"],
            requirements=["CI green required for merge on critical paths"],
            functional=funcs,
            nfr=["E2E flakiness < 2%", "Eval runtime budget documented"],
            architecture="Jest/Vitest for Nest; pytest for workers; Flutter tests; eval package in /ai/eval.",
            decisions=["No prod model enable without eval gate"],
            tradeoffs=["Real GPU tests costly — nightly"],
            dependencies=["../10_AI/06_Safety_Guardrails_Eval.md"],
            flows="Model candidate → eval → flag enable → canary → full",
            examples=["Identity fail rate > threshold blocks rollout"],
            edge_cases=["Dataset drift", "Flaky device farm"],
            acceptance=["Defined gates in roadmap milestones"],
            future=["Active learning for hard cases"],
            references=["ML test literature high-level"],
            related=["../15_Development/01_Engineering_Standards.md"],
            open_q=["Golden dataset licensing source"],
        ),
    )

# ========== 15_Development ==========
write("15_Development/00_README.md", "Development Index", """## Purpose
Engineering standards, repo folder structure, git/review/CI norms.
""")

write(
    "15_Development/01_Engineering_Standards.md",
    "Engineering Standards",
    doc(
        purpose="Coding and engineering standards for Face Match AI.",
        background="Standards keep Flutter/Nest/Python coherent under Cursor-assisted development.",
        goals=["SOLID/DRY/KISS/YAGNI applied pragmatically", "Security and logging defaults"],
        scope_in=["All application code once scaffolding starts"],
        scope_out=["Docs standards (see 00_Project_Overview)"],
        requirements=[
            "Feature-based folders",
            "Clean architecture boundaries",
            "Repository pattern for persistence",
            "No secrets in repo",
            "Structured logging with request/job ids — never image bytes",
            "Tests for billing and authz mandatory",
            "Accessibility labels on interactive UI",
            "Performance budgets for editor interactions",
        ],
        functional=["Naming: camelCase Dart, snake_case Python, camelCase TS vars, PascalCase types"],
        nfr=["Lint + typecheck enforced in CI"],
        architecture="Apply DDD lightly: modules mirror domains Projects/Jobs/Billing/Media.",
        decisions=["Prefer boring patterns over frameworks du jour"],
        tradeoffs=["Some duplication allowed over premature abstractions (YAGNI)"],
        dependencies=["02_Folder_Structure.md", "03_Git_Review_CI.md"],
        flows="Implement from ProjectDocs → PR checklist → review",
        examples=["JobService does not import Flutter; workers do not debit wallet directly without API contract"],
        edge_cases=["Hotfixes still require post-facto tests"],
        acceptance=["PR template references standards"],
        future=["API lint via Spectral"],
        references=["Clean Architecture", "OWASP"],
        related=["../16_Cursor/01_Cursor_Rules.md"],
        open_q=["Monorepo tool: pnpm+melos vs nx"],
    ),
)

write(
    "15_Development/02_Folder_Structure.md",
    "Folder Structure",
    doc(
        purpose="Recommended monorepo layout for Face Match AI implementation.",
        background="Docs live in ProjectDocs/; code will be added later per this structure.",
        goals=["Cursor-friendly discovery", "Clear AI/worker separation"],
        scope_in=["Target structure"],
        scope_out=["Implementing code now"],
        requirements=["Match feature-based architecture"],
        functional=[
            "/ProjectDocs — this blueprint",
            "/apps/mobile — Flutter",
            "/apps/api — NestJS",
            "/apps/worker-gpu — Python",
            "/apps/worker-cpu — Python/Node thumbnails",
            "/packages/shared-types — OpenAPI types",
            "/infra/terraform",
            "/.github/workflows",
            "/.cursor/rules",
        ],
        nfr=["Deep nesting avoided"],
        architecture="Apps + packages monorepo.",
        decisions=["Keep docs at ProjectDocs/ root for blueprint primacy"],
        tradeoffs=["Monorepo vs polyrepo — monorepo for early team"],
        dependencies=["01_Engineering_Standards.md"],
        flows="Generate code into apps/* following docs",
        examples=["apps/mobile/lib/features/enhance/"],
        edge_cases=["Do not commit model weights large files — use artifact store"],
        acceptance=["README pointers after scaffold"],
        future=["packages/ui_kit"],
        references=["Melos/pnpm workspaces"],
        related=["../09_Frontend/01_Flutter_Architecture.md", "../08_Backend/01_Backend_Architecture.md"],
        open_q=["Exact package manager set"],
    ),
)

write(
    "15_Development/03_Git_Review_CI.md",
    "Git Review CI",
    doc(
        purpose="Branching, commits, reviews, CI gates.",
        background="AI-assisted commits need strong review on billing, authz, and model changes.",
        goals=["Safe mainline", "Traceable history"],
        scope_in=["GitHub flow"],
        scope_out=["GitLab"],
        requirements=[
            "Branch: main, develop optional, feature/* fix/*",
            "Conventional commits: feat/fix/docs/chore/refactor/test",
            "PR required; 1 reviewer minimum; 2 for billing/security/AI model",
            "CI must pass",
            "No --no-verify unless emergency + documented",
        ],
        functional=["CODEOWNERS for /apps/api/src/billing and /apps/worker-gpu"],
        nfr=["PR descriptions link ProjectDocs section"],
        architecture="GitHub Actions as CI system of record.",
        decisions=["Squash merge preferred"],
        tradeoffs=["Speed vs review depth on AI changes — require eval note"],
        dependencies=["../13_DevOps/02_CICD.md", "../16_Cursor/"],
        flows="branch → PR → CI → review → merge → deploy staging",
        examples=["feat(jobs): reserve credits before enqueue"],
        edge_cases=["Revert plan for model flag"],
        acceptance=["Branch protection enabled before launch"],
        future=["Required CODEOWNERS for privacy"],
        references=["Conventional Commits"],
        related=["../18_SOP/04_Release_SOP.md"],
        open_q=["Whether develop branch is used"],
    ),
)

# ========== 16_Cursor ==========
write("16_Cursor/00_README.md", "Cursor Documentation Index", """## Purpose
Rules, workflows, prompt templates, and context loading guidance for building Face Match AI in Cursor.
""")

write(
    "16_Cursor/01_Cursor_Rules.md",
    "Cursor Rules",
    doc(
        purpose="Define Cursor rules for Face Match AI implementation agents.",
        background="Agents must treat ProjectDocs as source of truth and not invent face-match search features.",
        goals=["Deterministic coding assistance", "Prevent scope creep"],
        scope_in=[".cursor/rules recommendations"],
        scope_out=["Changing user global rules without ask"],
        requirements=[
            "Always read relevant ProjectDocs before coding a feature",
            "Do not implement F-MATCH face search",
            "Respect hybrid AI architecture",
            "Never log or commit face images",
            "Billing changes require tests",
            "Follow folder structure in 15_Development",
        ],
        functional=[
            "Rule: docs-first",
            "Rule: identity-and-safety",
            "Rule: credits-integrity",
            "Rule: flutter-feature-modules",
            "Rule: nest-modules",
            "Rule: python-workers",
        ],
        nfr=["Rules kept short and enforceable"],
        architecture="Rules mirror ProjectDocs principles.",
        decisions=["Generate .cursor/rules when scaffolding code phase starts"],
        tradeoffs=["Too many rules reduce compliance — keep ≤10 core"],
        dependencies=["../00_Project_Overview/03_Product_Principles.md"],
        flows="Agent loads rules → loads docs → implements → runs tests",
        examples=["When asked for face search, refuse and cite Non-Goals"],
        edge_cases=["Conflicting user request vs docs — ask clarification"],
        acceptance=["Rules files exist before first feature PR"],
        future=["Auto-attach rules by path globs"],
        references=["Cursor rules skill/docs"],
        related=["02_Workflows_Prompt_Templates.md", "03_Context_Loading.md"],
        open_q=["Team rule vs project rule split"],
    ),
)

write(
    "16_Cursor/02_Workflows_Prompt_Templates.md",
    "Workflows and Prompt Templates",
    doc(
        purpose="Provide reusable Cursor prompt templates for Face Match AI tasks.",
        background="Consistent prompts reduce architectural drift.",
        goals=["Cover implement/refactor/debug/docs/PR workflows"],
        scope_in=["Prompt templates"],
        scope_out=["Running production incidents (see SOP)"],
        requirements=["Templates must cite docs paths"],
        functional=[
            "Template Implement Feature: read PRD + API + DB + AI docs then code",
            "Template Add JobType: end-to-end vertical slice",
            "Template Billing Change: ledger invariants checklist",
            "Template Model Router Provider: interface + eval",
            "Template Debug Job Failure: trace jobId across API/worker",
            "Template PR: summary, docs touched, test plan, principle impact",
            "Template Refactor: no behavior change + tests",
            "Template Release: follow SOP + checklists",
        ],
        nfr=["Prompts include acceptance criteria echo"],
        architecture="Workflow aligns with git/review CI.",
        decisions=["Docs-linked prompts mandatory for AI features"],
        tradeoffs=["Longer prompts vs missing constraints"],
        dependencies=["01_Cursor_Rules.md", "../19_Checklists/01_Definition_of_Done.md"],
        flows="Pick template → fill IDs → run agent → review diff",
        examples=["Implement F-ENH using 02_Product/06_PRD_Enhance.md and 11_APIs/04_Job_APIs.md"],
        edge_cases=["Partial outage debugging template"],
        acceptance=["Team uses templates for first 10 PRs"],
        future=["Slash-command shortcuts"],
        references=["16_Cursor skill patterns"],
        related=["03_Context_Loading.md"],
        open_q=["Whether to add Cursor Automations later"],
    ),
)

write(
    "16_Cursor/03_Context_Loading.md",
    "Context Loading",
    doc(
        purpose="Tell agents which docs to load for each task type.",
        background="Context windows are limited; load the minimum sufficient set.",
        goals=["Reduce hallucinations", "Speed implementation"],
        scope_in=["Context packs by task"],
        scope_out=["Embedding the entire ProjectDocs always"],
        requirements=["Always include glossary + non-goals for product tasks"],
        functional=[
            "Pack Mobile Feature: 09_Frontend + relevant PRD + UX flow + API",
            "Pack API Feature: 08_Backend + 11_APIs + 07_Database",
            "Pack AI Pipeline: 10_AI + architecture inference flow + eval",
            "Pack Billing: monetization PRD + billing backend + APIs + DB ledger",
            "Pack Security: 12_Security + retention + checklists",
            "Pack Launch: roadmap + SOPs + checklists",
        ],
        nfr=["Prefer @-linking files over paste"],
        architecture="Documentation index is the router for context packs.",
        decisions=["Start from folder 00 README then drill down"],
        tradeoffs=["Missing a doc vs overloading context"],
        dependencies=["../00_Project_Overview/06_Documentation_Index.md"],
        flows="Task → pack → implement → update docs if contract changed",
        examples=["Beautify intensity slider: PRD Beautify + UX + Flutter feature module"],
        edge_cases=["Cross-cutting change updates multiple packs"],
        acceptance=["Agent PRs list context docs read"],
        future=["Automated context pack tool"],
        references=["Documentation standards"],
        related=["01_Cursor_Rules.md", "02_Workflows_Prompt_Templates.md"],
        open_q=["Max files per pack guideline number"],
    ),
)

# ========== 17_Roadmap ==========
write("17_Roadmap/00_README.md", "Roadmap Index", """## Purpose
Phased delivery roadmap and milestone dependencies for Face Match AI.
""")

write(
    "17_Roadmap/01_Phased_Roadmap.md",
    "Phased Roadmap",
    doc(
        purpose="Sequence delivery from blueprint to production launch.",
        background="Research suggests enhance delight first, then beautify/restyle, then generation + monetization hardening.",
        goals=["Ship MVP with measurable activation", "De-risk AI quality early"],
        scope_in=["Phases M0–M5"],
        scope_out=["Multi-year speculative platform"],
        requirements=["Each phase has exit criteria"],
        functional=[
            "M0: Monorepo scaffold, CI, terraform staging, auth stub",
            "M1: Media upload + enhance job E2E + on-device detect",
            "M2: Beautify + restyle packs + identity gate",
            "M3: Portrait generate + safety + credits/paywall/RevenueCat",
            "M4: Beta hardening, retention purge, observability, store listing",
            "M5: India open launch + growth loops",
            "Post: batch, localization, self-host GPUs, optional brand/match recharter",
        ],
        nfr=["No open launch without privacy checklist"],
        architecture="Phases map to architecture vertical slices.",
        decisions=["Commercial Model Router in M1–M3; self-host evaluation in post"],
        tradeoffs=["Generate earlier increases safety load"],
        dependencies=["02_Milestones_Dependencies.md", "../02_Product/05_MVP_Scope.md"],
        flows="M0→M1→M2→M3→M4→M5",
        examples=["Exit M1: enhance golden set + mobile journey passes"],
        edge_cases=["Provider outage delays M2 — keep enhance shippable"],
        acceptance=["Phase exits signed by eng+PM"],
        future=["Creator tier phase"],
        references=["03_Research roadmap research"],
        related=["../19_Checklists/02_Launch_Checklist.md"],
        open_q=["Calendar dates / team size"],
    ),
)

write(
    "17_Roadmap/02_Milestones_Dependencies.md",
    "Milestones and Dependencies",
    doc(
        purpose="Dependency graph across milestones.",
        background="Billing depends on jobs; generate depends on safety; launch depends on purge+legal.",
        goals=["Prevent impossible parallelization mistakes"],
        scope_in=["MVP milestones"],
        scope_out=["Hiring plan detail"],
        requirements=["Explicit blockers listed"],
        functional=[
            "Auth before media ownership",
            "Media before jobs",
            "Wallet before paid job types in prod",
            "Eval harness before restyle/generate enable",
            "Retention sweeper before launch",
            "Store assets depend on UI freeze",
        ],
        nfr=["Critical path visible to team"],
        architecture="""```mermaid
flowchart TD
  M0[M0_Scaffold] --> M1[M1_Enhance]
  M1 --> M2[M2_BeautifyRestyle]
  M1 --> W[Wallet]
  M2 --> M3[M3_GeneratePaywall]
  W --> M3
  M3 --> M4[M4_Beta]
  M4 --> M5[M5_Launch]
```""",
        decisions=["Wallet can parallelize after M1 starts"],
        tradeoffs=["Parallelism vs integration risk"],
        dependencies=["01_Phased_Roadmap.md"],
        flows="Update dependencies when scope changes",
        examples=["Cannot enable generate flag without safety model"],
        edge_cases=["IAP review delay — keep soft launch geo-locked"],
        acceptance=["Milestone board mirrors this graph"],
        future=["Capacity planning sheet"],
        references=["Phase 1 plan"],
        related=["../14_Testing/02_AI_Eval_Harness.md"],
        open_q=["Team allocation"],
    ),
)

# ========== 18_SOP ==========
write("18_SOP/00_README.md", "SOP Index", """## Purpose
Standard operating procedures for incidents, model rollback, abuse, and releases.
""")

for fname, title, funcs in [
    ("01_Incident_Response.md", "Incident Response", [
        "Severity SEV1–SEV4 definitions for face app (data leak SEV1)",
        "Roles: incident lead, comms, eng",
        "Timeline, mitigation, customer notice",
        "Postmortem within 72h for SEV1/2",
    ]),
    ("02_Model_Rollback.md", "Model Rollback", [
        "Disable model_key feature flag",
        "Route to last known good",
        "Refund impacted jobs if systemic identity failure",
        "Eval required before re-enable",
    ]),
    ("03_Content_Abuse.md", "Content Abuse", [
        "User report flow",
        "CSAM/zero tolerance escalation",
        "Ban + retain evidence policy with counsel",
        "Style pack takedown",
    ]),
    ("04_Release_SOP.md", "Release SOP", [
        "Staging signoff",
        "Mobile version bump",
        "API migrate expand/contract",
        "Feature flags default",
        "Store submission checklist link",
    ]),
]:
    write(
        f"18_SOP/{fname}",
        title,
        doc(
            purpose=f"SOP: {title}.",
            background="Operational discipline protects users of a sensitive face AI product.",
            goals=["Fast mitigation", "Clear ownership"],
            scope_in=["Production operations"],
            scope_out=["Legal opinions (escalate to counsel)"],
            requirements=["On-call reachable", "Runbooks linked from alerts"],
            functional=funcs,
            nfr=["SEV1 acknowledge < 15 min ASSUMPTION"],
            architecture="Flags + observability enable SOPs.",
            decisions=["Prefer flag rollback over hasty redeploy for models"],
            tradeoffs=["Speed vs perfect RCA during incident"],
            dependencies=["../13_DevOps/03_Observability.md"],
            flows="Detect → triage → mitigate → communicate → postmortem",
            examples=["Identity fail spike → disable restyle_v3"],
            edge_cases=["Provider-side outage — status page message in-app"],
            acceptance=["Dry-run tabletop before launch"],
            future=["PagerDuty integration"],
            references=["Incident management best practices"],
            related=["../19_Checklists/02_Launch_Checklist.md"],
            open_q=["On-call rotation"],
        ),
    )

# ========== 19_Checklists ==========
write("19_Checklists/00_README.md", "Checklists Index", """## Purpose
Definition of Done, launch, and security/privacy checklists for Face Match AI.
""")

write(
    "19_Checklists/01_Definition_of_Done.md",
    "Definition of Done",
    doc(
        purpose="Checklist for completing a Face Match AI work item.",
        background="DoD prevents shipping undocumented AI or untested billing.",
        goals=["Consistent quality bar"],
        scope_in=["Features, bugfixes, model changes"],
        scope_out=["Spikes (use spike DoD subset)"],
        requirements=["All boxes checked before merge/release as applicable"],
        functional=[
            "Requirements mapped to PRD/API/DB/AI docs",
            "Code in correct feature module",
            "Unit/integration tests added",
            "Billing/authz tests if touched",
            "Eval note if model_key changed",
            "No secrets or sample face images committed",
            "Analytics events added",
            "Error states handled",
            "Docs updated if contracts changed",
            "PR template completed",
            "CI green",
        ],
        nfr=["Reviewer verifies DoD"],
        architecture="DoD aligns with Cursor PR template.",
        decisions=["Model changes always need eval note"],
        tradeoffs=["Slightly slower PRs vs production incidents"],
        dependencies=["../15_Development/03_Git_Review_CI.md"],
        flows="Dev checklist → reviewer checklist → merge",
        examples=["Enhance intensity slider PR DoD"],
        edge_cases=["Emergency hotfix: DoD within 24h follow-up"],
        acceptance=["Used on all PRs post-M0"],
        future=["Automate checklist in PR template"],
        references=["Engineering standards"],
        related=["../16_Cursor/02_Workflows_Prompt_Templates.md"],
        open_q=["None"],
    ),
)

write(
    "19_Checklists/02_Launch_Checklist.md",
    "Launch Checklist",
    doc(
        purpose="Go/no-go checklist for India open launch.",
        background="Launching a face AI app without privacy/safety readiness is unacceptable.",
        goals=["Safe launch"],
        scope_in=["M5 open launch"],
        scope_out=["Marketing launch party logistics"],
        requirements=["All critical items yes"],
        functional=[
            "Privacy policy + terms live",
            "DPDP/GDPR notices + deletion path tested",
            "Age gate for generative",
            "Safety blocks validated on sample set",
            "Retention sweeper verified",
            "Sentry + dashboards + alerts",
            "IAP products approved/sandbox verified",
            "Credit costs confirmed vs GPU$",
            "Enhance SLO met on staging load",
            "Store AI disclosures/screenshots",
            "Incident on-call assigned",
            "Model rollback dry-run done",
            "Support email/process ready",
            "Feature flags defaults reviewed",
            "Backup/restore RDS tested",
        ],
        nfr=["Launch owner named"],
        architecture="Checklist gates M5.",
        decisions=["No launch if deletion SLA untested"],
        tradeoffs=["Delay launch vs reputational risk"],
        dependencies=["../18_SOP/", "../12_Security/"],
        flows="Walk checklist in launch meeting → go/no-go",
        examples=["Missing abuse report email → no-go"],
        edge_cases=["Soft launch to 5% users via store staged rollout"],
        acceptance=["Signed go by PM+Eng+Safety"],
        future=["Localization checklist addendum"],
        references=["Store guideline checklists"],
        related=["03_Security_Privacy_Checklist.md", "../17_Roadmap/01_Phased_Roadmap.md"],
        open_q=["Launch date"],
    ),
)

write(
    "19_Checklists/03_Security_Privacy_Checklist.md",
    "Security and Privacy Checklist",
    doc(
        purpose="Security/privacy verification checklist for Face Match AI.",
        background="Complements launch checklist with deeper control verification.",
        goals=["Demonstrate due care for face media"],
        scope_in=["Pre-launch and major releases"],
        scope_out=["Full pentest report content"],
        requirements=["Evidence links for each control"],
        functional=[
            "S3 public access blocked",
            "KMS encryption enabled",
            "IAM least privilege reviewed",
            "Presigned URL TTLs short",
            "AuthZ tests for media/jobs",
            "Webhook signatures verified",
            "Logs free of image bytes/base64",
            "Secrets not in git/CI logs",
            "Account deletion E2E tested",
            "Retention purge E2E tested",
            "Dependency scan clean of criticals",
            "Mobile secure storage for tokens",
            "Privacy nutrition labels prepared",
            "Threat model reviewed this release",
        ],
        nfr=["Re-run each major release"],
        architecture="Controls map to 12_Security docs.",
        decisions=["Evidence required — not checkbox theater"],
        tradeoffs=["Time cost vs risk"],
        dependencies=["../12_Security/"],
        flows="Security owner completes → eng verifies → attach to release",
        examples=["Screenshot of S3 block public access"],
        edge_cases=["Third-party model provider DPA ASSUMPTION"],
        acceptance=["All critical controls evidenced"],
        future=["Continuous compliance automation"],
        references=["OWASP", "DPDP/GDPR high-level"],
        related=["02_Launch_Checklist.md"],
        open_q=["External pentest vendor timing"],
    ),
)

print("Generated 12-19")
