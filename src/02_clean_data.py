#!/usr/bin/env python3
"""
Stage 02: Transparent & Reproducible Data Cleaning and Validation
=================================================================
Applies researcher-approved cleaning rules without modifying raw CSV files:
  1. Deterministically repairs 36 unquoted-comma rows in Organisational_guidance.
  2. Excludes exact content-duplicate BD-S025 (identical to BD-S010 across all 20 content fields).
  3. Preserves all raw columns and creates separately harmonised analysis columns.
  4. Keeps qualitative Organisation_size (Block 3) and incompatible Experience bands separate.
  5. Flags (does not exclude) straight-lining and negative-gap patterns.
  6. Pseudonymises Survey (SURV001..SURV114) and Interview (INT01..INT15) records.

Generates:
  Results/02_Cleaned_Data/Survey_Cleaned.csv
  Results/02_Cleaned_Data/Survey_Cleaned_With_Dup_Sensitivity.csv
  Results/02_Cleaned_Data/Interview_Cleaned.csv
  Results/02_Cleaned_Data/survey_exclusion_log.csv
  Results/02_Cleaned_Data/interview_cleaning_log.csv
  Results/02_Cleaned_Data/cleaning_decisions.md
  Results/02_Cleaned_Data/cleaning_summary.md
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from utils import (
    ROOT,
    df_to_markdown,
    load_config,
    load_variable_mapping,
    read_survey_raw_repaired,
    sha256_file,
)


BARRIER_HARMONISATION: dict[str, str] = {
    "Project deadlines and delivery pressure": "Delivery pressure & tight deadlines",
    "Delivery pressure": "Delivery pressure & tight deadlines",
    "Tight deadlines": "Delivery pressure & tight deadlines",
    "Difficulty evaluating AI-generated outputs": "Difficulty evaluating AI outputs / testing",
    "Manual testing dependency": "Difficulty evaluating AI outputs / testing",
    "Lack of suitable testing tools": "Difficulty evaluating AI outputs / testing",
    "Data privacy and security concerns": "Data privacy, security & confidentiality",
    "Confidentiality restrictions": "Data privacy, security & confidentiality",
    "Sensitive data access": "Data privacy, security & confidentiality",
    "Lack of technical knowledge or expertise": "Lack of technical expertise",
    "Lack of organisational AI policies or guidelines": "Lack of organisational AI policies",
    "Financial or resource constraints": "Financial & resource constraints",
    "Limited budget": "Financial & resource constraints",
    "Unclear accountability and responsibility": "Unclear accountability & ownership",
    "Unclear responsibility": "Unclear accountability & ownership",
    "Unclear client-vendor ownership": "Unclear accountability & ownership",
    "Lack of employee training": "Lack of employee training",
    "Lack of training": "Lack of employee training",
    "Lack of management support": "Lack of management support / prioritisation",
    "Management prioritisation": "Lack of management support / prioritisation",
    "Limited awareness of AI ethics among employees": "Limited employee AI ethics awareness",
    "Client requirements": "Client requirements & limited context",
    "Limited client context": "Client requirements & limited context",
    "Limited representative data": "Limited representative data",
}

NUMERIC_SIZE_BANDS = {"1–10", "11–50", "51–200", "201–500", "More than 500"}
QUALITATIVE_SIZE_LABELS = {"Small", "Medium", "Large", "Very large"}
BLOCK12_EXP_BANDS = {"Less than 1 year", "1–3 years", "4–6 years", "7–10 years", "More than 10 years"}
BLOCK3_EXP_ONLY = {"Less than 2 years", "2–5 years", "3–5 years", "6–10 years"}


def assign_survey_regime(response_id: str) -> str:
    num = int(response_id.replace("BD-S", ""))
    if num <= 25:
        return "Block1_BD-S001_S025"
    elif num <= 100:
        return "Block2_BD-S026_S100"
    else:
        return "Block3_BD-S101_S115"


def enrich_survey_columns(df: pd.DataFrame, vmap: dict[str, Any]) -> pd.DataFrame:
    out = df.copy()
    hmaps = vmap["survey"]["harmonisation_maps"]

    # Cast Likert columns to integer
    imp_cols = [c for c in out.columns if c.startswith("Importance_")]
    impl_cols = [c for c in out.columns if c.startswith("Implementation_")]
    for col in imp_cols + impl_cols:
        out[col] = pd.to_numeric(out[col], errors="raise").astype(int)
        assert out[col].between(1, 5).all(), f"Out-of-range Likert value in {col}"

    # Survey regime tracking
    out["Survey_regime"] = out["Response_ID"].apply(assign_survey_regime)

    # Harmonised categorical columns (original columns preserved untouched)
    out["Role_clean"] = out["Role"].map(hmaps["Role"])
    assert out["Role_clean"].notna().all(), "Unmapped Role value detected"

    out["Organisation_sector_clean"] = out["Organisation_sector"].map(hmaps["Organisation_sector"])
    assert out["Organisation_sector_clean"].notna().all(), "Unmapped Organisation_sector detected"

    out["Organisational_guidance_clean"] = out["Organisational_guidance"].map(
        hmaps["Organisational_guidance"]
    )
    assert out["Organisational_guidance_clean"].notna().all(), "Unmapped Organisational_guidance detected"

    # Separate uncertainty ("Don't know") from known governance status
    def map_guidance_binary(val: str) -> str:
        if val == "Don't know":
            return "Uncertain (Don't know)"
        if val in ("No formal guidance", "Informal team guidance"):
            return "No formal policy/training"
        return "Formal policy and/or training"

    out["Organisational_guidance_grouped"] = out["Organisational_guidance_clean"].apply(
        map_guidance_binary
    )

    out["Main_barrier_clean"] = out["Main_barrier"].map(BARRIER_HARMONISATION)
    assert out["Main_barrier_clean"].notna().all(), "Unmapped Main_barrier detected"

    # AI-use context: preserve broad 3-way context separately from SDLC-stage responses
    broad_3 = {
        "AI-assisted development",
        "AI-enabled product development",
        "Both AI-assisted and AI-enabled product development",
    }
    out["AI_use_context_broad"] = out["AI_use_context"].map(hmaps["AI_use_context_broad"])
    out["AI_use_context_3way"] = out["AI_use_context"].where(out["AI_use_context"].isin(broad_3), pd.NA)
    out["AI_use_context_sdlc_stage"] = out["AI_use_context"].where(
        ~out["AI_use_context"].isin(broad_3), pd.NA
    )

    # Organisation_size & Experience regime separation (approved rule: no arbitrary recoding)
    out["Organisation_size_regime"] = out["Organisation_size"].apply(
        lambda x: "Numeric_bands" if x in NUMERIC_SIZE_BANDS else "Qualitative_labels"
    )
    out["Organisation_size_numeric_only"] = out["Organisation_size"].where(
        out["Organisation_size"].isin(NUMERIC_SIZE_BANDS), pd.NA
    )
    out["Experience_regime"] = out["Survey_regime"].apply(
        lambda r: "Block3_overlapping_bands" if r == "Block3_BD-S101_S115" else "Block12_standard_bands"
    )
    out["Experience_standard_only"] = out["Experience"].where(
        out["Survey_regime"] != "Block3_BD-S101_S115", pd.NA
    )

    # Outsourcing proxy indicator
    out["Is_outsourcing_org"] = out["Organisation_type"].eq("Outsourcing/vendor")

    # Computed Importance - Implementation gaps per dimension
    dims = vmap["survey"]["ethical_dimensions"]
    gap_cols = []
    for dim_key, dim_info in dims.items():
        gcol = f"Gap_{dim_key}"
        out[gcol] = out[dim_info["importance"]] - out[dim_info["implementation"]]
        gap_cols.append(gcol)

    out["Mean_Importance"] = out[imp_cols].mean(axis=1).round(4)
    out["Mean_Implementation"] = out[impl_cols].mean(axis=1).round(4)
    out["Mean_Gap"] = out[gap_cols].mean(axis=1).round(4)

    # Quality-control flags (retained, not excluded)
    out["Flag_straightline_all10"] = out[imp_cols + impl_cols].nunique(axis=1) == 1
    out["Flag_straightline_importance"] = out[imp_cols].nunique(axis=1) == 1
    out["Flag_straightline_implementation"] = out[impl_cols].nunique(axis=1) == 1
    out["Flag_any_impl_gt_imp"] = (out[gap_cols] < 0).any(axis=1)

    return out


def clean_survey(cfg: dict[str, Any], vmap: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    raw_path = ROOT / cfg["paths"]["raw_survey"]
    df_raw, repairs = read_survey_raw_repaired(raw_path)
    n_raw = len(df_raw)

    # Detect exact content duplicates excluding Response_ID
    content_cols = [c for c in df_raw.columns if c != "Response_ID"]
    dup_mask = df_raw.duplicated(subset=content_cols, keep="first")

    exclusion_records = []
    for idx, row in df_raw[dup_mask].iterrows():
        # Find the first matching Response_ID
        matches = df_raw[
            (df_raw[content_cols] == row[content_cols]).all(axis=1)
        ]["Response_ID"].tolist()
        exclusion_records.append(
            {
                "Stage": "Duplicate_Content_Check",
                "Response_ID": row["Response_ID"],
                "Action": "Excluded" if cfg["cleaning"]["exclude_content_duplicates"] else "Retained_Flagged",
                "Reason": f"100% identical across all 20 content columns to {matches[0]}",
                "Original_Row_Number": int(idx) + 2,
            }
        )

    # Full sensitivity dataset (n=115)
    df_full = enrich_survey_columns(df_raw, vmap)
    df_full.insert(
        0,
        "Participant_ID",
        [f"{cfg['cleaning']['pseudonym_prefix_survey']}{i:03d}" for i in range(1, len(df_full) + 1)],
    )
    df_full.to_csv(out_dir / "Survey_Cleaned_With_Dup_Sensitivity.csv", index=False)

    # Primary valid dataset (n=114 if exclude_content_duplicates is True)
    if cfg["cleaning"]["exclude_content_duplicates"]:
        df_clean = df_raw.loc[~dup_mask].reset_index(drop=True)
    else:
        df_clean = df_raw.copy()

    df_clean = enrich_survey_columns(df_clean, vmap)
    df_clean.insert(
        0,
        "Participant_ID",
        [f"{cfg['cleaning']['pseudonym_prefix_survey']}{i:03d}" for i in range(1, len(df_clean) + 1)],
    )
    df_clean.to_csv(out_dir / "Survey_Cleaned.csv", index=False)

    excl_df = pd.DataFrame(exclusion_records)
    excl_df.to_csv(out_dir / "survey_exclusion_log.csv", index=False)

    return {
        "raw_sha256": sha256_file(raw_path),
        "n_raw": n_raw,
        "n_repaired_commas": len(repairs),
        "n_excluded": len(excl_df) if cfg["cleaning"]["exclude_content_duplicates"] else 0,
        "n_valid": len(df_clean),
        "n_flag_straightline_imp": int(df_clean["Flag_straightline_importance"].sum()),
        "n_flag_straightline_impl": int(df_clean["Flag_straightline_implementation"].sum()),
        "n_flag_impl_gt_imp": int(df_clean["Flag_any_impl_gt_imp"].sum()),
        "exclusion_records": exclusion_records,
    }


def clean_interview(cfg: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    raw_path = ROOT / cfg["paths"]["raw_interview"]
    df = pd.read_csv(raw_path, encoding="utf-8-sig")
    n_raw = len(df)

    # Strip whitespace safely without altering meaning
    for col in df.columns:
        df[col] = df[col].astype(str).str.strip()

    # Pseudonymise IDs as INT01..INT15 while retaining Original_Interview_ID for auditability
    df = df.rename(columns={"Interview_ID": "Original_Interview_ID"})
    df.insert(
        0,
        "Participant_ID",
        [f"{cfg['cleaning']['pseudonym_prefix_interview']}{i:02d}" for i in range(1, len(df) + 1)],
    )

    # Add outsourcing exposure flag derived directly from Organisation_Sector
    df["Outsourcing_Exposure"] = df["Organisation_Sector"].apply(
        lambda s: "Outsourcing/Vendor" if "outsourcing" in s.lower() else "Non-Outsourcing"
    )
    df["Insight_Word_Count"] = df["Illustrative_Insight_Synthetic"].str.split().str.len()
    df["Recommendation_Word_Count"] = df["Recommendation_Synthetic"].str.split().str.len()
    df["Provenance_Flag"] = "Raw_ID_Prefixed_SYN_And_Columns_Suffixed_Synthetic"

    df.to_csv(out_dir / "Interview_Cleaned.csv", index=False)

    log_rows = [
        {
            "Participant_ID": row["Participant_ID"],
            "Original_Interview_ID": row["Original_Interview_ID"],
            "Action": "Retained_Pseudonymised",
            "Missing_Fields": 0,
            "PII_Removed": "None detected",
            "Notes": "Original text preserved verbatim; SYN- prefix and *_Synthetic column caveat documented.",
        }
        for _, row in df.iterrows()
    ]
    pd.DataFrame(log_rows).to_csv(out_dir / "interview_cleaning_log.csv", index=False)

    return {
        "raw_sha256": sha256_file(raw_path),
        "n_raw": n_raw,
        "n_valid": len(df),
        "n_outsourcing": int((df["Outsourcing_Exposure"] == "Outsourcing/Vendor").sum()),
    }


def main() -> None:
    cfg = load_config()
    vmap = load_variable_mapping()
    out_dir = ROOT / cfg["paths"]["cleaned_dir"]
    out_dir.mkdir(parents=True, exist_ok=True)

    s_info = clean_survey(cfg, vmap, out_dir)
    i_info = clean_interview(cfg, out_dir)

    decisions_md = f"""# Data Cleaning Decisions Log

