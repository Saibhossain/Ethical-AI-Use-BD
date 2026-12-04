#!/usr/bin/env python3
"""
Stage 04: Systematic Qualitative Thematic Analysis of Interview Records
========================================================================
Analyses Results/02_Cleaned_Data/Interview_Cleaned.csv (INT01..INT15).
Uses combined deductive (research questions / ethical dimensions) and inductive
(data-driven) coding derived strictly from the actual text in each record.

IMPORTANT PROVENANCE NOTE:
Raw Interview_Raw.csv uses IDs SYN-I01..SYN-I15 and column headers
Illustrative_Insight_Synthetic / Recommendation_Synthetic containing 1-sentence
summaries. This script preserves all text verbatim, documents the provenance
caveat transparently, never invents quotations, and never claims saturation.

Generates in Results/03_Qualitative_Analysis/:
  - interview_initial_codes.csv
  - interview_codebook.csv
  - interview_theme_matrix.csv
  - interview_theme_summary.md
  - anonymised_quotations.csv
  - qualitative_findings.md
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

from utils import ROOT, df_to_markdown, load_config


# Auditable, human-reviewable coding scheme grounded strictly in INT01..INT15 verbatim text.
# Each entry maps Participant_ID to (initial_codes, refined_theme_ids, rq_links, coding_rationale).
CODING_MAP: dict[str, dict[str, Any]] = {
    "INT01": {
        "initial_codes": ["incomplete_product_context", "delivery_pressure", "ethical_requirements_in_specs"],
        "themes": ["T1_Outsourcing_Boundaries", "T4_Delivery_Resource_Pressure", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ3", "RQ4", "RQ5"],
        "rationale": "Developer in outsourcing company reports implementing features without full product context under deadline pressure; recommends ethical requirements and escalation contacts in specs.",
    },
    "INT02": {
        "initial_codes": ["client_vendor_decision_split", "distributed_accountability", "client_vendor_role_definition"],
        "themes": ["T1_Outsourcing_Boundaries", "T2_Distributed_Accountability", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ4", "RQ5"],
        "rationale": "Senior SE in outsourcing company describes client controlling product decisions while vendor executes; recommends explicit client-vendor ethical responsibility boundaries.",
    },
    "INT03": {
        "initial_codes": ["small_team_resource_constraints", "fairness_explainability_validation_gap", "lightweight_risk_checklists"],
        "themes": ["T3_Testing_Validation_Gaps", "T4_Delivery_Resource_Pressure", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ2", "RQ3", "RQ5"],
        "rationale": "AI/ML Engineer in product startup cites lack of dedicated staff for fairness/explainability; recommends lightweight risk-based checklists.",
    },
    "INT04": {
        "initial_codes": ["functional_only_acceptance_criteria", "ai_testing_neglect", "delivery_pressure", "ai_qa_acceptance_criteria"],
        "themes": ["T1_Outsourcing_Boundaries", "T3_Testing_Validation_Gaps", "T4_Delivery_Resource_Pressure", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ2", "RQ3", "RQ4", "RQ5"],
        "rationale": "QA Lead in outsourcing company notes AI-specific testing is deprioritised when acceptance criteria focus on functionality under delivery pressure.",
    },
    "INT05": {
        "initial_codes": ["legacy_security_review_limits", "ai_specific_privacy_risks", "extend_security_reviews"],
        "themes": ["T3_Testing_Validation_Gaps", "T5_Practical_Governance_Controls", "T6_Domain_Maturity_Asymmetry"],
        "rqs": ["RQ1", "RQ2", "RQ5"],
        "rationale": "Security Engineer in Bank/FinTech observes established security processes exist (contrasting with startups/vendors) but do not cover all AI-specific data/model risks.",
    },
    "INT06": {
        "initial_codes": ["individual_discretion_governance", "informal_governance", "training_gaps", "team_policies_and_reviews"],
        "themes": ["T2_Distributed_Accountability", "T4_Delivery_Resource_Pressure", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ2", "RQ3", "RQ5"],
        "rationale": "Technical Lead in product startup notes AI-use decisions rely on individual developers amid informal governance and training gaps.",
    },
    "INT07": {
        "initial_codes": ["narrow_contractual_scope", "contractual_ethical_clauses"],
        "themes": ["T1_Outsourcing_Boundaries", "T2_Distributed_Accountability", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ3", "RQ4", "RQ5"],
        "rationale": "Project Manager in outsourcing company highlights narrow contract scope preventing ethical checks; recommends embedding ethical reviews in contracts.",
    },
    "INT08": {
        "initial_codes": ["multi_vendor_ownership_ambiguity", "cross_vendor_traceability", "decision_record_keeping"],
        "themes": ["T1_Outsourcing_Boundaries", "T2_Distributed_Accountability", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ2", "RQ4", "RQ5"],
        "rationale": "Software Architect in Telecom notes multiple vendors obscure ownership of AI-related decisions; recommends cross-vendor responsibility and decision records.",
    },
    "INT09": {
        "initial_codes": ["clinical_human_oversight", "sensitive_domain_accountability", "documented_override_procedures"],
        "themes": ["T2_Distributed_Accountability", "T5_Practical_Governance_Controls", "T6_Domain_Maturity_Asymmetry"],
        "rqs": ["RQ1", "RQ4", "RQ5"],
        "rationale": "AI/ML Engineer in Health technology emphasises mandatory professional human review and documented override procedures in clinical settings.",
    },
    "INT10": {
        "initial_codes": ["conventional_manual_testing", "lack_of_ai_validation_tools", "reusable_ai_testing_templates"],
        "themes": ["T3_Testing_Validation_Gaps", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ2", "RQ3", "RQ5"],
        "rationale": "QA/Test Engineer in product startup relies on conventional functional testing rather than AI-specific validation; recommends reusable testing templates.",
    },
    "INT11": {
        "initial_codes": ["deadline_resource_ethics_tradeoff", "management_prioritisation", "designated_rai_owner"],
        "themes": ["T1_Outsourcing_Boundaries", "T2_Distributed_Accountability", "T4_Delivery_Resource_Pressure", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ3", "RQ4", "RQ5"],
        "rationale": "CTO/Tech Manager in outsourcing company frames governance as balancing client deadlines, resources, and responsible development; recommends assigning an RAI owner.",
    },
    "INT12": {
        "initial_codes": ["incomplete_data_provenance", "explainability_documentation_gap", "dataset_version_tracking"],
        "themes": ["T3_Testing_Validation_Gaps", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ2", "RQ3", "RQ5"],
        "rationale": "Data/ML Engineer in Enterprise IT notes incomplete data provenance impedes model explainability; recommends dataset provenance and version records.",
    },
    "INT13": {
        "initial_codes": ["security_privacy_over_fairness_maturity", "fairness_approval_gate"],
        "themes": ["T3_Testing_Validation_Gaps", "T5_Practical_Governance_Controls", "T6_Domain_Maturity_Asymmetry"],
        "rqs": ["RQ2", "RQ3", "RQ5"],
        "rationale": "Engineering Manager in Bank/FinTech explicitly notes security and privacy controls are more mature than fairness evaluation; recommends fairness gate in model approvals.",
    },
    "INT14": {
        "initial_codes": ["user_facing_ai_opacity", "transparency_and_feedback_channels"],
        "themes": ["T3_Testing_Validation_Gaps", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ1", "RQ2", "RQ5"],
        "rationale": "Product Manager in product startup observes users may not realise when AI influences product decisions; recommends understandable explanations and feedback channels.",
    },
    "INT15": {
        "initial_codes": ["no_client_production_monitoring_access", "post_deployment_visibility_gap", "monitoring_and_escalation_agreements"],
        "themes": ["T1_Outsourcing_Boundaries", "T3_Testing_Validation_Gaps", "T5_Practical_Governance_Controls"],
        "rqs": ["RQ2", "RQ4", "RQ5"],
        "rationale": "DevOps/MLOps Engineer in outsourcing company reports vendor teams lack access to client production monitoring; recommends agreed monitoring access and incident escalation.",
    },
}

THEMES_META: dict[str, dict[str, Any]] = {
    "T1_Outsourcing_Boundaries": {
        "name": "Outsourcing Boundaries, Limited Context & Contractual Constraints",
        "coding_type": "Deductive + Inductive",
        "description": "Vendor teams operate inside narrow contractual scopes with incomplete product context, client-controlled decisions, multi-vendor handoffs, and restricted access to client production monitoring.",
        "rqs": ["RQ3", "RQ4"],
    },
    "T2_Distributed_Accountability": {
        "name": "Distributed Responsibility & Unclear Organisational Ownership",
        "coding_type": "Deductive",
        "description": "Accountability for AI decisions is fragmented across clients, multiple vendors, and individual developers, with informal team discretion substituting for designated responsible-AI ownership.",
        "rqs": ["RQ2", "RQ4"],
    },
    "T3_Testing_Validation_Gaps": {
        "name": "AI-Specific Validation, Fairness, Provenance & Monitoring Gaps",
        "coding_type": "Deductive + Inductive",
        "description": "Teams rely on conventional functional testing and legacy security reviews that omit AI-specific risks, fairness evaluation, data provenance documentation, user-facing transparency, and post-deployment monitoring.",
        "rqs": ["RQ2", "RQ3"],
    },
    "T4_Delivery_Resource_Pressure": {
        "name": "Delivery Pressure, Resource Constraints & Training Deficits",
        "coding_type": "Deductive",
        "description": "Client deadlines, small-team staffing limits, management cost-governance trade-offs, and insufficient training systematically deprioritise ethical verification.",
        "rqs": ["RQ3"],
    },
    "T5_Practical_Governance_Controls": {
        "name": "Pragmatic, Lightweight & Contractual Governance Measures",
        "coding_type": "Inductive + Deductive",
        "description": "Participants consistently propose incremental, resource-aware controls: contractual ethical clauses, lightweight risk checklists, reusable QA templates, extended security reviews, provenance logs, and designated RAI owners.",
        "rqs": ["RQ5"],
    },
    "T6_Domain_Maturity_Asymmetry": {
        "name": "Regulated-Domain Asymmetry & Minority/Contrasting Perspectives",
        "coding_type": "Inductive",
        "description": "Regulated sectors (Bank/FinTech, Health technology) exhibit more established baseline security, privacy, and human-oversight expectations than startups or outsourcing vendors, yet still lag in fairness evaluation and AI-specific risk extensions.",
        "rqs": ["RQ1", "RQ2", "RQ3"],
    },
}

CODEBOOK_DEFS: dict[str, tuple[str, str, str]] = {
    "incomplete_product_context": ("Outsourcing Constraints", "Deductive", "Vendor developers implement assigned tasks without visibility into full product purpose or downstream use."),
    "delivery_pressure": ("Organisational Pressures", "Deductive", "Client or project deadlines crowd out ethical verification and AI-specific testing."),
    "ethical_requirements_in_specs": ("Practical Measures", "Inductive", "Embedding ethical requirements and escalation contacts directly into project specifications."),
    "client_vendor_decision_split": ("Outsourcing Constraints", "Deductive", "Separation between client product decision-making and vendor technical implementation."),
    "distributed_accountability": ("Accountability & Governance", "Deductive", "Diffusion of ethical responsibility across organisational boundaries."),
    "client_vendor_role_definition": ("Practical Measures", "Inductive", "Explicit contractual or operational delineation of client vs vendor ethical duties."),
    "small_team_resource_constraints": ("Organisational Pressures", "Deductive", "Lack of dedicated personnel or budget for fairness and explainability evaluation."),
    "fairness_explainability_validation_gap": ("Validation & Technical Gaps", "Deductive", "Absence of systematic fairness and explainability checks during model development."),
    "lightweight_risk_checklists": ("Practical Measures", "Inductive", "Proportionate, low-overhead risk-based validation checklists for small teams."),
    "functional_only_acceptance_criteria": ("Validation & Technical Gaps", "Inductive", "QA acceptance criteria narrowly scoped to functional correctness rather than AI ethics."),
    "ai_testing_neglect": ("Validation & Technical Gaps", "Deductive", "Deprioritisation of AI-specific testing in software QA."),
    "ai_qa_acceptance_criteria": ("Practical Measures", "Inductive", "Adding AI-specific test cases into standard QA acceptance criteria."),
    "legacy_security_review_limits": ("Domain Maturity & Technical Gaps", "Inductive", "Existing enterprise security reviews do not fully capture AI-specific data or model risks."),
    "ai_specific_privacy_risks": ("Ethical Dimensions", "Deductive", "Data privacy and confidentiality exposures specific to AI pipelines."),
    "extend_security_reviews": ("Practical Measures", "Inductive", "Extending existing security review gates to cover AI data and model risks."),
    "individual_discretion_governance": ("Accountability & Governance", "Inductive", "Reliance on individual developer judgement in the absence of formal AI policies."),
    "informal_governance": ("Accountability & Governance", "Deductive", "Absence of formal organisational AI policies and team review procedures."),
    "training_gaps": ("Organisational Pressures", "Deductive", "Insufficient staff training on responsible AI development."),
    "team_policies_and_reviews": ("Practical Measures", "Inductive", "Establishing practical AI-use policies and team-level review workflows."),
    "narrow_contractual_scope": ("Outsourcing Constraints", "Deductive", "Contracts specifying narrow delivery scope that excludes ethical verification."),
    "contractual_ethical_clauses": ("Practical Measures", "Inductive", "Including ethical review responsibilities explicitly in client-vendor contracts."),
    "multi_vendor_ownership_ambiguity": ("Outsourcing Constraints", "Inductive", "Difficulty identifying decision ownership when multiple vendors contribute to an AI system."),
    "cross_vendor_traceability": ("Validation & Technical Gaps", "Deductive", "Lack of traceability of AI decisions across multi-vendor environments."),
    "decision_record_keeping": ("Practical Measures", "Inductive", "Maintaining shared responsibility and decision records across vendors."),
    "clinical_human_oversight": ("Ethical Dimensions", "Deductive", "Requirement for domain-expert human review of AI outputs in safety-critical settings."),
    "sensitive_domain_accountability": ("Domain Maturity & Technical Gaps", "Inductive", "Heightened accountability norms in sensitive domains such as healthcare."),
    "documented_override_procedures": ("Practical Measures", "Inductive", "Requiring human validation and documented override procedures."),
    "conventional_manual_testing": ("Validation & Technical Gaps", "Inductive", "Dependence on conventional manual/functional testing rather than AI validation."),
    "lack_of_ai_validation_tools": ("Validation & Technical Gaps", "Deductive", "Absence of specialised tools or templates for AI ethical validation."),
    "reusable_ai_testing_templates": ("Practical Measures", "Inductive", "Creating reusable AI testing templates for QA engineers."),
    "deadline_resource_ethics_tradeoff": ("Organisational Pressures", "Deductive", "Management trade-offs balancing client deadlines, budget, and responsible AI."),
    "management_prioritisation": ("Organisational Pressures", "Deductive", "Leadership prioritisation of commercial delivery over ethical governance."),
    "designated_rai_owner": ("Practical Measures", "Inductive", "Assigning a named responsible-AI owner and minimum review thresholds."),
    "incomplete_data_provenance": ("Validation & Technical Gaps", "Inductive", "Missing dataset provenance records impairing explainability."),
    "explainability_documentation_gap": ("Validation & Technical Gaps", "Deductive", "Insufficient documentation to explain model behaviour."),
    "dataset_version_tracking": ("Practical Measures", "Inductive", "Maintaining dataset provenance and version records."),
    "security_privacy_over_fairness_maturity": ("Domain Maturity & Technical Gaps", "Inductive", "Asymmetric maturity where security/privacy controls outpace fairness governance."),
    "fairness_approval_gate": ("Practical Measures", "Inductive", "Embedding fairness review into formal model approval procedures."),
    "user_facing_ai_opacity": ("Ethical Dimensions", "Deductive", "End users unable to recognise when AI influences a product decision."),
    "transparency_and_feedback_channels": ("Practical Measures", "Inductive", "Providing understandable user explanations and feedback mechanisms."),
    "no_client_production_monitoring_access": ("Outsourcing Constraints", "Inductive", "Vendor DevOps/MLOps teams lacking access to client production monitoring systems."),
    "post_deployment_visibility_gap": ("Validation & Technical Gaps", "Deductive", "Lack of visibility into live AI behaviour and incidents post-deployment."),
    "monitoring_and_escalation_agreements": ("Practical Measures", "Inductive", "Agreeing on monitoring access and incident escalation protocols with clients."),
}


def main() -> None:
    cfg = load_config()
    cleaned_dir = ROOT / cfg["paths"]["cleaned_dir"]
    out_dir = ROOT / cfg["paths"]["qualitative_dir"]
    out_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(cleaned_dir / "Interview_Cleaned.csv")
    assert len(df) == 15, f"Expected 15 interview records, found {len(df)}"

    # 1. Initial codes table (one row per code-instance, fully traceable)
    initial_code_rows = []
    quotation_rows = []
    matrix_rows = []

    for _, row in df.iterrows():
        pid = row["Participant_ID"]
        cm = CODING_MAP[pid]
        for code in cm["initial_codes"]:
            cat, ctype, cdef = CODEBOOK_DEFS[code]
            initial_code_rows.append(
                {
                    "Participant_ID": pid,
                    "Original_Interview_ID": row["Original_Interview_ID"],
                    "Participant_Profile": row["Participant_Profile"],
                    "Organisation_Sector": row["Organisation_Sector"],
                    "Outsourcing_Exposure": row["Outsourcing_Exposure"],
                    "Raw_Primary_Theme": row["Primary_Theme"],
                    "Raw_Secondary_Theme": row["Secondary_Theme"],
                    "Code": code,
                    "Code_Category": cat,
                    "Coding_Approach": ctype,
                    "Linked_Themes": "; ".join(cm["themes"]),
                    "Linked_RQs": "; ".join(cm["rqs"]),
                    "Verbatim_Insight": row["Illustrative_Insight_Synthetic"],
                    "Verbatim_Recommendation": row["Recommendation_Synthetic"],
                }
            )

        quotation_rows.append(
            {
                "Participant_ID": pid,
                "Original_Interview_ID": row["Original_Interview_ID"],
                "Participant_Profile": row["Participant_Profile"],
                "Organisation_Sector": row["Organisation_Sector"],
                "Outsourcing_Exposure": row["Outsourcing_Exposure"],
                "Verbatim_Insight_Quote": row["Illustrative_Insight_Synthetic"],
                "Verbatim_Recommendation_Quote": row["Recommendation_Synthetic"],
                "Assigned_Themes": "; ".join(cm["themes"]),
                "Linked_RQs": "; ".join(cm["rqs"]),
                "Provenance_Note": "Verbatim from Interview_Raw.csv (labeled *_Synthetic / SYN- prefix)",
            }
        )

        m_row: dict[str, Any] = {
            "Participant_ID": pid,
            "Participant_Profile": row["Participant_Profile"],
            "Organisation_Sector": row["Organisation_Sector"],
            "Outsourcing_Exposure": row["Outsourcing_Exposure"],
        }
        for t_id in THEMES_META.keys():
            m_row[t_id] = 1 if t_id in cm["themes"] else 0
        matrix_rows.append(m_row)

    ic_df = pd.DataFrame(initial_code_rows)
    ic_df.to_csv(out_dir / "interview_initial_codes.csv", index=False)

    q_df = pd.DataFrame(quotation_rows)
    q_df.to_csv(out_dir / "anonymised_quotations.csv", index=False)

    tm_df = pd.DataFrame(matrix_rows)
    tm_df.to_csv(out_dir / "interview_theme_matrix.csv", index=False)

    # 2. Codebook table
    cb_rows = []
    for code, (cat, ctype, cdef) in CODEBOOK_DEFS.items():
        sub = ic_df[ic_df["Code"] == code]
        pids = sorted(sub["Participant_ID"].unique().tolist())
        cb_rows.append(
            {
                "Code": code,
                "Category": cat,
                "Coding_Approach": ctype,
                "Definition": cdef,
                "Interview_Count": len(pids),
                "Participants": ", ".join(pids),
            }
        )
    cb_df = pd.DataFrame(cb_rows).sort_values(["Category", "Interview_Count"], ascending=[True, False])
    cb_df.to_csv(out_dir / "interview_codebook.csv", index=False)

    # 3. Theme summary & structured JSON
    theme_summary_rows = []
    theme_md_sections = []
    for t_id, meta in THEMES_META.items():
        pids = tm_df.loc[tm_df[t_id] == 1, "Participant_ID"].tolist()
        out_cnt = int(
            tm_df.loc[(tm_df[t_id] == 1) & (tm_df["Outsourcing_Exposure"] == "Outsourcing/Vendor")].shape[0]
        )
        codes_used = sorted(
            ic_df.loc[ic_df["Linked_Themes"].str.contains(t_id), "Code"].unique().tolist()
        )
        quotes = q_df[q_df["Participant_ID"].isin(pids)].head(3)
        quote_bullets = "\n".join(
            f'  - **{r["Participant_ID"]}** ({r["Participant_Profile"]}, {r["Organisation_Sector"]}): '
            f'"{r["Verbatim_Insight_Quote"]}" | *Recommendation:* "{r["Verbatim_Recommendation_Quote"]}"'
            for _, r in quotes.iterrows()
        )
        theme_summary_rows.append(
            {
                "Theme_ID": t_id,
                "Theme_Name": meta["name"],
                "Coding_Type": meta["coding_type"],
                "Interview_Count": len(pids),
                "Outsourcing_Participant_Count": out_cnt,
                "Participants": ", ".join(pids),
                "Related_RQs": ", ".join(meta["rqs"]),
            }
        )
        theme_md_sections.append(
            f"""### {t_id}: {meta["name"]}
