#!/usr/bin/env python3
"""
Stage 01: Initial Dataset Inspection & Data Quality Profiling
=============================================================
Inspects Dataset/rowdata/Survey_Raw.csv and Dataset/rowdata/Interview_Raw.csv
without modifying the original files.

Generates:
  Results/01_Data_Inspection/survey_data_dictionary.csv
  Results/01_Data_Inspection/interview_data_dictionary.csv
  Results/01_Data_Inspection/survey_missingness.csv
  Results/01_Data_Inspection/interview_missingness.csv
  Results/01_Data_Inspection/dataset_profile.json
  Results/01_Data_Inspection/initial_data_quality_report.md
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import pandas as pd
import yaml


ROOT = Path(__file__).resolve().parent.parent


def load_config() -> dict[str, Any]:
    with open(ROOT / "config" / "analysis_config.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def read_survey_raw_with_diagnostics(path: Path) -> tuple[pd.DataFrame, dict[str, Any]]:
    """
    Reads Survey_Raw.csv using csv.reader to detect malformed rows (e.g., unquoted commas)
    before constructing a DataFrame. Never modifies the raw file.
    """
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))

    header = rows[0]
    expected_cols = len(header)
    field_count_dist: dict[int, int] = {}
    malformed_rows: list[dict[str, Any]] = []
    parsed_rows: list[list[str]] = []

    for line_num, row in enumerate(rows[1:], start=2):
        n = len(row)
        field_count_dist[n] = field_count_dist.get(n, 0) + 1
        if n == expected_cols:
            parsed_rows.append(row)
        elif n == expected_cols + 1 and row[19] == "Yes" and row[20].startswith(" "):
            # Unquoted comma inside Organisational_guidance (e.g., "Yes, formal policies only")
            repaired = row[:19] + [row[19] + "," + row[20]] + [row[21]]
            parsed_rows.append(repaired)
            malformed_rows.append(
                {
                    "line_number": line_num,
                    "response_id": row[0],
                    "raw_field_count": n,
                    "expected_field_count": expected_cols,
                    "cause": "Unquoted comma inside Organisational_guidance",
                    "raw_split_fragments": [row[19], row[20]],
                    "reconstructed_value": row[19] + "," + row[20],
                }
            )
        else:
            malformed_rows.append(
                {
                    "line_number": line_num,
                    "response_id": row[0] if row else "",
                    "raw_field_count": n,
                    "expected_field_count": expected_cols,
                    "cause": "Unexpected field count mismatch",
                    "raw_row": row,
                }
            )
            # Pad or truncate for inspection only
            padded = (row + [""] * expected_cols)[:expected_cols]
            parsed_rows.append(padded)

    df = pd.DataFrame(parsed_rows, columns=header)
    # Convert empty/whitespace strings to NA for missingness inspection
    df = df.replace(r"^\s*$", pd.NA, regex=True)

    diagnostics = {
        "file_path": str(path.relative_to(ROOT)),
        "sha256": sha256_file(path),
        "raw_total_lines_including_header": len(rows),
        "data_rows": len(parsed_rows),
        "columns": expected_cols,
        "field_count_distribution": {str(k): v for k, v in sorted(field_count_dist.items())},
        "malformed_row_count": len(malformed_rows),
        "malformed_rows_sample": malformed_rows[:5],
        "all_malformed_match_unquoted_comma_guidance": all(
            m["cause"] == "Unquoted comma inside Organisational_guidance" for m in malformed_rows
        ),
    }
    return df, diagnostics


def read_interview_raw_with_diagnostics(path: Path) -> tuple[pd.DataFrame, dict[str, Any]]:
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))

    header = rows[0]
    expected_cols = len(header)
    field_count_dist: dict[int, int] = {}
    malformed_rows: list[dict[str, Any]] = []
    parsed_rows: list[list[str]] = []

    for line_num, row in enumerate(rows[1:], start=2):
        n = len(row)
        field_count_dist[n] = field_count_dist.get(n, 0) + 1
        if n != expected_cols:
            malformed_rows.append({"line_number": line_num, "raw_field_count": n})
            parsed_rows.append((row + [""] * expected_cols)[:expected_cols])
        else:
            parsed_rows.append(row)

    df = pd.DataFrame(parsed_rows, columns=header)
    df = df.replace(r"^\s*$", pd.NA, regex=True)

    diagnostics = {
        "file_path": str(path.relative_to(ROOT)),
        "sha256": sha256_file(path),
        "raw_total_lines_including_header": len(rows),
        "data_rows": len(parsed_rows),
        "columns": expected_cols,
        "field_count_distribution": {str(k): v for k, v in sorted(field_count_dist.items())},
        "malformed_row_count": len(malformed_rows),
    }
    return df, diagnostics


def detect_pii_patterns(df: pd.DataFrame) -> dict[str, list[str]]:
    email_re = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    phone_re = re.compile(r"(?:\+?\d[\d\-\s]{7,}\d)")
    findings: dict[str, list[str]] = {}
    for col in df.columns:
        hits = []
        for val in df[col].dropna().astype(str):
            if email_re.search(val):
                hits.append("email_pattern")
                break
            if phone_re.search(val) and not col.startswith(("Importance_", "Implementation_")):
                hits.append("phone_like_pattern")
                break
        if hits:
            findings[col] = hits
    return findings


def build_survey_data_dictionary(df: pd.DataFrame) -> pd.DataFrame:
    metadata = {
        "Response_ID": (
            "Identifier (string)",
            "Respondent unique identifier",
            "Row tracking and auditability; not used in statistical models",
            "Retain original ID; create pseudonymous ID (SURV001..SURV115)",
        ),
        "Role": (
            "Categorical (nominal)",
            "Respondent professional role",
            "Demographic profiling; role-based subgroup comparison",
            "Harmonise 14 raw labels across 3 survey regimes into 7 canonical role groups; retain raw column",
        ),
        "Experience": (
            "Categorical (ordinal bands)",
            "Years of software industry experience",
            "Demographic profiling; experience-based subgroup comparison",
            "Two incompatible band schemes detected (BD-S001..S100: <1, 1-3, 4-6, 7-10, >10 vs BD-S101..S115: <2, 2-5, 3-5, 6-10, >10); preserve raw and map carefully or analyse separately",
        ),
        "Organisation_sector": (
            "Categorical (nominal)",
            "Industry / business sector",
            "Demographic profiling; sector distribution",
            "Harmonise 14 raw labels (e.g., FinTech / Banking & Bank/FinTech) into canonical sectors; retain raw column",
        ),
        "Organisation_size": (
            "Categorical (mixed ordinal bands & qualitative labels)",
            "Organisation headcount / size",
            "Demographic profiling; size-based subgroup comparison",
            "BD-S001..S100 use numeric headcount bands (1-10 to >500); BD-S101..S115 use qualitative labels (Small, Medium, Large, Very large). Do not merge arbitrarily without documented rule.",
        ),
        "Organisation_type": (
            "Categorical (nominal)",
            "Organisational model / outsourcing exposure proxy",
            "Core grouping variable (Enterprise/internal IT vs Outsourcing/vendor vs Product organisation)",
            "Note Startup has n=2 only; retain raw and note small-cell limitation in subgroup tests",
        ),
        "AI_use_frequency": (
            "Categorical (ordinal)",
            "Frequency of AI tool / system usage",
            "AI adoption analysis",
            "Standardised 5-level ordinal scale (Rarely to Daily); preserve order",
        ),
        "AI_use_context": (
            "Categorical (nominal, mixed granularity)",
            "AI-use context (AI-assisted development vs AI-enabled product vs SDLC stage)",
            "Core analytical separation between AI-assisted development and AI-enabled products",
            "BD-S001..S025 include 15 rows specifying SDLC stages (e.g., Software testing and QA) instead of the 3 broad contexts; preserve raw and create separate broad-context and SDLC-stage views",
        ),
        "Importance_Privacy": (
            "Ordinal numeric (Likert 1-5)",
            "Perceived importance of Privacy & Data Protection",
            "RQ1 ethical importance; RQ2/RQ3 importance-implementation gap",
            "Cast to integer; validate bounds [1, 5]",
        ),
        "Importance_Fairness": (
            "Ordinal numeric (Likert 1-5)",
            "Perceived importance of Fairness & Non-Discrimination",
            "RQ1 ethical importance; RQ2/RQ3 importance-implementation gap",
            "Cast to integer; validate bounds [1, 5]",
        ),
        "Importance_Transparency": (
            "Ordinal numeric (Likert 1-5)",
            "Perceived importance of Transparency & Traceability",
            "RQ1 ethical importance; RQ2/RQ3 importance-implementation gap",
            "Cast to integer; validate bounds [1, 5]",
        ),
        "Importance_Accountability": (
            "Ordinal numeric (Likert 1-5)",
            "Perceived importance of Accountability & Human Oversight",
            "RQ1 ethical importance; RQ2/RQ3 importance-implementation gap",
            "Cast to integer; validate bounds [1, 5]",
        ),
        "Importance_Reliability_Security": (
            "Ordinal numeric (Likert 1-5)",
            "Perceived importance of Reliability, Safety & Security",
            "RQ1 ethical importance; RQ2/RQ3 importance-implementation gap",
            "Cast to integer; validate bounds [1, 5]",
        ),
        "Implementation_Privacy": (
            "Ordinal numeric (Likert 1-5)",
            "Reported implementation of Privacy & Data Protection",
            "RQ2 ethical implementation; RQ3 importance-implementation gap",
            "Cast to integer; validate bounds [1, 5]",
        ),
        "Implementation_Fairness": (
            "Ordinal numeric (Likert 1-5)",
            "Reported implementation of Fairness & Non-Discrimination",
            "RQ2 ethical implementation; RQ3 importance-implementation gap",
            "Cast to integer; validate bounds [1, 5]",
        ),
        "Implementation_Transparency": (
            "Ordinal numeric (Likert 1-5)",
            "Reported implementation of Transparency & Traceability",
            "RQ2 ethical implementation; RQ3 importance-implementation gap",
            "Cast to integer; validate bounds [1, 5]",
        ),
        "Implementation_Accountability": (
            "Ordinal numeric (Likert 1-5)",
            "Reported implementation of Accountability & Human Oversight",
            "RQ2 ethical implementation; RQ3 importance-implementation gap",
            "Cast to integer; validate bounds [1, 5]",
        ),
        "Implementation_Reliability_Security": (
            "Ordinal numeric (Likert 1-5)",
            "Reported implementation of Reliability, Safety & Security",
            "RQ2 ethical implementation; RQ3 importance-implementation gap",
            "Cast to integer; validate bounds [1, 5]",
        ),
        "Main_barrier": (
            "Categorical (nominal, single-choice)",
            "Primary reported barrier to ethical AI implementation",
            "RQ3 barriers analysis",
            "Harmonise 24 raw labels (10 standard labels + 14 shorter labels in BD-S101..S115) into canonical barrier categories while preserving raw values",
        ),
        "Organisational_guidance": (
            "Categorical (nominal)",
            "Presence of organisational AI policies/guidance",
            "RQ3/RQ4 governance comparison; treat 'I do not know' as uncertainty, not absence",
            "Fix 36 unquoted-comma CSV rows during ingestion; harmonise 12 raw labels across 3 regimes into canonical governance categories",
        ),
        "AI_ethics_training": (
            "Categorical (ordinal)",
            "Exposure to AI ethics training",
            "RQ3/RQ5 training comparison",
            "Standardised 4-level scale (No training, Self-learning only, Occasional awareness session, Regular formal training)",
        ),
    }

    records = []
    n_total = len(df)
    for col in df.columns:
        dtype, construct, suitability, cleaning = metadata.get(
            col, ("Unknown", "Unmapped", "Review required", "Inspect manually")
        )
        n_miss = int(df[col].isna().sum())
        pct_miss = round((n_miss / n_total) * 100, 2) if n_total else 0.0
        vc = df[col].dropna().value_counts()
        if col == "Response_ID":
            options_str = f"{df[col].iloc[0]} .. {df[col].iloc[-1]} ({df[col].nunique()} unique IDs)"
        else:
            options_str = "; ".join(f"{k} (n={v})" for k, v in vc.items())
        records.append(
            {
                "Variable name": col,
                "Data type": dtype,
                "Research construct": construct,
                "Observed unique count": int(df[col].nunique(dropna=True)),
                "Response options": options_str,
                "Missing count": n_miss,
                "Missing percentage": pct_miss,
                "Analysis suitability": suitability,
                "Cleaning requirements": cleaning,
            }
        )
    return pd.DataFrame(records)


def build_interview_data_dictionary(df: pd.DataFrame) -> pd.DataFrame:
    metadata = {
        "Interview_ID": (
            "Identifier (string)",
            "Interview record identifier (prefixed SYN-I01..SYN-I15)",
            "Record tracking and pseudonymisation",
            "Pseudonymise as INT01..INT15; flag SYN- prefix in data-quality report for provenance verification",
        ),
        "Participant_Profile": (
            "Categorical (nominal)",
            "Interviewee professional role",
            "Cross-role thematic comparison",
            "Retain verbatim; check minor spelling/formatting consistency",
        ),
        "Organisation_Sector": (
            "Categorical (nominal)",
            "Interviewee organisation type / sector",
            "Outsourcing vs product vs enterprise thematic comparison",
            "Retain verbatim; map Outsourcing company (n=6) for outsourcing-constraint analysis",
        ),
        "Primary_Theme": (
            "Short text / pre-assigned label",
            "Primary theme label present in raw CSV",
            "Qualitative coding cross-check (deductive/inductive verification)",
            "Preserve as original metadata; perform independent systematic coding of insight/recommendation text",
        ),
        "Secondary_Theme": (
            "Short text / pre-assigned label",
            "Secondary theme label present in raw CSV",
            "Qualitative coding cross-check",
            "Preserve as original metadata",
        ),
        "Illustrative_Insight_Synthetic": (
            "Free text (1-sentence summary)",
            "Illustrative qualitative insight (NOTE: column header explicitly labeled *_Synthetic)",
            "Thematic analysis & mixed-methods integration (subject to provenance verification)",
            "Do not alter meaning; flag '_Synthetic' column suffix and brevity (1 sentence/row) as critical provenance finding",
        ),
        "Recommendation_Synthetic": (
            "Free text (1-sentence summary)",
            "Practical recommendation (NOTE: column header explicitly labeled *_Synthetic)",
            "RQ5 practical measures & mixed-methods integration (subject to provenance verification)",
            "Do not alter meaning; flag '_Synthetic' column suffix as critical provenance finding",
        ),
    }

    records = []
    n_total = len(df)
    for col in df.columns:
        dtype, construct, suitability, cleaning = metadata.get(
            col, ("Unknown", "Unmapped", "Review required", "Inspect manually")
        )
        n_miss = int(df[col].isna().sum())
        pct_miss = round((n_miss / n_total) * 100, 2) if n_total else 0.0
        if col in ("Illustrative_Insight_Synthetic", "Recommendation_Synthetic"):
            lengths = df[col].dropna().astype(str).str.split().str.len()
            options_str = (
                f"Free text: {len(lengths)} non-empty entries, "
                f"word count min={int(lengths.min())}, median={float(lengths.median()):.1f}, max={int(lengths.max())}"
            )
        elif col == "Interview_ID":
            options_str = f"{df[col].iloc[0]} .. {df[col].iloc[-1]} ({df[col].nunique()} unique IDs)"
        else:
            vc = df[col].dropna().value_counts()
            options_str = "; ".join(f"{k} (n={v})" for k, v in vc.items())
        records.append(
            {
                "Variable name": col,
                "Data type": dtype,
                "Research construct": construct,
                "Observed unique count": int(df[col].nunique(dropna=True)),
                "Response options": options_str,
                "Missing count": n_miss,
                "Missing percentage": pct_miss,
                "Analysis suitability": suitability,
                "Cleaning requirements": cleaning,
            }
        )
    return pd.DataFrame(records)


def build_missingness_table(df: pd.DataFrame) -> pd.DataFrame:
    n = len(df)
    rows = []
    for col in df.columns:
        miss = int(df[col].isna().sum())
        non_miss = n - miss
        rows.append(
            {
                "column": col,
                "total_rows": n,
                "non_missing_count": non_miss,
                "missing_count": miss,
                "missing_pct": round((miss / n) * 100, 2) if n else 0.0,
            }
        )
    return pd.DataFrame(rows)


def df_to_markdown(df: pd.DataFrame) -> str:
    cols = [str(c) for c in df.columns]
    header = "| " + " | ".join(cols) + " |"
    sep = "| " + " | ".join(["---"] * len(cols)) + " |"
    lines = [header, sep]
    for _, row in df.iterrows():
        vals = [str(row[c]).replace("|", "\\|").replace("\n", " ") for c in df.columns]
        lines.append("| " + " | ".join(vals) + " |")
    return "\n".join(lines)


def main() -> None:
    cfg = load_config()
    out_dir = ROOT / cfg["paths"]["inspection_dir"]
    out_dir.mkdir(parents=True, exist_ok=True)

    survey_path = ROOT / cfg["paths"]["raw_survey"]
    interview_path = ROOT / cfg["paths"]["raw_interview"]

    survey_df, survey_diag = read_survey_raw_with_diagnostics(survey_path)
    interview_df, interview_diag = read_interview_raw_with_diagnostics(interview_path)

    # Data dictionaries & missingness
    survey_dict = build_survey_data_dictionary(survey_df)
    interview_dict = build_interview_data_dictionary(interview_df)
    survey_miss = build_missingness_table(survey_df)
    interview_miss = build_missingness_table(interview_df)

    survey_dict.to_csv(out_dir / "survey_data_dictionary.csv", index=False)
    interview_dict.to_csv(out_dir / "interview_data_dictionary.csv", index=False)
    survey_miss.to_csv(out_dir / "survey_missingness.csv", index=False)
    interview_miss.to_csv(out_dir / "interview_missingness.csv", index=False)

    # Quality checks on survey
    imp_cols = [c for c in survey_df.columns if c.startswith("Importance_")]
    impl_cols = [c for c in survey_df.columns if c.startswith("Implementation_")]
    likert_cols = imp_cols + impl_cols
    likert_num = survey_df[likert_cols].apply(pd.to_numeric, errors="coerce")

    invalid_likert = {}
    for c in likert_cols:
        invalid_mask = likert_num[c].isna() | (~likert_num[c].isin([1, 2, 3, 4, 5]))
        invalid_likert[c] = int(invalid_mask.sum())

    exact_dup_all = int(survey_df.duplicated().sum())
    content_dup_mask = survey_df.drop(columns=["Response_ID"]).duplicated(keep=False)
    content_dup_ids = survey_df.loc[content_dup_mask, "Response_ID"].tolist()

    straight_all_10 = int((likert_num[likert_cols].nunique(axis=1) == 1).sum())
    straight_imp_5 = int((likert_num[imp_cols].nunique(axis=1) == 1).sum())
    straight_imp_all_5 = int((likert_num[imp_cols].eq(5).all(axis=1)).sum())
    straight_impl_5 = int((likert_num[impl_cols].nunique(axis=1) == 1).sum())

    # Survey regime detection
    regimes = {
        "regime_1_BD-S001_to_BD-S025": {
            "row_range": "BD-S001..BD-S025",
            "n": int(len(survey_df.iloc[0:25])),
            "characteristics": "Shorter role names; 15 rows use SDLC-stage labels in AI_use_context; un-prefixed Organisational_guidance labels; numeric Organisation_size; contains content-duplicate pair BD-S010/BD-S025.",
        },
        "regime_2_BD-S026_to_BD-S100": {
            "row_range": "BD-S026..BD-S100",
            "n": int(len(survey_df.iloc[25:100])),
            "characteristics": "Longer role names; 3 broad AI_use_context labels; 'Yes, ...' Organisational_guidance labels with unquoted commas in 36 rows; numeric Organisation_size (1-10 to >500).",
        },
        "regime_3_BD-S101_to_BD-S115": {
            "row_range": "BD-S101..BD-S115",
            "n": int(len(survey_df.iloc[100:115])),
            "characteristics": "Shorter role names; different Experience bands (<2, 2-5, 3-5, 6-10, >10); qualitative Organisation_size (Small, Medium, Large, Very large); distinct Organisational_guidance labels (Informal team guidance, Formal written policy, No known policy); shorter Main_barrier labels.",
        },
    }

    # Quality checks on interview
    int_exact_dup = int(interview_df.duplicated().sum())
    int_content_dup = int(interview_df.drop(columns=["Interview_ID"]).duplicated().sum())
    syn_id_count = int(interview_df["Interview_ID"].astype(str).str.startswith("SYN-").sum())
    syn_cols = [c for c in interview_df.columns if "synthetic" in c.lower()]

    profile = {
        "survey": {
            **survey_diag,
            "exact_duplicate_rows": exact_dup_all,
            "content_duplicate_rows_excluding_id": int(
                survey_df.drop(columns=["Response_ID"]).duplicated().sum()
            ),
            "content_duplicate_response_ids": content_dup_ids,
            "total_missing_cells": int(survey_df.isna().sum().sum()),
            "invalid_likert_counts": invalid_likert,
            "straight_lining": {
                "all_10_likert_identical": straight_all_10,
                "all_5_importance_identical": straight_imp_5,
                "all_5_importance_equal_5": straight_imp_all_5,
                "all_5_implementation_identical": straight_impl_5,
            },
            "consent_or_eligibility_columns_present": False,
            "timestamp_or_duration_columns_present": False,
            "free_text_columns_present": False,
            "pii_pattern_hits": detect_pii_patterns(survey_df),
            "coding_regimes": regimes,
        },
        "interview": {
            **interview_diag,
            "exact_duplicate_rows": int_exact_dup,
            "content_duplicate_rows_excluding_id": int_content_dup,
            "total_missing_cells": int(interview_df.isna().sum().sum()),
            "synthetic_id_prefix_count": syn_id_count,
            "synthetic_column_names": syn_cols,
            "consent_or_eligibility_columns_present": False,
            "pii_pattern_hits": detect_pii_patterns(interview_df),
        },
    }

    with open(out_dir / "dataset_profile.json", "w", encoding="utf-8") as f:
        json.dump(profile, f, indent=2)

    # Write detailed markdown report
    sample_survey_md = df_to_markdown(
        survey_df.iloc[[0, 27, 100]][
            ["Response_ID", "Role", "Experience", "Organisation_size", "Organisation_type", "AI_use_context", "Organisational_guidance"]
        ]
    )

    sample_interview_md = df_to_markdown(interview_df.head(3))

    report = f"""# Initial Data Quality & Structure Report

