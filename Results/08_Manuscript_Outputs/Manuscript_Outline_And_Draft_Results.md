# Evidence-Based Manuscript Outline & Draft Results Section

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
