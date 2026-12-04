#!/usr/bin/env python3
"""
Stage 05: Mixed-Methods Integration
===================================
Integrates verified quantitative survey findings (Results/07_Tables/quantitative_results.json)
and qualitative interview findings (Results/03_Qualitative_Analysis/qualitative_summary.json).

Explicitly distinguishes Convergence, Complementarity, and Divergence without
forcing artificial agreement.

Generates in Results/04_Mixed_Methods_Integration/:
  - joint_display.csv
  - integrated_findings.md
  - research_question_evidence_matrix.csv
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from utils import ROOT, df_to_markdown, load_config


def main() -> None:
    cfg = load_config()
    tables_dir = ROOT / cfg["paths"]["tables_dir"]
    qual_dir = ROOT / cfg["paths"]["qualitative_dir"]
    out_dir = ROOT / cfg["paths"]["mixed_methods_dir"]
    out_dir.mkdir(parents=True, exist_ok=True)

    with open(tables_dir / "quantitative_results.json", "r", encoding="utf-8") as f:
        quant = json.load(f)
    with open(qual_dir / "qualitative_summary.json", "r", encoding="utf-8") as f:
        qual = json.load(f)

    gap_by_key = {r["Dimension_Key"]: r for r in quant["gap_table"]}
    out_by_type = {r["Organisation_Type"]: r for r in quant["outsourcing_table"]}
    barriers_top = quant["barriers_table"][:5]

    joint_rows = [
        {
            "Integration_ID": "MM-01",
            "Focus_Area": "Largest Gap: Accountability & Human Oversight",
            "Integration_Type": "Complementarity",
            "Quantitative_Finding": (
                f"Accountability & Human Oversight has the largest mean gap (M={gap_by_key['Accountability']['Gap_Mean']:.2f}, "
                f"Med={gap_by_key['Accountability']['Gap_Median']:.1f}, Wilcoxon p_holm={gap_by_key['Accountability']['Wilcoxon_p_Holm']:.2e}, "
                f"r={gap_by_key['Accountability']['Rank_Biserial_r']:.3f}; n=114). Unclear accountability/ownership is cited by 7.02% (8/114) as main barrier."
            ),
            "Qualitative_Theme": "T2_Distributed_Accountability (6/15 interviews)",
            "Supporting_Evidence": (
                "INT02 (client decides, vendor implements), INT06 (decisions depend on individual developers), "
                "INT08 (multi-vendor ownership ambiguity), INT09 (clinical accountability needs), INT11 (need designated RAI owner)."
            ),
            "Interpretation": (
                "Survey reveals a severe accountability gap but lacks a role-responsibility matrix; qualitative records explain WHY the gap persists: "
                "responsibility is diffused across client-vendor boundaries, multi-vendor chains, and individual developer discretion."
            ),
        },
        {
            "Integration_ID": "MM-02",
            "Focus_Area": "Second Largest Gap & Lowest Implementation: Fairness vs Security/Privacy",
            "Integration_Type": "Convergence",
            "Quantitative_Finding": (
                f"Fairness has the lowest reported implementation (M={gap_by_key['Fairness']['Implementation_Mean']:.2f}) and second-largest gap "
                f"(M={gap_by_key['Fairness']['Gap_Mean']:.2f}, r={gap_by_key['Fairness']['Rank_Biserial_r']:.3f}), whereas Reliability/Security has the "
                f"highest implementation (M={gap_by_key['Reliability_Security']['Implementation_Mean']:.2f}) and smallest gap (M={gap_by_key['Reliability_Security']['Gap_Mean']:.2f})."
            ),
            "Qualitative_Theme": "T3_Testing_Validation_Gaps (8/15) & T6_Domain_Maturity_Asymmetry (3/15)",
            "Supporting_Evidence": (
                "INT13 (Bank/FinTech): 'Security and privacy controls may be more mature than fairness evaluation.' "
                "INT03 (Startup): 'Small teams may lack dedicated staff for fairness and explainability checks.' "
                "INT05 (Bank/FinTech): established security reviews exist but miss AI-specific risks."
            ),
            "Interpretation": (
                "Strong convergence: both datasets show an asymmetric maturity hierarchy where legacy security/privacy practices partially transfer to AI, "
                "whereas fairness and explainability lack established engineering workflows and dedicated staffing."
            ),
        },
        {
            "Integration_ID": "MM-03",
            "Focus_Area": "Outsourcing Constraints vs Product Organisations",
            "Integration_Type": "Partial Convergence / Nuanced Divergence",
            "Quantitative_Finding": (
                f"Organisation Type significantly affects Mean Gap (Kruskal-Wallis H=19.01, p_holm=0.00052, eps^2=0.156). "
                f"Outsourcing/vendor (n=32, Mean Gap={out_by_type['Outsourcing/vendor']['Mean_Gap']:.2f}, 28.1% formal guidance, 0% regular training) "
                f"lags far behind Enterprise/internal IT (n=54, Mean Gap={out_by_type['Enterprise/internal IT']['Mean_Gap']:.2f}, 84.8% formal guidance, 29.6% regular training). "
                f"HOWEVER, Product organisations (n=26, Mean Gap={out_by_type['Product organisation']['Mean_Gap']:.2f}, 20.8% formal guidance) show an equally large or slightly larger gap than Outsourcing."
            ),
            "Qualitative_Theme": "T1_Outsourcing_Boundaries (6/15) & T4_Delivery_Resource_Pressure (5/15)",
            "Supporting_Evidence": (
                "Outsourcing (INT01, INT02, INT04, INT07, INT11, INT15) face contractual scope limits, missing product context, and no production monitoring access. "
                "Product startups (INT03, INT06, INT10, INT14) face small-team resource scarcity, informal governance, and manual testing."
            ),
            "Interpretation": (
                "Crucial nuance: outsourcing constraints are real and structurally distinct (contractual/visibility barriers), but wide implementation gaps are NOT unique to outsourcing. "
                "Product organisations/startups experience equally severe gaps for different reasons (informal governance and resource scarcity), whereas large Enterprise/internal IT drives higher maturity."
            ),
        },
        {
            "Integration_ID": "MM-04",
            "Focus_Area": "Organisational Policies & Guidance Association with Implementation",
            "Integration_Type": "Convergence",
            "Quantitative_Finding": (
                "Presence of formal policy/training (excl. Don't know) strongly lowers Mean Gap (Mann-Whitney U=522.0, p_holm=4.31e-07, |r|=0.613) "
                "and raises Mean Implementation (|r|=0.703), significant across all 5 dimensions. Lack of policies is cited by 8.77% (10/114) as main barrier."
            ),
            "Qualitative_Theme": "T2_Distributed_Accountability & T5_Practical_Governance_Controls",
            "Supporting_Evidence": (
                "INT06 notes that without formal policies, AI-use decisions depend on individual developers; "
                "INT05, INT07, INT11, INT13 emphasise embedding policies into existing security reviews, model approvals, and contracts."
            ),
            "Interpretation": (
                "Strong convergence: formal organisational guidance corresponds to substantially narrower reported gaps, though cross-sectional data cannot prove causality alone."
            ),
        },
        {
            "Integration_ID": "MM-05",
            "Focus_Area": "Training Deficits & Technical Evaluation Challenges",
            "Integration_Type": "Convergence",
            "Quantitative_Finding": (
                "AI Ethics Training strongly differentiates Mean Implementation (Kruskal-Wallis H=42.26, p_holm=2.83e-08, eps^2=0.357) and Mean Gap "
                "(H=26.21, p_holm=6.03e-05, eps^2=0.211) across all 5 dimensions. Regular formal training exists only in Enterprise/internal IT (29.6%), vs 0% in Outsourcing and Product orgs. "
                "Difficulty evaluating AI outputs (13.2%), lack of technical expertise (9.6%), and lack of training (6.1%) are top barriers."
            ),
            "Qualitative_Theme": "T3_Testing_Validation_Gaps & T4_Delivery_Resource_Pressure",
            "Supporting_Evidence": (
                "INT04 & INT10 highlight reliance on conventional functional/manual QA; INT06 flags training gaps; INT03 notes lack of specialist fairness/explainability staff."
            ),
            "Interpretation": (
                "Both strands converge: lack of structured training and AI-specific validation capability is a primary structural driver of the implementation gap."
            ),
        },
        {
            "Integration_ID": "MM-06",
            "Focus_Area": "Delivery Pressure as Top Operational Barrier",
            "Integration_Type": "Convergence",
            "Quantitative_Finding": (
                f"Delivery pressure & tight deadlines is the #1 reported main barrier ({barriers_top[0]['Count']}/114, {barriers_top[0]['Percentage']}%), "
                f"followed by difficulty evaluating AI outputs ({barriers_top[1]['Count']}/114, {barriers_top[1]['Percentage']}%)."
            ),
            "Qualitative_Theme": "T4_Delivery_Resource_Pressure (5/15 interviews)",
            "Supporting_Evidence": (
                "INT01 (deadline pressure), INT04 (delivery pressure crowding out AI testing), INT11 (balancing client deadlines, resources, and responsible development)."
            ),
            "Interpretation": (
                "Direct convergence: commercial delivery speed systematically overrides ethical verification unless ethical checks are embedded into contractual and QA acceptance gates."
            ),
        },
        {
            "Integration_ID": "MM-07",
            "Focus_Area": "AI-Assisted Development vs AI-Enabled Product Development",
            "Integration_Type": "Divergence / Non-Significance",
            "Quantitative_Finding": (
                "Across the 3 broad AI-use contexts (n=99 valid: AI-assisted n=33, AI-enabled product n=39, Both n=27), "
                "no statistically significant difference was found on Mean Gap, Mean Implementation, or any individual dimension after Holm correction (all p_holm >= 0.05)."
            ),
            "Qualitative_Theme": "T3_Testing_Validation_Gaps & T5_Practical_Governance_Controls",
            "Supporting_Evidence": (
                "Interview records do not explicitly stratify by AI-assisted coding vs AI-enabled products, though INT09/INT12/INT13/INT14 focus primarily on AI-enabled product/model risks "
                "(clinical outputs, dataset provenance, model approval, user transparency), whereas INT06 addresses developer AI-use discretion."
            ),
            "Interpretation": (
                "Important divergence from initial expectation: the survey does NOT support a claim that AI-assisted development and AI-enabled products have significantly different gap magnitudes. "
                "Organisational governance, training, size, and organisation type are far stronger predictors than AI-use context."
            ),
        },
    ]

    jd_df = pd.DataFrame(joint_rows)
    jd_df.to_csv(out_dir / "joint_display.csv", index=False)

    # Research question evidence matrix
    rq_matrix = [
        {
            "RQ": "RQ1",
            "Question": "What ethical AI practices are considered important by software professionals in the Bangladeshi software industry?",
            "Survey_Variables": "Importance_Privacy, Importance_Fairness, Importance_Transparency, Importance_Accountability, Importance_Reliability_Security",
            "Interview_Evidence": "T6_Domain_Maturity_Asymmetry (INT05, INT09, INT13); T3 (INT14)",
            "Quantitative_Summary": "All 5 dimensions rated high (Means 4.14–4.75 / 5.0; Medians 4–5). Ranked highest: Reliability/Security (M=4.75), Privacy (M=4.59), Accountability (M=4.56), Transparency (M=4.27), Fairness (M=4.14).",
            "Qualitative_Summary": "Qualitative records reinforce high awareness of security, privacy, and clinical human oversight, while noting lower operational familiarity with fairness and user-facing explainability.",
            "Integration_Status": "Convergence",
            "Sufficiency_Assessment": "Sufficient for dimension-level importance; limited for granular practice-level rankings (survey measures 5 broad dimensions, not sub-practices).",
        },
        {
            "RQ": "RQ2",
            "Question": "To what extent are ethical AI practices implemented across software production activities?",
            "Survey_Variables": "Implementation_* (5 dimensions), Gap_* (5 dimensions), AI_use_context, AI_use_frequency",
            "Interview_Evidence": "T3_Testing_Validation_Gaps (INT03, INT04, INT05, INT10, INT12, INT13, INT14, INT15); T2 (INT06, INT08)",
            "Quantitative_Summary": "Implementation is substantially lower than importance across all 5 dimensions (Means 2.62–3.75; all paired Wilcoxon p_holm < 1e-15, r = 0.944–0.991). Highest: Reliability/Security (3.75), Privacy (3.30); Lowest: Fairness (2.62), Transparency (2.91), Accountability (2.97).",
            "Qualitative_Summary": "Teams rely on conventional functional testing and legacy security reviews; fairness checks, dataset provenance, user transparency, and post-deployment monitoring are frequently absent.",
            "Integration_Status": "Convergence",
            "Sufficiency_Assessment": "Sufficient for overall dimension-level implementation gaps; limited for SDLC-stage-specific implementation (only 14 Block-1 respondents specified individual SDLC stages).",
        },
        {
            "RQ": "RQ3",
            "Question": "What organisational, technical, professional, and resource-related factors explain the gaps between perceived importance and reported implementation?",
            "Survey_Variables": "Main_barrier, Organisational_guidance, AI_ethics_training, Organisation_size, Organisation_type, Role, Experience, AI_use_context",
            "Interview_Evidence": "T4_Delivery_Resource_Pressure (INT01, INT03, INT04, INT06, INT11); T3 (INT10, INT12)",
            "Quantitative_Summary": "Top barriers: delivery pressure (21.9%), evaluating AI outputs (13.2%), privacy/security concerns (12.3%), technical expertise (9.6%), resources (8.8%), lack of policies (8.8%). Significant predictors of narrower gaps: formal guidance (|r|=0.613), AI ethics training (eps^2=0.211), Enterprise org type (eps^2=0.156), larger org size (eps^2=0.151). Role, Experience, and AI-use context were non-significant.",
            "Qualitative_Summary": "Explains mechanisms: deadlines crowd out AI testing, small teams lack specialist staff, and absence of policies leaves decisions to individual developer discretion.",
            "Integration_Status": "Convergence & Complementarity",
            "Sufficiency_Assessment": "Strong cross-sectional associative evidence; observational design cannot establish causal direction.",
        },
        {
            "RQ": "RQ4",
            "Question": "How do outsourcing arrangements, client–vendor relationships, and distributed organisational responsibilities influence ethical AI implementation?",
            "Survey_Variables": "Organisation_type (Outsourcing/vendor n=32 vs Enterprise n=54 vs Product n=26), Gap_Accountability, Main_barrier (Unclear accountability/ownership, Client requirements)",
            "Interview_Evidence": "T1_Outsourcing_Boundaries (INT01, INT02, INT04, INT07, INT11, INT15); T2_Distributed_Accountability (INT02, INT06, INT07, INT08, INT09, INT11)",
            "Quantitative_Summary": "Outsourcing/vendor firms show significantly larger gaps than Enterprise/internal IT (Mean Gap 1.52 vs 1.07; 28.1% vs 84.8% formal guidance; 0% vs 29.6% regular training) and the highest Fairness gap (1.81). However, Product organisations (n=26) show an equally wide gap (1.67). Survey lacks a direct role-by-role responsibility allocation matrix.",
            "Qualitative_Summary": "Outsourcing vendors report missing product context (INT01), client-controlled decisions (INT02), narrow contract scopes (INT07), multi-vendor ownership ambiguity (INT08), and no client production monitoring access (INT15).",
            "Integration_Status": "Complementarity & Nuanced Divergence",
            "Sufficiency_Assessment": "Partially sufficient: qualitative records illuminate outsourcing mechanisms (subject to synthetic-summary provenance caveat), while survey confirms Enterprise vs Outsourcing disparity but lacks direct responsibility-allocation and client-access variables.",
        },
        {
            "RQ": "RQ5",
            "Question": "What practical measures can improve ethical AI implementation in resource-constrained software organisations?",
            "Survey_Variables": "Organisational_guidance, AI_ethics_training, Main_barrier (indirect evidence of leverage points)",
            "Interview_Evidence": "T5_Practical_Governance_Controls (15/15 records: INT01–INT15)",
            "Quantitative_Summary": "Organisations with formal guidance and structured training exhibit large effect-size reductions in implementation gaps (|r|=0.613 for guidance; eps^2=0.211 for training), pointing to policy and training as high-leverage interventions.",
            "Qualitative_Summary": "All 15 records provide concrete low-overhead measures: contractual ethical clauses, ethical specs & escalation contacts, lightweight risk checklists, reusable QA templates, extended security reviews, provenance logs, fairness approval gates, and a designated RAI owner.",
            "Integration_Status": "Complementarity",
            "Sufficiency_Assessment": "Sufficient for generating grounded, pragmatic recommendations; however, interventions have not been empirically evaluated in longitudinal or field trials.",
        },
    ]
    rq_df = pd.DataFrame(rq_matrix)
    rq_df.to_csv(out_dir / "research_question_evidence_matrix.csv", index=False)

    integrated_md = f"""# Mixed-Methods Integrated Findings

