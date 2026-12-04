#!/usr/bin/env python3
"""
Stage 07: Research Question Evaluation & Originality/Contribution Assessment
============================================================================
Generates:
  Results/06_Research_Question_Analysis/research_question_evaluation.md
  Results/06_Research_Question_Analysis/originality_and_contribution_assessment.md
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
    mm_dir = ROOT / cfg["paths"]["mixed_methods_dir"]
    out_dir = ROOT / cfg["paths"]["rq_dir"]
    out_dir.mkdir(parents=True, exist_ok=True)

    with open(tables_dir / "quantitative_results.json", "r", encoding="utf-8") as f:
        quant = json.load(f)
    with open(qual_dir / "qualitative_summary.json", "r", encoding="utf-8") as f:
        qual = json.load(f)
    rq_mat = pd.read_csv(mm_dir / "research_question_evidence_matrix.csv")

    gap_by_key = {r["Dimension_Key"]: r for r in quant["gap_table"]}
    out_by_type = {r["Organisation_Type"]: r for r in quant["outsourcing_table"]}

    rq_eval_md = f"""# Research Question Evaluation (RQ1–RQ5)

Every evaluation below is derived strictly from `Results/02_Cleaned_Data/Survey_Cleaned.csv` (`n = 114`, sensitivity-checked at `n = 115`) and `Results/02_Cleaned_Data/Interview_Cleaned.csv` (`n = 15`, `INT01`–`INT15`).

> [!IMPORTANT]
> **Methodological Boundaries:**
> 1. Survey implementation gaps measure *self-reported* perceived importance minus *self-reported* organisational implementation—not objectively audited unethical behaviour.
> 2. Qualitative records (`INT01`–`INT15`) originate from `Interview_Raw.csv` (`SYN-I01`–`SYN-I15`, `*_Synthetic` 1-sentence fields) and require primary transcript verification prior to journal submission.

---

## RQ1: What ethical AI practices are considered important by software professionals in the Bangladeshi software industry?
- **Relevant Survey Variables:** `Importance_Privacy`, `Importance_Fairness`, `Importance_Transparency`, `Importance_Accountability`, `Importance_Reliability_Security` (`n = 114`).
- **Relevant Interview Records:** `INT05` (privacy/security), `INT09` (clinical human oversight), `INT13` (fairness vs security maturity), `INT14` (user transparency).
- **Quantitative Findings:** Respondents rate all five ethical dimensions as highly important (5-point Likert scale):
  1. Reliability, Safety & Security: **M = {gap_by_key['Reliability_Security']['Importance_Mean']:.3f}**, Med = {gap_by_key['Reliability_Security']['Importance_Median']:.0f}
  2. Privacy & Data Protection: **M = {gap_by_key['Privacy']['Importance_Mean']:.3f}**, Med = {gap_by_key['Privacy']['Importance_Median']:.0f}
  3. Accountability & Human Oversight: **M = {gap_by_key['Accountability']['Importance_Mean']:.3f}**, Med = {gap_by_key['Accountability']['Importance_Median']:.0f}
  4. Transparency & Traceability: **M = {gap_by_key['Transparency']['Importance_Mean']:.3f}**, Med = {gap_by_key['Transparency']['Importance_Median']:.0f}
  5. Fairness & Non-Discrimination: **M = {gap_by_key['Fairness']['Importance_Mean']:.3f}**, Med = {gap_by_key['Fairness']['Importance_Median']:.0f}
- **Qualitative Findings:** Interviews corroborate strong practitioner awareness of security, privacy, and domain-critical human oversight (`INT05`, `INT09`, `INT13`), while highlighting comparatively lower operational familiarity with fairness evaluation and user-facing explainability (`INT03`, `INT13`, `INT14`).
- **Integrated Interpretation:** **Convergence.** Practitioners broadly endorse ethical AI principles, prioritising engineering-proximate qualities (reliability/security, privacy) slightly ahead of socio-technical qualities (transparency, fairness).
- **Sufficiency & Remaining Evidence Gaps:** Sufficient at the five-dimension level. However, the survey uses a single item per dimension and does not measure granular sub-practices (e.g., differential privacy, model cards, red-teaming).

---

