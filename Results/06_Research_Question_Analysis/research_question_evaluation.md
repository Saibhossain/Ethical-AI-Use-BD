# Research Question Evaluation (RQ1–RQ5)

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
  1. Reliability, Safety & Security: **M = 4.746**, Med = 5
  2. Privacy & Data Protection: **M = 4.588**, Med = 5
  3. Accountability & Human Oversight: **M = 4.561**, Med = 5
  4. Transparency & Traceability: **M = 4.272**, Med = 4
  5. Fairness & Non-Discrimination: **M = 4.140**, Med = 4
- **Qualitative Findings:** Interviews corroborate strong practitioner awareness of security, privacy, and domain-critical human oversight (`INT05`, `INT09`, `INT13`), while highlighting comparatively lower operational familiarity with fairness evaluation and user-facing explainability (`INT03`, `INT13`, `INT14`).
- **Integrated Interpretation:** **Convergence.** Practitioners broadly endorse ethical AI principles, prioritising engineering-proximate qualities (reliability/security, privacy) slightly ahead of socio-technical qualities (transparency, fairness).
- **Sufficiency & Remaining Evidence Gaps:** Sufficient at the five-dimension level. However, the survey uses a single item per dimension and does not measure granular sub-practices (e.g., differential privacy, model cards, red-teaming).

---

## RQ2: To what extent are ethical AI practices implemented across software production activities?
- **Relevant Survey Variables:** `Implementation_*` (5 dimensions), paired `Gap_*` scores, `AI_use_frequency`, `AI_use_context_3way` (`n = 99`), `AI_use_context_sdlc_stage` (`n = 14`).
- **Relevant Interview Records:** `T3_Testing_Validation_Gaps` (`INT03`, `INT04`, `INT05`, `INT10`, `INT12`, `INT13`, `INT14`, `INT15`).
- **Quantitative Findings:** Reported implementation lags markedly behind perceived importance on every single dimension (all paired Wilcoxon `p_holm < 1e-15`, matched-pairs rank-biserial `r = 0.944` to `0.991`):
  - Highest implementation / smallest gap: Reliability, Safety & Security (`Impl M = 3.746`, `Gap M = 1.000`) and Privacy (`Impl M = 3.298`, `Gap M = 1.289`).
  - Lowest implementation / largest gaps: **Accountability & Human Oversight** (`Impl M = 2.974`, `Gap M = 1.588`), **Fairness & Non-Discrimination** (`Impl M = 2.623`, `Gap M = 1.518`), and **Transparency & Traceability** (`Impl M = 2.912`, `Gap M = 1.360`).
  - Sensitivity check (`n = 115` vs `n = 114`): Maximum difference in any mean gap is `0.0050` Likert points—conclusions are completely invariant.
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
  - Outsourcing/vendor firms (`n = 32`) show a significantly wider overall gap (`M = 1.519`) than Enterprise/internal IT (`n = 54`, `M = 1.070`), far lower formal guidance (`28.1%` vs `84.8%`), `0.0%` regular formal training (vs `29.6%` in Enterprise), and the widest Fairness gap (`1.812`).
  - **Critical nuance:** Product organisations (`n = 26`) exhibit an equally wide or slightly wider Mean Gap (`M = 1.669`) and even lower formal guidance (`20.8%`), demonstrating that outsourcing is one major pathway to wide gaps—not the sole pathway.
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

| RQ | Integration_Status | Sufficiency_Assessment |
| --- | --- | --- |
| RQ1 | Convergence | Sufficient for dimension-level importance; limited for granular practice-level rankings (survey measures 5 broad dimensions, not sub-practices). |
| RQ2 | Convergence | Sufficient for overall dimension-level implementation gaps; limited for SDLC-stage-specific implementation (only 14 Block-1 respondents specified individual SDLC stages). |
| RQ3 | Convergence & Complementarity | Strong cross-sectional associative evidence; observational design cannot establish causal direction. |
| RQ4 | Complementarity & Nuanced Divergence | Partially sufficient: qualitative records illuminate outsourcing mechanisms (subject to synthetic-summary provenance caveat), while survey confirms Enterprise vs Outsourcing disparity but lacks direct responsibility-allocation and client-access variables. |
| RQ5 | Complementarity | Sufficient for generating grounded, pragmatic recommendations; however, interventions have not been empirically evaluated in longitudinal or field trials. |