## 1. Integration Strategy
This mixed-methods integration combines quantitative survey results (`n = 114` valid respondents; sensitivity-checked at `n = 115`) with qualitative thematic analysis of `n = 15` interview records (`INT01`–`INT15`). Following rigorous mixed-methods reporting standards, findings are explicitly classified into **Convergence**, **Complementarity**, and **Divergence** without forcing artificial agreement.

> [!NOTE]
> **Provenance Reminder:** Qualitative evidence is derived verbatim from `Interview_Raw.csv` (`SYN-I01`–`SYN-I15`, 1-sentence `*_Synthetic` fields). Interpret qualitative explanations as provisional corroborating evidence pending verification against primary interview transcripts.

## 2. Joint Display Summary

{df_to_markdown(jd_df[["Integration_ID", "Focus_Area", "Integration_Type", "Quantitative_Finding", "Qualitative_Theme", "Interpretation"]])}

## 3. Synthesis of Key Mixed-Methods Insights

1. **Why Accountability & Fairness Have the Widest Gaps (Convergence + Complementarity):**
   Survey respondents rate all five ethical dimensions as highly important (means 4.14–4.75), yet reported implementation lags severely across every dimension (all paired Wilcoxon `p_holm < 1e-15`, rank-biserial `r = 0.944–0.991`). Accountability (`Gap M = 1.59`) and Fairness (`Gap M = 1.52`) exhibit the largest gaps, while Reliability/Security (`Gap M = 1.00`, `Impl M = 3.75`) is comparatively more mature. Qualitative evidence explains this hierarchy: established engineering practices (security reviews, functional QA) partially cover reliability and privacy (`INT05`, `INT13`), whereas accountability is fractured across client–vendor and multi-vendor boundaries (`INT02`, `INT08`) and fairness lacks dedicated tools, staff, and approval gates (`INT03`, `INT10`, `INT13`).

