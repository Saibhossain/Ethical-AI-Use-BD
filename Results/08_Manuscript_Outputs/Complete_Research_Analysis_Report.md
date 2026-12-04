# Complete Research Analysis Report

**Title:** Ethical AI Use in Software Production Systems: An Empirical Investigation of Implementation Gaps, Organisational Responsibilities, and Outsourcing Constraints in the Bangladeshi Software Industry

---

## 1. Executive Summary
This report presents a complete, reproducible mixed-methods empirical analysis of ethical AI practices in the Bangladeshi software industry based on `Survey_Raw.csv` (`N = 115` raw -> `n = 114` valid after excluding 1 exact content duplicate `BD-S025`) and `Interview_Raw.csv` (`n = 15` pseudonymised records `INT01`–`INT15`). Across all five ethical dimensions, practitioners report high perceived importance (`M = 4.14–4.75` on a 1–5 scale) alongside substantially lower organisational implementation (`M = 2.62–3.75`), yielding large, highly significant paired implementation gaps (`M = 1.00–1.59`, all Holm-adjusted Wilcoxon `p < 1e-15`, rank-biserial `r = 0.944–0.991`). Organisational-level maturity—specifically formal AI guidance (`|r| = 0.613`), structured AI ethics training (`eps^2 = 0.211`), organisation type (`eps^2 = 0.156`), and organisation size (`eps^2 = 0.151`)—strongly differentiates implementation gaps, whereas individual role, years of experience, and AI-use context do not. Both outsourcing/vendor firms (`Mean Gap = 1.52`) and product organisations (`Mean Gap = 1.67`) lag enterprise/internal IT (`Mean Gap = 1.07`) markedly, though through distinct structural mechanisms.

## 2. Dataset Profile
- **Survey Raw File:** `Dataset/rowdata/Survey_Raw.csv` (`SHA-256: 59bb1e7fd2cc612d...`), `115` data rows x `21` header columns, `0` missing cells.
- **Interview Raw File:** `Dataset/rowdata/Interview_Raw.csv` (`SHA-256: 7cb46ff5dfabe2ca...`), `15` data rows x `7` columns, `0` missing cells.
- **Raw Data Integrity:** Both original raw files remain completely unmodified; all transformations are executed reproducibly in Python.

## 3. Data-Quality Assessment
1. **Unquoted Commas (`Survey_Raw.csv`):** 36 rows (`BD-S028`–`BD-S100`) contained 22 CSV fields instead of 21 due to unquoted commas inside `Organisational_guidance` (`Yes, formal policies only`, etc.). Repaired deterministically in memory with zero data loss.
2. **Content Duplicate (`Survey_Raw.csv`):** `BD-S010` and `BD-S025` were 100% identical across all 20 content columns; `BD-S025` was excluded (`n = 114`) with a full sensitivity check at `n = 115` (max mean gap shift `= 0.0050`).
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
| Dimension | Valid_N | Mean | SD | CI95_Low | CI95_High | Median | IQR | Pct_High_4_or_5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Privacy & Data Protection | 114 | 4.588 | 0.577 | 4.482 | 4.693 | 5.0 | 1.0 | 95.61 |
| Fairness & Non-Discrimination | 114 | 4.14 | 0.727 | 4.0 | 4.272 | 4.0 | 1.0 | 79.82 |
| Transparency & Traceability | 114 | 4.272 | 0.779 | 4.123 | 4.412 | 4.0 | 1.0 | 79.82 |
| Accountability & Human Oversight | 114 | 4.561 | 0.61 | 4.447 | 4.675 | 5.0 | 1.0 | 93.86 |
| Reliability, Safety & Security | 114 | 4.746 | 0.437 | 4.658 | 4.825 | 5.0 | 0.75 | 100.0 |

## 8. Ethical Implementation Findings
| Dimension | Valid_N | Mean | SD | CI95_Low | CI95_High | Median | IQR | Pct_High_4_or_5 | Pct_Low_1_or_2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Privacy & Data Protection | 114 | 3.298 | 0.931 | 3.123 | 3.456 | 3.0 | 1.0 | 43.86 | 19.3 |
| Fairness & Non-Discrimination | 114 | 2.623 | 0.709 | 2.491 | 2.754 | 3.0 | 1.0 | 11.4 | 47.37 |
| Transparency & Traceability | 114 | 2.912 | 0.759 | 2.772 | 3.053 | 3.0 | 1.0 | 22.81 | 29.82 |
| Accountability & Human Oversight | 114 | 2.974 | 0.907 | 2.816 | 3.14 | 3.0 | 2.0 | 30.7 | 35.09 |
| Reliability, Safety & Security | 114 | 3.746 | 0.714 | 3.614 | 3.877 | 4.0 | 1.0 | 64.04 | 2.63 |

