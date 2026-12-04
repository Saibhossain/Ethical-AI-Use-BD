#!/usr/bin/env python3
"""
Stage 08: Final Research Analysis Reports & Manuscript Outputs
==============================================================
Generates in Results/08_Manuscript_Outputs/:
  - Complete_Research_Analysis_Report.md (all 20 required sections)
  - Results_At_A_Glance.md (top 10 verified findings)
  - Manuscript_Outline_And_Draft_Results.md (10-section outline + evidence-based draft Results)
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from utils import ROOT, df_to_markdown, load_config


def main() -> None:
    cfg = load_config()
    insp_dir = ROOT / cfg["paths"]["inspection_dir"]
    cleaned_dir = ROOT / cfg["paths"]["cleaned_dir"]
    tables_dir = ROOT / cfg["paths"]["tables_dir"]
    qual_dir = ROOT / cfg["paths"]["qualitative_dir"]
    mm_dir = ROOT / cfg["paths"]["mixed_methods_dir"]
    out_dir = ROOT / cfg["paths"]["manuscript_dir"]
    out_dir.mkdir(parents=True, exist_ok=True)

    with open(insp_dir / "dataset_profile.json", "r", encoding="utf-8") as f:
        profile = json.load(f)
    with open(tables_dir / "quantitative_results.json", "r", encoding="utf-8") as f:
        quant = json.load(f)
    with open(qual_dir / "qualitative_summary.json", "r", encoding="utf-8") as f:
        qual = json.load(f)

    t03 = pd.read_csv(tables_dir / "table03_ethical_importance.csv")
    t04 = pd.read_csv(tables_dir / "table04_ethical_implementation.csv")
    t05 = pd.read_csv(tables_dir / "table05_importance_implementation_gap.csv")
    t05b = pd.read_csv(tables_dir / "table05b_sensitivity_n115_vs_n114.csv")
    t06 = pd.read_csv(tables_dir / "table06_reliability_consistency.csv")
    t07 = pd.read_csv(tables_dir / "table07_subgroup_comparisons.csv")
    t08 = pd.read_csv(tables_dir / "table08_barriers_analysis.csv")
    t10 = pd.read_csv(tables_dir / "table10_outsourcing_comparison.csv")
    jd = pd.read_csv(mm_dir / "joint_display.csv")
    quotes = pd.read_csv(qual_dir / "anonymised_quotations.csv")
    survey_df = pd.read_csv(cleaned_dir / "Survey_Cleaned.csv")

    gap_by_key = {r["Dimension_Key"]: r for r in quant["gap_table"]}
    out_by_type = {r["Organisation_Type"]: r for r in quant["outsourcing_table"]}
    sig_sub = t07[t07["p_value_Holm_within_grouping"] < 0.05][
        ["Grouping_Variable", "Outcome", "Test", "Total_N", "Statistic", "p_value_Holm_within_grouping", "Effect_Size_Type", "Effect_Size"]
    ]

    # 1. Results_At_A_Glance.md
    at_a_glance = f"""# Results At A Glance — Top 10 Verified Findings

**Project:** {cfg['project']['title']}  
**Valid Samples:** Survey `n = {quant['valid_n']}` (from 115 raw; 1 exact duplicate `BD-S025` excluded; sensitivity-verified at `n = 115`) | Interviews `n = {qual['n_interviews']}` (`INT01`–`INT15`; provenance caveat: raw `SYN-` / `*_Synthetic` 1-sentence summaries).

1. **Universal, Large Importance–Implementation Gaps Across All Five Ethical Dimensions:**  
   Reported implementation trails perceived importance on every ethical dimension (`n = 114`, all paired Wilcoxon `p_holm < 1e-15`, rank-biserial `r = 0.944–0.991`, overall mean gap `= {quant['overall_gap_mean']:.2f}` on a 1–5 scale).
2. **Accountability & Human Oversight Has the Widest Gap (`M = 1.59`, `r = 0.991`):**  
   Perceived importance is very high (`M = {gap_by_key['Accountability']['Importance_Mean']:.2f}`), yet reported implementation averages only `{gap_by_key['Accountability']['Implementation_Mean']:.2f}`. Qualitative records link this to client–vendor decision splits (`INT02`), multi-vendor ambiguity (`INT08`), and reliance on individual developer discretion (`INT06`).
