# Ethical AI in Software Production (Bangladesh) — Reproducible Research Pipeline & Manuscript

**Manuscript Title:** *Ethical AI in Software Production: An Empirical Study of Organisational Governance and Implementation Gaps in Bangladesh*



This repository contains the complete, reproducible Python research pipeline, statistical outputs, publication figures, quality-control tests, and manuscript deliverables (`Research_Paper.md` and `Research_Paper.pdf`) investigating the gap between perceived ethical AI importance and reported organisational implementation in the Bangladeshi software industry.

---

## 1. Prerequisites & Environment Setup

### Required Software
- **Python 3.12+** (tested on Python 3.12.4)
- **Python packages:** `pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn`, `PyYAML`, and `statsmodels` (used by `src/09_prepare_manuscript_assets.py` for HC3-robust OLS regressions)
- **TeX Live / XeLaTeX** (only required if rebuilding `Research_Paper.pdf` via `src/10_build_pdf.py`; expects `/Library/TeX/texbin/xelatex` with standard packages `booktabs`, `longtable`, `tabularx`, `graphicx`, `fontspec`, `xurl`, `hyperref`)

### Setup Steps

1. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   pip install statsmodels
   ```

3. **Verify raw input datasets are present:**
   Ensure the unmodified raw CSV files are located at:
   - `Dataset/rowdata/Survey_Raw.csv` (`115` raw responses, `21` columns)
   - `Dataset/rowdata/Interview_Raw.csv` (`15` records, `7` columns; see provenance note in Section 4)

   *(Note: `Dataset/` is listed in `.gitignore` and is not tracked in Git.)*

---

## 2. How to Run the Full Pipeline

### A. Run Core Analysis Pipeline (Stages 01–08)
Executes data inspection, cleaning, quantitative survey analysis, qualitative coding, mixed-methods integration, figure generation, research-question evaluation, and summary report generation end-to-end:

```bash
python3 run_pipeline.py
```

### B. Regenerate Manuscript Figures & Verified Regression Stats (Stage 09)
Generates the 5 remediated/manuscript-specific PNGs and `manuscript_verified_stats.json` in `Manuscript_Assets/`:

```bash
python3 src/09_prepare_manuscript_assets.py
```

### C. Rebuild the Submission PDF from `Research_Paper.md` (Stage 10)
Converts `Research_Paper.md` into LaTeX (`Manuscript_Assets/Research_Paper.tex`) and compiles `Research_Paper.pdf` in the project root using XeLaTeX:

```bash
python3 src/10_build_pdf.py
```

### D. Run Automated Quality-Control Tests
Verifies raw-file SHA-256 immutability, exact sample denominators (`n = 114` primary / `n = 115` sensitivity), valid Likert bounds (`1–5`), verbatim quote integrity, barrier percentage denominators, and presence of all required outputs:

```bash
python3 -m unittest discover -s tests -v
```

All stochastic operations (bootstrap 95% confidence intervals) are deterministically seeded (`random_seed: 42` in `config/analysis_config.yaml`).

---

## 3. Repository Structure & What Each File Contains

```text
Ethical-AI-Use-BD/
├── Dataset/
│   ├── Research_idea_dreaft.md       # Initial research proposal, planned methodology & preliminary references
│   └── rowdata/
│       ├── Survey_Raw.csv            # Unmodified raw practitioner survey (N = 115, 21 columns)
│       └── Interview_Raw.csv         # Unmodified raw interview file (N = 15, SYN-I01..SYN-I15 *_Synthetic)
│
├── config/
│   ├── analysis_config.yaml          # Directory paths, random seed (42), cleaning flags, statistical settings
│   └── variable_mapping.yaml         # Variable schema, ethical dimension pairs & categorical harmonisation maps
│
├── src/
│   ├── utils.py                      # Shared CSV repair parser, Holm-Bonferroni, bootstrap CI, effect-size & alpha helpers
│   ├── 01_inspect_data.py            # Profiles raw CSVs, detects malformed rows/duplicates/PII & writes data dictionaries
│   ├── 02_clean_data.py              # Repairs 36 comma rows, excludes BD-S025 (n = 114), harmonises regimes, pseudonymises IDs
│   ├── 03_survey_analysis.py         # Descriptives, paired Wilcoxon/t-tests, subgroup tests (K-W/M-W), chi-square & sensitivity
│   ├── 04_interview_analysis.py      # Deductive + inductive thematic coding of Interview_Raw.csv (quarantined in final paper)
│   ├── 05_mixed_methods.py           # Joint display & RQ evidence matrix combining survey + interview outputs
│   ├── 06_visualizations.py          # Generates 12 PNG + 12 PDF figures in Results/05_Figures/ & figure_index.md
│   ├── 07_research_questions.py      # Evaluates RQ1–RQ5 & assesses originality/contributions against ESE standards
│   ├── 08_generate_report.py         # Generates Complete_Research_Analysis_Report.md, Results_At_A_Glance.md & draft Results
│   ├── 09_prepare_manuscript_assets.py # Generates Manuscript_Assets/ figures (1, 4–7) & HC3 OLS stats (manuscript_verified_stats.json)
│   └── 10_build_pdf.py               # Typesets Research_Paper.md into Research_Paper.pdf via XeLaTeX
│
├── Results/
│   ├── 01_Data_Inspection/           # Data dictionaries, missingness tables, dataset_profile.json, initial_data_quality_report.md
│   ├── 02_Cleaned_Data/              # Survey_Cleaned.csv (n = 114), sensitivity (n = 115), Interview_Cleaned.csv & exclusion logs
│   ├── 03_Qualitative_Analysis/      # Codebook, initial codes, theme matrix, anonymised quotes & thematic summaries
│   ├── 04_Mixed_Methods_Integration/ # joint_display.csv, integrated_findings.md & research_question_evidence_matrix.csv
│   ├── 05_Figures/                   # 12 analytical figures (PNG + PDF) and figure_index.md
│   ├── 06_Research_Question_Analysis/# research_question_evaluation.md & originality_and_contribution_assessment.md
│   ├── 07_Tables/                    # 12 statistical CSV tables (table01–table10, table05b, table07b) & quantitative_results.json
│   └── 08_Manuscript_Outputs/        # Complete_Research_Analysis_Report.md, Results_At_A_Glance.md & draft outline
│
├── Manuscript_Assets/
│   ├── fig01_study_design_and_provenance_workflow.png      # Manuscript Figure 1 (cleaning + provenance quarantine)
│   ├── fig04_importance_vs_implementation_distributions.png# Manuscript Figure 4 (Likert stacked distributions)
│   ├── fig05_importance_implementation_gaps.png            # Manuscript Figure 5 (unclipped paired gap dumbbell + CIs)
│   ├── fig06_gaps_by_governance_training_orgtype.png       # Manuscript Figure 6 (governance, training & org type boxplots)
│   ├── fig07_implementation_barriers_and_gaps.png          # Manuscript Figure 7 (12 barriers + H4 gap comparison)
│   ├── manuscript_verified_stats.json                      # Verified H1–H5 stats, HC3 OLS models & sensitivity checks
│   └── Research_Paper.tex                                  # Generated XeLaTeX source for Research_Paper.pdf
│
├── tests/
│   └── test_pipeline.py              # Automated integrity, bounds, denominator, quote & SHA-256 QC tests
│
├── Research_Paper.md                 # Complete publication-ready academic manuscript (Sections 1–17)
├── Research_Paper.pdf                # Compiled, submission-ready PDF (27 pages, all 7 figures & 10 tables)
├── Manuscript_Figure_Table_Index.md  # Traceability index for Figures 1–7 and Tables 1–10 (plus excluded figures)
├── Manuscript_Validation_Report.md   # Audit of sample sizes, resolved discrepancies, provenance & submission readiness
├── requirements.txt                  # Core Python dependencies
├── run_pipeline.py                   # Single-command runner for Stages 01–08
├── .gitignore                        # Excludes Dataset/, Model/, tests/, .venv/, caches & LaTeX temp files
└── README.md                         # Project documentation (this file)
```

---

## 4. Key Methodological & Data-Integrity Notes

1. **Raw File Immutability:** `Survey_Raw.csv` and `Interview_Raw.csv` are never modified. Thirty-six rows in `Survey_Raw.csv` (`BD-S028`–`BD-S100`) containing unquoted commas inside `Organisational_guidance` are repaired deterministically in memory during ingestion.
2. **Deduplication & Sensitivity:** `BD-S025` is 100% identical to `BD-S010` across all 20 content columns and is excluded from the primary valid sample (`n = 114`). All paired gap results are sensitivity-checked against `n = 115` (`table05b_sensitivity_n115_vs_n114.csv`, max mean gap difference = `0.005`).
3. **Survey Regime Preservation:** Original categorical columns are preserved alongside harmonised `*_clean` variables. Qualitative `Organisation_size` labels and overlapping `Experience` bands in Block 3 (`BD-S101`–`BD-S115`, `n = 15`) are kept separate from numeric bands (`n = 99`) without arbitrary recoding, and `"I do not know"` (`n = 10`) is treated as uncertainty rather than non-implementation.
4. **Interview Provenance Quarantine:** `Interview_Raw.csv` uses IDs `SYN-I01`–`SYN-I15` and one-sentence columns labelled `Illustrative_Insight_Synthetic` and `Recommendation_Synthetic`. While `Results/03_Qualitative_Analysis/` and `Results/04_Mixed_Methods_Integration/` retain the exploratory pipeline outputs, `Research_Paper.md` and `Research_Paper.pdf` **quarantine** those synthetic records from empirical inference and frame the paper honestly as a quantitative practitioner survey (`n = 114`).
5. **Pre-Submission Author Placeholders:** Before journal submission, fill in the `[AUTHOR TO CONFIRM]` fields in the Title block and Section 16 (*Declarations*) of `Research_Paper.md` and re-run `python3 src/10_build_pdf.py`.