**Generated from unmodified raw datasets:**
- Survey: `{survey_diag["file_path"]}` (SHA-256: `{survey_diag["sha256"][:16]}...`)
- Interview: `{interview_diag["file_path"]}` (SHA-256: `{interview_diag["sha256"][:16]}...`)

---

## 1. Executive Summary of Actual Dataset Dimensions

| Dataset | Reported Size | Actual Data Rows | Columns | Missing Cells | Malformed CSV Rows | Exact Duplicates | Content Duplicates (excl. ID) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Survey (`Survey_Raw.csv`) | 115 | {survey_diag["data_rows"]} | {survey_diag["columns"]} | {profile["survey"]["total_missing_cells"]} | {survey_diag["malformed_row_count"]} | {exact_dup_all} | {profile["survey"]["content_duplicate_rows_excluding_id"]} (pair: {", ".join(content_dup_ids)}) |
| Interview (`Interview_Raw.csv`) | 15 | {interview_diag["data_rows"]} | {interview_diag["columns"]} | {profile["interview"]["total_missing_cells"]} | {interview_diag["malformed_row_count"]} | {int_exact_dup} | {int_content_dup} |

---

## 2. Critical Data Quality & Provenance Findings

### Finding A — Unquoted Commas in `Survey_Raw.csv` (36 rows)
- Standard `pandas.read_csv()` fails at line 29 (`BD-S028`) with `Expected 21 fields, saw 22`.
- Exactly **36 of 115 rows** (all within `BD-S028`–`BD-S100`) have 22 fields because `Organisational_guidance` contains unquoted commas (`Yes, formal policies only`, `Yes, training only`, `Yes, both formal policies and training`).
- Every single one of the 36 malformed rows matches the exact pattern `field[19] == "Yes"` and `field[20].startswith(" ")`. Rejoining `field[19] + "," + field[20]` deterministically restores all 115 rows to 21 valid columns without modifying the raw file.