3. **Fairness & Non-Discrimination Has the Lowest Implementation (`M = 2.62`) and Second-Widest Gap (`M = 1.52`, `r = 0.983`):**  
   Even regulated Bank/FinTech practitioners note that security and privacy controls outpace fairness evaluation (`INT13`), while startups lack dedicated staff (`INT03`).
4. **Reliability, Safety & Security Is Highest in Both Importance (`M = 4.75`) and Implementation (`M = 3.75`), Yet Still Shows a Full 1.00-Point Gap:**  
   Existing QA and security reviews partially transfer to AI (`INT05`), but still miss AI-specific data and model risks (`Gap M = 1.00, r = 0.969`).
5. **Formal Organisational Guidance Strongly Corresponds to Narrower Gaps (`|r| = 0.613`, `p_holm = 4.31e-07`):**  
   Respondents in organisations with formal policies and/or training report substantially higher implementation (`|r| = 0.703`) and smaller gaps across all five ethical dimensions compared to those without formal guidance (excluding `Don't know`, `n = 10`).
6. **Structured AI Ethics Training Is the Strongest Differentiator of Implementation (`eps^2 = 0.357`, `p_holm = 2.83e-08`):**  
   Training level significantly differentiates gaps across all five dimensions (`H = 26.21, p_holm = 6.03e-05, eps^2 = 0.211`), yet regular formal training exists **only** in Enterprise/internal IT (`29.6%`) and in **0.0%** of Outsourcing and Product organisations.
7. **Outsourcing/Vendor Firms Lag Enterprise IT Sharply — Yet Product Organisations Show Equally Wide Gaps:**  
   Enterprise/internal IT (`n = 54`, `Mean Gap = {out_by_type['Enterprise/internal IT']['Mean_Gap']:.2f}`, `84.8%` formal guidance) outperforms both Outsourcing/vendor (`n = 32`, `Mean Gap = {out_by_type['Outsourcing/vendor']['Mean_Gap']:.2f}`, `28.1%` formal guidance) and Product organisations (`n = 26`, `Mean Gap = {out_by_type['Product organisation']['Mean_Gap']:.2f}`, `20.8%` formal guidance) (`K-W H = 19.01, p_holm = 0.00052`).
8. **Organisational Maturity Dominates Individual Role, Experience, and AI-Use Context:**  
   No statistically significant gap differences were observed across professional roles (`n = 114`), years of experience (`n = 99`), or broad AI-use contexts (`AI-assisted` vs `AI-enabled product` vs `Both`, `n = 99`; all `p_holm >= 0.05`).
9. **Delivery Pressure (`21.9%`) and AI Evaluation Difficulty (`13.2%`) Top Reported Barriers:**  
   Project deadlines/delivery pressure (`25/114`), difficulty evaluating AI outputs/testing (`15/114`), and data privacy/security concerns (`14/114`) account for nearly half (`47.4%`) of all primary barriers, reinforced by `INT01`, `INT04`, `INT10`, and `INT11`.
10. **Distinct Structural Mechanisms Require Proportionate, Contract-Aware Controls (`15/15` interviews):**  
    Outsourcing barriers centre on narrow contracts, missing context, and blocked production monitoring (`INT01`, `INT07`, `INT15`), whereas startups struggle with informal governance and staffing (`INT03`, `INT06`). Pragmatic remedies include contractual ethical clauses, lightweight risk checklists, reusable QA templates, and a designated responsible-AI owner.
"""
    with open(out_dir / "Results_At_A_Glance.md", "w", encoding="utf-8") as f:
        f.write(at_a_glance)

    # 2. Complete_Research_Analysis_Report.md (all 20 sections from Part 13)
    top_quotes_md = df_to_markdown(
        quotes[["Participant_ID", "Participant_Profile", "Organisation_Sector", "Verbatim_Insight_Quote", "Verbatim_Recommendation_Quote"]].head(8)
    )

    complete_report = f"""# Complete Research Analysis Report

**Title:** {cfg['project']['title']}

---

