# Publication Figure Index

All figures were generated programmatically at 300 DPI (`.png`) and vector format (`.pdf`) from cleaned datasets and verified output tables.

> [!NOTE]
> **Omitted Recommended Figure:** A role-by-role *Ethical Responsibility Distribution* chart was **not** generated because `Survey_Raw.csv` does not include a responsibility-allocation matrix variable. Figure 9 instead visualizes *Formal Governance & Training Maturity by Organisation Type*, which is directly measured in the survey.

| Figure | Files | Caption | Source_Traceability |
| --- | --- | --- | --- |
| Figure 1 | fig01_methodology_workflow.png/.pdf | Convergent mixed-methods research and reproducible pipeline workflow. | Pipeline architecture |
| Figure 2 | fig02_demographics.png/.pdf | Respondent demographic distribution across Role, Organisation Type, Organisation Size (numeric bands n=99), and AI Use Frequency. | Survey_Cleaned.csv (Role_clean, Organisation_type, Organisation_size_numeric_only, AI_use_frequency) |
| Figure 3 | fig03_ai_adoption_by_role.png/.pdf | Stacked percentage distribution of AI usage frequency across 7 canonical professional roles (n=114). | Survey_Cleaned.csv (Role_clean, AI_use_frequency) |
| Figure 4 | fig04_ai_use_contexts.png/.pdf | Distribution of broad AI-use contexts (n=99) alongside Block 1 SDLC-stage specifications (n=14). | Survey_Cleaned.csv (AI_use_context_3way, AI_use_context_sdlc_stage) |
| Figure 5 | fig05_ethical_importance.png/.pdf | Likert 1–5 response distributions, means, and medians for perceived ethical importance across five dimensions (n=114). | table03_ethical_importance.csv |
| Figure 6 | fig06_ethical_implementation.png/.pdf | Likert 1–5 response distributions, means, and medians for reported ethical implementation across five dimensions (n=114). | table04_ethical_implementation.csv |
| Figure 7 | fig07_importance_implementation_gap.png/.pdf | Dumbbell comparison of mean Importance vs Implementation and mean paired Gap with 95% bootstrap CIs and rank-biserial r (n=114). | table05_importance_implementation_gap.csv |
| Figure 8 | fig08_gap_by_org_governance.png/.pdf | Distribution of 5-dimension Mean Implementation Gap across Organisation Type, Organisational Guidance, and AI Ethics Training. | Survey_Cleaned.csv + table07_subgroup_comparisons.csv |
| Figure 9 | fig09_governance_training_by_org.png/.pdf | Formal policy/training presence and regular formal AI ethics training by Organisation Type (replaces unsupported role-responsibility matrix). | table10_outsourcing_comparison.csv |
| Figure 10 | fig10_implementation_barriers.png/.pdf | Frequency and percentage of primary reported barriers to ethical AI implementation (n=114). | table08_barriers_analysis.csv |
| Figure 11 | fig11_qualitative_thematic_map.png/.pdf | Prevalence of six qualitative themes across 15 interview records split by Outsourcing vs Non-Outsourcing context. | interview_theme_matrix.csv + qualitative_summary.json |
| Figure 12 | fig12_integrated_mixed_methods.png/.pdf | Visual synthesis of mixed-methods Convergence, Complementarity, and Divergence across quantitative and qualitative strands. | joint_display.csv |
