#!/usr/bin/env python3
"""Generate Face Match AI ProjectDocs markdown files."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "ProjectDocs"


def doc(
    purpose: str,
    background: str,
    goals: list[str],
    scope_in: list[str],
    scope_out: list[str],
    requirements: list[str],
    functional: list[str],
    nfr: list[str],
    architecture: str,
    decisions: list[str],
    tradeoffs: list[str],
    dependencies: list[str],
    flows: str,
    examples: list[str],
    edge_cases: list[str],
    acceptance: list[str],
    future: list[str],
    references: list[str],
    related: list[str],
    open_q: list[str],
) -> str:
    def bullets(items: list[str]) -> str:
        return "\n".join(f"- {i}" for i in items) if items else "- None"

    return f"""## Purpose

{purpose}

## Background

{background}

## Goals

{bullets(goals)}

## Scope

**In scope**
{bullets(scope_in)}

**Out of scope**
{bullets(scope_out)}

## Requirements

{bullets(requirements)}

## Functional Requirements

{bullets(functional)}

## Non-functional Requirements

{bullets(nfr)}

## Architecture

{architecture}

## Design Decisions

{bullets(decisions)}

## Trade-offs

{bullets(tradeoffs)}

## Dependencies

{bullets(dependencies)}

## Flows

{flows}

## Examples

{bullets(examples)}

## Edge Cases

{bullets(edge_cases)}

## Acceptance Criteria

{bullets(acceptance)}

## Future Improvements

{bullets(future)}

## References

{bullets(references)}

## Related Documents

{bullets(related)}

## Open Questions

{bullets(open_q)}
"""


def write(rel: str, title: str, body: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"# {title}\n\n{body.strip()}\n", encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT.parent)}")


# ---------------------------------------------------------------------------
# 00_Project_Overview
# ---------------------------------------------------------------------------

write(
    "00_Project_Overview/00_README.md",
    "Project Overview — Index",
    """## Purpose

Orient engineers and Cursor agents to Face Match AI's mission, constraints, and documentation entry points.

## Background

Face Match AI is a consumer mobile AI creative app focused on face enhancement, beautify/retouch, restyle, and portrait generation. Face search / identity lookup is explicitly out of MVP.

## Locked Defaults

| Area | Decision |
|------|----------|
| Cloud | AWS |
| Inference | Hybrid on-device + cloud GPU |
| Compliance | India DPDP + GDPR-ready |
| Geo | India-first |
| Monetization | Freemium credits + subscription |
| Stack | Flutter · NestJS · Python GPU workers · Postgres · S3 |

## Documents in This Folder

| File | Description |
|------|-------------|
| 01_Vision_and_Mission.md | Vision and mission |
| 02_Problem_Statement.md | Problem and opportunity |
| 03_Product_Principles.md | Product/engineering principles |
| 04_Glossary.md | Domain glossary |
| 05_Documentation_Standards.md | How docs are written |
| 06_Documentation_Index.md | Full index |

## Assumptions

- Working product name is Face Match AI until brand is finalized.
- Research numbers elsewhere are category patterns pending validation.
- No proprietary training pipeline in MVP; Model Router over commercial + OSS inference.

## Related Documents