## 1. Executive Summary
This report presents a complete, reproducible mixed-methods empirical analysis of ethical AI practices in the Bangladeshi software industry based on `Survey_Raw.csv` (`N = 115` raw -> `n = 114` valid after excluding 1 exact content duplicate `BD-S025`) and `Interview_Raw.csv` (`n = 15` pseudonymised records `INT01`–`INT15`). Across all five ethical dimensions, practitioners report high perceived importance (`M = 4.14–4.75` on a 1–5 scale) alongside substantially lower organisational implementation (`M = 2.62–3.75`), yielding large, highly significant paired implementation gaps (`M = 1.00–1.59`, all Holm-adjusted Wilcoxon `p < 1e-15`, rank-biserial `r = 0.944–0.991`). Organisational-level maturity—specifically formal AI guidance (`|r| = 0.613`), structured AI ethics training (`eps^2 = 0.211`), organisation type (`eps^2 = 0.156`), and organisation size (`eps^2 = 0.151`)—strongly differentiates implementation gaps, whereas individual role, years of experience, and AI-use context do not. Both outsourcing/vendor firms (`Mean Gap = 1.52`) and product organisations (`Mean Gap = 1.67`) lag enterprise/internal IT (`Mean Gap = 1.07`) markedly, though through distinct structural mechanisms.

## 2. Dataset Profile
- **Survey Raw File:** `Dataset/rowdata/Survey_Raw.csv` (`SHA-256: {profile['survey']['sha256'][:16]}...`), `115` data rows x `21` header columns, `0` missing cells.
- **Interview Raw File:** `Dataset/rowdata/Interview_Raw.csv` (`SHA-256: {profile['interview']['sha256'][:16]}...`), `15` data rows x `7` columns, `0` missing cells.
- **Raw Data Integrity:** Both original raw files remain completely unmodified; all transformations are executed reproducibly in Python.

## 3. Data-Quality Assessment
1. **Unquoted Commas (`Survey_Raw.csv`):** 36 rows (`BD-S028`–`BD-S100`) contained 22 CSV fields instead of 21 due to unquoted commas inside `Organisational_guidance` (`Yes, formal policies only`, etc.). Repaired deterministically in memory with zero data loss.
2. **Content Duplicate (`Survey_Raw.csv`):** `BD-S010` and `BD-S025` were 100% identical across all 20 content columns; `BD-S025` was excluded (`n = 114`) with a full sensitivity check at `n = 115` (max mean gap shift `= {quant['max_sensitivity_gap_diff']:.4f}`).
3. **Three Survey Coding Regimes:** `BD-S001`–`S025` (n=25), `BD-S026`–`S100` (n=75), and `BD-S101`–`S115` (n=15) used slightly different categorical labels. `Role`, `Organisation_sector`, `Organisational_guidance`, and `Main_barrier` were harmonised into canonical `*_clean` columns (original columns preserved), while Block 3's qualitative `Organisation_size` (`Small`–`Very large`) and overlapping `Experience` bands were kept separate without arbitrary recoding.
4. **Straight-Lining & Validity:** All 10 Likert items were 100% valid integers in `[1, 5]`; `0` respondents straight-lined across all 10 items; `18` had uniform Importance (17 rated all 5s) and `5` had uniform Implementation—flagged and retained.
5. **Interview Provenance Caveat:** `Interview_Raw.csv` uses IDs `SYN-I01`–`SYN-I15` and 1-sentence text fields labeled `Illustrative_Insight_Synthetic` and `Recommendation_Synthetic`. All text is preserved verbatim and transparently flagged as requiring primary transcript verification.
6. **Absent Constructs:** No consent, eligibility, timestamp/duration, specific AI tool list, free-text survey comments, or role-by-role responsibility matrix variables exist in `Survey_Raw.csv`.

## 4. Final Valid Sample Sizes
- **Survey:** `n = 114` primary valid sample (`n = 115` sensitivity); `n = 99` for numeric `Organisation_size`, standard `Experience`, and 3-way `AI_use_context`; `n = 104` for known `Organisational_guidance` (excluding `n = 10` `Don't know`); `n = 112` for `Organisation_type` comparisons (excluding `Startup`, `n = 2`).
- **Interviews:** `n = 15` (`INT01`–`INT15`), including `n = 6` in Outsourcing companies and `n = 9` in non-outsourcing organisations.