## RQ2: To what extent are ethical AI practices implemented across software production activities?
- **Relevant Survey Variables:** `Implementation_*` (5 dimensions), paired `Gap_*` scores, `AI_use_frequency`, `AI_use_context_3way` (`n = 99`), `AI_use_context_sdlc_stage` (`n = 14`).
- **Relevant Interview Records:** `T3_Testing_Validation_Gaps` (`INT03`, `INT04`, `INT05`, `INT10`, `INT12`, `INT13`, `INT14`, `INT15`).
- **Quantitative Findings:** Reported implementation lags markedly behind perceived importance on every single dimension (all paired Wilcoxon `p_holm < 1e-15`, matched-pairs rank-biserial `r = 0.944` to `0.991`):
  - Highest implementation / smallest gap: Reliability, Safety & Security (`Impl M = {gap_by_key['Reliability_Security']['Implementation_Mean']:.3f}`, `Gap M = {gap_by_key['Reliability_Security']['Gap_Mean']:.3f}`) and Privacy (`Impl M = {gap_by_key['Privacy']['Implementation_Mean']:.3f}`, `Gap M = {gap_by_key['Privacy']['Gap_Mean']:.3f}`).
  - Lowest implementation / largest gaps: **Accountability & Human Oversight** (`Impl M = {gap_by_key['Accountability']['Implementation_Mean']:.3f}`, `Gap M = {gap_by_key['Accountability']['Gap_Mean']:.3f}`), **Fairness & Non-Discrimination** (`Impl M = {gap_by_key['Fairness']['Implementation_Mean']:.3f}`, `Gap M = {gap_by_key['Fairness']['Gap_Mean']:.3f}`), and **Transparency & Traceability** (`Impl M = {gap_by_key['Transparency']['Implementation_Mean']:.3f}`, `Gap M = {gap_by_key['Transparency']['Gap_Mean']:.3f}`).
  - Sensitivity check (`n = 115` vs `n = 114`): Maximum difference in any mean gap is `{quant['max_sensitivity_gap_diff']:.4f}` Likert points—conclusions are completely invariant.
- **Qualitative Findings:** Teams rely on conventional functional testing (`INT04`, `INT10`) and legacy security reviews (`INT05`), leaving fairness checks (`INT03`, `INT13`), data provenance (`INT12`), user transparency (`INT14`), and post-deployment monitoring (`INT15`) under-implemented.
- **Integrated Interpretation:** **Convergence.** Implementation follows a clear maturity gradient: practices that overlap with traditional software QA/security are moderately implemented, while AI-specific socio-technical governance remains weak.
- **Sufficiency & Remaining Evidence Gaps:** Sufficient for overall dimension-level implementation. Insufficient for SDLC-stage-by-stage implementation breakdown (only 14 Block-1 respondents reported specific SDLC stages) and lacks objective artifact verification (code, pipelines, audit logs).

---

