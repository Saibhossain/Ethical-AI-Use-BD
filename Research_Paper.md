# Ethical AI in Software Production: An Empirical Study of Organisational Governance and Implementation Gaps in Bangladesh

**Authors:** [AUTHOR NAMES AND AFFILIATIONS — AUTHOR TO CONFIRM]  
**Corresponding Author:** [AUTHOR TO CONFIRM]  
**Recommended Precision Subtitle (Optional for Survey-Only Submission):** *Ethical AI in Software Production: A Practitioner Survey of Organisational Governance, Training, and Implementation Gaps in Bangladesh*

---

## 1. Abstract

**Background:** Artificial intelligence (AI) has become embedded across modern software engineering, spanning both AI-assisted software development (e.g., code generation, testing, and debugging) and AI-enabled software products (e.g., chatbots, recommendation engines, and predictive systems). Although global institutions and software engineering researchers have articulated principles for responsible AI, empirical evidence on how software practitioners operationalise these principles inside emerging-market and outsourcing-intensive software industries remains scarce.

**Objective:** This study investigates the gap between the perceived importance of ethical AI practices and their reported organisational implementation in Bangladesh's software production sector, examining how formal organisational governance, AI ethics training, organisational structure, and operational barriers relate to reported implementation gaps across five core ethical dimensions: privacy and data protection, fairness and non-discrimination, transparency and traceability, accountability and human oversight, and reliability, safety and security.

**Method:** Following a planned sequential explanatory mixed-methods protocol, we conducted a cross-sectional practitioner survey (`N = 115` raw responses; `n = 114` valid after deterministic CSV repair and exclusion of one exact content duplicate). A pre-execution data provenance audit revealed that the accompanying qualitative dataset (`Interview_Raw.csv`, `15` records prefixed `SYN-I01`–`SYN-I15` with columns labelled `*_Synthetic`) comprised one-sentence illustrative summaries rather than genuine human participant transcripts; accordingly, those records were quarantined from empirical inference, and the empirical claims of this paper rest strictly on the quantitative survey (`n = 114`), evaluated via paired Wilcoxon signed-rank tests with Holm–Bonferroni correction, Kruskal–Wallis and Mann–Whitney tests, Spearman rank correlations, chi-square analyses, and multivariable HC3-robust ordinary least squares (OLS) regression (`n = 102`).

**Results:** Respondents reported high AI usage (`73.68%` using AI daily or several times weekly) and strong endorsement of all five ethical dimensions (composite importance `M = 4.461`, `SD = 0.388`, `Med = 4.40` on a 1–5 scale). However, reported organisational implementation trailed significantly (`M = 3.111`, `SD = 0.634`, `Med = 3.00`), producing a large overall implementation gap (`M = 1.351`, `95% CI [1.233, 1.470]`, `Med = 1.40`, Wilcoxon `W = 15.5`, `p = 8.83e-20`, matched-pairs rank-biserial `r_rb = 0.995`, `95.61%` of respondents exhibiting a positive gap). Dimension-level gaps were widest for *Accountability and Human Oversight* (`M = 1.588`, `r_rb = 0.991`) and *Fairness and Non-Discrimination* (`M = 1.518`, `r_rb = 0.983`), followed by *Transparency and Traceability* (`M = 1.360`, `r_rb = 0.944`), *Privacy and Data Protection* (`M = 1.289`, `r_rb = 0.949`), and *Reliability, Safety and Security* (`M = 1.000`, `r_rb = 0.969`; all `p_holm <= 2.05e-16`). Organisations with formal AI policies and/or training (`n = 54`) exhibited substantially smaller gaps (`M = 0.985` vs `1.668`, Mann–Whitney `U = 522.0`, `p_holm = 4.31e-07`, `|r_rb| = 0.613`). Structured AI ethics training showed a strong monotonic association with implementation (`Spearman rho = 0.562`, `p = 8.03e-11`; Kruskal–Wallis `H = 42.257`, `p_holm = 2.83e-08`, `epsilon^2 = 0.357`), whereas self-learning alone (`M = 2.673`) did not outperform no training (`M = 2.790`). Enterprise/internal IT organisations (`n = 54`, gap `M = 1.070`, `84.78%` formal guidance, `29.63%` regular training) reported significantly smaller gaps than both outsourcing/vendor firms (`n = 32`, `M = 1.519`, `28.12%` formal guidance, `0.00%` regular training; `p_holm = 0.00225`) and product organisations (`n = 26`, `M = 1.669`, `20.83%` formal guidance, `0.00%` regular training; `p_holm = 0.00050`). By contrast, professional role (`n = 114`), experience (`n = 99`), and AI-use context (`AI-assisted` vs `AI-enabled product` vs `Both`, `n = 100`) were non-significant after Holm correction. Delivery pressure and tight deadlines (`21.93%`, `n = 25`), difficulty evaluating AI outputs (`13.16%`, `n = 15`), and data privacy/security concerns (`12.28%`, `n = 14`) were the leading barriers; respondents citing delivery pressure or financial/resource constraints (`n = 35`) reported larger bivariate gaps (`M = 1.594` vs `1.243`, `U = 1827.0`, `p = 0.0061`, `r_rb = 0.322`), though this attenuated in multivariable regression (`p = 0.127`).

**Conclusions and Practical Implications:** In Bangladesh's software industry, the disconnect between ethical aspiration and operational reality is structured primarily by organisational governance, structured training, and organisational scale/type rather than individual practitioner role or AI-use context. Closing these gaps—particularly in outsourcing vendors and domestic product organisations—requires transitioning from ad-hoc individual self-learning to formalised, lightweight organisational policies, structured training programmes, and explicit client–vendor accountability mechanisms verified through future empirical interviews and workflow audits.

---

## 2. Keywords

Responsible AI; AI ethics in software engineering; principles-to-practice gap; organisational AI governance; AI-assisted software development; software outsourcing; empirical software engineering.

---

## 3. Introduction

Artificial intelligence (AI) has rapidly transitioned from a specialised research capability into an everyday component of commercial software production. Across the software development lifecycle (SDLC), organisations increasingly rely on AI in two distinct but intersecting capacities: **AI-assisted software development**, wherein developers, testers, and architects deploy generative coding assistants, automated test generators, debugging aids, and documentation agents to accelerate delivery; and **AI-enabled software products**, wherein engineering teams build and operate machine learning (ML) models, chatbots, recommendation engines, and decision-support features inside end-user applications. While both contexts promise substantial productivity and capability gains, they also introduce distinct socio-technical and engineering risks—including insecure or unverified generated code, unintended exposure of confidential source code or client data to third-party model providers, algorithmic bias, opaque decision logic, and diffused human accountability when automated components fail in production (Pearce et al., 2022; Perry et al., 2023; Widder & Nafus, 2023; Pant et al., 2024a).

Over the past decade, governments, standards bodies, and technology firms have converged around high-level ethical AI principles—most notably privacy and data protection, fairness and non-discrimination, transparency and explainability, accountability and human oversight, and reliability, safety and security (Floridi et al., 2018; Jobin et al., 2019; National Institute of Standards and Technology [NIST], 2023; ISO/IEC, 2023). Yet an expanding empirical literature warns that endorsing ethical principles does not automatically translate into routine software engineering practice (Mittelstadt, 2019; Morley et al., 2020; Schiff et al., 2021). Translating abstract values into verifiable engineering workflows requires concrete organisational mechanisms—written policies, role-specific training, testing templates, review gates, and designated risk ownership—that compete directly with commercial delivery schedules and engineering budgets (Vakkuri et al., 2020; Rakova et al., 2021; Lu et al., 2024).

This distinction between *perceived ethical importance* and *operational organisational implementation* is especially consequential in emerging software economies that participate heavily in global software supply chains. Bangladesh represents a compelling empirical setting: its software and IT-enabled services (ITES) sector spans large domestic enterprises (such as banking, telecommunications, and public-sector IT), export-oriented outsourcing and vendor firms serving international clients, and domestic software product companies and startups (Begum et al., 2008; Chakraborty et al., 2024). Prior empirical research on software engineering in Bangladesh has documented persistent tensions around formal process maturity, quality standards adoption, and client–vendor requirements communication (Begum et al., 2008; Chakraborty et al., 2024; Tjia, 2003). However, quantitative empirical evidence examining how practitioners in Bangladesh perceive ethical AI risks, how widely their organisations implement ethical safeguards, and how governance, training, and organisational structure (including outsourcing versus product and enterprise settings) shape these practices remains scarce.

To address this gap, this study investigates five research questions (**RQ1–RQ5**) and tests five corresponding hypotheses (**H1–H5**) using a cross-sectional survey of `n = 114` valid software professionals across Bangladesh (`N = 115` raw responses prior to deduplication), spanning seven professional role groups and three primary organisational archetypes (enterprise/internal IT, outsourcing/vendor firms, and product organisations). Crucially, although the overarching research protocol envisaged a sequential explanatory mixed-methods study incorporating follow-up interviews (`n = 20–30`) and artifact inspections, an explicit pre-analysis provenance audit identified that the available qualitative file (`Interview_Raw.csv`) contained `15` synthetic one-sentence summary records (`SYN-I01`–`SYN-I15`, columns suffixed `*_Synthetic`) rather than verbatim human participant transcripts. In strict adherence to empirical integrity standards, those synthetic records are quarantined from all empirical claims; the empirical evidence reported here derives exclusively from the verified practitioner survey, while qualitative mechanisms from prior literature are framed transparently as testable propositions for future fieldwork.

This study makes three concrete contributions:
1. **Empirical quantification of ethical AI implementation gaps:** It provides verified, dimension-level estimates of perceived importance, reported organisational implementation, and paired implementation gaps across five ethical dimensions in Bangladesh's software production sector, confirming large positive deficits across all dimensions (`p_holm <= 2.05e-16`, `r_rb = 0.944–0.991`) and showing that accountability and fairness exhibit the widest gaps.
2. **Organisational versus individual determinants:** It demonstrates that formal organisational guidance (`|r_rb| = 0.613`), structured AI ethics training (`epsilon^2 = 0.357` on implementation), organisational type (`epsilon^2 = 0.156`), and organisational size (`epsilon^2 = 0.151`) strongly differentiate implementation gaps, whereas individual professional role, experience, and AI-use context (`AI-assisted` vs `AI-enabled product`) do not—and further uncovers a nuanced pattern in which both outsourcing/vendor and domestic product organisations lag enterprise IT sharply.
3. **Evidence-grounded organisational and policy implications:** It translates these findings into proportionate, context-sensitive recommendations for practitioners, managers, outsourcing vendors, product firms, educators, and policymakers, explicitly distinguishing survey-supported inferences from propositions requiring follow-up qualitative and interventional research.

The remainder of the paper is organised as follows. Section 4 reviews the literature on ethical AI principles, responsible AI in software engineering, AI-assisted versus AI-enabled risks, organisational governance and training, and software outsourcing in developing economies. Sections 5 and 6 formulate the research questions and hypotheses. Section 7 details the research methodology, data-cleaning audit trail, provenance quarantine, and statistical procedures. Section 8 presents the verified quantitative results, hypothesis tests, multivariable models, and sensitivity checks. Section 9 documents the mixed-methods provenance audit and outlines testable explanatory propositions for future fieldwork. Sections 10 through 15 discuss theoretical and practical implications, research contributions, limitations and threats to validity, future research directions, and conclusions, followed by Declarations (Section 16) and References (Section 17).

---

## 4. Background and Related Work

### 4.1 Ethical AI Principles and the Principles-to-Practice Gap

The global proliferation of AI ethics frameworks has produced broad conceptual consensus around core normative values. In an influential synthesis of 84 ethical AI guidelines, Jobin et al. (2019) observed convergence around transparency, justice and fairness, non-maleficence, responsibility, and privacy, while simultaneously noting deep divergence in how those principles are interpreted and operationalised. Floridi et al. (2018) similarly synthesised foundational bioethical principles into the AI4People framework, adding explicability as a vital bridge between technical systems and human accountability. Yet scholars have repeatedly cautioned that high-level principles alone lack the specificity, enforcement mechanisms, and professional norms required to govern day-to-day engineering work (Mittelstadt, 2019).

Schiff et al. (2021) framed this disconnect as the "principles-to-practices gap," attributing it to the disciplinary divide between ethicists and engineers, the absence of clear incentives, and the difficulty of embedding normative trade-offs into commercial software workflows. In an evaluation of publicly available AI ethics tools and methods, Morley et al. (2020) likewise concluded that available operationalisation artefacts remained fragmented, disproportionately focused on isolated model-level metrics, and poorly integrated across organisational roles and lifecycle phases. Empirical verification of this gap across diverse industrial settings—particularly outside North America and Western Europe—remains an active research priority.

### 4.2 Responsible AI in Software Engineering and Production Lifecycles

Within empirical software engineering (ESE), researchers have examined how practitioners actually perceive and enact ethical responsibilities during software production. Surveying and interviewing AI practitioners, Vakkuri et al. (2020) found that while developers recognised ethical concepts, companies lacked structured tools and formal governance routines, leading teams to fall back on ad-hoc individual judgement and prioritise functional delivery. In a grounded theory literature review of practitioners' views on AI ethics, Pant et al. (2024b) identified recurrent barriers including insufficient operational guidance, organisational silos, time pressure, and ambiguity over who bears ethical responsibility. In a subsequent empirical investigation, Pant et al. (2024a) reported substantial variation in practitioners' awareness across ethical dimensions, with privacy and security receiving more concrete technical attention than fairness or broader socio-technical impacts.

