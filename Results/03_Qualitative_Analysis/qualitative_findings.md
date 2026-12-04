# Qualitative Interview Analysis Findings

## 1. Methodological Overview & Provenance Transparency
- **Dataset:** `Results/02_Cleaned_Data/Interview_Cleaned.csv` (`n = 15`, pseudonymised `INT01`–`INT15`, mapped from `SYN-I01`–`SYN-I15`).
- **Sector Composition:**
| Organisation_Sector | Count |
| --- | --- |
| Outsourcing company | 6 |
| Product startup | 4 |
| Bank/FinTech | 2 |
| Telecommunications | 1 |
| Health technology | 1 |
| Enterprise IT | 1 |
- **Analytical Procedure:** Combined deductive (anchored in RQ1–RQ5 and the five ethical dimensions) and inductive coding. All 15 records were coded into 43 initial codes, grouped into 6 refined themes, and cross-tabulated in `interview_theme_matrix.csv`.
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