2. **Governance & Training Outweigh Individual Role, Experience, and AI-Use Context (Convergence + Divergence):**
   Contrary to the assumption that AI-assisted coding and AI-enabled products produce different ethical gap magnitudes, survey subgroup tests show **no significant differences** by AI-use context (`n = 99`), professional role (`n = 114`), or years of experience (`n = 99`) after Holm correction. Instead, **organisational-level structures**—formal guidance (`|r| = 0.613`), AI ethics training (`eps^2 = 0.211`), organisation type (`eps^2 = 0.156`), and organisation size (`eps^2 = 0.151`)—strongly differentiate reported implementation.

3. **Outsourcing Constraints Are Real, Yet Product Organisations Face Equally Severe Gaps (Nuanced Divergence):**
   Outsourcing/vendor firms (`n = 32`, `Mean Gap = 1.52`, 0% regular training) trail Enterprise/internal IT (`n = 54`, `Mean Gap = 1.07`, 29.6% regular training) sharply, and qualitative accounts detail uniquely outsourcing-driven constraints: missing product context (`INT01`), narrow contracts (`INT07`), and blocked access to client production monitoring (`INT15`). Crucially, however, Product organisations (`n = 26`, `Mean Gap = 1.67`, 20.8% formal guidance) display an equally wide or slightly wider gap due to informal governance and small-team resource limits (`INT03`, `INT06`). Thus, the core divide in this dataset is between **regulated/large Enterprise IT** and **resource- or contract-constrained Outsourcing & Product organisations**.
"""
    with open(out_dir / "integrated_findings.md", "w", encoding="utf-8") as f:
        f.write(integrated_md)

    print(f"Stage 05 Mixed-Methods Integration complete: {len(jd_df)} joint display entries, {len(rq_df)} RQ mappings.")


if __name__ == "__main__":
    main()
