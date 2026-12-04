# Qualitative Theme Summary (`INT01`–`INT15`)

> [!IMPORTANT]
> **Provenance & Methodological Note:** `Interview_Raw.csv` contains 15 records with original IDs `SYN-I01`–`SYN-I15` and 1-sentence text fields named `Illustrative_Insight_Synthetic` and `Recommendation_Synthetic`. Every quotation below is reproduced **verbatim** from the file. Because `n = 15` structured summaries do not constitute full verbatim interview transcripts, **thematic saturation is not claimed**, and provisional automated coding was audited against each source record via `interview_initial_codes.csv`.

## Theme Overview Table

| Theme_ID | Theme_Name | Coding_Type | Interview_Count | Outsourcing_Participant_Count | Participants | Related_RQs |
| --- | --- | --- | --- | --- | --- | --- |
| T1_Outsourcing_Boundaries | Outsourcing Boundaries, Limited Context & Contractual Constraints | Deductive + Inductive | 7 | 6 | INT01, INT02, INT04, INT07, INT08, INT11, INT15 | RQ3, RQ4 |
| T2_Distributed_Accountability | Distributed Responsibility & Unclear Organisational Ownership | Deductive | 6 | 3 | INT02, INT06, INT07, INT08, INT09, INT11 | RQ2, RQ4 |
| T3_Testing_Validation_Gaps | AI-Specific Validation, Fairness, Provenance & Monitoring Gaps | Deductive + Inductive | 8 | 2 | INT03, INT04, INT05, INT10, INT12, INT13, INT14, INT15 | RQ2, RQ3 |
| T4_Delivery_Resource_Pressure | Delivery Pressure, Resource Constraints & Training Deficits | Deductive | 5 | 3 | INT01, INT03, INT04, INT06, INT11 | RQ3 |
| T5_Practical_Governance_Controls | Pragmatic, Lightweight & Contractual Governance Measures | Inductive + Deductive | 15 | 6 | INT01, INT02, INT03, INT04, INT05, INT06, INT07, INT08, INT09, INT10, INT11, INT12, INT13, INT14, INT15 | RQ5 |
| T6_Domain_Maturity_Asymmetry | Regulated-Domain Asymmetry & Minority/Contrasting Perspectives | Inductive | 3 | 0 | INT05, INT09, INT13 | RQ1, RQ2, RQ3 |

---

## Detailed Theme Descriptions

### T1_Outsourcing_Boundaries: Outsourcing Boundaries, Limited Context & Contractual Constraints
- **Coding Approach:** Deductive + Inductive
- **Prevalence:** 7 / 15 records (6 in Outsourcing/Vendor organisations)
- **Participants:** INT01, INT02, INT04, INT07, INT08, INT11, INT15
- **Related Research Questions:** RQ3, RQ4
- **Supporting Codes:** `ai_qa_acceptance_criteria`, `ai_testing_neglect`, `client_vendor_decision_split`, `client_vendor_role_definition`, `contractual_ethical_clauses`, `cross_vendor_traceability`, `deadline_resource_ethics_tradeoff`, `decision_record_keeping`, `delivery_pressure`, `designated_rai_owner`, `distributed_accountability`, `ethical_requirements_in_specs`, `functional_only_acceptance_criteria`, `incomplete_product_context`, `management_prioritisation`, `monitoring_and_escalation_agreements`, `multi_vendor_ownership_ambiguity`, `narrow_contractual_scope`, `no_client_production_monitoring_access`, `post_deployment_visibility_gap`
- **Description:** Vendor teams operate inside narrow contractual scopes with incomplete product context, client-controlled decisions, multi-vendor handoffs, and restricted access to client production monitoring.
- **Representative Verbatim Quotations (from `Interview_Raw.csv`):**
  - **INT01** (Software Developer, Outsourcing company): "Developers may implement assigned features without knowing the complete product context." | *Recommendation:* "Include ethical requirements and escalation contacts in project specifications."
  - **INT02** (Senior Software Engineer, Outsourcing company): "The client controls product decisions while the vendor performs implementation." | *Recommendation:* "Define ethical responsibilities between client and vendor."
  - **INT04** (QA Lead, Outsourcing company): "AI-specific testing may receive less attention when acceptance criteria focus on functionality." | *Recommendation:* "Include AI-specific test cases in QA acceptance criteria."
