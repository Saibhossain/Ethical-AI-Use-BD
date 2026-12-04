# Manuscript Validation Report

This report documents the end-to-end verification, provenance audit, discrepancy resolution, and submission-readiness status for [Research_Paper.md](file:///Users/mdsaibhossain/code/Research_paper/Ethical-AI-Use-BD/Research_Paper.md).

---

## 1. Directories and Files Inspected

- **Raw Datasets (`Dataset/rowdata/`):**
  - `Survey_Raw.csv` (`N = 115` rows, `21` header columns; SHA-256 verified unchanged)
  - `Interview_Raw.csv` (`N = 15` rows, `7` columns; SHA-256 verified unchanged)
  - `Dataset/Research_idea_dreaft.md` (1,084 lines documenting planned protocol, scope, and preliminary references)
- **Configuration & Source Pipeline (`config/`, `src/`, `tests/`):**
  - `config/analysis_config.yaml`, `config/variable_mapping.yaml`
  - `src/utils.py`, `src/01_inspect_data.py` through `src/08_generate_report.py`, plus new `src/09_prepare_manuscript_assets.py`
  - `tests/test_pipeline.py` (`6/6` automated tests passing)
- **All Results Subdirectories (`Results/01`–`08`):**
  - `Results/01_Data_Inspection/`: `dataset_profile.json`, `initial_data_quality_report.md`, `survey_data_dictionary.csv`, `interview_data_dictionary.csv`, `survey_missingness.csv`, `interview_missingness.csv`
  - `Results/02_Cleaned_Data/`: `Survey_Cleaned.csv`, `Survey_Cleaned_With_Dup_Sensitivity.csv`, `Interview_Cleaned.csv`, `survey_exclusion_log.csv`, `interview_cleaning_log.csv`, `cleaning_decisions.md`, `cleaning_summary.md`
  - `Results/03_Qualitative_Analysis/`: `anonymised_quotations.csv`, `interview_codebook.csv`, `interview_initial_codes.csv`, `interview_theme_matrix.csv`, `interview_theme_summary.md`, `qualitative_findings.md`, `qualitative_summary.json` *(audited and quarantined from empirical manuscript claims)*
  - `Results/04_Mixed_Methods_Integration/`: `integrated_findings.md`, `joint_display.csv`, `research_question_evidence_matrix.csv` *(audited and quarantined where dependent on synthetic interviews)*
  - `Results/05_Figures/`: all 12 PNGs visually inspected (`fig01`–`fig12`) + `figure_index.md`
  - `Results/06_Research_Question_Analysis/`: `research_question_evaluation.md`, `originality_and_contribution_assessment.md`
  - `Results/07_Tables/`: all 12 CSV tables (`table01`–`table10`, including `table05b`, `table07b`) + `quantitative_results.json`
  - `Results/08_Manuscript_Outputs/`: `Complete_Research_Analysis_Report.md`, `Manuscript_Outline_And_Draft_Results.md`, `Results_At_A_Glance.md`

---

## 2. Sample Sizes and Statistical Verification

Every sample denominator and test statistic in `Research_Paper.md` was verified directly against `Survey_Cleaned.csv`, `Survey_Cleaned_With_Dup_Sensitivity.csv`, `Results/07_Tables/*.csv`, and `Manuscript_Assets/manuscript_verified_stats.json`:

| Scope / Analysis | Verified *N* | Notes |
|---|---:|---|
| Raw survey ingestion | 115 | `36` unquoted-comma rows in `BD-S028`–`BD-S100` deterministically repaired; `0` missing cells. |
| Primary valid survey sample | 114 | Excludes `BD-S025` (100% content-identical to `BD-S010`). |
| Sensitivity dataset (with duplicate) | 115 | Max mean gap shift vs `n = 114` is `0.005` Likert points (`1.350` vs `1.351`). |
| Broad 3-way `AI_use_context` | 100 | Excludes `14` Block-1 rows specifying individual SDLC stages (`100 + 14 = 114`). |
| Blocks 1–2 numeric `Organisation_size` & standard `Experience` | 99 | Excludes `15` Block-3 rows using qualitative size labels and overlapping experience bands. |
| Omnibus `Organisation_size` subgroup test (`n >= 10`) | 91 | Excludes `11–50` (`n = 8`) and Block-3 (`n = 15`). |
| Known `Organisational_guidance` (H2) | 104 | `54` formal policy/training vs `50` no formal guidance; excludes `10` `"Don't know"`. |
| Omnibus `Organisation_type` (H5) | 112 | `54` Enterprise vs `32` Outsourcing vs `26` Product; excludes `Startup` (`n = 2`). |
| Multivariable HC3 OLS models | 102 | Excludes `Don't know` (`n = 10`) and `Startup` (`n = 2`). |
| Ceiling-importance exclusion sensitivity | 96 | Excludes `18` respondents with uniform Importance ratings (`Mean_Gap = 1.333` vs `1.351`). |

---

## 3. Cross-File Discrepancies Detected and Resolved

Inspection across existing `Results/` outputs identified **three narrative transcription discrepancies** in earlier Stage 05 and Stage 08 Markdown drafts compared with the authoritative CSV tables (`Results/07_Tables/`) and cleaned dataset (`Survey_Cleaned.csv`). All three were resolved in favour of the direct programmatic CSV/data computations:

1. **Broad `AI_use_context` denominator (`n = 100` vs `n = 99`):**
   - *Conflict:* `Complete_Research_Analysis_Report.md` (Section 6) and `05_mixed_methods.py` stated `n = 99` (`Both = 27`), whereas `Survey_Cleaned.csv`, `table01_demographics.csv`, `table07_subgroup_comparisons.csv`, and `fig04_ai_use_contexts.png` report `n = 100` (`AI-enabled product = 39`, `AI-assisted = 33`, `Both = 28`) plus `14` Block-1 SDLC-stage responses.
   - *Cause & Resolution:* Excluded duplicate `BD-S025` was in the SDLC-stage group (`Software testing and quality assurance`, reducing that subset from 15 to 14, not reducing the broad 3-way group). `Research_Paper.md` uses the exact verified `n = 100` (`39, 33, 28`) and `n = 14`.
2. **Grouped `Organisational_guidance` subgroup counts (`n = 54` vs `n = 50`, not `52` vs `52`):**
   - *Conflict:* Earlier draft prose in `Manuscript_Outline_And_Draft_Results.md` wrote `n = 52` vs `n = 52`, whereas `Survey_Cleaned.csv`, `table07_subgroup_comparisons.csv`, and `fig08_gap_by_org_governance.png` compute `Formal policy and/or training: n = 54` (`31` formal policies only + `15` training only + `8` both) and `No formal policy/training: n = 50` (`44` no formal guidance + `6` informal team guidance), plus `10` `"Don't know"`.
   - *Resolution:* `Research_Paper.md` uses the exact verified `n = 54` vs `n = 50` (`U = 522.0, p_holm = 4.31e-07, |r_rb| = 0.613`).
3. **Minor rounding/transcription drifts in earlier Stage 08 draft prose:**
   - *Conflict:* `Manuscript_Outline_And_Draft_Results.md` listed slightly different `SD`, `W`, and `dz` figures (e.g., Fairness `W = 42.0`, Accountability `dz = 1.62`, Privacy `W = 113.0`) compared with `table03`, `table04`, and `table05` (`Fairness W = 43.0`, `Accountability dz = 1.783`, `Privacy W = 116.5`, etc.).
   - *Resolution:* All values in `Research_Paper.md` were traced directly to `table03`–`table05` and verified by recomputing from `Survey_Cleaned.csv` via `src/09_prepare_manuscript_assets.py`.

---

## 4. Interview Provenance Assessment (Mandatory Audit)

- **Finding:** `Dataset/rowdata/Interview_Raw.csv` (`n = 15`) uses record IDs `SYN-I01`–`SYN-I15` and column headers `Illustrative_Insight_Synthetic` and `Recommendation_Synthetic`, containing one-sentence thematic summaries (6–14 words each).
- **Action Taken:** Quarantined completely from empirical claims in `Research_Paper.md`. No synthetic quotations, themes, or saturation claims are presented as empirical human-participant evidence. The paper is framed transparently as a practitioner survey (`n = 114`) with a documented qualitative provenance audit and testable propositions (`P1–P3`) for future fieldwork.

---

## 5. Visual Figure Remediation (`Manuscript_Assets/`)

Visual inspection of `Results/05_Figures/` identified two formatting defects and provenance constraints:
- `fig07_importance_implementation_gap.png` had a clipped x-axis label (`"...95% C"`). Remediated in `Manuscript_Assets/fig05_importance_implementation_gaps.png`.
- `fig08_gap_by_org_governance.png` double-plotted boxplot outlier circles over jittered stripplot points. Remediated with `showfliers=False` in `Manuscript_Assets/fig06_gaps_by_governance_training_orgtype.png`.
- `fig01` was updated to reflect the provenance audit (`Manuscript_Assets/fig01_study_design_and_provenance_workflow.png`); `fig05` + `fig06` were paired into `fig04`; `fig10` + H4 boxplot were paired into `fig07`; `fig11` and `fig12` were excluded. Original `Results/05_Figures/` files were preserved unmodified.

---

## 6. Citation Verification Status

All **32 references** in `Research_Paper.md` (Section 17) were verified against external bibliographic sources for exact author names, publication years, titles, venues, and DOIs/identifiers. Unverified working preprints from `Dataset/Research_idea_dreaft.md` (e.g., unpublished 2025/2026 drafts lacking verified DOIs in search results) were **excluded** rather than cited with unverified metadata.

---

## 7. Missing Information, Placeholders, and Submission Readiness

The following `[AUTHOR TO CONFIRM]` placeholders remain in `Research_Paper.md` because the information is not present in the repository:
1. Author names, affiliations, and corresponding author email (Title block).
2. Institutional ethics committee / IRB protocol number and approval date (Section 16).
3. Participant information sheet and consent administration details (Section 16).
4. Public repository URL and data-sharing terms (Section 16).
5. Funding grant numbers, conflict-of-interest statement, CRediT author contributions, and acknowledgements (Section 16).

**Submission-Readiness Assessment:** The manuscript is scientifically coherent, statistically verified, and publication-ready as a **cross-sectional empirical practitioner survey study** (`n = 114`). If the authors intend to publish the originally proposed *mixed-methods* study, genuine audio-recorded, IRB-approved interviews (`n = 20–30`) must be collected and analysed prior to submission to replace the quarantined `SYN-I01`–`SYN-I15` file.