To bridge principles and software engineering lifecycles, several scholars have proposed lifecycle-embedded frameworks and pattern catalogues. Amugongo et al. (2023) examined how ethical requirements and safeguards can be integrated across agile software development sprints for AI-enabled mobile health applications, arguing that ethics cannot be deferred to post-hoc compliance reviews. Extending architectural thinking to responsible AI, Lu et al. (2024) compiled a catalogue of concrete governance, process, and product patterns spanning multi-level governance, verifiable documentation, and continuous runtime monitoring. Collectively, these studies highlight that ethical AI in software production is fundamentally an *organisational and process engineering challenge* rather than solely a model-optimisation problem.

### 4.3 Ethical Risks in AI-Assisted Development Versus AI-Enabled Software Products

Software production organisations face ethical risks across two distinct AI-use modalities that are often conflated in generic AI ethics surveys. In **AI-assisted software development**, practitioners employ large language models (LLMs) and coding assistants for code generation, refactoring, debugging, test synthesis, and documentation. Empirical security studies demonstrate that AI coding assistants frequently reproduce insecure coding patterns (Pearce et al., 2022) and that developers assisted by AI may write less secure code while exhibiting misplaced confidence in its correctness (Perry et al., 2023). Moreover, pasting proprietary business logic or client datasets into external cloud-hosted AI assistants creates acute data privacy, confidentiality, and intellectual-property risks.

In **AI-enabled software products**, ethical risks shift toward data representativeness, algorithmic discrimination, model opacity, human-in-the-loop oversight, and post-deployment drift. Holstein et al. (2019) documented persistent gaps between academic fairness toolkits and what industry ML teams actually need—particularly support for auditing datasets, anticipating domain-specific harms, and integrating fairness checks into existing QA workflows. Foundational documentation proposals such as *Datasheets for Datasets* (Gebru et al., 2021) and *Model Cards for Model Reporting* (Mitchell et al., 2019) aim to institutionalise provenance and limitation disclosure across the ML lifecycle. Whether organisations in emerging markets exhibit wider implementation gaps in AI-enabled product engineering than in AI-assisted software development—or whether organisational governance dominates both contexts—remains an open empirical question tested in this study.

### 4.4 Organisational AI Governance, Standards, and Professional Training

Recent international standards emphasise that operationalising ethical AI requires formal organisational management structures. The NIST AI Risk Management Framework (AI RMF 1.0) organises trustworthy AI practice into four continuous organisational functions—*Govern, Map, Measure, and Manage*—positioning organisational governance culture, defined roles, and training as prerequisites for technical measurement (NIST, 2023). Similarly, ISO/IEC 42001 establishes certifiable requirements for an organisational AI Management System (ISO/IEC, 2023). Empirical studies of practitioner enablers corroborate the centrality of internal organisational infrastructure: Rakova et al. (2021) showed that moving organisations from reactive to proactive responsible AI practice depends on executive sponsorship, cross-functional accountability structures, and clear internal escalation pathways, while Raji et al. (2020) proposed end-to-end internal algorithmic auditing linked to sign-off gates prior to deployment.

Alongside organisational policies, professional training shapes engineers' ability to recognise and mitigate ethical risks. Studies of computing and ML education reveal that ethics instruction is frequently treated as peripheral or disconnected from core engineering workflows (Saltz et al., 2019; Garrett et al., 2020; Borenstein & Howard, 2021). Consequently, software professionals often rely on informal self-learning rather than structured organisational training. Empirical evidence comparing the effectiveness of regular formal training, occasional awareness sessions, and self-learning inside active software organisations—especially in South Asia—remains limited.

### 4.5 Software Outsourcing, Supply-Chain Accountability, and Developing Economies

Ethical AI challenges are further complicated when software is built across organisational boundaries. In global software engineering and outsourcing, Damian (2007) demonstrated that geographical, contractual, and organisational separation between clients and offshore vendors creates persistent requirements communication breakdowns and restricts stakeholder visibility. Examining modern AI supply chains, Widder and Nafus (2023) documented "dislocated accountabilities," wherein modularity and distributed vendor-client boundaries allow teams to treat ethical risks as outside their narrow technical scope or as another actor's responsibility.

Meanwhile, Responsible AI scholars working in the Global South emphasise that governance frameworks designed in Western regulatory environments frequently assume institutional resources, domain datasets, and legal enforcement infrastructures that do not hold in developing economies (Okolo et al., 2022). In Bangladesh specifically, empirical software engineering research has long documented structural disparities across firm types. Early field studies noted the emergence of offshore outsourcing links alongside uneven process formalisation (Tjia, 2003), while Begum et al. (2008) observed substantial variation in software process standard adoption (such as ISO/CMM practices) between mature enterprises and smaller local software houses. More recently, Chakraborty et al. (2024) surveyed Bangladeshi software practitioners and highlighted persistent gaps in formalised engineering practices, tooling, and quality assurance relative to mature markets. Yet no peer-reviewed quantitative study to date has systematically compared ethical AI importance–implementation gaps across Bangladesh's enterprise/internal IT, outsourcing/vendor, and domestic product organisations.

---

## 5. Research Gap and Research Questions

Synthesising Sections 4.1–4.5 reveals three clear empirical gaps:
1. **Lack of quantitative gap baselines in emerging software ecosystems:** While qualitative and conceptual studies confirm a principles-to-practice gap globally (Vakkuri et al., 2020; Schiff et al., 2021; Pant et al., 2024b), empirical benchmarks quantifying the *magnitude* of dimension-specific gaps across software practitioners in Bangladesh are absent.
2. **Confounded organisational versus individual drivers:** Existing literature leaves unclear whether implementation gaps are driven primarily by individual characteristics (professional role, years of experience, or AI-use modality) or by organisational-level structures (formal AI governance, structured training, organisation size, and business model).
3. **Outsourcing versus domestic product dynamics:** Although supply-chain theory predicts accountability challenges in outsourcing vendors (Damian, 2007; Widder & Nafus, 2023), little empirical work compares outsourcing/vendor firms directly against domestic product organisations and internal enterprise IT departments within the same emerging-market ecosystem.

To address these gaps, this study investigates five research questions:

- **RQ1:** What is the perceived importance of ethical AI practices in software production compared with their reported organisational implementation?
- **RQ2:** Which ethical AI dimensions demonstrate the largest implementation gaps?
- **RQ3:** How are organisational governance and AI ethics training associated with ethical AI implementation?
- **RQ4:** How do organisational characteristics relate to ethical AI implementation gaps?
- **RQ5:** What organisational and professional barriers affect ethical AI implementation in software production?

---

## 6. Hypotheses

Grounded in the principles-to-practice literature (Mittelstadt, 2019; Schiff et al., 2021), AI governance standards (NIST, 2023; Rakova et al., 2021), and global software engineering research (Damian, 2007; Chakraborty et al., 2024), we evaluate five hypotheses using the survey dataset (`n = 114`). Consistent with our cross-sectional observational design, all group-difference and regression tests evaluate *statistical association* rather than causal proof.

- **H1:** *The perceived importance of ethical AI practices is higher than their reported organisational implementation.*  
  - *Operationalisation:* Paired comparison of composite `Mean_Importance` vs `Mean_Implementation` and each of the five paired dimension scores (`Importance_*` vs `Implementation_*`, 1–5 Likert scales, `n = 114`), tested via two-sided Wilcoxon signed-rank tests (and paired *t*-tests as parametric sensitivity) with Holm–Bonferroni correction across the five dimensions.
- **H2:** *Formal AI governance is associated with smaller ethical AI implementation gaps.*  
  - *Operationalisation:* Comparison of `Mean_Gap` and dimension-specific `Gap_*` scores between respondents reporting formal organisational policies and/or training (`n = 54`) versus those reporting no formal policy/training (`n = 50`; excluding `n = 10` `"I do not know"` uncertainty responses) using two-sided Mann–Whitney *U* tests with Holm correction, supplemented by multivariable HC3-robust OLS (`n = 102`).
- **H3:** *AI ethics training is associated with better reported ethical AI implementation.*  
  - *Operationalisation:* Comparison of `Mean_Implementation` (and `Mean_Gap`) across the four ordinal levels of `AI_ethics_training` (*No training*, *Self-learning only*, *Occasional awareness session*, *Regular formal training*; `n = 114`) using Kruskal–Wallis *H* tests, Holm-adjusted pairwise Mann–Whitney post-hoc tests, Spearman rank correlation (`rho`), and multivariable HC3 OLS (`n = 102`).
- **H4:** *Delivery pressure and resource constraints are associated with larger implementation gaps.*  
  - *Operationalisation and Measurement Boundary:* The survey recorded barriers using a single-choice `Main_barrier` item rather than continuous multi-item intensity scales for deadline pressure or resource scarcity. Accordingly, H4 is evaluated indirectly by testing whether respondents identifying *Delivery pressure & tight deadlines* (`n = 25`) or *Financial & resource constraints* (`n = 10`; combined `n = 35`) as their primary barrier exhibit larger `Mean_Gap` than respondents citing other primary barriers (`n = 79`) via Mann–Whitney *U* test and multivariable HC3 OLS.
- **H5:** *Ethical AI implementation gaps differ across organisational types, including outsourcing, product-based and enterprise/internal IT organisations.*  
  - *Operationalisation:* Comparison of `Mean_Gap`, `Mean_Implementation`, and dimension-level gaps across *Enterprise/internal IT* (`n = 54`), *Outsourcing/vendor* (`n = 32`), and *Product organisation* (`n = 26`; excluding *Startup*, `n = 2`, due to insufficient subgroup size) via Kruskal–Wallis *H* tests and Holm-adjusted pairwise Mann–Whitney *U* post-hoc comparisons, alongside chi-square comparisons of governance and training prevalence across organisational types.

---

## 7. Research Methodology

### 7.1 Study Design and Transparency Between Planned and Executed Procedures

Following empirical software engineering reporting guidelines (Kitchenham & Pfleeger, 2008; Wohlin et al., 2012), we distinguish explicitly between *planned protocol procedures*, *actual executed procedures*, and *post-collection analytical decisions*.

1. **Planned protocol vs executed scope:** The study proposal (`Dataset/Research_idea_dreaft.md`) outlined a sequential explanatory mixed-methods design targeting `250–350` survey responses, `20–30` semi-structured follow-up interviews, and optional organisational document/artifact audits. In actual execution, `115` raw survey responses (`Survey_Raw.csv`) were collected, yielding `n = 114` valid records after cleaning; optional organisational artifact audits were not performed; and a pre-analysis provenance check of `Interview_Raw.csv` (`15` records) revealed IDs `SYN-I01`–`SYN-I15` with columns explicitly named `Illustrative_Insight_Synthetic` and `Recommendation_Synthetic` containing brief one-sentence summaries.
2. **Mandatory provenance quarantine:** Because `SYN-I01`–`SYN-I15` are synthetic/illustrative summaries rather than verbatim human participant interviews, they were quarantined from all empirical statistical and thematic claims in this manuscript (Section 9 documents this audit in full). Consequently, the empirical evidence presented in Section 8 derives strictly from the quantitative cross-sectional practitioner survey (`n = 114`).

**Figure 1** illustrates the executed survey ingestion, cleaning, statistical inference, robustness verification, and qualitative provenance audit pipeline.

![Figure 1. Research design, survey cleaning pipeline, and data provenance audit](Manuscript_Assets/fig01_study_design_and_provenance_workflow.png)

**Figure 1.** Research design, survey cleaning pipeline, and data provenance audit distinguishing the executed quantitative survey (`n = 114`) from the quarantined synthetic interview file (`SYN-I01`–`SYN-I15`).

### 7.2 Setting, Target Population, and Sampling

The study targeted software engineering and technology professionals working in Bangladesh's software production sector across four organisational settings: enterprise/internal IT departments (banking/FinTech, telecommunications, healthcare, and public-sector IT), export-oriented outsourcing/vendor companies, domestic software product organisations, and technology startups. Eligible roles encompassed developers/engineers, AI/ML engineers, QA/testing engineers, cybersecurity engineers, software architects/technical leads, project/product managers, and CTOs/senior technology managers engaged in AI-assisted software development, AI-enabled product development, or both.

Recruitment used non-probability purposive and convenience sampling across professional software communities and industry networks in Bangladesh. No formal power calculation was preregistered prior to recruitment; however, for paired two-sided tests at `n = 114` (`alpha = 0.05`), the sample provides high statistical power for medium-to-large effects, while subgroup comparisons were strictly restricted to groups with `n >= 10` (`Startup`, `n = 2`, and `11–50` headcount in numeric size tests, `n = 8`, were excluded from omnibus subgroup tests rather than combined arbitrarily).

### 7.3 Survey Instrument and Measurement Constructs

The raw survey (`Dataset/rowdata/Survey_Raw.csv`) comprises `21` columns covering:
- **Respondent and organisational background (6 items):** `Response_ID`, `Role`, `Experience`, `Organisation_sector`, `Organisation_size`, and `Organisation_type`.
- **AI adoption and context (2 items):** `AI_use_frequency` (5-level ordinal scale from *Rarely* to *Daily*) and `AI_use_context` (distinguishing *AI-assisted development*, *AI-enabled product development*, *Both*, or specific SDLC stages in Wave 1).
- **Perceived importance and reported implementation (10 items):** Five paired single-item 5-point Likert measures (`1 = Very Low` to `5 = Very High`) capturing *Privacy and Data Protection*, *Fairness and Non-Discrimination*, *Transparency and Traceability*, *Accountability and Human Oversight*, and *Reliability, Safety and Security* (`Importance_*` and `Implementation_*`).
- **Governance, training, and primary barrier (3 items):** `Organisational_guidance`, `AI_ethics_training`, and a single-choice `Main_barrier` item.