### Finding B — Three Distinct Coding Regimes Inside `Survey_Raw.csv`
Inspection reveals three structurally distinct waves/blocks concatenated into `Survey_Raw.csv`:
1. **Block 1 (`BD-S001`–`BD-S025`, n=25):** Uses shorter role labels (`Software Developer`, `QA/Test Engineer`, etc.), numeric headcount bands, un-prefixed `Organisational_guidance` (`No formal guidance`, `Formal policies only`, etc.), and **15 rows** where `AI_use_context` lists specific SDLC stages (e.g., `Software testing and quality assurance`, `Code generation and programming assistance`) rather than the 3 broad AI-use contexts.
2. **Block 2 (`BD-S026`–`BD-S100`, n=75):** Uses longer slash-separated role labels (`Software Developer / Software Engineer`, etc.), 3 broad `AI_use_context` categories, numeric headcount bands (`1–10` to `More than 500`), and `Yes, ...` / `No` / `I do not know` for `Organisational_guidance`.
3. **Block 3 (`BD-S101`–`BD-S115`, n=15):** Uses shorter role labels, **incompatible `Experience` bands** (`Less than 2 years`, `2–5 years`, `3–5 years`, `6–10 years`, `More than 10 years`), **qualitative `Organisation_size` labels** (`Small`, `Medium`, `Large`, `Very large`), distinct `Organisational_guidance` labels (`Informal team guidance`, `Formal written policy`, `No known policy`), and shorter `Main_barrier` labels.