## RQ3: What organisational, technical, professional, and resource-related factors explain the gaps between perceived importance and reported implementation?
- **Relevant Survey Variables:** `Main_barrier_clean`, `Organisational_guidance_grouped`, `AI_ethics_training`, `Organisation_type`, `Organisation_size_numeric_only` (`n = 99`), `Role_clean`, `Experience_standard_only` (`n = 99`), `AI_use_context_3way` (`n = 99`).
- **Relevant Interview Records:** `T4_Delivery_Resource_Pressure` (`INT01`, `INT03`, `INT04`, `INT06`, `INT11`), `T3_Testing_Validation_Gaps` (`INT10`, `INT12`).
- **Quantitative Findings:**
  - **Top reported primary barriers (`n = 114`):** Delivery pressure & tight deadlines (21.9%, `n = 25`), difficulty evaluating AI outputs / testing (13.2%, `n = 15`), data privacy/security/confidentiality concerns (12.3%, `n = 14`), lack of technical expertise (9.6%, `n = 11`), financial/resource constraints (8.8%, `n = 10`), lack of organisational AI policies (8.8%, `n = 10`), unclear accountability & ownership (7.0%, `n = 8`).
  - **Statistically significant subgroup predictors of Mean Gap (Holm-adjusted `p < 0.05`):**
    - *Organisational Guidance* (excl. Don't know): Mann-Whitney `U = 522.0, p_holm = 4.31e-07, |r| = 0.613` (significant on all 5 dimensions).
    - *AI Ethics Training*: Kruskal-Wallis `H = 26.21, p_holm = 6.03e-05, eps^2 = 0.211` (significant on all 5 dimensions).
    - *Organisation Type* (excl. Startup `n = 2`): Kruskal-Wallis `H = 19.01, p_holm = 0.00052, eps^2 = 0.156`.
    - *Organisation Size* (numeric bands, `n = 99`): Kruskal-Wallis `H = 16.16, p_holm = 0.00736, eps^2 = 0.151`.
  - **Non-significant factors:** Professional Role, Years of Experience, and AI-Use Context (all `p_holm >= 0.05`).
- **Qualitative Findings:** Deadlines and management prioritisation (`INT01`, `INT04`, `INT11`), small-team staffing limits (`INT03`), absence of formal policies (`INT06`), and lack of AI-specific testing tools (`INT10`) explain why implementation stalls despite high individual awareness.
- **Integrated Interpretation:** **Convergence & Complementarity.** Implementation gaps are predominantly driven by **organisational maturity** (formal guidance, structured training, organisational scale/type) and operational delivery pressure rather than individual role or years of experience.
- **Sufficiency & Remaining Evidence Gaps:** Strong cross-sectional associative evidence. Cross-sectional observational data cannot establish causality, and `Organisation_size` / `Experience` had 15 Block-3 records excluded from numeric-band tests due to incompatible response scales.

---

## RQ4: How do outsourcing arrangements, client–vendor relationships, and distributed organisational responsibilities influence ethical AI implementation?
- **Relevant Survey Variables:** `Organisation_type` (Outsourcing/vendor `n = 32` vs Enterprise/internal IT `n = 54` vs Product organisation `n = 26`), `Gap_Accountability`, `Main_barrier_clean` (Unclear accountability & ownership `n = 8`; Client requirements & limited context `n = 2`).
- **Relevant Interview Records:** `T1_Outsourcing_Boundaries` (`INT01`, `INT02`, `INT04`, `INT07`, `INT11`, `INT15`), `T2_Distributed_Accountability` (`INT02`, `INT06`, `INT07`, `INT08`, `INT09`, `INT11`).
- **Quantitative Findings:**
  - Outsourcing/vendor firms (`n = 32`) show a significantly wider overall gap (`M = {out_by_type['Outsourcing/vendor']['Mean_Gap']:.3f}`) than Enterprise/internal IT (`n = 54`, `M = {out_by_type['Enterprise/internal IT']['Mean_Gap']:.3f}`), far lower formal guidance (`28.1%` vs `84.8%`), `0.0%` regular formal training (vs `29.6%` in Enterprise), and the widest Fairness gap (`1.812`).
  - **Critical nuance:** Product organisations (`n = 26`) exhibit an equally wide or slightly wider Mean Gap (`M = {out_by_type['Product organisation']['Mean_Gap']:.3f}`) and even lower formal guidance (`20.8%`), demonstrating that outsourcing is one major pathway to wide gaps—not the sole pathway.
- **Qualitative Findings:** Outsourcing records articulate five distinct boundary mechanisms: incomplete product context (`INT01`), client-controlled product decisions (`INT02`), narrow contractual scope (`INT07`), multi-vendor ownership ambiguity (`INT08`), and lack of access to client production monitoring (`INT15`).
- **Integrated Interpretation:** **Complementarity with Nuanced Divergence.** Outsourcing creates structurally unique contractual and visibility barriers, while Product organisations suffer comparable gaps via informal governance and resource scarcity.
- **Sufficiency & Remaining Evidence Gaps:** **Partially sufficient.** The survey lacks dedicated variables for role-by-role responsibility allocation, international vs domestic client origin, contract type, and deployment-environment access. Collecting these variables in a follow-up survey or artifact study would substantially strengthen RQ4.

---

## RQ5: What practical measures can improve ethical AI implementation in resource-constrained software organisations?
- **Relevant Survey Variables:** `Organisational_guidance_grouped`, `AI_ethics_training`, `Main_barrier_clean` (identifying leverage points).
- **Relevant Interview Records:** `T5_Practical_Governance_Controls` (all 15 records: `INT01`–`INT15`).
- **Quantitative Findings:** Organisations with formal policy/training (`|r| = 0.613`) and structured AI ethics training (`eps^2 = 0.211`) exhibit substantially smaller gaps across all five ethical dimensions, indicating that formalising lightweight guidance and regular training are high-leverage organisational interventions.
- **Qualitative Findings:** Participants propose four pragmatic, resource-aware layers: (1) contractual ethical clauses, specs, escalation contacts, and monitoring access (`INT01`, `INT02`, `INT07`, `INT15`); (2) lightweight risk checklists, reusable QA templates, AI acceptance criteria, extended security reviews, provenance records, and fairness gates (`INT03`, `INT04`, `INT05`, `INT10`, `INT12`, `INT13`); (3) designated responsible-AI owners and documented override rules (`INT06`, `INT08`, `INT09`, `INT11`); and (4) user explanations and feedback channels (`INT14`).
- **Integrated Interpretation:** **Complementarity.** Quantitative effect sizes identify *where* organisational leverage lies (policy + training), while qualitative records specify *how* resource-constrained teams can operationalise controls without heavy bureaucracy.
- **Sufficiency & Remaining Evidence Gaps:** Sufficient to formulate evidence-informed, actionable recommendations. However, no longitudinal or interventional evaluation was conducted to verify effectiveness in practice.

---

## Summary Evidence Matrix

{df_to_markdown(rq_mat[["RQ", "Integration_Status", "Sufficiency_Assessment"]])}
"""

    contrib_md = f"""# Originality and Contribution Assessment

This assessment evaluates the five proposed contributions realistically against empirical software engineering (ESE) publication standards, strictly distinguishing what the current datasets demonstrate from what they do **not** demonstrate.

> [!NOTE]
> Literature comparisons below reference the preliminary corpus listed in `Dataset/Research_idea_dreaft.md` (Section 22, items 1–13). Per research integrity standards, all bibliographic metadata and DOIs for those works must be independently verified prior to manuscript submission.

| Potential Contribution | Contribution Type | What the Dataset Demonstrates | What It Does NOT Demonstrate | Comparison with Supplied Literature | Additional Evidence Needed to Strengthen |
|---|---|---|---|---|---|
| **1. Empirical evidence of ethical AI importance–implementation gaps** | Empirical contribution | Strong, consistent paired gaps across all 5 ethical dimensions (`n = 114`, all `p_holm < 1e-15`, rank-biserial `r = 0.944–0.991`), with Accountability (`1.59`) and Fairness (`1.52`) widest and Reliability/Security (`1.00`) narrowest; robust to duplicate sensitivity (`max diff = 0.005`). | Does not prove objective unethical behaviour or audit actual production code/models; single-item Likert scales per dimension cannot establish a validated psychometric instrument; non-probability sample (`n = 114`) is not statistically representative of all Bangladeshi IT firms. | Extends global principles-to-practice decoupling literature (e.g., Pant et al., 2024; Dotan et al., 2026; Ximenes et al., 2026 [verify metadata]) to an under-studied emerging-market software industry (Bangladesh; cf. Sultana et al., 2026 [verify]). | Multi-item validated scales, probability or stratified industry sampling, and objective artifact inspection (CI/CD checks, model cards, QA test suites). |
| **2. Organisational responsibility allocation in AI-enabled software production** | Partial empirical / conceptual contribution | Demonstrates that Accountability & Human Oversight has the largest gap (`1.59`), unclear accountability is cited by 7.0% as primary barrier, and qualitative records describe diffused ownership across clients, multiple vendors, and individual developers (`INT02`, `INT06`, `INT08`, `INT11`). | **Major gap:** `Survey_Raw.csv` does **not** include a role-by-role responsibility allocation matrix (who owns ethical requirements, data governance, fairness checks, code review, deployment approval, incident response). | Connects to distributed accountability discussions (e.g., Hossain et al., 2025 [verify]), but currently relies primarily on qualitative summaries rather than quantitative RACI/responsibility mapping. | Add a structured responsibility-allocation module in a follow-up survey and verify against real organisational governance documents/RACI charts. |
| **3. Outsourcing-related constraints on ethical AI implementation** | Empirical & practical contribution (nuanced) | Shows Outsourcing/vendor firms (`n = 32`) have significantly wider gaps (`1.52` vs `1.07`), much lower formal guidance (`28.1%` vs `84.8%`), and `0%` regular training compared to Enterprise/internal IT (`n = 54`), while qualitative records specify contractual, context, and monitoring barriers (`INT01`, `INT02`, `INT07`, `INT15`). | Does **not** show that outsourcing firms have worse gaps than Product organisations (`n = 26`, `Gap = 1.67`, `20.8%` formal guidance); does not distinguish international vs domestic outsourcing contracts or measure client-access quantitatively. | Adds a nuanced developing-country outsourcing perspective rarely quantified in Western-centric Responsible AI SE studies (e.g., Amugongo et al., 2023; Nirujan et al., 2026 [verify]). | Replace/verify `SYN-` interview summaries with verbatim transcripts from outsourcing practitioners; add contract-scope and client-access survey items. |
| **4. Differences between AI-assisted development and AI-enabled product development** | Null / refining empirical finding | Demonstrates **no statistically significant difference** in implementation gap or implementation level across AI-assisted development (`n = 33`), AI-enabled products (`n = 39`), and Both (`n = 27`) after Holm correction (`p_holm >= 0.05`). | Does not rule out subtle practice-level differences (e.g., coding-assistant IP/security risks vs ML model bias) because the survey only measured 5 broad ethical dimensions rather than context-specific risks. | Refines assumptions in emerging AI-assisted SE debt/risk work (e.g., Jahan et al., 2026 [verify]) by showing organisational governance maturity dominates context type at the macro level. | Context-specific practice checklists comparing coding-assistant governance (e.g., Copilot/LLM code review) vs ML product governance (e.g., bias/drift monitoring). |
| **5. Practical recommendations for resource-constrained software organisations** | Practical implication | Grounds recommendations in both high-leverage quantitative correlates (formal guidance `|r| = 0.61`, training `eps^2 = 0.21`) and concrete low-overhead qualitative proposals (checklists, QA templates, contractual clauses, extended security reviews, designated RAI owner). | Does not empirically test or evaluate whether adopting these recommendations reduces gaps in live organisations. | Complements heavyweight frameworks (NIST AI RMF, ISO/IEC 42001, SAFE-AI [verify]) with proportionate, contract-aware controls tailored to SMEs and outsourcing vendors. | Conduct a follow-up practitioner validation workshop, Delphi study, or pilot case study evaluating feasibility and adoption barriers. |

---

## Realistic Publication Readiness Assessment (ESE Standards)

- **Current Strengths:** Reproducible, transparent statistical pipeline; large, unambiguous effect sizes on paired importance–implementation gaps; clear demonstration that organisational governance and training outweigh individual demographics; nuanced finding that both Outsourcing and Product organisations lag Enterprise IT for distinct structural reasons.
- **Critical Blockers to Address Before Journal Submission:**
  1. **Interview Provenance:** `Interview_Raw.csv` currently contains `SYN-I01`–`SYN-I15` and `*_Synthetic` 1-sentence summaries. For any peer-reviewed empirical venue, this file **must** be replaced with verified, primary verbatim interview transcripts (with IRB/ethics approval and coding reliability documentation) or clearly excluded from empirical claims.
  2. **Survey Instrument Heterogeneity:** The three concatenated coding regimes in `Survey_Raw.csv` (especially Block 3's qualitative org sizes and overlapping experience bands) must be documented transparently in the Methodology/Threats to Validity section (e.g., pilot vs main wave evolution).
  3. **Missing Constructs:** Claims regarding *role-specific responsibility allocation* and *specific AI tools* should be scoped down to match what the dataset actually measures, or supplemented by targeted follow-up data collection.
"""

    with open(out_dir / "research_question_evaluation.md", "w", encoding="utf-8") as f:
        f.write(rq_eval_md)
    with open(out_dir / "originality_and_contribution_assessment.md", "w", encoding="utf-8") as f:
        f.write(contrib_md)

    print("Stage 07 RQ Evaluation & Contribution Assessment complete.")


if __name__ == "__main__":
    main()