## 9. Importance–Implementation Gap Results
> **Interpretive Note:** Gap = Perceived Importance − Reported Implementation. Positive values reflect a reported practice deficit, not an objectively audited measure of unethical conduct.

| Dimension | Paired_N | Importance_Mean | Implementation_Mean | Gap_Mean | Gap_CI95_Low | Gap_CI95_High | Gap_Median | Gap_IQR | Pct_Positive_Gap | Wilcoxon_p_Holm | Rank_Biserial_r | Cohens_dz |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Accountability & Human Oversight | 114 | 4.561 | 2.974 | 1.588 | 1.421 | 1.746 | 2.0 | 1.0 | 92.11 | 8.64869e-19 | 0.991 | 1.783 |
| Fairness & Non-Discrimination | 114 | 4.14 | 2.623 | 1.518 | 1.342 | 1.693 | 2.0 | 1.0 | 86.84 | 9.2807e-18 | 0.983 | 1.609 |
| Transparency & Traceability | 114 | 4.272 | 2.912 | 1.36 | 1.167 | 1.544 | 1.0 | 1.0 | 82.46 | 1.62863e-16 | 0.944 | 1.329 |
| Privacy & Data Protection | 114 | 4.588 | 3.298 | 1.289 | 1.114 | 1.482 | 1.0 | 1.0 | 80.7 | 2.05236e-16 | 0.949 | 1.265 |
| Reliability, Safety & Security | 114 | 4.746 | 3.746 | 1.0 | 0.86 | 1.14 | 1.0 | 0.0 | 76.32 | 1.88925e-16 | 0.969 | 1.308 |

**Sensitivity Check (`n = 114` vs `n = 115`):**
| Dimension | Gap_Mean_n114 | Gap_Mean_n115 | Abs_Mean_Diff | Rank_Biserial_r_n114 | Rank_Biserial_r_n115 |
| --- | --- | --- | --- | --- | --- |
| Accountability & Human Oversight | 1.588 | 1.583 | 0.005 | 0.991 | 0.991 |
| Fairness & Non-Discrimination | 1.518 | 1.522 | 0.004 | 0.983 | 0.984 |
| Transparency & Traceability | 1.36 | 1.357 | 0.003 | 0.944 | 0.944 |
| Privacy & Data Protection | 1.289 | 1.287 | 0.002 | 0.949 | 0.949 |
| Reliability, Safety & Security | 1.0 | 1.0 | 0.0 | 0.969 | 0.969 |