*Absent instrument constructs:* Inspection of the raw CSV confirmed that consent confirmation, eligibility timestamps, completion duration, named AI tools, open-ended free-text comments, and a role-by-role responsibility allocation matrix were not recorded in `Survey_Raw.csv` (see Section 13).

### 7.4 Data Inspection, Cleaning, and Regime Harmonisation

All data processing was implemented in Python without altering `Dataset/rowdata/Survey_Raw.csv` (SHA-256 verified before and after pipeline runs):
1. **Deterministic CSV parsing repair:** Standard CSV parsers failed on `36` rows (`BD-S028`–`BD-S100`) containing `22` instead of `21` comma-separated fields because `Organisational_guidance` values such as `"Yes, formal policies only"` were unquoted. Every affected row matched the exact pattern `field[19] == "Yes"` and `field[20].startswith(" ")` and was deterministically rejoined in memory with zero data loss.
2. **Duplicate exclusion (`n = 115` -> `n = 114`):** `BD-S010` and `BD-S025` were 100% identical across all `20` content columns; `BD-S025` was excluded (`n = 114` primary sample), while `Survey_Cleaned_With_Dup_Sensitivity.csv` (`n = 115`) was retained for sensitivity verification.
3. **Three coding regimes harmonised without distortion:** Inspection revealed three sequential coding blocks inside `Survey_Raw.csv` (Table 1). `Role`, `Organisation_sector`, `Organisational_guidance`, and `Main_barrier` were mapped into canonical `*_clean` variables while retaining all original columns. Crucially, Block 3 (`BD-S101`–`BD-S115`, `n = 15`) used qualitative `Organisation_size` labels (*Small*, *Medium*, *Large*, *Very large*) and overlapping `Experience` bands (*Less than 2 years*, *2–5 years*, *3–5 years*, *6–10 years*); these were **kept separate** from Blocks 1–2 numeric bands (`n = 99`) rather than arbitrarily recoded. Similarly, Block 1 contained `14` valid respondents who named specific SDLC stages in `AI_use_context` instead of the three broad contexts (`n = 100` for broad 3-way analysis; `n = 14` reported separately).
4. **Uncertainty and quality-control flags:** `"I do not know"` in `Organisational_guidance` (`n = 10`, `8.77%`) was treated as respondent uncertainty rather than absence of policy and excluded from binary governance tests (`n = 54` vs `n = 50`). Respondents with uniform Importance ratings (`n = 18`, including `17` rating all five items as `5`) or uniform Implementation (`n = 5`) were flagged rather than discarded (`n = 0` straight-lined all 10 Likert items) and verified via sensitivity exclusion (`n = 96`). All 10 Likert columns had `0` missing and `0` out-of-range values.

**Table 1.** Survey coding regimes, data-cleaning actions, and analytical sample denominators (`N = 115` raw -> `n = 114` valid).

| Survey Regime / Subset | Raw IDs | Raw *n* | Valid *n* | Key Structural Characteristics & Cleaning Treatment | Analytical Use / Denominator |
|---|---|---:|---:|---|---|
| **Block 1** | `BD-S001`–`BD-S025` | 25 | 24 | Shorter role labels; numeric size bands; un-prefixed guidance; 1 exact duplicate (`BD-S025`) excluded; `14` valid rows specify individual SDLC stages in `AI_use_context`. | Included in full `n = 114` analyses; SDLC-stage context (`n = 14`) kept separate from broad 3-way context (`n = 100`). |
| **Block 2** | `BD-S026`–`BD-S100` | 75 | 75 | Slash-separated role labels; `36` unquoted-comma rows repaired in `Organisational_guidance`; numeric size bands (`1–10` to `>500`); 3 broad `AI_use_context` options. | Included in full `n = 114` analyses; combined with Block 1 (`n = 99`) for numeric size & standard experience analyses. |
| **Block 3** | `BD-S101`–`BD-S115` | 15 | 15 | Shorter role labels; qualitative `Organisation_size` (*Small*–*Very large*); overlapping `Experience` bands (`<2`, `2–5`, `3–5`, `6–10`); distinct guidance & shorter barrier labels. | Included in full `n = 114` analyses (`Role`, `Org_type`, `Guidance`, `Training`, `Barriers`, Likert); size/experience kept separate (`n = 15`). |
| **Full Valid Sample** | `BD-S001`–`BD-S115` (excl. `S025`) | **115** | **114** | 0 missing values across all 21 original columns; 36 CSV comma repairs; 1 duplicate excluded. | Primary sample (`n = 114`); sensitivity dataset (`n = 115`); known-guidance subset (`n = 104`); org-type comparison (`n = 112`); HC3 OLS (`n = 102`). |

### 7.5 Statistical Analysis and Reproducibility

Because Shapiro–Wilk tests rejected normality on all five paired dimension difference scores (`p < 0.001`) and Likert items are ordinal, non-parametric tests served as the primary inferential strategy:
- **Paired comparisons (H1, RQ1–RQ2):** Two-sided Wilcoxon signed-rank tests with matched-pairs rank-biserial correlation (`r_rb`) as effect size, Holm–Bonferroni step-down correction across the five dimensions (Holm, 1979), and 5,000-iteration seeded bootstrap (`seed = 42`) 95% confidence intervals for mean gaps. Paired *t*-tests and Cohen's `dz` are reported alongside as parametric robustness checks.
- **Scale consistency:** Cronbach's `alpha` and mean inter-item Spearman rank correlations were evaluated across the five Importance, Implementation, and Gap items, interpreted cautiously as cross-domain formative composites rather than unidimensional psychometric scales.
- **Subgroup and categorical analyses (H2–H5, RQ3–RQ5):** Two-group comparisons used two-sided Mann–Whitney *U* tests with rank-biserial `r_rb`; multi-group comparisons (`k >= 3`, restricted to groups with `n >= 10`) used Kruskal–Wallis *H* tests with Tomczak and Tomczak's (2014) `epsilon^2` effect size and Holm-adjusted pairwise Mann–Whitney post-hoc tests. Categorical associations across organisational types used Pearson chi-square tests with Cramér's *V*. Ordinal trends for training used Spearman `rho`.
- **Multivariable robustness check:** To assess whether governance, training, organisation type, and barrier indicators retained independent associations when mutually adjusted, HC3 heteroscedasticity-consistent OLS regressions (`n = 102`, excluding `Don't know` `n = 10` and `Startup` `n = 2`) were estimated on composite `Mean_Gap` and `Mean_Implementation`.

All analyses are 100% reproducible from the raw CSVs via `python3 run_pipeline.py` and `python3 src/09_prepare_manuscript_assets.py` using Python 3.12 (`pandas 2.3.3`, `scipy 1.17.1`, `statsmodels 0.15.0`, `matplotlib 3.10.8`, `seaborn 0.13.2`), verified by `tests/test_pipeline.py`.

---

## 8. Results

### 8.1 Participant, Organisational, and AI-Adoption Characteristics

The valid primary sample (`n = 114`) achieved balanced representation across seven technical and managerial roles (Table 2; Figure 2A). Software Architects / Technical Leads formed the largest group (`18.42%`, `n = 21`), followed by Software Developers / Engineers (`15.79%`, `n = 18`), Cybersecurity / Security Engineers (`14.91%`, `n = 17`), QA / Software Testing Engineers (`14.04%`, `n = 16`), AI/ML Engineers (`13.16%`, `n = 15`), Project / Product Managers (`12.28%`, `n = 14`), and CTOs / Senior Management (`11.40%`, `n = 13`). Among Blocks 1–2 (`n = 99`), `28.28%` (`n = 28`) held over 10 years of experience and `19.19%` (`n = 19`) held 7–10 years, alongside early-career respondents (`16.16%` `<1 year`, `20.20%` `1–3 years`); Block 3 (`n = 15`) similarly included mid-to-senior practitioners (`40.00%` `6–10 years`, `20.00%` `>10 years`).

Organisationally (Figure 2B–C), nearly half worked in Enterprise/internal IT (`47.37%`, `n = 54`), followed by Outsourcing/vendor firms (`28.07%`, `n = 32`), Product organisations (`22.81%`, `n = 26`), and Startups (`1.75%`, `n = 2`). Industry sectors spanned IT Services / Outsourcing (`21.05%`, `n = 24`), FinTech / Banking (`14.04%`, `n = 16`), Government / Public-Sector IT (`12.28%`, `n = 14`), E-commerce / Retail (`11.40%`, `n = 13`), Telecom / Technology (`10.53%`, `n = 12`), Healthcare Technology (`10.53%`, `n = 12`), Software Development / Product (`10.53%`, `n = 12`), Startup (`8.77%`, `n = 10`), and Enterprise IT / Other (`0.88%`, `n = 1`). In Blocks 1–2 (`n = 99`), large organisations predominated (`37.37%` `>500` employees; `30.30%` `201–500`), whereas smaller firms (`1–10` and `11–50`) represented `19.19%` combined.

AI adoption was pervasive (Figure 2D; Figure 3): `45.61%` (`n = 52`) used AI daily and `28.07%` (`n = 32`) several times per week (`73.68%` frequent users), with Software Developers (`72.2%` daily) and AI/ML Engineers (`66.7%` daily) leading daily adoption and QA/Testing Engineers reporting `100%` usage at least several times per week (`50.0%` daily, `50.0%` several times/week). Among the `n = 100` respondents answering the broad AI-use context item, `39.00%` (`n = 39`) engaged in AI-enabled product development, `33.00%` (`n = 33`) in AI-assisted development, and `28.00%` (`n = 28`) in both; the remaining `14` Block-1 respondents specified individual SDLC activities (testing/QA `n = 3`, cybersecurity `n = 3`, requirements/documentation `n = 3`, code generation `n = 3`, debugging/code review `n = 1`, architecture/design `n = 1`).

**Table 2.** Demographic, organisational, and AI-adoption profile of survey respondents (`n = 114` valid primary sample).

| Variable | Category | *n* | Valid *N* | % |
|---|---|---:|---:|---:|
| **Professional Role (harmonised)** | Software Architect / Technical Lead | 21 | 114 | 18.42 |
| | Software Developer / Engineer | 18 | 114 | 15.79 |
| | Cybersecurity / Security Engineer | 17 | 114 | 14.91 |
| | QA / Software Testing Engineer | 16 | 114 | 14.04 |
| | AI/ML Engineer | 15 | 114 | 13.16 |
| | Project / Product Manager | 14 | 114 | 12.28 |
| | CTO / Technology Manager / Senior Management | 13 | 114 | 11.40 |
| **Organisation Type** | Enterprise/internal IT | 54 | 114 | 47.37 |
| | Outsourcing/vendor | 32 | 114 | 28.07 |
| | Product organisation | 26 | 114 | 22.81 |
| | Startup | 2 | 114 | 1.75 |
| **Organisation Size (Blocks 1–2 numeric)** | More than 500 | 37 | 99 | 37.37 |
| | 201–500 | 30 | 99 | 30.30 |
| | 51–200 | 13 | 99 | 13.13 |
| | 1–10 | 11 | 99 | 11.11 |
| | 11–50 | 8 | 99 | 8.08 |
| **Organisation Size (Block 3 qualitative)** | Medium / Small / Large / Very large | 5 / 4 / 4 / 2 | 15 | 33.3 / 26.7 / 26.7 / 13.3 |
| **Experience (Blocks 1–2 standard)** | More than 10 years | 28 | 99 | 28.28 |
| | 1–3 years | 20 | 99 | 20.20 |
| | 7–10 years | 19 | 99 | 19.19 |
| | 4–6 years | 16 | 99 | 16.16 |
| | Less than 1 year | 16 | 99 | 16.16 |
| **Experience (Block 3 overlapping)** | 6–10 / 2–5 / >10 / 3–5 / <2 years | 6 / 3 / 3 / 2 / 1 | 15 | 40.0 / 20.0 / 20.0 / 13.3 / 6.7 |
| **AI Use Frequency** | Daily | 52 | 114 | 45.61 |
| | Several times a week | 32 | 114 | 28.07 |
| | About once a week | 19 | 114 | 16.67 |
| | A few times a month | 10 | 114 | 8.77 |
| | Rarely | 1 | 114 | 0.88 |
| **AI Use Context (3 broad categories)** | AI-enabled product development | 39 | 100 | 39.00 |
| | AI-assisted development | 33 | 100 | 33.00 |
| | Both AI-assisted and AI-enabled products | 28 | 100 | 28.00 |
| **Organisational Guidance (harmonised)** | No formal guidance | 44 | 114 | 38.60 |
| | Formal policies only | 31 | 114 | 27.19 |
| | Training only | 15 | 114 | 13.16 |
| | Don't know (uncertainty) | 10 | 114 | 8.77 |
| | Both formal policies and training | 8 | 114 | 7.02 |
| | Informal team guidance | 6 | 114 | 5.26 |
| **AI Ethics Training** | Occasional awareness session | 48 | 114 | 42.11 |
| | Self-learning only | 30 | 114 | 26.32 |
| | No training | 20 | 114 | 17.54 |
| | Regular formal training | 16 | 114 | 14.04 |