### T2_Distributed_Accountability: Distributed Responsibility & Unclear Organisational Ownership
- **Coding Approach:** Deductive
- **Prevalence:** 6 / 15 records (3 in Outsourcing/Vendor organisations)
- **Participants:** INT02, INT06, INT07, INT08, INT09, INT11
- **Related Research Questions:** RQ2, RQ4
- **Supporting Codes:** `client_vendor_decision_split`, `client_vendor_role_definition`, `clinical_human_oversight`, `contractual_ethical_clauses`, `cross_vendor_traceability`, `deadline_resource_ethics_tradeoff`, `decision_record_keeping`, `designated_rai_owner`, `distributed_accountability`, `documented_override_procedures`, `individual_discretion_governance`, `informal_governance`, `management_prioritisation`, `multi_vendor_ownership_ambiguity`, `narrow_contractual_scope`, `sensitive_domain_accountability`, `team_policies_and_reviews`, `training_gaps`
- **Description:** Accountability for AI decisions is fragmented across clients, multiple vendors, and individual developers, with informal team discretion substituting for designated responsible-AI ownership.
- **Representative Verbatim Quotations (from `Interview_Raw.csv`):**
  - **INT02** (Senior Software Engineer, Outsourcing company): "The client controls product decisions while the vendor performs implementation." | *Recommendation:* "Define ethical responsibilities between client and vendor."
  - **INT06** (Technical Lead, Product startup): "AI-use decisions may depend heavily on individual developers." | *Recommendation:* "Create practical AI-use policies and team-level review procedures."
  - **INT07** (Project Manager, Outsourcing company): "Ethical checks may be difficult to add when contracts define narrow delivery scope." | *Recommendation:* "Include ethical review responsibilities in project contracts."
### T3_Testing_Validation_Gaps: AI-Specific Validation, Fairness, Provenance & Monitoring Gaps
- **Coding Approach:** Deductive + Inductive
- **Prevalence:** 8 / 15 records (2 in Outsourcing/Vendor organisations)
- **Participants:** INT03, INT04, INT05, INT10, INT12, INT13, INT14, INT15
- **Related Research Questions:** RQ2, RQ3
- **Supporting Codes:** `ai_qa_acceptance_criteria`, `ai_specific_privacy_risks`, `ai_testing_neglect`, `conventional_manual_testing`, `dataset_version_tracking`, `delivery_pressure`, `explainability_documentation_gap`, `extend_security_reviews`, `fairness_approval_gate`, `fairness_explainability_validation_gap`, `functional_only_acceptance_criteria`, `incomplete_data_provenance`, `lack_of_ai_validation_tools`, `legacy_security_review_limits`, `lightweight_risk_checklists`, `monitoring_and_escalation_agreements`, `no_client_production_monitoring_access`, `post_deployment_visibility_gap`, `reusable_ai_testing_templates`, `security_privacy_over_fairness_maturity`, `small_team_resource_constraints`, `transparency_and_feedback_channels`, `user_facing_ai_opacity`
- **Description:** Teams rely on conventional functional testing and legacy security reviews that omit AI-specific risks, fairness evaluation, data provenance documentation, user-facing transparency, and post-deployment monitoring.
- **Representative Verbatim Quotations (from `Interview_Raw.csv`):**
  - **INT03** (AI/ML Engineer, Product startup): "Small teams may lack dedicated staff for fairness and explainability checks." | *Recommendation:* "Introduce lightweight risk-based validation checklists."
  - **INT04** (QA Lead, Outsourcing company): "AI-specific testing may receive less attention when acceptance criteria focus on functionality." | *Recommendation:* "Include AI-specific test cases in QA acceptance criteria."
  - **INT05** (Security Engineer, Bank/FinTech): "Established security review processes may not cover every AI-specific risk." | *Recommendation:* "Extend existing security reviews to AI data and model risks."
### T4_Delivery_Resource_Pressure: Delivery Pressure, Resource Constraints & Training Deficits
- **Coding Approach:** Deductive
- **Prevalence:** 5 / 15 records (3 in Outsourcing/Vendor organisations)
- **Participants:** INT01, INT03, INT04, INT06, INT11
- **Related Research Questions:** RQ3
- **Supporting Codes:** `ai_qa_acceptance_criteria`, `ai_testing_neglect`, `deadline_resource_ethics_tradeoff`, `delivery_pressure`, `designated_rai_owner`, `ethical_requirements_in_specs`, `fairness_explainability_validation_gap`, `functional_only_acceptance_criteria`, `incomplete_product_context`, `individual_discretion_governance`, `informal_governance`, `lightweight_risk_checklists`, `management_prioritisation`, `small_team_resource_constraints`, `team_policies_and_reviews`, `training_gaps`
- **Description:** Client deadlines, small-team staffing limits, management cost-governance trade-offs, and insufficient training systematically deprioritise ethical verification.
- **Representative Verbatim Quotations (from `Interview_Raw.csv`):**
  - **INT01** (Software Developer, Outsourcing company): "Developers may implement assigned features without knowing the complete product context." | *Recommendation:* "Include ethical requirements and escalation contacts in project specifications."
  - **INT03** (AI/ML Engineer, Product startup): "Small teams may lack dedicated staff for fairness and explainability checks." | *Recommendation:* "Introduce lightweight risk-based validation checklists."
  - **INT04** (QA Lead, Outsourcing company): "AI-specific testing may receive less attention when acceptance criteria focus on functionality." | *Recommendation:* "Include AI-specific test cases in QA acceptance criteria."