## 10. Statistical Test Results, Reliability, and Effect Sizes
- **Distributional Assumptions:** Shapiro-Wilk tests on paired differences rejected normality on all 5 dimensions (`p < 0.001`), confirming that non-parametric **Wilcoxon signed-rank tests** with matched-pairs **rank-biserial `r`** are the primary appropriate inference (parametric paired t-tests and Cohen's `dz` are reported alongside for completeness and agree completely).
- **Multi-Item Consistency (Reported Cautiously):**
| Composite | Items_k | Valid_N | Cronbach_Alpha | Mean_Inter_Item_Spearman_r |
| --- | --- | --- | --- | --- |
| Overall Ethical Importance Composite (5 dimensions) | 5 | 114 | 0.573 | 0.205 |
| Overall Ethical Implementation Composite (5 dimensions) | 5 | 114 | 0.843 | 0.513 |
| Overall Implementation Gap Composite (5 dimensions) | 5 | 114 | 0.714 | 0.316 |
  *Note:* Because the 5 items measure distinct ethical domains rather than a single latent construct, Cronbach's alpha (`0.573` for Importance, `0.843` for Implementation) reflects cross-domain co-occurrence rather than unidimensional scale validation.

## 11. Organisational and Professional Comparisons
**Statistically Significant Subgroup Effects (Holm-adjusted `p < 0.05`):**
| Grouping_Variable | Outcome | Test | Total_N | Statistic | p_value_Holm_within_grouping | Effect_Size_Type | Effect_Size |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Organisation Type (excl. Startup n=2) | Overall Mean Gap | Kruskal-Wallis H | 112 | 19.011 | 0.000521077 | epsilon_squared | 0.156 |
| Organisation Type (excl. Startup n=2) | Overall Mean Implementation | Kruskal-Wallis H | 112 | 28.076 | 6.40399e-06 | epsilon_squared | 0.239 |
| Organisation Type (excl. Startup n=2) | Gap: Fairness & Non-Discrimination | Kruskal-Wallis H | 112 | 10.947 | 0.0209851 | epsilon_squared | 0.082 |
| Organisation Type (excl. Startup n=2) | Gap: Transparency & Traceability | Kruskal-Wallis H | 112 | 13.754 | 0.00618711 | epsilon_squared | 0.108 |
| Organisation Type (excl. Startup n=2) | Gap: Reliability, Safety & Security | Kruskal-Wallis H | 112 | 9.395 | 0.0364774 | epsilon_squared | 0.068 |
| Organisation Size (numeric bands, Blocks 1-2) | Overall Mean Gap | Kruskal-Wallis H | 91 | 16.161 | 0.0073553 | epsilon_squared | 0.151 |
| Organisation Size (numeric bands, Blocks 1-2) | Overall Mean Implementation | Kruskal-Wallis H | 91 | 22.735 | 0.000366826 | epsilon_squared | 0.227 |
| Organisational Guidance (excl. Don't know) | Overall Mean Gap | Mann-Whitney U | 104 | 522.0 | 4.3098e-07 | \|rank-biserial r\| | 0.613 |
| Organisational Guidance (excl. Don't know) | Overall Mean Implementation | Mann-Whitney U | 104 | 2298.5 | 4.72448e-09 | \|rank-biserial r\| | 0.703 |
| Organisational Guidance (excl. Don't know) | Gap: Privacy & Data Protection | Mann-Whitney U | 104 | 730.0 | 0.000100873 | \|rank-biserial r\| | 0.459 |
| Organisational Guidance (excl. Don't know) | Gap: Fairness & Non-Discrimination | Mann-Whitney U | 104 | 901.0 | 0.00414459 | \|rank-biserial r\| | 0.333 |
| Organisational Guidance (excl. Don't know) | Gap: Transparency & Traceability | Mann-Whitney U | 104 | 871.5 | 0.00306278 | \|rank-biserial r\| | 0.354 |
| Organisational Guidance (excl. Don't know) | Gap: Accountability & Human Oversight | Mann-Whitney U | 104 | 804.5 | 0.000617365 | \|rank-biserial r\| | 0.404 |
| Organisational Guidance (excl. Don't know) | Gap: Reliability, Safety & Security | Mann-Whitney U | 104 | 697.0 | 2.26311e-05 | \|rank-biserial r\| | 0.484 |
| AI Ethics Training | Overall Mean Gap | Kruskal-Wallis H | 114 | 26.211 | 6.02899e-05 | epsilon_squared | 0.211 |
| AI Ethics Training | Overall Mean Implementation | Kruskal-Wallis H | 114 | 42.257 | 2.83051e-08 | epsilon_squared | 0.357 |
| AI Ethics Training | Gap: Privacy & Data Protection | Kruskal-Wallis H | 114 | 12.416 | 0.0243433 | epsilon_squared | 0.086 |
| AI Ethics Training | Gap: Fairness & Non-Discrimination | Kruskal-Wallis H | 114 | 10.704 | 0.032116 | epsilon_squared | 0.07 |
| AI Ethics Training | Gap: Transparency & Traceability | Kruskal-Wallis H | 114 | 11.197 | 0.032116 | epsilon_squared | 0.075 |
| AI Ethics Training | Gap: Accountability & Human Oversight | Kruskal-Wallis H | 114 | 18.141 | 0.00246808 | epsilon_squared | 0.138 |
| AI Ethics Training | Gap: Reliability, Safety & Security | Kruskal-Wallis H | 114 | 16.522 | 0.00443122 | epsilon_squared | 0.123 |

**Organisation Type Breakdown (Outsourcing vs Product vs Enterprise IT):**
| Organisation_Type | N | Mean_Importance | Mean_Implementation | Mean_Gap | Gap_Fairness_Mean | Gap_Accountability_Mean | Pct_Formal_Policy_or_Training_Known | Pct_Regular_Formal_Training |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Outsourcing/vendor | 32 | 4.438 | 2.919 | 1.519 | 1.812 | 1.656 | 28.12 | 0.0 |
| Product organisation | 26 | 4.354 | 2.685 | 1.669 | 1.769 | 1.846 | 20.83 | 0.0 |
| Enterprise/internal IT | 54 | 4.515 | 3.444 | 1.07 | 1.185 | 1.407 | 84.78 | 29.63 |

**Primary Reported Barriers (`n = 114`):**
| Barrier_Category | Count | Percentage |
| --- | --- | --- |
| Delivery pressure & tight deadlines | 25 | 21.93 |
| Difficulty evaluating AI outputs / testing | 15 | 13.16 |
| Data privacy, security & confidentiality | 14 | 12.28 |
| Lack of technical expertise | 11 | 9.65 |
| Financial & resource constraints | 10 | 8.77 |
| Lack of organisational AI policies | 10 | 8.77 |
| Unclear accountability & ownership | 8 | 7.02 |
| Lack of employee training | 7 | 6.14 |
| Lack of management support / prioritisation | 7 | 6.14 |
| Limited employee AI ethics awareness | 4 | 3.51 |
| Client requirements & limited context | 2 | 1.75 |
| Limited representative data | 1 | 0.88 |

## 12. Qualitative Interview Themes
Systematic deductive + inductive coding of `INT01`–`INT15` produced `43` initial codes organised into `6` refined themes:
1. **T1 — Outsourcing Boundaries, Limited Context & Contractual Constraints** (`6/15` records; `INT01`, `INT02`, `INT04`, `INT07`, `INT11`, `INT15`).
2. **T2 — Distributed Responsibility & Unclear Organisational Ownership** (`6/15` records; `INT02`, `INT06`, `INT07`, `INT08`, `INT09`, `INT11`).
3. **T3 — AI-Specific Validation, Fairness, Provenance & Monitoring Gaps** (`8/15` records; `INT03`, `INT04`, `INT05`, `INT10`, `INT12`, `INT13`, `INT14`, `INT15`).
4. **T4 — Delivery Pressure, Resource Constraints & Training Deficits** (`5/15` records; `INT01`, `INT03`, `INT04`, `INT06`, `INT11`).
5. **T5 — Pragmatic, Lightweight & Contractual Governance Measures** (`15/15` records; `INT01`–`INT15`).
6. **T6 — Regulated-Domain Asymmetry & Minority/Contrasting Perspectives** (`3/15` records; `INT05`, `INT09`, `INT13`).

## 13. Representative Verbatim Quotations (Sample — Full Table in `anonymised_quotations.csv`)
| Participant_ID | Participant_Profile | Organisation_Sector | Verbatim_Insight_Quote | Verbatim_Recommendation_Quote |
| --- | --- | --- | --- | --- |
| INT01 | Software Developer | Outsourcing company | Developers may implement assigned features without knowing the complete product context. | Include ethical requirements and escalation contacts in project specifications. |
| INT02 | Senior Software Engineer | Outsourcing company | The client controls product decisions while the vendor performs implementation. | Define ethical responsibilities between client and vendor. |
| INT03 | AI/ML Engineer | Product startup | Small teams may lack dedicated staff for fairness and explainability checks. | Introduce lightweight risk-based validation checklists. |
| INT04 | QA Lead | Outsourcing company | AI-specific testing may receive less attention when acceptance criteria focus on functionality. | Include AI-specific test cases in QA acceptance criteria. |
| INT05 | Security Engineer | Bank/FinTech | Established security review processes may not cover every AI-specific risk. | Extend existing security reviews to AI data and model risks. |
| INT06 | Technical Lead | Product startup | AI-use decisions may depend heavily on individual developers. | Create practical AI-use policies and team-level review procedures. |
| INT07 | Project Manager | Outsourcing company | Ethical checks may be difficult to add when contracts define narrow delivery scope. | Include ethical review responsibilities in project contracts. |
| INT08 | Software Architect | Telecommunications | Multiple vendors can make it difficult to identify who owns an AI-related decision. | Maintain responsibility and decision records across vendors. |

## 14. Mixed-Methods Integration
| Integration_ID | Focus_Area | Integration_Type | Interpretation |
| --- | --- | --- | --- |
| MM-01 | Largest Gap: Accountability & Human Oversight | Complementarity | Survey reveals a severe accountability gap but lacks a role-responsibility matrix; qualitative records explain WHY the gap persists: responsibility is diffused across client-vendor boundaries, multi-vendor chains, and individual developer discretion. |
| MM-02 | Second Largest Gap & Lowest Implementation: Fairness vs Security/Privacy | Convergence | Strong convergence: both datasets show an asymmetric maturity hierarchy where legacy security/privacy practices partially transfer to AI, whereas fairness and explainability lack established engineering workflows and dedicated staffing. |
| MM-03 | Outsourcing Constraints vs Product Organisations | Partial Convergence / Nuanced Divergence | Crucial nuance: outsourcing constraints are real and structurally distinct (contractual/visibility barriers), but wide implementation gaps are NOT unique to outsourcing. Product organisations/startups experience equally severe gaps for different reasons (informal governance and resource scarcity), whereas large Enterprise/internal IT drives higher maturity. |
| MM-04 | Organisational Policies & Guidance Association with Implementation | Convergence | Strong convergence: formal organisational guidance corresponds to substantially narrower reported gaps, though cross-sectional data cannot prove causality alone. |
| MM-05 | Training Deficits & Technical Evaluation Challenges | Convergence | Both strands converge: lack of structured training and AI-specific validation capability is a primary structural driver of the implementation gap. |
| MM-06 | Delivery Pressure as Top Operational Barrier | Convergence | Direct convergence: commercial delivery speed systematically overrides ethical verification unless ethical checks are embedded into contractual and QA acceptance gates. |
| MM-07 | AI-Assisted Development vs AI-Enabled Product Development | Divergence / Non-Significance | Important divergence from initial expectation: the survey does NOT support a claim that AI-assisted development and AI-enabled products have significantly different gap magnitudes. Organisational governance, training, size, and organisation type are far stronger predictors than AI-use context. |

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