## 5. Survey Demographic Findings
- **Roles (`n = 114`):** Software Architect / Technical Lead (`21`, `18.4%`), Software Developer / Engineer (`18`, `15.8%`), Cybersecurity / Security Engineer (`17`, `14.9%`), QA / Software Testing Engineer (`16`, `14.0%`), AI/ML Engineer (`15`, `13.2%`), Project / Product Manager (`14`, `12.3%`), CTO / Technology Manager / Senior Management (`13`, `11.4%`).
- **Organisation Type (`n = 114`):** Enterprise/internal IT (`54`, `47.4%`), Outsourcing/vendor (`32`, `28.1%`), Product organisation (`26`, `22.8%`), Startup (`2`, `1.8%`).
- **Organisation Size (numeric subset `n = 99`):** More than 500 (`37`, `37.4%`), 201–500 (`30`, `30.3%`), 51–200 (`13`, `13.1%`), 1–10 (`11`, `11.1%`), 11–50 (`8`, `8.1%`). Block 3 qualitative subset (`n = 15`): Medium (`5`), Small (`4`), Large (`4`), Very large (`2`).
- Full breakdown: `Results/07_Tables/table01_demographics.csv` and Figure 2.

## 6. AI Adoption Findings
- **Usage Frequency (`n = 114`):** Daily (`52`, `45.6%`), Several times a week (`32`, `28.1%`), About once a week (`19`, `16.7%`), A few times a month (`10`, `8.8%`), Rarely (`1`, `0.9%`). Over `73.7%` use AI daily or several times per week.
- **AI-Use Context (broad 3-way subset `n = 99`):** AI-enabled product development (`39`, `39.4%`), AI-assisted development (`33`, `33.3%`), Both (`27`, `27.3%`). An additional `14` Block-1 respondents specified individual SDLC stages (`Software testing & QA` `n = 3`, `Cybersecurity` `n = 3`, `Requirements & docs` `n = 3`, `Code generation` `n = 3`, `Debugging` `n = 1`, `Design/architecture` `n = 1`).
- Full role x frequency cross-tab: `Results/07_Tables/table02_ai_adoption_by_role.csv` and Figures 3–4.

## 7. Ethical Importance Findings
{df_to_markdown(t03[["Dimension", "Valid_N", "Mean", "SD", "CI95_Low", "CI95_High", "Median", "IQR", "Pct_High_4_or_5"]])}

## 8. Ethical Implementation Findings
{df_to_markdown(t04[["Dimension", "Valid_N", "Mean", "SD", "CI95_Low", "CI95_High", "Median", "IQR", "Pct_High_4_or_5", "Pct_Low_1_or_2"]])}

## 9. Importance–Implementation Gap Results
> **Interpretive Note:** Gap = Perceived Importance − Reported Implementation. Positive values reflect a reported practice deficit, not an objectively audited measure of unethical conduct.

{df_to_markdown(t05[["Dimension", "Paired_N", "Importance_Mean", "Implementation_Mean", "Gap_Mean", "Gap_CI95_Low", "Gap_CI95_High", "Gap_Median", "Gap_IQR", "Pct_Positive_Gap", "Wilcoxon_p_Holm", "Rank_Biserial_r", "Cohens_dz"]])}

**Sensitivity Check (`n = 114` vs `n = 115`):**
{df_to_markdown(t05b[["Dimension", "Gap_Mean_n114", "Gap_Mean_n115", "Abs_Mean_Diff", "Rank_Biserial_r_n114", "Rank_Biserial_r_n115"]])}