- **Coding Approach:** {meta["coding_type"]}
- **Prevalence:** {len(pids)} / 15 records ({out_cnt} in Outsourcing/Vendor organisations)
- **Participants:** {", ".join(pids)}
- **Related Research Questions:** {", ".join(meta["rqs"])}
- **Supporting Codes:** {", ".join(f"`{c}`" for c in codes_used)}
- **Description:** {meta["description"]}
- **Representative Verbatim Quotations (from `Interview_Raw.csv`):**
{quote_bullets}
"""
        )

    ts_df = pd.DataFrame(theme_summary_rows)
    with open(out_dir / "qualitative_summary.json", "w", encoding="utf-8") as f:
        json.dump(
            {
                "n_interviews": len(df),
                "n_outsourcing": int((df["Outsourcing_Exposure"] == "Outsourcing/Vendor").sum()),
                "n_codes": len(cb_df),
                "n_themes": len(THEMES_META),
                "themes": theme_summary_rows,
                "provenance_caveat": "Interview_Raw.csv uses IDs SYN-I01..SYN-I15 and columns Illustrative_Insight_Synthetic / Recommendation_Synthetic (1-sentence summaries). All quotes are preserved verbatim from the file without fabrication.",
            },
            f,
            indent=2,
        )

    theme_summary_md = f"""# Qualitative Theme Summary (`INT01`–`INT15`)