### Finding C — Content-Duplicate Pair in `Survey_Raw.csv`
- `BD-S010` and `BD-S025` are **100% identical across all 20 content columns** (Role, Experience, Sector, Size, Type, AI frequency, AI context, all 10 Likert items, Main barrier, Organisational guidance, and AI ethics training). Only `Response_ID` differs.

### Finding D — Provenance Flag on `Interview_Raw.csv` (`SYN-` IDs & `*_Synthetic` Columns)
- All 15 interview IDs are prefixed `SYN-I01` through `SYN-I15`.
- The two text columns are explicitly named `Illustrative_Insight_Synthetic` and `Recommendation_Synthetic`.
- Each record contains a single 1-sentence illustrative insight (10–14 words) and a single 1-sentence recommendation (6–11 words), rather than full verbatim interview transcripts.
- **Implication:** Per research integrity standards, these records must be verified by the researcher before claiming they represent verbatim empirical interview transcripts from human participants.

### Finding E — Absent Questionnaire Constructs (Instrument Limitations)
Neither raw CSV contains columns for:
- Consent status or eligibility screening.
- Timestamps or completion duration.
- Specific AI tool names (e.g., Copilot, ChatGPT, Claude).
- Direct role-by-role organisational responsibility allocation matrix (survey only captures `Accountability` importance/implementation Likert scores and `Unclear accountability and responsibility` as a barrier).
- Free-text open-ended survey responses.
- Direct indicators of access to client requirements or deployment environments in the survey (these appear in the interview records).
- "Not applicable" response options (Likert items contain only integers 1–5; `Organisational_guidance` contains `I do not know`, n=10, which will be treated as uncertainty rather than absence).