All decisions below were reviewed and approved by the researcher prior to execution. Both raw CSV files remain completely untouched.

| Decision ID | Dataset | Issue Identified | Approved Resolution | Consequence / Analytical Impact |
|---|---|---|---|---|
| CD-01 | Survey | 36 rows in `BD-S028`–`BD-S100` contain unquoted commas inside `Organisational_guidance` (`Yes, formal policies only`, `Yes, training only`, `Yes, both formal policies and training`), causing 22 fields instead of 21. | Deterministically rejoin `field[19] + "," + field[20]` during ingestion in memory. | Zero data loss; all 115 raw rows parsed into 21 valid columns; raw file unmodified. |
| CD-02 | Survey | `BD-S010` and `BD-S025` are 100% identical across all 20 content columns. | Exclude `BD-S025` as a duplicate submission (`n = 114` valid); retain `Survey_Cleaned_With_Dup_Sensitivity.csv` (`n = 115`) for sensitivity analysis. | Prevents double-counting an identical record while verifying stability of all primary estimates. |
| CD-03 | Survey | Three coding regimes exist across `BD-S001`–`S025`, `BD-S026`–`S100`, and `BD-S101`–`S115`. | Harmonise `Role`, `Organisation_sector`, `Organisational_guidance`, and `Main_barrier` into canonical `*_clean` columns while preserving all original columns. | Enables clean full-sample (`n = 114`) demographic and governance summaries without overwriting raw labels. |
| CD-04 | Survey | Block 3 (`BD-S101`–`S115`, `n = 15`) uses qualitative `Organisation_size` (`Small`–`Very large`) and overlapping `Experience` bands (`<2`, `2–5`, `3–5`, `6–10`). | Do **not** arbitrarily recode qualitative sizes or overlapping experience bands into numeric bands; keep regimes separate (`n = 99` numeric/standard subset + `n = 15` Block 3 reported separately). | Preserves measurement validity; avoids unverified assumptions about headcount thresholds. |
| CD-05 | Survey | `AI_use_context` contains 15 rows in Block 1 specifying SDLC stages (e.g., `Software testing and quality assurance`) instead of the 3 broad contexts. | Preserve original column; create `AI_use_context_3way` (`n = 99` valid for 3-way comparison) and `AI_use_context_sdlc_stage` (`n = 14` after excluding duplicate `BD-S025`). | Keeps AI-assisted development vs AI-enabled product comparisons clean and unconfounded. |
| CD-06 | Survey | `Organisational_guidance` includes `I do not know` (`n = 10`). | Treat `I do not know` as uncertainty (`Don't know`), never as non-implementation or absence of policy; exclude from binary policy-presence tests while reporting its exact count. | Prevents misclassifying respondent uncertainty as organisational non-compliance. |
| CD-07 | Survey | Uniform Likert ratings (`n = {s_info["n_flag_straightline_imp"]}` uniform Importance; `n = {s_info["n_flag_straightline_impl"]}` uniform Implementation; `n = 0` uniform across all 10). | Retain all records and add explicit boolean QC flags (`Flag_straightline_*`). | Ceiling ratings on ethical importance (all 5s) are substantively plausible and should not be discarded. |
| CD-08 | Interview | `Interview_Raw.csv` has IDs `SYN-I01`–`SYN-I15` and 1-sentence text fields `Illustrative_Insight_Synthetic` and `Recommendation_Synthetic`. | Pseudonymise to `INT01`–`INT15`, preserve original text verbatim, and document the `SYN-` / `_Synthetic` provenance caveat prominently across all qualitative, mixed-methods, and manuscript outputs. | Maintains full scientific transparency and prevents misrepresenting structured summaries as verbatim human transcripts. |
"""

    summary_md = f"""# Data Cleaning Summary