> [!IMPORTANT]
> **Provenance & Methodological Note:** `Interview_Raw.csv` contains 15 records with original IDs `SYN-I01`–`SYN-I15` and 1-sentence text fields named `Illustrative_Insight_Synthetic` and `Recommendation_Synthetic`. Every quotation below is reproduced **verbatim** from the file. Because `n = 15` structured summaries do not constitute full verbatim interview transcripts, **thematic saturation is not claimed**, and provisional automated coding was audited against each source record via `interview_initial_codes.csv`.

## Theme Overview Table

{df_to_markdown(ts_df)}

---

## Detailed Theme Descriptions

{"".join(theme_md_sections)}
"""
    with open(out_dir / "interview_theme_summary.md", "w", encoding="utf-8") as f:
        f.write(theme_summary_md)

    # 4. Full qualitative findings narrative
    sector_dist = df["Organisation_Sector"].value_counts().reset_index()
    sector_dist.columns = ["Organisation_Sector", "Count"]

    qual_findings_md = f"""# Qualitative Interview Analysis Findings

## 1. Methodological Overview & Provenance Transparency
- **Dataset:** `Results/02_Cleaned_Data/Interview_Cleaned.csv` (`n = 15`, pseudonymised `INT01`–`INT15`, mapped from `SYN-I01`–`SYN-I15`).
- **Sector Composition:**
{df_to_markdown(sector_dist)}
- **Analytical Procedure:** Combined deductive (anchored in RQ1–RQ5 and the five ethical dimensions) and inductive coding. All 15 records were coded into {len(cb_df)} initial codes, grouped into 6 refined themes, and cross-tabulated in `interview_theme_matrix.csv`.
- **Saturation & Provenance Caveat:** This analysis **does not claim thematic saturation**. Furthermore, the raw file's `SYN-` identifiers and `*_Synthetic` column labels indicate structured illustrative summaries rather than verbatim human transcripts; findings should be verified against primary audio/transcript records before final journal submission.

