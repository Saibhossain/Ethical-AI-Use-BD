# Ethical AI Use in Software Production Systems — Reproducible Research Analysis Pipeline

**Research Title:** *Ethical AI Use in Software Production Systems: An Empirical Investigation of Implementation Gaps, Organisational Responsibilities, and Outsourcing Constraints in the Bangladeshi Software Industry.*

This repository contains a fully reproducible, modular Python pipeline for inspecting, cleaning, analysing, visualising, and integrating the quantitative survey (`Dataset/rowdata/Survey_Raw.csv`) and qualitative interview (`Dataset/rowdata/Interview_Raw.csv`) datasets without modifying either raw file.

---

## Project Structure

```
Ethical-AI-Use-BD/
├── Dataset/
│   ├── Research_idea_dreaft.md
│   └── rowdata/
│       ├── Survey_Raw.csv          # Unmodified raw survey data (N = 115)
│       └── Interview_Raw.csv       # Unmodified raw interview data (N = 15)
├── config/
│   ├── analysis_config.yaml        # Paths, random seed, statistical & cleaning parameters
│   └── variable_mapping.yaml       # Variable schema & categorical harmonisation maps
├── src/
│   ├── utils.py                    # Shared statistical & CSV parsing helpers
│   ├── 01_inspect_data.py          # Data profiling, missingness & quality diagnostics
│   ├── 02_clean_data.py            # Approved cleaning, deduplication & pseudonymisation
│   ├── 03_survey_analysis.py       # Quantitative statistics, gaps, subgroups & sensitivity
│   ├── 04_interview_analysis.py    # Deductive + inductive thematic analysis
│   ├── 05_mixed_methods.py         # Joint display & convergence/complementarity/divergence
│   ├── 06_visualizations.py        # 12 publication-quality figures (300 DPI PNG + PDF)
│   ├── 07_research_questions.py    # RQ1–RQ5 evaluation & contribution assessment
│   └── 08_generate_report.py       # Complete report, Results at a Glance & manuscript draft
├── Results/
│   ├── 01_Data_Inspection/
│   ├── 02_Cleaned_Data/
│   ├── 03_Qualitative_Analysis/
│   ├── 04_Mixed_Methods_Integration/
│   ├── 05_Figures/
│   ├── 06_Research_Question_Analysis/
│   ├── 07_Tables/
│   └── 08_Manuscript_Outputs/
├── tests/
│   └── test_pipeline.py            # Automated integrity & reproducibility tests
├── requirements.txt
├── run_pipeline.py                 # Single-command full pipeline runner
└── README.md
```

---

## Installation & Execution

```bash
pip install -r requirements.txt
python3 run_pipeline.py
python3 -m unittest discover -s tests -v
```

All random operations (bootstrap 95% confidence intervals) are seeded deterministically (`random_seed: 42` in `config/analysis_config.yaml`).

---

## Key Methodological & Data-Quality Notes

1. **Raw File Immutability:** `Survey_Raw.csv` and `Interview_Raw.csv` are never modified. Thirty-six rows in `Survey_Raw.csv` with unquoted commas in `Organisational_guidance` are repaired deterministically in memory during ingestion.
2. **Deduplication & Sensitivity:** `BD-S025` is 100% identical to `BD-S010` across all 20 content columns and is excluded from the primary sample (`n = 114`), with a full sensitivity check retained at `n = 115` (`table05b_sensitivity_n115_vs_n114.csv`, max mean gap difference = `0.005`).
3. **Survey Regime Preservation:** Original categorical columns are preserved alongside harmonised `*_clean` variables. Qualitative `Organisation_size` labels and overlapping `Experience` bands in Block 3 (`BD-S101`–`BD-S115`, `n = 15`) are kept separate from numeric bands without arbitrary recoding.
4. **Interview Provenance Caveat:** `Interview_Raw.csv` uses IDs `SYN-I01`–`SYN-I15` and 1-sentence fields named `Illustrative_Insight_Synthetic` and `Recommendation_Synthetic`. All text is reproduced verbatim and clearly flagged across all outputs as requiring primary transcript verification before journal submission.
# Ethical-AI-Use-BD