- [../README.md](../README.md)
- [06_Documentation_Index.md](06_Documentation_Index.md)
""",
)

write(
    "00_Project_Overview/01_Vision_and_Mission.md",
    "Vision and Mission",
    doc(
        purpose="Define the long-term vision and near-term mission for Face Match AI so product and engineering stay aligned.",
        background="Consumers use Remini-, FaceApp-, Lensa-, and YouCam-class apps to fix and restyle face photos. Face Match AI competes on identity fidelity, latency, safety, and transparent credits—not as a generic Stable Diffusion wrapper.",
        goals=[
            "State a clear north-star outcome for users",
            "Bound what success means for MVP vs scale",
            "Guide prioritization when trade-offs arise (quality vs cost vs speed)",
        ],
        scope_in=["Vision statement", "Mission statement", "Strategic pillars for face edit/gen"],
        scope_out=["Detailed PRDs", "Marketing copy localization", "Legal entity naming"],
        requirements=[
            "Vision must center on face-centric creative outcomes",
            "Mission must include trust/safety for biometric imagery",
        ],
        functional=[
            "Vision: Anyone with a phone photo can get identity-preserving enhance, beautify, restyle, or portrait generation in seconds",
            "Mission: Ship a delightful India-first mobile app with hybrid AI, clear credits, and DPDP/GDPR-ready data handling",
        ],
        nfr=["Statements must remain stable across MVP; feature lists may change"],
        architecture="Vision informs product pillars → feature catalog → architecture TDRs → roadmap milestones.",
        decisions=[
            "Identity preservation is a first-class pillar, not a post-hoc metric",
            "Hybrid inference is part of the mission (privacy + cost + quality)",
        ],
        tradeoffs=["Broad creative platform vision deferred; deep face workflows preferred for MVP"],
        dependencies=["02_Product/01_Product_Vision.md", "03_Research/"],
        flows="Vision → Principles → MVP Scope → Architecture TDRs → Roadmap.",
        examples=["User restores a blurry wedding guest photo and shares HD export without watermark on paid tier"],
        edge_cases=["Brand rename must not invalidate technical docs; use glossary aliases"],
        acceptance=["Engineering can reject features that violate identity/safety pillars without PM ambiguity"],
        future=["Expand to creator tools and optional social after core quality is proven"],
        references=["Category patterns: Remini, FaceApp, Lensa, YouCam"],
        related=["02_Problem_Statement.md", "03_Product_Principles.md", "../02_Product/01_Product_Vision.md"],
        open_q=["Final brand name and trademark"],
    ),
)

write(
    "00_Project_Overview/02_Problem_Statement.md",
    "Problem Statement",
    doc(
        purpose="Capture the user and market problems Face Match AI solves.",
        background="Phone cameras and casual photography produce dull, noisy, or poorly lit face photos. Generative apps often distort identity, feel unsafe, or hide costs behind opaque credits and watermarks.",
        goals=["Define problem, who hurts, why existing solutions fail", "Tie problems to measurable outcomes"],
        scope_in=["Consumer face photo quality and generative portrait problems"],
        scope_out=["B2B KYC, surveillance, face search databases"],
        requirements=["Problems must map to MVP features: enhance, beautify, restyle, generate, credits UX"],
        functional=[
            "P1: Photos look low quality; users want one-tap restore/enhance",
            "P2: Beautify tools are either too weak or uncanny",
            "P3: Style/portrait gen changes who the person is",
            "P4: Jobs are slow; users abandon before preview",
            "P5: Credits and paywalls feel unfair or unclear",
            "P6: Users worry about face photo privacy and misuse",
        ],
        nfr=["Problem statements remain valid across India-first and later global expansion"],
        architecture="Problems → personas → journeys → PRDs → AI eval metrics.",
        decisions=["Prioritize enhance/beautify latency before exotic style packs"],
        tradeoffs=["Solving deepfake/social network problems is deferred"],
        dependencies=["01_Vision_and_Mission.md", "../02_Product/02_Personas.md"],
        flows="```mermaid\nflowchart LR\n  pain[LowQualityOrBoringFacePhoto] --> want[WantEnhanceOrStyle]\n  want --> fail[IdentityLossOrSlowOrOpaqueCredits]\n  fail --> opp[FaceMatchAIOpportunity]\n```",
        examples=["Old scanned photo enhance; selfie beautify for WhatsApp status; stylized portrait for Instagram"],
        edge_cases=["Multi-face group photos; children; heavy occlusion; extreme profile angles"],
        acceptance=["Each MVP PRD maps to at least one problem ID P1–P6"],
        future=["Creator batch workflows as secondary problem set"],
        references=["Public app-store review themes for Remini/FaceApp/Lensa-class apps"],
        related=["../02_Product/05_MVP_Scope.md", "../03_Research/03_User_Review_Mining.md"],
        open_q=["Primary launch persona weighting (enhancer vs style seeker)"],
    ),
)

write(
    "00_Project_Overview/03_Product_Principles.md",
    "Product Principles",
    doc(
        purpose="Establish non-negotiable principles for product and engineering decisions.",
        background="Face editing products fail when they optimize novelty over identity, speed, safety, or trust. Principles prevent feature sprawl.",
        goals=["Decision filters for PM/eng/design/AI", "Align Cursor agents on trade-off resolution"],
        scope_in=["Product, UX, AI, privacy, monetization principles"],
        scope_out=["Visual brand tokens (see UI design system)"],
        requirements=["Every major TDR must cite which principles it upholds"],
        functional=[
            "Identity first: output must look like the same person",
            "Time-to-delight: enhance p50 < 8s target",
            "Honest credits: show cost before run; no surprise drains",
            "Safety by default: block abusive generations; protect minors",
            "Data minimization: short retention for face media by default",
            "Progressive quality: preview fast, upscale as paid/optional",
            "Kill switches: model/feature flags for bad rollouts",
            "Offline honesty: on-device features work offline; cloud features say so",
        ],
        nfr=["Principles reviewed each major release; changes require ADR"],
        architecture="Principles constrain Model Router, paywall UX, retention jobs, and eval gates.",
        decisions=["Reject features that require building a face search DB in MVP"],
        tradeoffs=["May ship fewer styles initially to protect identity metrics"],
        dependencies=["01_Vision_and_Mission.md", "../10_AI/06_Safety_Guardrails_Eval.md"],
        flows="Proposal → Principle check → Build / Defer / Reject.",
        examples=["A style that scores high virality but fails identity threshold is rejected or gated"],
        edge_cases=["User uploads non-face image; principle: clear empty state, no silent garbage output"],
        acceptance=["PR template requires principle impact note"],
        future=["Creator fairness principles when batch APIs arrive"],
        references=["Apple/Google generative AI disclosure guidance (high level)"],
        related=["../15_Development/01_Engineering_Standards.md", "../02_Product/11_Non_Goals.md"],
        open_q=["Exact identity cosine threshold numbers (set in AI eval doc)"],
    ),
)

write(
    "00_Project_Overview/04_Glossary.md",
    "Glossary",
    doc(
        purpose="Normalize Face Match AI domain language for docs and code.",
        background="Teams confuse enhance vs beautify vs restyle vs generate; credits vs subscription entitlements; jobs vs projects.",
        goals=["Single glossary for PM, eng, AI, support", "Stable names for APIs and DB tables"],
        scope_in=["Product and technical terms for face edit/gen app"],
        scope_out=["General ML textbook definitions beyond product use"],
        requirements=["Terms used in APIs must match glossary snake_case/enum names"],
        functional=[
            "**Project** — user session container for an input media + derived outputs",
            "**Asset / Media** — stored image object (original, mask, result)",
            "**Job** — async unit of AI work (enhance, beautify, restyle, generate)",
            "**Enhance** — restore/sharpen/denoise/upscale face photo quality",
            "**Beautify** — retouch skin/teeth/eyes/makeup-lite without full restyle",
            "**Restyle** — apply artistic/style transfer while preserving identity",
            "**Portrait generation** — create new portrait from face reference ± prompt/style",
            "**Identity score** — embedding similarity between source and result faces",
            "**Model Router** — service choosing provider/model per job type and tier",
            "**Credits** — consumable units deducted per billable job",
            "**Entitlement** — subscription perk (HD export, no watermark, priority queue)",
            "**Presigned upload** — S3 URL client uses to upload without API body streaming",
            "**On-device path** — MediaPipe/ML Kit detect/align/light enhance on phone",
            "**Guardrail** — safety check (NSFW, minor, abuse policy) pre/post inference",
            "**Retention window** — time before face media hard-delete",
        ],
        nfr=["Glossary updates are backward compatible or include migration notes"],
        architecture="Glossary terms map to DB entities: users, projects, media_assets, jobs, wallets, ledger_entries.",
        decisions=["Use JobType enum: enhance | beautify | restyle | generate"],
        tradeoffs=["Avoid marketing synonyms in API; UI may use friendlier labels"],
        dependencies=["../07_Database/02_Table_Definitions.md", "../11_APIs/01_API_Standards.md"],
        flows="Author writes PRD → check glossary → update glossary if new term.",
        examples=["UI label 'Magic Fix' maps to JobType.enhance"],
        edge_cases=["Multi-face: primary face selection required before job"],
        acceptance=["No PR merges introducing undefined domain terms in public APIs"],
        future=["Add creator/batch terms later"],
        references=["Phase 1 blueprint glossary decisions"],
        related=["05_Documentation_Standards.md", "../02_Product/04_Feature_Catalog.md"],
        open_q=["Whether 'Face Match' remains consumer brand despite no matching feature"],
    ),
)

write(
    "00_Project_Overview/05_Documentation_Standards.md",
    "Documentation Standards",
    doc(
        purpose="Define how Face Match AI documentation is authored, reviewed, and kept consistent for humans and Cursor.",
        background="Enterprise blueprint quality requires uniform structure, explicit assumptions, and cross-links. Generic SaaS filler is forbidden.",
        goals=["Every doc uses the required section set", "Assumptions labeled; no fabricated market facts", "Tech choices include ≥3 alternatives where TDRs apply"],
        scope_in=["Markdown under ProjectDocs/", "Mermaid diagrams", "API and TDR formats"],
        scope_out=["Code comments standards (see 15_Development)", "External wiki mirrors"],
        requirements=[
            "Required sections listed in ProjectDocs/README.md",
            "File names match the Documentation Index",
            "Use relative links between docs",
            "Mark ASSUMPTION and VALIDATE tags in research",
            "Include acceptance criteria that are testable",
        ],
        functional=[
            "New feature docs start from PRD template in 02_Product",
            "Architecture changes require TDR update in 06_System_Architecture",
            "API changes update 11_APIs and versioning notes",
        ],
        nfr=["Docs must be readable in GitHub and Cursor", "Prefer concise production prose over marketing fluff"],
        architecture="Docs are source-of-truth; code implements docs; drift is a defect.",
        decisions=["One folder at a time generation history preserved; index is canonical"],
        tradeoffs=["Depth vs speed: MVP docs complete first; advanced scale notes in Future Improvements"],
        dependencies=["06_Documentation_Index.md", "../16_Cursor/01_Cursor_Rules.md"],
        flows="Draft → Peer review → Link check → Merge → Update index if new file",
        examples=["Adding batch enhance: update Feature Catalog, PRD, API, DB, AI pipeline, checklist"],
        edge_cases=["Conflicting docs: higher-number folder does not override; use ADR date + index note"],
        acceptance=["CI optional markdown link check later; for now PR checklist includes related docs"],
        future=["Auto-generate OpenAPI from 11_APIs"],
        references=["Google eng doc practices; Stripe-style API clarity"],
        related=["../README.md", "../16_Cursor/03_Context_Loading.md"],
        open_q=["Whether to adopt Vale/markdownlint in CI in milestone 1"],
    ),
)

write(
    "00_Project_Overview/06_Documentation_Index.md",
    "Documentation Index",
    """## Purpose