## 2. Cross-Role and Cross-Organisational Patterns

### Outsourcing / Vendor Organisations (`INT01`, `INT02`, `INT04`, `INT07`, `INT11`, `INT15`; n = 6)
Outsourcing participants consistently highlight structural **client–vendor boundaries** that impede ethical AI implementation even when technical awareness exists:
- **Context deprivation:** `INT01` (Software Developer) reports: *"Developers may implement assigned features without knowing the complete product context."*
- **Decision–implementation split:** `INT02` (Senior Software Engineer) notes: *"The client controls product decisions while the vendor performs implementation."*
- **Contractual rigidity:** `INT07` (Project Manager) states: *"Ethical checks may be difficult to add when contracts define narrow delivery scope."*
- **QA & deadline squeeze:** `INT04` (QA Lead) and `INT11` (CTO/Technology Manager) describe how functional acceptance criteria and client deadlines crowd out AI-specific validation.
- **Post-deployment blindness:** `INT15` (DevOps/MLOps Engineer) observes: *"Vendor teams may not have access to client production monitoring systems."*

### Product Startups (`INT03`, `INT06`, `INT10`, `INT14`; n = 4)
Startup participants do not face contractual client-vendor walls, yet still experience acute implementation gaps driven by **resource scarcity and informal governance**:
- `INT03` (AI/ML Engineer): *"Small teams may lack dedicated staff for fairness and explainability checks."*
- `INT06` (Technical Lead): *"AI-use decisions may depend heavily on individual developers."*
- `INT10` (QA/Test Engineer): *"Teams may rely on conventional functional testing rather than AI-specific validation."*
- `INT14` (Product Manager): *"Users may not understand when AI influences a product decision."*