![Figure 2. Survey respondent demographic and AI usage profile](Results/05_Figures/fig02_demographics.png)

**Figure 2.** Respondent demographic distribution across professional role (`n = 114`), organisation type (`n = 114`), numeric organisation size bands (`n = 99`, excluding `15` Block-3 qualitative-size responses), and AI usage frequency (`n = 114`).

![Figure 3. AI usage frequency distribution across professional roles](Results/05_Figures/fig03_ai_adoption_by_role.png)

**Figure 3.** Stacked percentage distribution of AI usage frequency across the seven harmonised professional role categories (`n = 114`).

### 8.2 Measurement Consistency and Distributional Diagnostics

Because the five ethical items evaluate conceptually distinct domains rather than redundant indicators of a single unidimensional construct, internal consistency statistics are reported cautiously as indicators of cross-domain co-occurrence (Table 3). Reported implementation across the five domains showed high internal consistency (`Cronbach's alpha = 0.843`, mean inter-item Spearman `r = 0.513`, range `0.399–0.586`), indicating that organisations implementing safeguards in one ethical domain tended to implement them in others. By contrast, perceived importance exhibited modest consistency (`alpha = 0.573`, mean Spearman `r = 0.205`, range `0.058–0.415`), reflecting both ceiling compression on reliability/security (`74.56%` rated `5`) and genuinely distinct prioritisation across domains. The five-dimension gap composite achieved `alpha = 0.714` (`mean r = 0.316`).

Shapiro–Wilk normality tests rejected normality on all five individual dimension difference scores (`W = 0.8581` to `0.9144`, all `p <= 1.96e-06`), whereas the 5-dimension composite `Mean_Gap` did not significantly depart from normality (`W = 0.9801, p = 0.0869`). Accordingly, non-parametric tests remain primary throughout.

**Table 3.** Cross-domain internal consistency and inter-item correlation diagnostics (`n = 114`).

| 5-Dimension Composite | Items (*k*) | Valid *N* | Cronbach's `alpha` | Mean Inter-Item Spearman `r` | Min–Max Spearman `r` | Interpretive Note |
|---|---:|---:|---:|---:|---|---|
| Perceived Importance Composite | 5 | 114 | 0.573 | 0.205 | 0.058–0.415 | Formative multi-domain index; constrained by ceiling ratings on technical safety/privacy. |
| Reported Implementation Composite | 5 | 114 | 0.843 | 0.513 | 0.399–0.586 | Reflects co-occurrence of organisational ethical practices across domains. |
| Implementation Gap Composite | 5 | 114 | 0.714 | 0.316 | 0.184–0.443 | Difference composite (`Importance - Implementation`) across five paired domains. |

### 8.3 Perceived Ethical Importance and Reported Implementation Scores

Answering **RQ1**, practitioners endorsed high importance across all five ethical dimensions, with composite importance averaging `M = 4.461` (`SD = 0.388, Med = 4.40, IQR = 0.60`), while composite reported implementation averaged only `M = 3.111` (`SD = 0.634, Med = 3.00, IQR = 1.00`) (Table 4; Figure 4).

A clear domain hierarchy emerged. On perceived importance, *Reliability, Safety and Security* ranked highest (`M = 4.746, Med = 5.0`, with `100.00%` rating `4` or `5` and `74.56%` rating `5`), closely followed by *Privacy and Data Protection* (`M = 4.588, Med = 5.0, 95.61%` high) and *Accountability and Human Oversight* (`M = 4.561, Med = 5.0, 93.86%` high). *Transparency and Traceability* (`M = 4.272, Med = 4.0, 79.82%` high) and *Fairness and Non-Discrimination* (`M = 4.140, Med = 4.0, 79.82%` high) were rated slightly lower, with `20.18%` (`n = 23`) selecting neutral (`3`), yet zero respondents rated any dimension `1` or `2` on importance.

Reported organisational implementation exhibited a markedly wider downward spread (Figure 4B). Only *Reliability, Safety and Security* attained a median of `4.0` (`M = 3.746, 64.04%` high `4–5`, `2.63%` low `1–2`), followed by *Privacy and Data Protection* (`M = 3.298, Med = 3.0, 43.86%` high, `19.30%` low). By contrast, three socio-technical dimensions showed predominantly low-to-moderate implementation: *Accountability and Human Oversight* (`M = 2.974, Med = 3.0, 35.09%` rating `1–2`), *Transparency and Traceability* (`M = 2.912, Med = 3.0, 29.82%` rating `1–2`, `0` ratings of `5`), and *Fairness and Non-Discrimination* (`M = 2.623, Med = 3.0, 47.37%` rating `1–2`, `0` ratings of `5`, and only `11.40%` rating `4`).

**Table 4.** Descriptive statistics and response distributions for perceived importance and reported implementation (`n = 114`).

| Ethical Dimension | Construct | Mean | SD | 95% Bootstrap CI | Med | IQR | Rating 1–2 (%) | Rating 3 (%) | Rating 4–5 (%) |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| **Privacy & Data Protection** | Importance | 4.588 | 0.577 | [4.482, 4.693] | 5.0 | 1.00 | 0.00 | 4.39 | 95.61 |
| | Implementation | 3.298 | 0.931 | [3.123, 3.456] | 3.0 | 1.00 | 19.30 | 36.84 | 43.86 |
| **Fairness & Non-Discrimination** | Importance | 4.140 | 0.727 | [4.000, 4.272] | 4.0 | 1.00 | 0.00 | 20.18 | 79.82 |
| | Implementation | 2.623 | 0.709 | [2.491, 2.754] | 3.0 | 1.00 | 47.37 | 41.23 | 11.40 |
| **Transparency & Traceability** | Importance | 4.272 | 0.779 | [4.123, 4.412] | 4.0 | 1.00 | 0.00 | 20.18 | 79.82 |
| | Implementation | 2.912 | 0.759 | [2.772, 3.053] | 3.0 | 1.00 | 29.82 | 47.37 | 22.81 |
| **Accountability & Human Oversight** | Importance | 4.561 | 0.610 | [4.447, 4.675] | 5.0 | 1.00 | 0.00 | 6.14 | 93.86 |
| | Implementation | 2.974 | 0.907 | [2.816, 3.140] | 3.0 | 2.00 | 35.09 | 34.21 | 30.70 |
| **Reliability, Safety & Security** | Importance | 4.746 | 0.437 | [4.658, 4.825] | 5.0 | 0.75 | 0.00 | 0.00 | 100.00 |
| | Implementation | 3.746 | 0.714 | [3.614, 3.877] | 4.0 | 1.00 | 2.63 | 33.33 | 64.04 |

![Figure 4. Likert response distributions for perceived importance and reported implementation](Manuscript_Assets/fig04_importance_vs_implementation_distributions.png)

**Figure 4.** Stacked Likert response distributions (1 = Very Low to 5 = Very High), means (*M*), and medians (*Med*) for perceived importance (Panel A) and reported organisational implementation (Panel B) across the five ethical AI dimensions (`n = 114`).

### 8.4 Ethical AI Implementation Gaps and Paired Statistical Comparisons

Addressing **RQ1**, **RQ2**, and **H1**, paired comparisons revealed large, statistically significant implementation deficits across the composite score and every individual dimension (Table 5; Figure 5). Overall, `95.61%` (`109/114`) of respondents exhibited a positive composite gap (`M = 1.351, SD = 0.637, 95% CI [1.233, 1.470], Med = 1.40, IQR = 0.80`; Wilcoxon `W = 15.5, p = 8.83e-20, r_rb = 0.995`; paired `t(113) = 22.635, p = 8.63e-44, dz = 2.120`), while `3` respondents (`2.63%`) showed zero composite gap and `2` (`1.75%`) showed a slight negative composite gap.

Across individual dimensions (**RQ2**), *Accountability and Human Oversight* demonstrated the largest gap (`M = 1.588, 95% CI [1.421, 1.746], Med = 2.0`, positive in `92.11%` of respondents, `p_holm = 8.65e-19, r_rb = 0.991`), closely followed by *Fairness and Non-Discrimination* (`M = 1.518, 95% CI [1.342, 1.693], Med = 2.0`, positive in `86.84%`, `p_holm = 9.28e-18, r_rb = 0.983`). *Transparency and Traceability* (`M = 1.360, Med = 1.0, r_rb = 0.944`) and *Privacy and Data Protection* (`M = 1.289, Med = 1.0, r_rb = 0.949`) formed a middle tier, whereas *Reliability, Safety and Security* showed the smallest—yet still substantial—gap (`M = 1.000, 95% CI [0.860, 1.140], Med = 1.0`, positive in `76.32%`, `p_holm = 1.89e-16, r_rb = 0.969`). Notably, the confidence intervals for Accountability `[1.421, 1.746]` and Fairness `[1.342, 1.693]` lie completely above the confidence interval for Reliability, Safety and Security `[0.860, 1.140]`, confirming a meaningful practical separation between socio-technical governance dimensions and engineering reliability/security.

**Table 5.** Paired importance–implementation gap statistics, non-parametric Wilcoxon tests, and parametric robustness checks (`n = 114`).