Canonical index of all Face Match AI engineering documents.

## Background

Generated from the Phase 1 blueprint. Paths are relative to `ProjectDocs/`.

## Complete Index

### Root
- [README.md](../README.md)

### 00_Project_Overview
- [00_README.md](00_README.md)
- [01_Vision_and_Mission.md](01_Vision_and_Mission.md)
- [02_Problem_Statement.md](02_Problem_Statement.md)
- [03_Product_Principles.md](03_Product_Principles.md)
- [04_Glossary.md](04_Glossary.md)
- [05_Documentation_Standards.md](05_Documentation_Standards.md)
- [06_Documentation_Index.md](06_Documentation_Index.md)

### 01_Business
- [00_README.md](../01_Business/00_README.md)
- [01_Business_Model.md](../01_Business/01_Business_Model.md)
- [02_Monetization.md](../01_Business/02_Monetization.md)
- [03_Go_To_Market.md](../01_Business/03_Go_To_Market.md)
- [04_Success_Metrics_KPI.md](../01_Business/04_Success_Metrics_KPI.md)
- [05_Risks_and_Compliance_Business.md](../01_Business/05_Risks_and_Compliance_Business.md)

### 02_Product
- [00_README.md](../02_Product/00_README.md)
- [01_Product_Vision.md](../02_Product/01_Product_Vision.md)
- [02_Personas.md](../02_Product/02_Personas.md)
- [03_User_Journeys.md](../02_Product/03_User_Journeys.md)
- [04_Feature_Catalog.md](../02_Product/04_Feature_Catalog.md)
- [05_MVP_Scope.md](../02_Product/05_MVP_Scope.md)
- [06_PRD_Enhance.md](../02_Product/06_PRD_Enhance.md)
- [07_PRD_Beautify.md](../02_Product/07_PRD_Beautify.md)
- [08_PRD_Restyle.md](../02_Product/08_PRD_Restyle.md)
- [09_PRD_Portrait_Generation.md](../02_Product/09_PRD_Portrait_Generation.md)
- [10_PRD_Credits_Paywall.md](../02_Product/10_PRD_Credits_Paywall.md)
- [11_Non_Goals.md](../02_Product/11_Non_Goals.md)

### 03_Research through 19_Checklists
See folder `00_README.md` files and the tree in [../README.md](../README.md). Full file lists match the Phase 1 index exactly.

## Related Documents

- [05_Documentation_Standards.md](05_Documentation_Standards.md)

## Open Questions

- None for index structure; content completeness tracked per folder README.
""",
)

print("Phase 2 overview files done")