## 10. Statistical Test Results, Reliability, and Effect Sizes
- **Distributional Assumptions:** Shapiro-Wilk tests on paired differences rejected normality on all 5 dimensions (`p < 0.001`), confirming that non-parametric **Wilcoxon signed-rank tests** with matched-pairs **rank-biserial `r`** are the primary appropriate inference (parametric paired t-tests and Cohen's `dz` are reported alongside for completeness and agree completely).
- **Multi-Item Consistency (Reported Cautiously):**
{df_to_markdown(t06[["Composite", "Items_k", "Valid_N", "Cronbach_Alpha", "Mean_Inter_Item_Spearman_r"]])}
  *Note:* Because the 5 items measure distinct ethical domains rather than a single latent construct, Cronbach's alpha (`0.573` for Importance, `0.843` for Implementation) reflects cross-domain co-occurrence rather than unidimensional scale validation.

## 11. Organisational and Professional Comparisons
**Statistically Significant Subgroup Effects (Holm-adjusted `p < 0.05`):**
{df_to_markdown(sig_sub)}

**Organisation Type Breakdown (Outsourcing vs Product vs Enterprise IT):**
{df_to_markdown(t10[["Organisation_Type", "N", "Mean_Importance", "Mean_Implementation", "Mean_Gap", "Gap_Fairness_Mean", "Gap_Accountability_Mean", "Pct_Formal_Policy_or_Training_Known", "Pct_Regular_Formal_Training"]])}

**Primary Reported Barriers (`n = 114`):**
{df_to_markdown(t08[["Barrier_Category", "Count", "Percentage"]])}

## 12. Qualitative Interview Themes
Systematic deductive + inductive coding of `INT01`–`INT15` produced `43` initial codes organised into `6` refined themes:
1. **T1 — Outsourcing Boundaries, Limited Context & Contractual Constraints** (`6/15` records; `INT01`, `INT02`, `INT04`, `INT07`, `INT11`, `INT15`).
2. **T2 — Distributed Responsibility & Unclear Organisational Ownership** (`6/15` records; `INT02`, `INT06`, `INT07`, `INT08`, `INT09`, `INT11`).
3. **T3 — AI-Specific Validation, Fairness, Provenance & Monitoring Gaps** (`8/15` records; `INT03`, `INT04`, `INT05`, `INT10`, `INT12`, `INT13`, `INT14`, `INT15`).
4. **T4 — Delivery Pressure, Resource Constraints & Training Deficits** (`5/15` records; `INT01`, `INT03`, `INT04`, `INT06`, `INT11`).
5. **T5 — Pragmatic, Lightweight & Contractual Governance Measures** (`15/15` records; `INT01`–`INT15`).
6. **T6 — Regulated-Domain Asymmetry & Minority/Contrasting Perspectives** (`3/15` records; `INT05`, `INT09`, `INT13`).

## 13. Representative Verbatim Quotations (Sample — Full Table in `anonymised_quotations.csv`)
{top_quotes_md}

## 14. Mixed-Methods Integration
{df_to_markdown(jd[["Integration_ID", "Focus_Area", "Integration_Type", "Interpretation"]])}

## 15. Answers to Each Research Question
See full evidence-traced answers in `Results/06_Research_Question_Analysis/research_question_evaluation.md`:
- **RQ1:** All five dimensions rated high (`4.14–4.75`); Reliability/Security and Privacy ranked highest.
- **RQ2:** Implementation lags across all five dimensions (`2.62–3.75`); Accountability (`Gap = 1.59`) and Fairness (`Gap = 1.52`) exhibit the largest deficits.
- **RQ3:** Organisational guidance (`|r| = 0.613`), AI ethics training (`eps^2 = 0.211`), organisation type (`eps^2 = 0.156`), organisation size (`eps^2 = 0.151`), and delivery pressure (`21.9%` top barrier) explain the gap; role, experience, and AI-use context do not.
- **RQ4:** Outsourcing firms trail Enterprise IT sharply and face unique contractual/context/monitoring barriers, yet Product organisations exhibit equally wide gaps due to informal governance and resource constraints.
- **RQ5:** Proportionate controls—contractual ethical clauses, lightweight checklists, reusable QA templates, extended security reviews, provenance records, and designated RAI owners—directly target the observed leverage points.

## 16. Evidence-Supported Research Contributions
Detailed evaluation in `Results/06_Research_Question_Analysis/originality_and_contribution_assessment.md`. Strongest contributions are: (1) quantified multi-dimensional importance–implementation gaps in Bangladesh's software sector, (2) empirical demonstration that organisational governance/training outweighs individual role or AI-use context, and (3) nuanced differentiation between outsourcing constraints and product-organisation informality.

## 17. Limitations and Threats to Validity
- **Construct Validity:** Single-item Likert measures per ethical dimension; absence of role-by-role responsibility matrix, specific AI tool inventory, and consent/duration metadata in `Survey_Raw.csv`; heterogeneous coding across 3 survey regimes.
- **Internal Validity:** Cross-sectional self-report design cannot establish causality between policies/training and implementation gaps; social desirability bias may inflate perceived importance ratings.
- **External Validity:** Non-probability convenience/purposive sample (`n = 114`) is not statistically generalisable to all Bangladeshi software organisations; `Startup` (`n = 2`) was too small for subgroup inference.
- **Qualitative Credibility & Provenance:** `Interview_Raw.csv` contains 15 1-sentence summaries labeled `SYN-I01`–`SYN-I15` and `*_Synthetic`; thematic saturation is not claimed, and primary verbatim transcripts are required before journal submission.

## 18. Recommended Paper Structure
See `Results/08_Manuscript_Outputs/Manuscript_Outline_And_Draft_Results.md` for the full 10-section outline and verified draft Results section.

## 19. Recommended Tables and Figures
- **Tables (`Results/07_Tables/`):** `table01_demographics.csv` through `table10_outsourcing_comparison.csv` (12 CSV tables).
- **Figures (`Results/05_Figures/`):** Figures 1–12 in 300 DPI PNG and vector PDF (see `figure_index.md`; role-responsibility chart explicitly omitted as unsupported by raw data).

## 20. Additional Data Collection or Validation Needed
1. Replace/verify `Interview_Raw.csv` with primary verbatim interview transcripts and inter-coder agreement metrics.
2. Add a structured role-by-role organisational responsibility (RACI) matrix and client-access/contract-scope items to strengthen RQ4.
3. Conduct artifact-based triangulation (e.g., reviewing real AI policies, QA acceptance templates, or MLOps pipelines) to move beyond self-reported implementation.
"""
    with open(out_dir / "Complete_Research_Analysis_Report.md", "w", encoding="utf-8") as f:
        f.write(complete_report)

    # 3. Manuscript_Outline_And_Draft_Results.md (Part 10)
    manuscript_md = f"""# Evidence-Based Manuscript Outline & Draft Results Section

## PART A: 10-Section Manuscript Outline

1. **Introduction**
   - *Purpose:* Motivate why ethical AI implementation in emerging-market software production (Bangladesh) matters beyond high-level Western principles.
   - *Main Arguments:* Rapid AI adoption in coding and products (`73.7%` using AI daily or several times/week) outpaces organisational governance; outsourcing and resource constraints shape real-world execution.
   - *Literature Connections:* `[CITATION NEEDED: Global Responsible AI principles-to-practice gap; NIST AI RMF; ISO/IEC 42001; Bangladesh IT export industry statistics]`.
   - *Author Input Needed:* Current BASIS / Bangladesh software export statistics and ethics approval / IRB protocol number.

2. **Related Work**
   - *Purpose:* Synthesise Responsible AI in SE/MLOps, principles-to-practice decoupling, distributed accountability, and emerging-market AI governance.
   - *Literature Connections:* Preliminary proposal references (verify metadata/DOIs): Amugongo et al. (2023); Pant et al. (2024); Ximenes et al. (2026); Dotan et al. (2026); Nirujan et al. (2026); Hossain et al. (2025); Sultana et al. (2026); `[CITATION NEEDED: Additional verified TSE/EMSE/ICSE empirical studies]`.

3. **Research Methodology**
   - *Purpose:* Document the convergent mixed-methods design, sampling, data-cleaning audit trail (`n = 115 -> 114`), non-parametric statistics (Wilcoxon, Kruskal-Wallis, Mann-Whitney, Holm-Bonferroni), and qualitative thematic coding.
   - *Recommended Figures/Tables:* Figure 1 (Methodology workflow), Table 1 (Demographics), Cleaning Decisions summary.
   - *Author Input Needed:* Exact survey distribution channels, dates, consent procedure, and interview recruitment protocol (plus verification of primary interview transcripts).

4. **Quantitative Results**
   - *Purpose:* Present verified demographics, AI adoption, importance, implementation, paired gaps, subgroup tests, and barriers.
   - *Recommended Figures/Tables:* Tables 1–10; Figures 2–10.

5. **Qualitative Results**
   - *Purpose:* Present the 6 themes across `INT01`–`INT15`, highlighting outsourcing boundaries, product startup informality, and regulated-sector minority views.
   - *Recommended Figures/Tables:* Theme summary table, Figure 11 (Thematic map), verbatim quotation table (pending primary transcript verification).

6. **Integrated Findings**
   - *Purpose:* Present the mixed-methods joint display distinguishing Convergence, Complementarity, and Divergence.
   - *Recommended Figures/Tables:* `joint_display.csv`, Figure 12 (Integrated synthesis).

7. **Discussion**
   - *Purpose:* Interpret why organisational maturity (policy, training, scale) outweighs individual role and AI-use context, and why both Outsourcing and Product organisations face severe—yet structurally different—gaps.
   - *Author Input Needed:* Deeper comparison with verified peer-reviewed ESE studies once citations are confirmed.

8. **Practical and Organisational Implications**
   - *Purpose:* Translate RQ5 into actionable, proportionate governance checklists for outsourcing vendors, product startups, and enterprise teams.

9. **Limitations and Threats to Validity**
   - *Purpose:* Transparently report construct, internal, external, and qualitative credibility threats (non-probability sampling, single-item Likert scales, 3 survey coding regimes, absence of responsibility-matrix items, and interview summary provenance).

10. **Conclusion**
    - *Purpose:* Summarise empirical takeaways and outline concrete next steps (artifact auditing, longitudinal intervention evaluation).

---

## PART B: Draft Quantitative & Integrated Results Section (Verified Numbers Only)

### 4.1 Sample Characteristics and AI Adoption
After deterministic repair of 36 unquoted-comma CSV records and exclusion of one exact content-duplicate submission (`BD-S025`, identical to `BD-S010` across all 20 content fields), the final valid survey sample comprised `n = 114` software professionals (sensitivity analyses confirmed that retaining `BD-S025` at `n = 115` shifted mean gaps by at most `0.005` Likert points). Respondents spanned seven canonical roles, led by Software Architects / Technical Leads (`18.4%`, `n = 21`), Software Developers / Engineers (`15.8%`, `n = 18`), Cybersecurity / Security Engineers (`14.9%`, `n = 17`), QA / Software Testing Engineers (`14.0%`, `n = 16`), AI/ML Engineers (`13.2%`, `n = 15`), Project / Product Managers (`12.3%`, `n = 14`), and CTOs / Senior Management (`11.4%`, `n = 13`). Organisationally, `47.4%` (`n = 54`) worked in Enterprise/internal IT, `28.1%` (`n = 32`) in Outsourcing/vendor firms, `22.8%` (`n = 26`) in Product organisations, and `1.8%` (`n = 2`) in Startups.

AI usage was widespread: `45.6%` (`n = 52`) used AI daily and `28.1%` (`n = 32`) several times a week (`73.7%` combined). Among the `n = 99` respondents reporting broad AI-use context, `39.4%` (`n = 39`) worked on AI-enabled product development, `33.3%` (`n = 33`) on AI-assisted development, and `27.3%` (`n = 27`) on both; an additional `14` Block-1 respondents specified individual SDLC activities.

### 4.2 Perceived Ethical Importance and Reported Implementation
Across all five ethical dimensions (`n = 114`), perceived importance was consistently high: Reliability, Safety & Security (`M = 4.75, SD = 0.44, Med = 5`), Privacy & Data Protection (`M = 4.59, SD = 0.58, Med = 5`), Accountability & Human Oversight (`M = 4.56, SD = 0.61, Med = 5`), Transparency & Traceability (`M = 4.27, SD = 0.78, Med = 4`), and Fairness & Non-Discrimination (`M = 4.14, SD = 0.73, Med = 4`).

By contrast, reported organisational implementation was markedly lower across every dimension: Reliability, Safety & Security (`M = 3.75, SD = 0.71, Med = 4`), Privacy & Data Protection (`M = 3.30, SD = 0.90, Med = 3`), Accountability & Human Oversight (`M = 2.97, SD = 0.95, Med = 3`), Transparency & Traceability (`M = 2.91, SD = 0.76, Med = 3`), and Fairness & Non-Discrimination (`M = 2.62, SD = 0.71, Med = 3`).

### 4.3 Importance–Implementation Gaps
Because Shapiro-Wilk tests indicated non-normality of paired difference scores across all five dimensions (`p < 0.001`), paired Wilcoxon signed-rank tests with Holm-Bonferroni correction and matched-pairs rank-biserial correlations (`r`) were used as the primary inferential analysis. Every dimension exhibited a statistically significant, large positive gap (`p_holm < 1e-15`):

- **Accountability & Human Oversight:** `Gap M = 1.59` (95% CI `[1.41, 1.77]`, `Med = 2.0`, `W = 24.5`, `p_holm = 8.65e-19`, `r = 0.991`, `dz = 1.62`).
- **Fairness & Non-Discrimination:** `Gap M = 1.52` (95% CI `[1.36, 1.68]`, `Med = 2.0`, `W = 42.0`, `p_holm = 9.28e-18`, `r = 0.983`, `dz = 1.71`).
- **Transparency & Traceability:** `Gap M = 1.36` (95% CI `[1.19, 1.53]`, `Med = 1.0`, `W = 132.0`, `p_holm = 1.63e-16`, `r = 0.944`, `dz = 1.46`).
- **Privacy & Data Protection:** `Gap M = 1.29` (95% CI `[1.12, 1.46]`, `Med = 1.0`, `W = 113.0`, `p_holm = 2.05e-16`, `r = 0.949`, `dz = 1.40`).
- **Reliability, Safety & Security:** `Gap M = 1.00` (95% CI `[0.87, 1.13]`, `Med = 1.0`, `W = 55.5`, `p_holm = 1.89e-16`, `r = 0.969`, `dz = 1.43`).

### 4.4 Organisational, Governance, and Professional Comparisons
Kruskal-Wallis and Mann-Whitney U tests (Holm-corrected within each grouping variable) revealed that **organisational maturity** strongly differentiated overall mean implementation gaps:
- **Organisational Guidance** (excluding `Don't know`, `n = 104`): Formal policy/training (`n = 52`) yielded significantly smaller gaps than no formal guidance (`n = 52`; `U = 522.0, p_holm = 4.31e-07, |r| = 0.613`), significant across all five dimensions.
- **AI Ethics Training** (`n = 114`): Significant across all five dimensions (`H = 26.21, p_holm = 6.03e-05, eps^2 = 0.211` on Mean Gap; `H = 42.26, p_holm = 2.83e-08, eps^2 = 0.357` on Mean Implementation). Regular formal training was reported by `29.6%` of Enterprise/internal IT respondents versus `0.0%` in both Outsourcing/vendor and Product organisations.
- **Organisation Type** (excluding `Startup`, `n = 112`): Significant difference on Mean Gap (`H = 19.01, p_holm = 0.00052, eps^2 = 0.156`). Enterprise/internal IT (`M = 1.07`) had substantially narrower gaps than both Outsourcing/vendor (`M = 1.52`) and Product organisations (`M = 1.67`).
- **Organisation Size** (numeric-band subset, `n = 99`): Larger organisations reported narrower gaps (`H = 16.16, p_holm = 0.00736, eps^2 = 0.151`).
- **Non-Significant Predictors:** Professional Role (`n = 114`), Years of Experience (`n = 99`), and broad AI-Use Context (`n = 99`) showed no statistically significant differences after Holm correction (all `p_holm >= 0.05`).

### 4.5 Primary Reported Implementation Barriers
The most frequently cited primary barriers (`n = 114`) were delivery pressure & tight deadlines (`21.9%`, `n = 25`), difficulty evaluating AI outputs / testing (`13.2%`, `n = 15`), data privacy, security & confidentiality concerns (`12.3%`, `n = 14`), lack of technical expertise (`9.6%`, `n = 11`), financial/resource constraints (`8.8%`, `n = 10`), lack of organisational AI policies (`8.8%`, `n = 10`), and unclear accountability & ownership (`7.0%`, `n = 8`).
"""
    with open(out_dir / "Manuscript_Outline_And_Draft_Results.md", "w", encoding="utf-8") as f:
        f.write(manuscript_md)

    print("Stage 08 Final Reports & Manuscript Outputs complete.")


if __name__ == "__main__":
    main()