### Regulated & Enterprise Organisations — Minority & Contrasting Perspectives (`INT05`, `INT08`, `INT09`, `INT12`, `INT13`; n = 5)
Preserving minority/contrasting perspectives reveals an **asymmetry in ethical maturity** rather than uniform neglect:
- **Bank/FinTech (`INT05`, `INT13`):** Both participants acknowledge established baseline security/privacy processes, yet point out that AI-specific risks and fairness lag behind: `INT13` (Engineering Manager) states *"Security and privacy controls may be more mature than fairness evaluation,"* while `INT05` (Security Engineer) notes *"Established security review processes may not cover every AI-specific risk."*
- **Health Technology (`INT09`):** Highlights stronger domain-driven human-oversight norms: *"AI outputs in clinical settings require professional review and clear accountability."*
- **Telecommunications (`INT08`) & Enterprise IT (`INT12`):** Point to multi-vendor traceability challenges (`INT08`) and incomplete data provenance impeding explainability (`INT12`).

## 3. Synthesis of Practical Recommendations (RQ5)
Across all 15 records (`T5_Practical_Governance_Controls`), recommendations cluster into four actionable layers:
1. **Contractual & Specification Layer (`INT01`, `INT02`, `INT07`, `INT15`):** Embed ethical requirements, escalation contacts, client–vendor responsibility splits, and production monitoring access into contracts and specifications.
2. **Engineering & QA Workflow Layer (`INT03`, `INT04`, `INT05`, `INT10`, `INT12`, `INT13`):** Adopt lightweight risk-based checklists, reusable AI testing templates, AI-specific QA acceptance criteria, extended security reviews, dataset provenance/versioning, and fairness approval gates.
3. **Organisational Ownership Layer (`INT06`, `INT08`, `INT09`, `INT11`):** Assign a responsible-AI owner, enforce team-level review policies, maintain cross-vendor decision logs, and document human override procedures.
4. **User Transparency Layer (`INT14`):** Provide understandable user explanations and feedback channels where AI influences product decisions.
"""
    with open(out_dir / "qualitative_findings.md", "w", encoding="utf-8") as f:
        f.write(qual_findings_md)

    print(f"Stage 04 Qualitative Analysis complete: {len(cb_df)} codes, {len(THEMES_META)} themes across {len(df)} records.")


if __name__ == "__main__":
    main()