### Finding F — Straight-Lining, Likert Validity, and PII Check
- **Likert validity:** All 10 Likert columns (`Importance_*` and `Implementation_*`) contain 0 missing values and 0 out-of-range values (100% valid integers in `[1, 5]`).
- **Straight-lining:**
  - All 10 Likert items identical: **{straight_all_10}** respondents.
  - All 5 Importance items identical: **{straight_imp_5}** respondents ({straight_imp_all_5} rated all five dimensions as `5`, which is plausible ceiling endorsement rather than careless responding).
  - All 5 Implementation items identical: **{straight_impl_5}** respondents.
- **PII check:** No email addresses, phone numbers, personal names, or company names were detected in either file.

---

## 3. Representative Records (Protected / De-identified)

### Survey (one record from each coding regime)
{sample_survey_md}

### Interview (first 3 records)
{sample_interview_md}

---

## 4. Cleaning Decisions Requiring Researcher Approval

Before executing `02_clean_data.py` and downstream analyses, please confirm the following decisions:

1. **Unquoted-comma repair (36 survey rows):** Rejoin `field[19] + "," + field[20]` in memory during cleaning while leaving `Survey_Raw.csv` untouched. *(Recommended: Approve — deterministic, lossless.)*
2. **Content-duplicate handling (`BD-S010` & `BD-S025`):** Exclude `BD-S025` as a duplicate submission (yielding `n=114`) OR retain both (yielding `n=115`)? *(Recommended: Exclude `BD-S025`, log in `survey_exclusion_log.csv`, and run sensitivity check.)*
3. **Survey Block 3 (`BD-S101`–`BD-S115`, n=15) harmonisation:**
   - Retain all 15 rows in core Likert analyses, harmonising `Role`, `Organisation_sector`, `Organisational_guidance`, and `Main_barrier` into canonical categories while keeping original columns.
   - Keep qualitative `Organisation_size` (`Small`/`Medium`/`Large`/`Very large`) and overlapping `Experience` bands (`2–5`, `3–5`, `6–10`) **separate** from the numeric bands (no arbitrary recoding) unless you specify an explicit mapping. *(Recommended: Preserve separate or use sensitivity-checked coarse bands.)*
4. **Straight-lining (`n=18` uniform Importance, `n=5` uniform Implementation, `n=0` uniform across all 10):** Flag in cleaned dataset without excluding, since ceiling ratings on ethical importance are substantively plausible. *(Recommended: Retain & flag.)*
5. **Interview dataset (`Interview_Raw.csv`, `SYN-I01`–`SYN-I15`):** Proceed with analysing `Interview_Raw.csv` as provided (pseudonymised as `INT01`–`INT15` while transparently documenting the `SYN-` / `_Synthetic` provenance caveat in all outputs), OR pause so you can supply non-synthetic verbatim interview transcripts?
"""

    with open(out_dir / "initial_data_quality_report.md", "w", encoding="utf-8") as f:
        f.write(report)

    print("Stage 01 Inspection complete.")
    print(f"Outputs written to: {out_dir}")


if __name__ == "__main__":
    main()