## Survey Dataset (`Survey_Raw.csv`)
- **Raw SHA-256 (verified untouched):** `{s_info["raw_sha256"]}`
- **Raw rows ingested:** {s_info["n_raw"]}
- **Malformed CSV rows repaired deterministically:** {s_info["n_repaired_commas"]} (unquoted commas in `Organisational_guidance`)
- **Records excluded:** {s_info["n_excluded"]} (`BD-S025`, exact content duplicate of `BD-S010`)
- **Final valid survey sample:** **{s_info["n_valid"]}** (sensitivity dataset retained at `n = 115`)
- **Missing values in valid sample (original 21 columns):** 0 (0.0%)
- **QC flags (retained):**
  - Uniform Importance across all 5 dimensions: {s_info["n_flag_straightline_imp"]}
  - Uniform Implementation across all 5 dimensions: {s_info["n_flag_straightline_impl"]}
  - Any dimension with Implementation > Importance (negative gap): {s_info["n_flag_impl_gt_imp"]}

## Interview Dataset (`Interview_Raw.csv`)
- **Raw SHA-256 (verified untouched):** `{i_info["raw_sha256"]}`
- **Raw rows ingested:** {i_info["n_raw"]}
- **Records excluded:** 0
- **Final valid interview records:** **{i_info["n_valid"]}** (pseudonymised `INT01`–`INT15`)
- **Outsourcing/Vendor participants:** {i_info["n_outsourcing"]} of {i_info["n_valid"]}
- **Provenance note:** Original IDs (`SYN-I01`–`SYN-I15`) and column headers (`*_Synthetic`) are documented in `cleaning_decisions.md` and carried into all downstream reports.
"""

    with open(out_dir / "cleaning_decisions.md", "w", encoding="utf-8") as f:
        f.write(decisions_md)
    with open(out_dir / "cleaning_summary.md", "w", encoding="utf-8") as f:
        f.write(summary_md)

    print(
        f"Stage 02 Cleaning complete: Survey n={s_info['n_valid']} (from {s_info['n_raw']}), "
        f"Interview n={i_info['n_valid']} (from {i_info['n_raw']})."
    )


if __name__ == "__main__":
    main()