| Dimension / Composite | Paired *N* | Gap Mean (SD) | 95% Bootstrap CI | Gap Med (IQR) | Positive / Zero / Negative (%) | Wilcoxon `W` | `p` (Holm) | Rank-Biserial `r_rb` | Paired `t` (Cohen's `dz`) |
|---|---:|---:|---|---:|---|---:|---:|---:|---:|
| **Accountability & Human Oversight** | 114 | 1.588 (0.891) | [1.421, 1.746] | 2.0 (1.0) | 92.11 / 7.02 / 0.88 | 24.5 | 8.65e-19 | 0.991 | 19.035 (1.783) |
| **Fairness & Non-Discrimination** | 114 | 1.518 (0.943) | [1.342, 1.693] | 2.0 (1.0) | 86.84 / 11.40 / 1.75 | 43.0 | 9.28e-18 | 0.983 | 17.184 (1.609) |
| **Transparency & Traceability** | 114 | 1.360 (1.023) | [1.167, 1.544] | 1.0 (1.0) | 82.46 / 12.28 / 5.26 | 141.0 | 1.63e-16 | 0.944 | 14.191 (1.329) |
| **Privacy & Data Protection** | 114 | 1.289 (1.019) | [1.114, 1.482] | 1.0 (1.0) | 80.70 / 16.67 / 2.63 | 116.5 | 2.05e-16 | 0.949 | 13.505 (1.265) |
| **Reliability, Safety & Security** | 114 | 1.000 (0.764) | [0.860, 1.140] | 1.0 (0.0) | 76.32 / 21.93 / 1.75 | 63.0 | 1.89e-16 | 0.969 | 13.971 (1.308) |
| **5-Dimension Composite Gap** | 114 | **1.351 (0.637)** | **[1.233, 1.470]** | **1.4 (0.8)** | **95.61 / 2.63 / 1.75** | **15.5** | **8.83e-20*** | **0.995** | **22.635 (2.120)** |

*Note:* `*` denotes single omnibus test `p`-value for the composite score; individual dimensions report Holm–Bonferroni adjusted `p`-values across 5 tests. All paired *t*-tests also yielded `p_holm <= 2.51e-25`.

![Figure 5. Paired importance-implementation gaps across five ethical AI dimensions](Manuscript_Assets/fig05_importance_implementation_gaps.png)

**Figure 5.** Mean perceived importance versus reported organisational implementation (Panel A) and mean paired implementation gaps with 95% bootstrap confidence intervals and matched-pairs rank-biserial effect sizes (`r_rb`) across five ethical AI dimensions (`n = 114`).

### 8.5 Associations with Organisational Governance and AI Ethics Training

Addressing **RQ3**, **H2**, and **H3**, both formal organisational guidance and structured AI ethics training showed strong, consistent associations with higher reported implementation and narrower implementation gaps across every ethical dimension (Table 6; Figure 6A–B).

Excluding the `n = 10` respondents who answered `"I do not know"` to `Organisational_guidance`, respondents in organisations with formal policies and/or training (`n = 54`) reported substantially higher composite implementation (`M = 3.515, SD = 0.562, Med = 3.60`) than those without formal guidance (`n = 50, M = 2.724, SD = 0.474, Med = 2.70`; Mann–Whitney `U = 2298.5, p = 5.91e-10, p_holm = 4.72e-09, r_rb = 0.703`) and significantly smaller composite gaps (`M = 0.985, Med = 1.00` vs `M = 1.668, Med = 1.60`; `U = 522.0, p = 6.16e-08, p_holm = 4.31e-07, |r_rb| = 0.613`), whereas perceived importance did not differ (`M = 4.500` vs `4.392, p_holm = 0.170`). Across individual dimensions, formal guidance corresponded to significantly smaller gaps in *Reliability, Safety and Security* (`M = 0.63` vs `1.32, p_holm = 2.26e-05, |r_rb| = 0.484`), *Privacy* (`M = 0.83` vs `1.68, p_holm = 1.01e-04, |r_rb| = 0.459`), *Accountability* (`M = 1.22` vs `1.88, p_holm = 6.17e-04, |r_rb| = 0.404`), *Transparency* (`M = 1.02` vs `1.66, p_holm = 0.00306, |r_rb| = 0.354`), and *Fairness* (`M = 1.22` vs `1.80, p_holm = 0.00414, |r_rb| = 0.333`). Granularly, respondents reporting *both formal policies and training* (`n = 8`) achieved the highest implementation (`M = 3.875`) and smallest gap (`M = 0.600`), followed by *formal policies only* (`n = 31`, `Impl M = 3.639, Gap M = 0.877`), whereas *training only* (`n = 15`, `Impl M = 3.067, Gap M = 1.413`), *informal team guidance* (`n = 6`, `Impl M = 3.033, Gap M = 1.633`), and *no formal guidance* (`n = 44`, `Impl M = 2.682, Gap M = 1.673`) trailed noticeably.

AI ethics training (`n = 114`) exhibited a strong monotonic positive correlation with composite implementation (`Spearman rho = 0.562, p = 8.03e-11`) and a negative correlation with composite gap (`rho = -0.423, p = 2.81e-06`). Kruskal–Wallis tests confirmed large omnibus differences on `Mean_Implementation` (`H = 42.257, p_holm = 2.83e-08, epsilon^2 = 0.357`) and `Mean_Gap` (`H = 26.211, p_holm = 6.03e-05, epsilon^2 = 0.211`), significant across all five individual dimensions (`p_holm <= 0.0321`). Holm-adjusted pairwise post-hoc tests revealed a critical pattern: *Regular formal training* (`n = 16, Impl M = 3.800, Gap M = 0.787`) outperformed *Occasional awareness sessions* (`n = 48, Impl M = 3.288, p_holm = 0.00805; Gap M = 1.242, p_holm = 0.0115`), *No training* (`n = 20, Impl M = 2.790, p_holm = 3.77e-06`), and *Self-learning only* (`n = 30, Impl M = 2.673, p_holm = 1.92e-07`). Moreover, *Occasional awareness sessions* outperformed both *No training* (`Impl p_holm = 0.0115`) and *Self-learning only* (`Impl p_holm = 1.43e-04`), whereas *Self-learning only* did **not** differ significantly from *No training* on either implementation (`p_holm = 0.302`) or gap (`p_holm = 0.523`).

**Table 6.** Subgroup comparisons for organisational governance (`n = 104`) and AI ethics training (`n = 114`).

| Grouping Variable & Subgroup (*n*) | Implementation *M* (Med) | Gap *M* (Med) | Omnibus / Two-Group Test on Gap | `p` (Holm) | Effect Size |
|---|---:|---:|---|---:|---|
| **Organisational Guidance (excl. *Don't know*, *n* = 104)** | | | Mann–Whitney `U = 522.0` | `4.31e-07` | `\|r_rb\| = 0.613` |
| — Formal policy and/or training (`n = 54`) | 3.515 (3.60) | 0.985 (1.00) | *(Impl test: `U = 2298.5`)* | `4.72e-09` | `r_rb = 0.703` |
| — No formal policy/training (`n = 50`) | 2.724 (2.70) | 1.668 (1.60) | | | |
| **AI Ethics Training (*n* = 114)** | | | Kruskal–Wallis `H = 26.211` | `6.03e-05` | `epsilon^2 = 0.211` |
| — Regular formal training (`n = 16`) | 3.800 (3.80) | 0.787 (0.90) | *(Impl test: `H = 42.257`)* | `2.83e-08` | `epsilon^2 = 0.357` |
| — Occasional awareness session (`n = 48`) | 3.288 (3.20) | 1.242 (1.40) | | | |
| — Self-learning only (`n = 30`) | 2.673 (2.80) | 1.660 (1.60) | | | |
| — No training (`n = 20`) | 2.790 (2.80) | 1.600 (1.50) | | | |

![Figure 6. Ethical AI implementation gaps by governance, training, and organisation type](Manuscript_Assets/fig06_gaps_by_governance_training_orgtype.png)

**Figure 6.** Distribution of five-dimension composite implementation gaps across formal organisational governance (`n = 104`, Panel A), AI ethics training level (`n = 114`, Panel B), and organisation type (`n = 112`, Panel C). Boxplots show median and interquartile range (`showfliers = False`); points show individual respondents.

### 8.6 Organisational Type, Size, Role, Experience, and AI-Use Context Comparisons

Addressing **RQ4** and **H5**, organisational structure strongly differentiated implementation gaps, whereas individual professional role, experience, and AI-use context did not (Table 7; Figure 6C).

Across the three organisational types with adequate sample sizes (`n = 112`, excluding *Startup*, `n = 2`), Kruskal–Wallis tests identified significant differences in `Mean_Gap` (`H = 19.011, p_holm = 5.21e-04, epsilon^2 = 0.156`) and `Mean_Implementation` (`H = 28.076, p_holm = 6.40e-06, epsilon^2 = 0.239`), along with dimension-level gaps in *Transparency* (`H = 13.754, p_holm = 0.00619, epsilon^2 = 0.108`), *Fairness* (`H = 10.947, p_holm = 0.02099, epsilon^2 = 0.082`), and *Reliability, Safety and Security* (`H = 9.395, p_holm = 0.03648, epsilon^2 = 0.068`). Holm-adjusted pairwise post-hoc tests confirmed that Enterprise/internal IT (`n = 54`, `Gap M = 1.070, Impl M = 3.444`) achieved significantly smaller gaps than both Outsourcing/vendor firms (`n = 32`, `Gap M = 1.519, Impl M = 2.919`; `U = 501.0, p_holm = 0.00225, r_rb = -0.420`) and Product organisations (`n = 26`, `Gap M = 1.669, Impl M = 2.685`; `U = 336.5, p_holm = 0.00050, r_rb = -0.521`). Crucially, however, Outsourcing/vendor and Product organisations did **not** differ significantly from one another on `Mean_Gap` (`U = 344.5, p_holm = 0.263, r_rb = -0.172`) or `Mean_Implementation` (`p_holm = 0.0577`). Chi-square cross-tabulations illuminate this divide: among respondents with known governance status, `84.78%` (`39/46`) in Enterprise/internal IT reported formal policies and/or training compared with only `28.12%` (`9/32`) in Outsourcing/vendor firms and `20.83%` (`5/24`) in Product organisations (`chi^2 = 36.452, df = 2, p = 1.22e-08, Cramér's V = 0.598`). Similarly, `29.63%` (`16/54`) of Enterprise respondents received regular formal AI ethics training versus `0.00%` (`0/32`) in Outsourcing/vendor and `0.00%` (`0/26`) in Product organisations (`chi^2 = 36.120, df = 6, p = 2.61e-06, Cramér's V = 0.402`).

Organisation size (`n = 91` across numeric bands with `n >= 10`, excluding `11–50` [`n = 8`] and Block-3 qualitative labels [`n = 15`]) likewise showed a clear gradient: organisations with `>500` employees (`n = 37`, `Gap M = 1.06, Impl M = 3.48`) outperformed micro-firms of `1–10` employees (`n = 11`, `Gap M = 1.87, Impl M = 2.53`; post-hoc `p_holm = 0.00422, r_rb = -0.678`), with `201–500` (`n = 30`, `Gap M = 1.28`) also outperforming `1–10` (`p_holm = 0.0272, r_rb = -0.570`; omnibus `H = 16.161, p_holm = 0.00736, epsilon^2 = 0.151`).

By contrast, **Professional Role** (`n = 114`), **Experience** (Blocks 1–2, `n = 99`), and **AI-Use Context** (`AI-enabled product` `n = 39`, `AI-assisted` `n = 33`, `Both` `n = 28`; `n = 100`) yielded **zero statistically significant differences** on `Mean_Gap`, `Mean_Implementation`, `Mean_Importance`, or any individual dimension after Holm correction (`all p_holm >= 0.128` for Role; `all p_holm >= 0.728` for Experience; `all p_holm = 1.000` for AI-Use Context).

**Table 7.** Omnibus subgroup tests and key pairwise comparisons across organisational and professional factors.

| Grouping Factor (Valid *N*) | Outcome | Test | Statistic | `p` (Raw) | `p` (Holm) | Effect Size | Key Group Means / Post-Hoc Summary |
|---|---|---|---:|---:|---:|---|---|
| **Organisation Type** (`n = 112`, excl. Startup `n = 2`) | Composite Mean Gap | Kruskal–Wallis | `H = 19.011` | `7.44e-05` | `5.21e-04` | `epsilon^2 = 0.156` | Enterprise (`1.07`) < Outsourcing (`1.52`, `p_holm = 0.0023`) & Product (`1.67`, `p_holm = 0.0005`); Outsourcing vs Product NS (`p_holm = 0.263`). |
| | Composite Mean Impl. | Kruskal–Wallis | `H = 28.076` | `8.00e-07` | `6.40e-06` | `epsilon^2 = 0.239` | Enterprise (`3.44`) > Outsourcing (`2.92`, `p_holm = 1.38e-04`) & Product (`2.68`, `p_holm = 2.36e-05`). |
| | Gap: Transparency | Kruskal–Wallis | `H = 13.754` | `1.03e-03` | `6.19e-03` | `epsilon^2 = 0.108` | Enterprise (`0.98`) < Outsourcing (`1.62`, `p_holm = 0.0077`) & Product (`1.77`, `p_holm = 0.0048`). |
| | Gap: Fairness | Kruskal–Wallis | `H = 10.947` | `4.20e-03` | `2.10e-02` | `epsilon^2 = 0.082` | Enterprise (`1.19`) < Outsourcing (`1.81`, `p_holm = 0.0164`) & Product (`1.77`, `p_holm = 0.0188`). |
| | Gap: Reliability/Security | Kruskal–Wallis | `H = 9.395` | `9.12e-03` | `3.65e-02` | `epsilon^2 = 0.068` | Enterprise (`0.78`) < Product (`1.31`, `p_holm = 0.0138`); Outsourcing (`1.09`) NS vs both. |
| **Organisation Size** (`n = 91`, numeric bands `n >= 10`) | Composite Mean Gap | Kruskal–Wallis | `H = 16.161` | `1.05e-03` | `7.36e-03` | `epsilon^2 = 0.151` | `>500` (`1.06`) & `201–500` (`1.28`) < `1–10` (`1.87`, `p_holm = 0.0042`, `0.0272`); `51–200` (`1.54`). |
| | Composite Mean Impl. | Kruskal–Wallis | `H = 22.735` | `4.59e-05` | `3.67e-04` | `epsilon^2 = 0.227` | `>500` (`3.48`) > `201–500` (`3.06`), `51–200` (`2.92`), and `1–10` (`2.53`; all `p_holm <= 0.0171`). |
| **Professional Role** (`n = 114`, `k = 7`) | Composite Mean Gap | Kruskal–Wallis | `H = 9.542` | `0.145` | `0.727` | `epsilon^2 = 0.033` | Non-significant (`M = 1.12` AI/ML Eng. to `1.61` Software Dev.). |
| | Composite Mean Impl. | Kruskal–Wallis | `H = 15.615` | `0.016` | `0.128` | `epsilon^2 = 0.090` | Unadjusted `p = 0.016`, but non-significant after Holm correction (`p_holm = 0.128`). |
| **Experience** (`n = 99`, standard bands, `k = 5`) | Composite Mean Gap | Kruskal–Wallis | `H = 2.670` | `0.615` | `1.000` | `epsilon^2 = 0.000` | Non-significant across tenure bands (`M = 1.16` to `1.52`). |
| **AI-Use Context** (`n = 100`, 3 broad categories) | Composite Mean Gap | Kruskal–Wallis | `H = 0.137` | `0.934` | `1.000` | `epsilon^2 = 0.000` | Non-significant: AI-enabled product (`1.30`), AI-assisted (`1.44`), Both (`1.39`). |

### 8.7 Implementation Barriers and Multivariable Robustness Analysis

Addressing **RQ5** and **H4**, respondents selected one primary barrier to ethical AI implementation (`n = 114`; Figure 7A). *Delivery pressure and tight deadlines* was the most frequent primary barrier (`21.93%`, `n = 25`), followed by *Difficulty evaluating AI outputs / testing* (`13.16%`, `n = 15`), *Data privacy, security and confidentiality* (`12.28%`, `n = 14`), *Lack of technical expertise* (`9.65%`, `n = 11`), *Financial and resource constraints* (`8.77%`, `n = 10`), *Lack of organisational AI policies* (`8.77%`, `n = 10`), *Unclear accountability and ownership* (`7.02%`, `n = 8`), *Lack of employee training* (`6.14%`, `n = 7`), *Lack of management support / prioritisation* (`6.14%`, `n = 7`), *Limited employee AI ethics awareness* (`3.51%`, `n = 4`), *Client requirements and limited context* (`1.75%`, `n = 2`), and *Limited representative data* (`0.88%`, `n = 1`).

In bivariate testing for **H4** (Figure 7B), respondents identifying *Delivery pressure & tight deadlines* (`M = 1.576`) or *Financial & resource constraints* (`M = 1.640`; combined `n = 35`) as their primary barrier exhibited a significantly larger `Mean_Gap` (`M = 1.594, SD = 0.573, Med = 1.60`) than respondents naming other primary barriers (`n = 79, M = 1.243, SD = 0.638, Med = 1.20`; Mann–Whitney `U = 1827.0, p = 0.0061, r_rb = 0.322`). Across the six barrier categories with `n >= 10` (`n = 85`, Kruskal–Wallis `H = 23.023, p = 0.0003`), financial/resource constraints (`M = 1.640`), delivery pressure (`M = 1.576`), AI output evaluation difficulty (`M = 1.533`), and lack of organisational policies (`M = 1.440`) were associated with noticeably wider gaps than data privacy/security concerns (`M = 0.929`) or lack of technical expertise (`M = 0.709`).

To evaluate independent associations while controlling for mutual confounding among governance, training, organisation type, and barrier selection, Table 8 reports HC3-robust OLS models (`n = 102`, excluding `Don't know` `n = 10` and `Startup` `n = 2`). Both models were statistically significant (`Mean_Gap`: `R^2 = 0.3915, Adj. R^2 = 0.3462, F = 8.232, p = 8.43e-08`; `Mean_Implementation`: `R^2 = 0.5500, Adj. R^2 = 0.5164, F = 21.173, p = 7.23e-17`). Controlling for all covariates, **formal governance** independently predicted both a smaller gap (`beta = -0.3679, 95% CI [-0.6012, -0.1345], p = 0.0020`) and higher implementation (`beta = +0.3640, 95% CI [+0.1168, +0.6112], p = 0.0039`). **AI ethics training** independently predicted higher implementation (`Regular formal vs None: beta = +0.5717, p = 0.00083`; `Occasional vs None: beta = +0.3687, p = 0.00720`), while `Self-learning only` remained indistinguishable from `No training` (`beta = -0.0490, p = 0.708`). Notably, after adjusting for formal governance and training, the `Outsourcing/vendor` coefficient attenuated (`beta = +0.1950, p = 0.181` on gap), indicating that much of the enterprise-versus-outsourcing disparity overlaps with lower formal governance and training coverage, whereas `Product organisation` retained a modest positive direct association with `Mean_Gap` (`beta = +0.3087, p = 0.0392`). The `Delivery/Resource barrier` indicator attenuated (`beta = +0.1781, p = 0.127` on gap), reflecting co-occurrence with low-governance environments.

**Table 8.** Multivariable HC3-robust OLS regressions on composite `Mean_Gap` and `Mean_Implementation` (`n = 102`).

| Predictor (Reference Category) | Model 1: `Mean_Gap` (`R^2 = 0.392, Adj. R^2 = 0.346`) `beta` [95% CI] | `p` | Model 2: `Mean_Implementation` (`R^2 = 0.550, Adj. R^2 = 0.516`) `beta` [95% CI] | `p` |
|---|---|---:|---|---:|
| Intercept | +1.4237 [1.0838, 1.7636] | <0.0001 | +2.8895 [2.5537, 3.2252] | <0.0001 |
| Formal Governance (`Formal policy and/or training` vs `None`) | **−0.3679 [−0.6012, −0.1345]** | **0.0020** | **+0.3640 [+0.1168, +0.6112]** | **0.0039** |
| Training: Occasional awareness (vs `No training`) | −0.1809 [−0.4845, +0.1226] | 0.2428 | **+0.3687 [+0.0998, +0.6376]** | **0.0072** |
| Training: Regular formal (vs `No training`) | −0.2906 [−0.6929, +0.1118] | 0.1569 | **+0.5717 [+0.2364, +0.9069]** | **0.0008** |
| Training: Self-learning only (vs `No training`) | +0.0119 [−0.3144, +0.3383] | 0.9429 | −0.0490 [−0.3059, +0.2078] | 0.7084 |
| Org Type: Outsourcing/vendor (vs `Enterprise/internal IT`) | +0.1950 [−0.0910, +0.4811] | 0.1815 | −0.1123 [−0.3869, +0.1622] | 0.4227 |
| Org Type: Product organisation (vs `Enterprise/internal IT`) | **+0.3087 [+0.0152, +0.6021]** | **0.0392** | −0.3306 [−0.6820, +0.0208] | 0.0652 |
| Primary Barrier: Delivery/Resource (vs `Other barriers`) | +0.1781 [−0.0508, +0.4071] | 0.1273 | −0.2011 [−0.4321, +0.0299] | 0.0880 |

![Figure 7. Primary implementation barriers and associated implementation gaps](Manuscript_Assets/fig07_implementation_barriers_and_gaps.png)

**Figure 7.** Primary reported barriers to ethical AI implementation (`n = 114`, Panel A; red bars denote delivery-pressure and financial/resource constraints) and composite gap comparison for H4 (`n = 35` vs `n = 79`, Panel B).

### 8.8 Hypothesis Evaluation Summary and Sensitivity Analyses

Table 9 summarises the formal evaluation of **H1–H5**. **H1**, **H2**, **H3**, and **H5** are **Supported** (with H5 showing an important nuance: Outsourcing/vendor and Product organisations both exhibit larger gaps than Enterprise IT, without differing significantly from each other). **H4** is **Partially Supported**, reflecting strong bivariate support (`p = 0.0061, r_rb = 0.322`) alongside attenuation in multivariable OLS (`p = 0.127`) and single-choice barrier measurement limits.

Three sensitivity analyses verified the robustness of these conclusions:
1. **Duplicate sensitivity (`n = 115` vs `n = 114`):** Retaining the excluded content-duplicate `BD-S025` yielded an overall composite `Mean_Gap = 1.350` (vs `1.351`) and shifted dimension-level mean gaps by at most `0.005` Likert points (*Accountability*: `1.583` vs `1.588`; *Fairness*: `1.522` vs `1.518`; *Transparency*: `1.357` vs `1.360`; *Privacy*: `1.287` vs `1.289`; *Reliability/Security*: `1.000` vs `1.000`), leaving every Holm-adjusted test identical in inference.
2. **Survey coding-regime invariance:** Across Block 1 (`n = 24, Gap M = 1.300`), Block 2 (`n = 75, Gap M = 1.339`), and Block 3 (`n = 15, Gap M = 1.493`), composite `Mean_Gap` did not differ significantly (Kruskal–Wallis `H = 1.846, p = 0.3974`), indicating that wording variations across the three survey waves did not materially distort gap estimates.
3. **Ceiling-importance sensitivity (`n = 96`):** Excluding the `18` respondents with uniform importance ratings across all five dimensions yielded `Mean_Importance = 4.371`, `Mean_Implementation = 3.038`, and `Mean_Gap = 1.333` (compared with `1.351` in `n = 114`), confirming that ceiling endorsement did not artificially inflate the observed gaps.

**Table 9.** Summary evaluation of hypotheses H1–H5.

| Hypothesis | Operationalised Variables (*N*) | Statistical Test(s) | Key Result, *p*-Value, Effect Size & 95% CI | Verdict |
|---|---|---|---|---|
| **H1:** Perceived importance > reported implementation | Composite & 5 paired dimensions (`n = 114`) | Paired Wilcoxon signed-rank (+ Holm); paired *t* | Composite `Gap M = 1.351` `[1.233, 1.470]`, `W = 15.5, p = 8.83e-20, r_rb = 0.995`, `dz = 2.120`; all 5 dimensions `p_holm <= 2.05e-16` (`r_rb = 0.944–0.991`). | **Supported** |
| **H2:** Formal AI governance -> smaller implementation gaps | `Organisational_guidance_grouped` (`n = 54` vs `n = 50`; excl. `Don't know` `n = 10`) on `Mean_Gap` & 5 dims | Mann–Whitney *U* (+ Holm); HC3 OLS (`n = 102`) | `M = 0.985` vs `1.668`, `U = 522.0, p_holm = 4.31e-07, \|r_rb\| = 0.613`; significant on all 5 dims (`p_holm <= 0.0041`); OLS `beta = -0.368 [-0.601, -0.135], p = 0.0020`. | **Supported** |
| **H3:** AI ethics training -> better reported implementation | `AI_ethics_training` (4 ordinal levels, `n = 114`) on `Mean_Implementation` | Kruskal–Wallis *H* (+ Holm post-hoc); Spearman `rho`; HC3 OLS (`n = 102`) | `H = 42.257, p_holm = 2.83e-08, epsilon^2 = 0.357`; `rho = 0.562, p = 8.03e-11`; Regular (`3.80`) > Occasional (`3.29`) > None (`2.79`) ≈ Self (`2.67`); OLS Regular `beta = +0.572, p = 0.00083`. | **Supported** |
| **H4:** Delivery pressure & resource constraints -> larger gaps | `Main_barrier_clean` (`Delivery/Resource` `n = 35` vs `Other` `n = 79`) on `Mean_Gap` | Mann–Whitney *U*; HC3 OLS (`n = 102`) | Bivariate `M = 1.594` vs `1.243`, `U = 1827.0, p = 0.0061, r_rb = 0.322`; attenuates in HC3 OLS (`beta = +0.178 [-0.051, +0.407], p = 0.127`); single-choice item limitation. | **Partially Supported** |
| **H5:** Gaps differ across organisational types | `Organisation_type` (`Enterprise n = 54`, `Outsourcing n = 32`, `Product n = 26`; excl. `Startup n = 2`) | Kruskal–Wallis *H* (+ Holm post-hoc); chi-square | `H = 19.011, p_holm = 5.21e-04, epsilon^2 = 0.156`; Enterprise (`1.07`) < Outsourcing (`1.52`, `p_holm = 0.0023`) & Product (`1.67`, `p_holm = 0.0005`); Outsourcing vs Product NS (`p_holm = 0.263`). | **Supported** *(with nuance)* |

---

## 9. Mixed-Methods Findings and Qualitative Provenance Audit

### 9.1 Provenance Audit of `Interview_Raw.csv`

Although the project repository contains a qualitative analysis pipeline (`Results/03_Qualitative_Analysis/` and `Results/04_Mixed_Methods_Integration/`) generated from `Dataset/rowdata/Interview_Raw.csv`, rigorous pre-manuscript verification revealed decisive provenance indicators demonstrating that `Interview_Raw.csv` does **not** contain genuine empirical interviews with human participants:
1. **Explicit synthetic identifiers:** Every record identifier in `Interview_Raw.csv` carries the prefix `SYN-` (`SYN-I01` through `SYN-I15`).
2. **Explicit synthetic column headers:** The two narrative fields are explicitly named `Illustrative_Insight_Synthetic` and `Recommendation_Synthetic`.
3. **Non-transcript structure:** Each record consists of a single generic, declarative sentence of 10–14 words (insight) and 6–11 words (recommendation), accompanied by pre-assigned theme labels (`Primary_Theme`, `Secondary_Theme`), rather than verbatim transcripts, field notes, or contextually rich interview accounts.

Accordingly, under strict empirical research integrity standards:
- `SYN-I01`–`SYN-I15` (pseudonymised in intermediate outputs as `INT01`–`INT15`) are **not** presented as real participant interviews, **not** quoted as empirical participant evidence, and **not** combined with survey findings to claim mixed-methods convergence, divergence, or thematic saturation.
- This manuscript reframes the empirical contribution honestly as a **survey-based quantitative empirical study (`n = 114`)**, while preserving the quarantined pipeline audit trail in `Results/03_Qualitative_Analysis/` and `Results/04_Mixed_Methods_Integration/` strictly as a methodological record.

### 9.2 What the Quantitative Data Explain — And Explanatory Propositions for Follow-Up Fieldwork

Without genuine interview transcripts, the survey establishes *what* gaps exist and *which* organisational variables correlate with them, while leaving the underlying *day-to-day operational mechanisms* open to future qualitative investigation:
- **Survey-verified patterns requiring qualitative explanation:**
  1. Why *Accountability and Human Oversight* (`Gap M = 1.588`) and *Fairness and Non-Discrimination* (`Gap M = 1.518`) lag furthest behind *Reliability, Safety and Security* (`Gap M = 1.000`).
  2. Why *Outsourcing/vendor* firms (`Gap M = 1.519`, `28.12%` formal guidance) and *Product organisations* (`Gap M = 1.669`, `20.83%` formal guidance) report comparably wide gaps relative to *Enterprise/internal IT* (`Gap M = 1.070`, `84.78%` formal guidance).
  3. Why *Self-learning only* (`Impl M = 2.673`) fails to improve implementation over *No training* (`Impl M = 2.790`), whereas *Occasional awareness* (`M = 3.288`) and *Regular formal training* (`M = 3.800`) yield progressively higher implementation.

Grounded in prior ESE and Responsible AI literature (Damian, 2007; Vakkuri et al., 2020; Rakova et al., 2021; Widder & Nafus, 2023), we formulate three **testable explanatory propositions** for the unexecuted qualitative phase:
- *Proposition P1 (Asymmetric Legacy Transfer):* Reliability, safety, and privacy practices partially inherit existing enterprise security, QA, and compliance gates, whereas fairness and AI accountability lack established SDLC templates and role ownership.
- *Proposition P2 (Dual Pathways to Wide Gaps — Outsourcing Boundaries vs Product Informality):* Outsourcing vendors may experience wide gaps due to contractual scope limits, incomplete client product context, and restricted post-deployment monitoring access, whereas domestic product organisations and small firms may experience equally wide gaps due to informal governance, staffing constraints, and rapid iteration pressure.
- *Proposition P3 (Individual Discretion vs Institutionalised Routines):* Individual self-learning raises ethical awareness (reflected in high importance scores across all groups) but cannot overcome organisational delivery pressure (`21.93%` top barrier) without formal policies, management sign-off gates, and shared team review routines.

---

## 10. Discussion

### 10.1 Why Perceived Importance Outpaces Reported Implementation

Consistent with international "principles-to-practices" scholarship (Mittelstadt, 2019; Schiff et al., 2021; Pant et al., 2024a, 2024b), Bangladeshi software practitioners exhibit near-universal normative endorsement of ethical AI alongside persistent operational deficits (`95.61%` positive composite gap, `M = 1.351`). Crucially, the absence of significant differences in perceived importance across organisation types (`p_holm = 0.236`), governance availability (`p_holm = 0.170`), or training levels (`p_holm = 0.079`) indicates that implementation gaps do **not** stem from practitioner indifference or lack of ethical concern. Instead, importance remains uniformly high (`M = 4.14–4.75`) while reported implementation fluctuates sharply (`M = 2.62–3.75`) according to organisational infrastructure. This pattern aligns directly with Vakkuri et al.'s (2020) observation that developers care about ethical outcomes yet lack institutionalised procedures to act on those concerns under commercial delivery schedules.

### 10.2 Dimension Hierarchy: Technical Maturity Versus Socio-Technical Neglect

The observed dimension ordering reveals a clear maturity gradient between engineering-proximate safeguards and socio-technical governance. *Reliability, Safety and Security* (`Impl M = 3.746, Gap M = 1.000`) and *Privacy and Data Protection* (`Impl M = 3.298, Gap M = 1.289`) achieved substantially higher implementation than *Transparency and Traceability* (`M = 2.912`), *Accountability and Human Oversight* (`M = 2.974`), and *Fairness and Non-Discrimination* (`M = 2.623`). This mirrors Pant et al.'s (2024a) finding that practitioners operationalise privacy and security more concretely than fairness or broader transparency, and Holstein et al.'s (2019) evidence that industry teams struggle to integrate fairness auditing into conventional QA pipelines. Traditional software engineering already possesses mature regression testing, vulnerability scanning, and access-control routines that partially extend to AI components; by contrast, algorithmic fairness testing, dataset/model documentation (Gebru et al., 2021; Mitchell et al., 2019), and AI accountability escalation gates require new cross-functional practices that remain largely absent in almost half the surveyed organisations (`47.37%` rating fairness implementation `1` or `2`).

### 10.3 Organisational Governance and Structured Training Outweigh Individual Attributes

A striking empirical finding of this study is the primacy of organisational-level factors over individual practitioner attributes. Neither professional role (`p_holm = 0.727`), years of experience (`p_holm = 1.000`), nor broad AI-use context (`p_holm = 1.000`) significantly predicted implementation gaps after Holm correction. Conversely, formal organisational guidance (`|r_rb| = 0.613`) and structured AI ethics training (`epsilon^2 = 0.357` on implementation) exerted large, consistent associations across all five ethical dimensions, and both remained independently significant predictors of implementation in multivariable HC3 OLS (`R^2 = 0.550`).

Moreover, the granular training results expose the inadequacy of relying on individual initiative: *Self-learning only* (`26.32%` of the sample, `Impl M = 2.673`) was statistically indistinguishable from *No training* (`M = 2.790, p_holm = 0.302`), whereas *Occasional awareness sessions* (`M = 3.288`) and *Regular formal training* (`M = 3.800`) showed progressive, significant gains. This finding empirically reinforces critiques by Borenstein and Howard (2021), Saltz et al. (2019), and Garrett et al. (2020) that ethical software engineering cannot be left to voluntary self-study; actionable guidance and role-relevant training must be embedded into organisational onboarding and continuing engineering curricula.

### 10.4 Organisational Architecture in Bangladesh: Enterprise Advantage and the Outsourcing–Product Parity

Bangladesh's software sector displays a pronounced structural bifurcation (`chi^2 = 36.452, Cramér's V = 0.598` on governance; `V = 0.402` on training). Large enterprise/internal IT units—heavily represented in banking/FinTech, telecommunications, and public-sector IT (`67.67%` of Blocks 1–2 firms having `>200` employees)—reported `84.78%` formal guidance coverage, `29.63%` regular formal training, and the smallest composite gap (`M = 1.070`). This reflects established compliance structures in regulated sectors, echoing Begum et al.'s (2008) earlier observation that larger institutional software units in Bangladesh adopt formal process standards earlier than smaller firms.

By contrast, outsourcing/vendor firms (`n = 32`, `Gap M = 1.519`, `28.12%` formal guidance, `0.00%` regular training) lagged enterprise IT significantly, consistent with supply-chain governance challenges noted in global software engineering (Damian, 2007; Widder & Nafus, 2023). Importantly, however, our data refute any simplistic narrative that outsourcing alone drives ethical implementation deficits: **domestic product organisations** (`n = 26`, `Gap M = 1.669`, `20.83%` formal guidance, `0.00%` regular training) exhibited gaps at least as wide as outsourcing vendors—and retained a significant direct gap coefficient (`beta = +0.309, p = 0.039`) even after controlling for formal guidance and training in multivariable OLS. Combined with the size gradient (`1–10` employees `Gap M = 1.87` vs `>500` `M = 1.06`) and the predominance of delivery pressure (`21.93%`) as the top barrier, the evidence indicates that Bangladesh's ethical AI gap is driven by two distinct structural vulnerabilities: *contractual/supply-chain under-governance* in outsourcing vendors and *resource-constrained informality* in smaller and domestic product companies.

### 10.5 AI-Assisted Development Versus AI-Enabled Products

Contrary to expectations that AI-enabled product teams would face measurably larger or smaller ethical implementation gaps than teams using AI coding assistants, no statistically significant difference emerged across *AI-enabled product development* (`n = 39, Gap M = 1.30`), *AI-assisted development* (`n = 33, M = 1.44`), and *Both* (`n = 28, M = 1.39`; `H = 0.137, p = 0.934`). Two interpretations merit consideration. First, at a macro governance level, an organisation that lacks formal AI policies, training, and review gates leaves *both* AI-assisted coding (e.g., insecure generated code or confidential prompt leakage; Pearce et al., 2022; Perry et al., 2023) and AI-enabled products (e.g., unvalidated model bias or opacity; Holstein et al., 2019) under-governed. Second, because our survey used five broad dimension-level items rather than context-specific engineering checklists, subtle practice-level differences between coding-assistant governance and ML-pipeline governance may not have been captured (see Section 13).

---

## 11. Practical and Policy Implications

To ensure strict traceability, Table 10 separates **evidence-supported recommendations** (directly grounded in verified survey associations from Section 8) from **propositions for future consideration** (informed by literature and structural context, requiring empirical testing).

**Table 10.** Traceable practical and policy recommendations across stakeholder groups.

| Stakeholder Group | Evidence-Supported Action (Grounded in Survey Findings) | Evidence Basis | Proposition for Future Consideration (Requires Validation) |
|---|---|---|---|
| **Software Development & Product Companies** | Replace ad-hoc developer discretion with a written organisational AI policy and lightweight review gates across all five ethical dimensions, especially in smaller firms (`1–10` employees) and product organisations (`20.83%` formal guidance). | H2 (`\|r_rb\| = 0.613`); H5 (`Product Gap M = 1.669`); Org Size (`p_holm = 0.0074`). | Adopt risk-tiered checklists adapted from NIST AI RMF (2023) and Lu et al. (2024) calibrated to team headcount. |
| **AI/ML Engineering Teams** | Prioritise structured fairness evaluation, bias checks, and model/data traceability documentation—the two lowest-implemented domains (`Fairness M = 2.623`, `Transparency M = 2.912`). | RQ2 paired gaps (`Fairness Gap = 1.518`, `Transparency Gap = 1.360`). | Standardise lightweight *Model Cards* (Mitchell et al., 2019) and *Datasheets* (Gebru et al., 2021) within ML repositories. |
| **Software Developers & QA Engineers** | Expand verification beyond functional correctness to address AI output evaluation difficulty (`13.16%` #2 barrier) and AI-assisted code security/privacy risks (`12.28%` #3 barrier). | Barriers analysis (Table 8; Figure 7); universal `Reliability/Security` gap (`M = 1.000`). | Introduce AI-specific QA acceptance criteria and automated static/security scanning gates in CI/CD pipelines. |
| **Technical Leadership & Project Managers** | Establish formal accountability sign-off and human-oversight escalation points—the widest ethical deficit (`Gap M = 1.588`)—and allocate explicit sprint capacity so deadline pressure (`21.93%` #1 barrier) does not crowd out reviews. | RQ2 (`Accountability Gap = 1.588`); H4 (`Delivery/Resource` bivariate `p = 0.0061`). | Designate an explicit Responsible-AI owner per product/project and embed ethical checks into Definition of Done. |
| **Outsourcing Companies & Vendors** | Eliminate the `0.00%` regular training deficit and low formal policy coverage (`28.12%`) across vendor teams to close the gap (`M = 1.519`) relative to enterprise IT (`1.070`). | H3 (`epsilon^2 = 0.357`); H5 & Table 9 chi-square (`V = 0.598`). | Negotiate explicit client–vendor ethical responsibility matrices, escalation contacts, and production monitoring access in contracts. |
| **International Clients** | Recognise that offshore vendor teams frequently operate under narrow governance coverage (`28.12%`); supply clear ethical requirements, privacy constraints, and acceptable AI-use rules rather than assuming vendor self-regulation. | H5 (`Outsourcing Gap = 1.519` vs `Enterprise = 1.070`). | Co-define shared incident-reporting and post-deployment monitoring protocols across multi-vendor supply chains. |
| **Universities & Professional Training Providers** | Shift from voluntary self-study resources to structured, mandatory continuing-education and university modules, as self-learning alone (`Impl M = 2.673`) showed no improvement over no training (`2.790`). | H3 post-hoc (`Self vs None p_holm = 0.302`; `Regular vs Self p_holm = 1.92e-07`). | Integrate hands-on fairness auditing, AI security testing, and data governance labs into SE/CS curricula (Saltz et al., 2019). |
| **Industry Associations & Policymakers** | Target sector-wide policy templates and subsidised training programmes toward SMEs, product firms, and outsourcing vendors rather than large enterprises alone (`84.78%` already covered). | H2, H3, H5, and Org Size comparisons (`>500` vs `1–10` `p_holm = 0.0042`). | Develop voluntary industry-wide responsible AI baseline toolkits aligned with national digital governance initiatives. |

---

## 12. Research Contributions and Novelty

Evaluated realistically against empirical software engineering standards, this study offers three bounded contributions:

1. **Empirical contribution:** It provides quantified, multi-dimensional empirical evidence on the gap between perceived ethical AI importance and reported organisational implementation across `n = 114` practitioners in Bangladesh (`M = 1.000` to `1.588`, all `p_holm <= 2.05e-16`), establishing a clear ranking of deficits led by *Accountability and Human Oversight* and *Fairness and Non-Discrimination*, and confirming stability across sensitivity checks (`n = 115`, coding regimes, and ceiling-responder exclusions). We do not claim this is the first study of AI ethics globally, nor do we claim national statistical representativeness under non-probability sampling.
2. **Organisational contribution:** It isolates organisational governance (`|r_rb| = 0.613`), structured AI ethics training (`epsilon^2 = 0.357`), organisational type (`epsilon^2 = 0.156`), and firm size (`epsilon^2 = 0.151`) as primary correlates of ethical AI implementation—contrasting sharply with the non-significance of individual role, experience, and AI-use context (`AI-assisted` vs `AI-enabled product`). Furthermore, it uncovers the empirical parity between outsourcing/vendor and domestic product organisation gaps in Bangladesh.
3. **Practical contribution:** It distinguishes empirically supported interventions (formal organisational guidance and structured training over self-learning) from context-sensitive operational propositions, yielding an actionable roadmap tailored to resource-constrained software organisations in developing economies.

---

## 13. Limitations and Threats to Validity

Following Wohlin et al. (2012) and Kitchenham and Pfleeger (2008), we report threats across four validity dimensions alongside instrument and provenance limitations:

- **Construct Validity:** Each ethical dimension was measured using a single-item 5-point Likert importance score and a single-item implementation score rather than multi-item psychometric scales, preventing confirmatory factor analysis or construct-level reliability assessment (the five-item composites yielded `alpha = 0.573` for importance and `0.843` for implementation across distinct domains). Additionally, the raw survey lacked explicit `"Not applicable"` options on Likert items, specific AI tool inventories, a role-by-role responsibility matrix, continuous scales for deadline/resource pressure (limiting H4 to single-choice `Main_barrier` analysis), and consent/completion-duration fields. Three slightly differing coding regimes (`Blocks 1–3`) were present in `Survey_Raw.csv`; although harmonised transparently without arbitrary recoding of Block 3 qualitative sizes (`n = 15`) or Block 1 SDLC-stage contexts (`n = 14`), `15` Block-3 records could not be included in numeric size or standard experience subgroup tests.
- **Internal Validity and Causal Inference:** Because the survey is cross-sectional and observational, strong associations (such as formal governance and training with higher implementation) cannot establish causal direction; mature enterprises may simultaneously adopt formal policies, training, and technical controls. Self-reported importance and implementation scores are susceptible to social desirability bias, ceiling effects (17 respondents rated all five importance items `5`, though excluding all `18` uniform-importance rows yielded an almost identical `Mean_Gap = 1.333`), and perceptual errors—implementation scores reflect *practitioner perceptions* rather than objectively audited engineering artifacts.
- **External Validity and Sampling:** Convenience/purposive recruitment achieved `n = 114` valid responses against a planned target of `250–350`, and is not statistically representative of the entire Bangladeshi software workforce. Large enterprises (`>200` employees in Blocks 1–2) were comparatively well represented (`67.67%`), whereas independent *Startups* (`n = 2`) and `11–50` headcount firms (`n = 8`) were under-represented and excluded from subgroup tests. Potential clustering of multiple respondents within the same employer could not be modelled because company identifiers were absent. Findings reflect a single emerging-market country and require cross-national replication.
- **Conclusion Validity and Qualitative Provenance:** Statistical conclusions were protected via non-parametric tests matching skewed difference distributions, Holm–Bonferroni correction across multiple tests, exact reporting of group denominators, and HC3-robust multivariable checks. Most importantly, the planned qualitative interview strand (`20–30` interviews) and organisational artifact audits were not available as verified empirical data; `Interview_Raw.csv` (`SYN-I01`–`SYN-I15`, `*_Synthetic`) was strictly excluded from empirical evidence.

---

## 14. Future Research

1. **Genuine qualitative fieldwork and thematic saturation:** Conduct `20–30` audio-recorded, IRB-approved semi-structured interviews with purposively sampled Bangladeshi developers, QA leads, managers, and outsourcing practitioners to test Propositions P1–P3 empirically.
2. **Direct engineering workflow and artifact audits:** Triangulate self-reported survey scores against inspection of internal AI policies, CI/CD pipelines, pull-request review checklists, dataset datasheets, and model cards inside participating firms.
3. **Client–vendor responsibility and contract modelling:** Develop and validate structured RACI-style responsibility allocation instruments specifically capturing international client contracts, cross-vendor handoffs, and production monitoring access.
4. **Validated multi-item measurement instruments:** Construct and psychometrically validate multi-item scales separating **AI-assisted development** practices (prompt privacy, generated-code security scanning, attribution) from **AI-enabled product** practices (fairness metrics, explainability, drift monitoring).
5. **Larger probability or stratified industry surveys:** Collaborate with national software industry associations to achieve broader coverage of startups, micro-firms, and regional tech hubs outside major metropolitan centres.
6. **Longitudinal and interventional field studies:** Evaluate whether introducing lightweight ethical checklists, formal policies, and structured training modules measurably narrows implementation gaps over 6–12 month production cycles.
7. **Cross-country comparative studies:** Compare Bangladesh with peer software-exporting and emerging digital economies (e.g., India, Vietnam, Kenya, Eastern Europe) to disentangle local institutional factors from global supply-chain constraints.
8. **AI-generated code review and governance practices:** Empirically measure how software teams verify, test, and track AI-generated code within real pull-request and QA workflows.

---

## 15. Conclusion

This study provides a transparent, reproducible empirical baseline of ethical AI importance, reported organisational implementation, and associated governance drivers across `n = 114` software professionals in Bangladesh. Answering **RQ1** and **RQ2**, practitioners strongly endorse all five ethical dimensions (`M = 4.140–4.746`), yet reported organisational implementation lags substantially across every dimension (`M = 2.623–3.746`), yielding large paired implementation gaps (`M = 1.000–1.588`, all `p_holm <= 2.05e-16`), led by *Accountability and Human Oversight* and *Fairness and Non-Discrimination*. Answering **RQ3–RQ5**, implementation gaps are structured primarily by organisational-level mechanisms—presence of formal AI policies and/or training (`|r_rb| = 0.613`), structured AI ethics training (`epsilon^2 = 0.357` on implementation, whereas individual self-learning shows no advantage over no training), organisational type (`epsilon^2 = 0.156`), firm size (`epsilon^2 = 0.151`), and operational delivery pressure (`21.93%` top barrier)—rather than individual role, experience, or AI-use context. Both outsourcing/vendor firms (`Gap M = 1.519`) and domestic product organisations (`Gap M = 1.669`) trail enterprise/internal IT (`Gap M = 1.070`) sharply, highlighting the need for proportionate organisational governance, structured practitioner training, and clear accountability structures verified through future qualitative fieldwork and workflow audits.

---

## 16. Declarations

- **Ethics approval and consent:** [AUTHOR TO CONFIRM — Institutional ethics committee / IRB name, approval protocol number, and approval date. Note: `Survey_Raw.csv` did not store a separate consent flag column.]
- **Informed consent:** [AUTHOR TO CONFIRM — Details of participant information sheet and online informed consent procedure administered prior to survey completion.]
- **Data availability:** Raw survey data (`Dataset/rowdata/Survey_Raw.csv`) and cleaned analysis datasets (`Results/02_Cleaned_Data/Survey_Cleaned.csv`) are stored in the project repository; public release terms and anonymisation governance are `[AUTHOR TO CONFIRM]`. The quarantined synthetic summary file (`Dataset/rowdata/Interview_Raw.csv`) is excluded from empirical inference and flagged transparently.
- **Code availability:** All reproducible Python analysis scripts (`src/01_inspect_data.py` through `src/09_prepare_manuscript_assets.py`), configuration files (`config/`), automated quality-control tests (`tests/test_pipeline.py`), and single-command runner (`run_pipeline.py`) are available in the project repository (`[REPOSITORY URL — AUTHOR TO CONFIRM]`).
- **Funding:** [AUTHOR TO CONFIRM — Grant numbers, funding agencies, or statement of no external funding.]
- **Conflict of interest:** [AUTHOR TO CONFIRM — Statement declaring competing financial or non-financial interests, or none.]
- **Author contributions:** [AUTHOR TO CONFIRM — CRediT author contribution statement.]
- **Acknowledgements:** [AUTHOR TO CONFIRM — Acknowledgements of participating organisations, pilot reviewers, or institutional support.]

---

## 17. References

Amugongo, L. M., Kriebitz, A., Boch, A., & Lütge, C. (2023). Operationalising AI ethics through the agile software development lifecycle: A case study of AI-enabled mobile health applications. *AI and Ethics*. https://doi.org/10.1007/s43681-023-00331-3

Begum, Z., Khan, M. S. A., Hafiz, M., Islam, M. S., & Shoyaib, M. (2008). Software development standard and software engineering practice: A case study of Bangladesh. *Journal of Bangladesh Academy of Sciences*, *32*(2), 131–141. https://doi.org/10.3329/jbas.v32i2.2432

Borenstein, J., & Howard, A. (2021). Emerging challenges in AI and the need for AI ethics education. *AI and Ethics*, *1*(1), 61–65. https://doi.org/10.1007/s43681-020-00002-7

Chakraborty, P., Hasan, K., Iqbal, A., Uddin, G., & Shahriyar, R. (2024). A comparative study of software development practices in Bangladesh, an emerging country. *International Journal of Software Engineering, Technology and Applications*, *2*(2), 149–187. https://doi.org/10.1504/IJSETA.2024.140232

Damian, D. (2007). Stakeholders in global requirements engineering: Lessons learned from practice. *IEEE Software*, *24*(2), 21–27. https://doi.org/10.1109/MS.2007.55

Floridi, L., Cowls, J., Beltrametti, M., Chatila, R., Chazerand, P., Dignum, V., Luetge, C., Madelin, R., Pagallo, U., Rossi, F., Schafer, B., Valcke, P., & Vayena, E. (2018). AI4People—An ethical framework for a good AI society: Opportunities, risks, principles, and recommendations. *Minds and Machines*, *28*(4), 689–707. https://doi.org/10.1007/s11023-018-9482-5

Garrett, N., Beard, N., & Fiesler, C. (2020). More than "if time allows": The role of ethics in AI education. In *Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society (AIES '20)* (pp. 272–278). ACM. https://doi.org/10.1145/3375627.3375868

Gebru, T., Morgenstern, J., Vecchione, B., Wortman Vaughan, J., Wallach, H., Daumé III, H., & Crawford, K. (2021). Datasheets for datasets. *Communications of the ACM*, *64*(12), 86–92. https://doi.org/10.1145/3458723

Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, *6*(2), 65–70. https://www.jstor.org/stable/4615733

Holstein, K., Wortman Vaughan, J., Daumé III, H., Dudík, M., & Wallach, H. (2019). Improving fairness in machine learning systems: What do industry practitioners need? In *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems (CHI '19)* (Paper 600). ACM. https://doi.org/10.1145/3290605.3300830

ISO/IEC. (2023). *ISO/IEC 42001:2023 Information technology — Artificial intelligence — Management system*. International Organization for Standardization.

Jobin, A., Ienca, M., & Vayena, E. (2019). The global landscape of AI ethics guidelines. *Nature Machine Intelligence*, *1*(9), 389–399. https://doi.org/10.1038/s42256-019-0088-2

Kitchenham, B. A., & Pfleeger, S. L. (2008). Personal opinion surveys. In F. Shull, J. Singer, & D. I. K. Sjøberg (Eds.), *Guide to advanced empirical software engineering* (pp. 63–92). Springer. https://doi.org/10.1007/978-1-84800-044-4

Lu, Q., Zhu, L., Xu, X., Whittle, J., Zowghi, D., & Jacquet, A. (2024). Responsible AI pattern catalogue: A collection of best practices for AI governance and engineering. *ACM Computing Surveys*, *56*(7), Article 173. https://doi.org/10.1145/3626234

Mitchell, M., Wu, S., Zaldivar, A., Barnes, P., Vasserman, L., Hutchinson, B., Spitzer, E., Raji, I. D., & Gebru, T. (2019). Model cards for model reporting. In *Proceedings of the Conference on Fairness, Accountability, and Transparency (FAT\* '19)* (pp. 220–229). ACM. https://doi.org/10.1145/3287560.3287596

Mittelstadt, B. (2019). Principles alone cannot guarantee ethical AI. *Nature Machine Intelligence*, *1*(11), 501–507. https://doi.org/10.1038/s42256-019-0114-4

Morley, J., Floridi, L., Kinsey, L., & Elhalal, A. (2020). From what to how: An initial review of publicly available AI ethics tools, methods and research to translate principles into practices. *Science and Engineering Ethics*, *26*(4), 2141–2168. https://doi.org/10.1007/s11948-019-00165-5

National Institute of Standards and Technology [NIST]. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)* (NIST AI 100-1). U.S. Department of Commerce. https://doi.org/10.6028/NIST.AI.100-1

Okolo, C. T., Dell, N., & Vashistha, A. (2022). Making AI explainable in the Global South: A systematic review. In *Proceedings of the ACM SIGCAS/SIGCHI Conference on Computing and Sustainable Societies (COMPASS '22)* (pp. 439–452). ACM. https://doi.org/10.1145/3530190.3534802

Pant, A., Hoda, R., Spiegler, S. V., Tantithamthavorn, C., & Turhan, B. (2024a). Ethics in the age of AI: An analysis of AI practitioners' awareness and challenges. *ACM Transactions on Software Engineering and Methodology*. https://doi.org/10.1145/3635715

Pant, A., Hoda, R., Tantithamthavorn, C., & Turhan, B. (2024b). Ethics in AI through the practitioner's view: A grounded theory literature review. *Empirical Software Engineering*, *29*, Article 67. https://doi.org/10.1007/s10664-024-10465-5

Pearce, H., Ahmad, B., Tan, B., Dolan-Gavitt, B., & Karri, R. (2022). Asleep at the keyboard? Assessing the security of GitHub Copilot's code contributions. In *2022 IEEE Symposium on Security and Privacy (SP)* (pp. 754–768). IEEE. https://doi.org/10.1109/SP46214.2022.9833571

Perry, N., Srivastava, M., Kumar, D., & Boneh, D. (2023). Do users write more insecure code with AI assistants? In *Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security (CCS '23)* (pp. 2785–2799). ACM. https://doi.org/10.1145/3576915.3623157

Raji, I. D., Smart, A., White, R. N., Mitchell, M., Gebru, T., Hutchinson, B., Smith-Loud, J., Theron, D., & Barnes, P. (2020). Closing the AI accountability gap: Defining an end-to-end framework for internal algorithmic auditing. In *Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency (FAT\* '20)* (pp. 33–44). ACM. https://doi.org/10.1145/3351095.3372873

Rakova, B., Yang, J., Cramer, H., & Chowdhury, R. (2021). Where responsible AI meets reality: Practitioner perspectives on enablers for shifting organizational practices. *Proceedings of the ACM on Human-Computer Interaction*, *5*(CSCW1), Article 7. https://doi.org/10.1145/3449081

Saltz, J. S., Skirpan, M. W., Fiesler, C., Gorelick, M., Yeh, T., Heckman, R., Dewar, N. I., & Beard, N. (2019). Integrating ethics within machine learning courses. *ACM Transactions on Computing Education*, *19*(4), Article 32. https://doi.org/10.1145/3341164

Schiff, D. S., Rakova, B., Ayesh, A., Fanti, A., & Lennon, M. (2021). Explaining the principles to practices gap in AI. *IEEE Technology and Society Magazine*, *40*(2), 81–94. https://doi.org/10.1109/MTS.2021.3056286

Tjia, P. F. (2003). The software industry in Bangladesh and its links to the Netherlands. *The Electronic Journal on Information Systems in Developing Countries*, *14*(1), 1–8. https://doi.org/10.1002/j.1681-4835.2003.tb00085.x

Tomczak, M., & Tomczak, E. (2014). The need to report effect size estimates revisited. An overview of some recommended measures of effect size. *Trends in Sport Sciences*, *21*(1), 19–25.

Vakkuri, V., Kemell, K.-K., Kultanen, J., & Abrahamsson, P. (2020). The current state of industrial practice in artificial intelligence ethics. *IEEE Software*, *37*(4), 50–57. https://doi.org/10.1109/MS.2020.2985621

Widder, D. G., & Nafus, D. (2023). Dislocated accountabilities in the "AI supply chain": Modularity and developers' notions of responsibility. *Big Data & Society*, *10*(1). https://doi.org/10.1177/20539517231177620

Wohlin, C., Runeson, P., Höst, M., Ohlsson, M. C., Regnell, B., & Wesslén, A. (2012). *Experimentation in software engineering*. Springer. https://doi.org/10.1007/978-3-642-29044-2