### T5_Practical_Governance_Controls: Pragmatic, Lightweight & Contractual Governance Measures
- **Coding Approach:** Inductive + Deductive
- **Prevalence:** 15 / 15 records (6 in Outsourcing/Vendor organisations)
- **Participants:** INT01, INT02, INT03, INT04, INT05, INT06, INT07, INT08, INT09, INT10, INT11, INT12, INT13, INT14, INT15
- **Related Research Questions:** RQ5
- **Supporting Codes:** `ai_qa_acceptance_criteria`, `ai_specific_privacy_risks`, `ai_testing_neglect`, `client_vendor_decision_split`, `client_vendor_role_definition`, `clinical_human_oversight`, `contractual_ethical_clauses`, `conventional_manual_testing`, `cross_vendor_traceability`, `dataset_version_tracking`, `deadline_resource_ethics_tradeoff`, `decision_record_keeping`, `delivery_pressure`, `designated_rai_owner`, `distributed_accountability`, `documented_override_procedures`, `ethical_requirements_in_specs`, `explainability_documentation_gap`, `extend_security_reviews`, `fairness_approval_gate`, `fairness_explainability_validation_gap`, `functional_only_acceptance_criteria`, `incomplete_data_provenance`, `incomplete_product_context`, `individual_discretion_governance`, `informal_governance`, `lack_of_ai_validation_tools`, `legacy_security_review_limits`, `lightweight_risk_checklists`, `management_prioritisation`, `monitoring_and_escalation_agreements`, `multi_vendor_ownership_ambiguity`, `narrow_contractual_scope`, `no_client_production_monitoring_access`, `post_deployment_visibility_gap`, `reusable_ai_testing_templates`, `security_privacy_over_fairness_maturity`, `sensitive_domain_accountability`, `small_team_resource_constraints`, `team_policies_and_reviews`, `training_gaps`, `transparency_and_feedback_channels`, `user_facing_ai_opacity`
- **Description:** Participants consistently propose incremental, resource-aware controls: contractual ethical clauses, lightweight risk checklists, reusable QA templates, extended security reviews, provenance logs, and designated RAI owners.
- **Representative Verbatim Quotations (from `Interview_Raw.csv`):**
  - **INT01** (Software Developer, Outsourcing company): "Developers may implement assigned features without knowing the complete product context." | *Recommendation:* "Include ethical requirements and escalation contacts in project specifications."
  - **INT02** (Senior Software Engineer, Outsourcing company): "The client controls product decisions while the vendor performs implementation." | *Recommendation:* "Define ethical responsibilities between client and vendor."
  - **INT03** (AI/ML Engineer, Product startup): "Small teams may lack dedicated staff for fairness and explainability checks." | *Recommendation:* "Introduce lightweight risk-based validation checklists."
### T6_Domain_Maturity_Asymmetry: Regulated-Domain Asymmetry & Minority/Contrasting Perspectives
- **Coding Approach:** Inductive
- **Prevalence:** 3 / 15 records (0 in Outsourcing/Vendor organisations)
- **Participants:** INT05, INT09, INT13
- **Related Research Questions:** RQ1, RQ2, RQ3
- **Supporting Codes:** `ai_specific_privacy_risks`, `clinical_human_oversight`, `documented_override_procedures`, `extend_security_reviews`, `fairness_approval_gate`, `legacy_security_review_limits`, `security_privacy_over_fairness_maturity`, `sensitive_domain_accountability`
- **Description:** Regulated sectors (Bank/FinTech, Health technology) exhibit more established baseline security, privacy, and human-oversight expectations than startups or outsourcing vendors, yet still lag in fairness evaluation and AI-specific risk extensions.
- **Representative Verbatim Quotations (from `Interview_Raw.csv`):**
  - **INT05** (Security Engineer, Bank/FinTech): "Established security review processes may not cover every AI-specific risk." | *Recommendation:* "Extend existing security reviews to AI data and model risks."
  - **INT09** (AI/ML Engineer, Health technology): "AI outputs in clinical settings require professional review and clear accountability." | *Recommendation:* "Require human validation and documented override procedures."
  - **INT13** (Engineering Manager, Bank/FinTech): "Security and privacy controls may be more mature than fairness evaluation." | *Recommendation:* "Add fairness review to model approval procedures."

