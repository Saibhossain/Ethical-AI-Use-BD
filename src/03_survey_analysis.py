#!/usr/bin/env python3
"""
Stage 03: Rigorous Quantitative Survey Analysis
===============================================
Analyses Results/02_Cleaned_Data/Survey_Cleaned.csv (n=114) and runs a
sensitivity check against Survey_Cleaned_With_Dup_Sensitivity.csv (n=115).

Generates publication-ready CSV tables and a structured JSON summary in
Results/07_Tables/:
  - table01_demographics.csv
  - table02_ai_adoption_by_role.csv
  - table03_ethical_importance.csv
  - table04_ethical_implementation.csv
  - table05_importance_implementation_gap.csv
  - table05b_sensitivity_n115_vs_n114.csv
  - table06_reliability_consistency.csv
  - table07_subgroup_comparisons.csv
  - table07b_pairwise_posthoc.csv
  - table08_barriers_analysis.csv
  - table09_governance_and_training.csv
  - table10_outsourcing_comparison.csv
  - quantitative_results.json
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats

from utils import (
    ROOT,
    bootstrap_mean_ci,
    cramers_v,
    cronbach_alpha,
    holm_bonferroni,
    kruskal_epsilon_squared,
    load_config,
    load_variable_mapping,
    mann_whitney_rank_biserial,
    rank_biserial_paired,
)


def compute_demographics(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    n_total = len(df)

    def add_cat(var_label: str, series: pd.Series, note: str = "") -> None:
        valid = series.dropna()
        denom = len(valid)
        vc = valid.value_counts()
        for cat, cnt in vc.items():
            rows.append(
                {
                    "Variable": var_label,
                    "Category": str(cat),
                    "Count": int(cnt),
                    "Valid_N": int(denom),
                    "Percentage": round((cnt / denom) * 100, 2) if denom else 0.0,
                    "Note": note,
                }
            )

    add_cat("Role (harmonised)", df["Role_clean"], f"Full valid sample (n={n_total})")
    add_cat(
        "Experience (standard bands, Blocks 1-2)",
        df["Experience_standard_only"],
        "Blocks 1-2 numeric bands only; Block 3 reported separately",
    )
    add_cat(
        "Experience (Block 3 overlapping bands)",
        df.loc[df["Experience_regime"] == "Block3_overlapping_bands", "Experience"],
        "Block 3 (BD-S101..S115) kept separate",
    )
    add_cat("Organisation Sector (harmonised)", df["Organisation_sector_clean"], f"Full valid sample (n={n_total})")
    add_cat(
        "Organisation Size (numeric bands, Blocks 1-2)",
        df["Organisation_size_numeric_only"],
        "Blocks 1-2 numeric bands only; Block 3 qualitative labels reported separately",
    )
    add_cat(
        "Organisation Size (Block 3 qualitative)",
        df.loc[df["Organisation_size_regime"] == "Qualitative_labels", "Organisation_size"],
        "Block 3 (BD-S101..S115) kept separate",
    )
    add_cat("Organisation Type", df["Organisation_type"], f"Full valid sample (n={n_total}; Startup n=2)")
    add_cat("AI Use Frequency", df["AI_use_frequency"], f"Full valid sample (n={n_total})")
    add_cat(
        "AI Use Context (3 broad categories)",
        df["AI_use_context_3way"],
        "Respondents who answered broad context (excludes 14 SDLC-stage-only rows in Block 1)",
    )
    add_cat(
        "AI Use Context (SDLC stage specified, Block 1)",
        df["AI_use_context_sdlc_stage"],
        "Subset in Block 1 specifying specific SDLC stage",
    )
    add_cat(
        "Organisational Guidance (harmonised)",
        df["Organisational_guidance_clean"],
        "Don't know treated as uncertainty, not absence",
    )
    add_cat("AI Ethics Training", df["AI_ethics_training"], f"Full valid sample (n={n_total})")

    return pd.DataFrame(rows)


def compute_likert_summary(
    df: pd.DataFrame, dims: dict[str, Any], kind: str, seed: int, n_boot: int
) -> pd.DataFrame:
    rows = []
    for dim_key, info in dims.items():
        col = info[kind]
        s = df[col].dropna().astype(float)
        n = len(s)
        ci_low, ci_high = bootstrap_mean_ci(s.to_numpy(), n_boot=n_boot, seed=seed)
        q25, q50, q75 = np.percentile(s, [25, 50, 75])
        dist = {i: int((s == i).sum()) for i in range(1, 6)}
        pct_high = round(((s >= 4).sum() / n) * 100, 2) if n else 0.0
        pct_low = round(((s <= 2).sum() / n) * 100, 2) if n else 0.0
        rows.append(
            {
                "Dimension_Key": dim_key,
                "Dimension": info["label"],
                "Column": col,
                "Valid_N": n,
                "Mean": round(float(s.mean()), 3),
                "SD": round(float(s.std(ddof=1)), 3),
                "CI95_Low": round(ci_low, 3),
                "CI95_High": round(ci_high, 3),
                "Median": round(float(q50), 2),
                "IQR": round(float(q75 - q25), 2),
                "Q25": round(float(q25), 2),
                "Q75": round(float(q75), 2),
                "Count_1": dist[1],
                "Count_2": dist[2],
                "Count_3": dist[3],
                "Count_4": dist[4],
                "Count_5": dist[5],
                "Pct_High_4_or_5": pct_high,
                "Pct_Low_1_or_2": pct_low,
            }
        )
    return pd.DataFrame(rows)


def compute_gap_analysis(
    df: pd.DataFrame, dims: dict[str, Any], seed: int, n_boot: int
) -> pd.DataFrame:
    rows = []
    raw_p_wilcoxon = []
    raw_p_ttest = []

    for dim_key, info in dims.items():
        imp = df[info["importance"]].astype(float)
        impl = df[info["implementation"]].astype(float)
        diff = imp - impl
        n = len(diff.dropna())

        ci_low, ci_high = bootstrap_mean_ci(diff.to_numpy(), n_boot=n_boot, seed=seed)
        q25, q50, q75 = np.percentile(diff, [25, 50, 75])

        shapiro_w, shapiro_p = stats.shapiro(diff)
        w_stat, w_p = stats.wilcoxon(imp, impl, zero_method="wilcox", alternative="two-sided")
        t_stat, t_p = stats.ttest_rel(imp, impl)
        r_rb = rank_biserial_paired(diff.to_numpy())
        sd_diff = float(diff.std(ddof=1))
        cohens_dz = float(diff.mean() / sd_diff) if sd_diff > 0 else float("nan")

        raw_p_wilcoxon.append(float(w_p))
        raw_p_ttest.append(float(t_p))

        rows.append(
            {
                "Dimension_Key": dim_key,
                "Dimension": info["label"],
                "Paired_N": n,
                "Importance_Mean": round(float(imp.mean()), 3),
                "Importance_Median": round(float(imp.median()), 2),
                "Implementation_Mean": round(float(impl.mean()), 3),
                "Implementation_Median": round(float(impl.median()), 2),
                "Gap_Mean": round(float(diff.mean()), 3),
                "Gap_SD": round(sd_diff, 3),
                "Gap_CI95_Low": round(ci_low, 3),
                "Gap_CI95_High": round(ci_high, 3),
                "Gap_Median": round(float(q50), 2),
                "Gap_IQR": round(float(q75 - q25), 2),
                "Pct_Positive_Gap": round(float((diff > 0).mean() * 100), 2),
                "Pct_Zero_Gap": round(float((diff == 0).mean() * 100), 2),
                "Pct_Negative_Gap": round(float((diff < 0).mean() * 100), 2),
                "Shapiro_W_Diff": round(float(shapiro_w), 4),
                "Shapiro_p_Diff": float(f"{shapiro_p:.6g}"),
                "Wilcoxon_W": round(float(w_stat), 2),
                "Wilcoxon_p": float(f"{w_p:.6g}"),
                "Rank_Biserial_r": round(r_rb, 3),
                "Paired_t": round(float(t_stat), 3),
                "Paired_t_p": float(f"{t_p:.6g}"),
                "Cohens_dz": round(cohens_dz, 3),
            }
        )

    adj_w = holm_bonferroni(raw_p_wilcoxon)
    adj_t = holm_bonferroni(raw_p_ttest)
    for idx, row in enumerate(rows):
        row["Wilcoxon_p_Holm"] = float(f"{adj_w[idx]:.6g}")
        row["Paired_t_p_Holm"] = float(f"{adj_t[idx]:.6g}")

    out = pd.DataFrame(rows).sort_values("Gap_Mean", ascending=False).reset_index(drop=True)
    return out


def compute_reliability(df: pd.DataFrame, dims: dict[str, Any]) -> pd.DataFrame:
    imp_cols = [info["importance"] for info in dims.values()]
    impl_cols = [info["implementation"] for info in dims.values()]
    gap_cols = [f"Gap_{k}" for k in dims.keys()]

    rows = []
    for label, cols, note in [
        (
            "Overall Ethical Importance Composite (5 dimensions)",
            imp_cols,
            "Formative/multi-dimensional index across 5 distinct ethical domains; alpha reported cautiously as internal consistency of cross-domain endorsement.",
        ),
        (
            "Overall Ethical Implementation Composite (5 dimensions)",
            impl_cols,
            "Multi-dimensional index across 5 distinct ethical practices; reflects co-occurrence of organisational practices.",
        ),
        (
            "Overall Implementation Gap Composite (5 dimensions)",
            gap_cols,
            "Composite gap across 5 paired dimensions.",
        ),
    ]:
        sub = df[cols].dropna()
        alpha = cronbach_alpha(sub)
        # Average inter-item Spearman correlation
        corr = sub.corr(method="spearman").to_numpy()
        tri = corr[np.triu_indices_from(corr, k=1)]
        rows.append(
            {
                "Composite": label,
                "Items_k": len(cols),
                "Valid_N": len(sub),
                "Cronbach_Alpha": round(alpha, 3),
                "Mean_Inter_Item_Spearman_r": round(float(np.mean(tri)), 3),
                "Min_Inter_Item_Spearman_r": round(float(np.min(tri)), 3),
                "Max_Inter_Item_Spearman_r": round(float(np.max(tri)), 3),
                "Methodological_Caveat": note,
            }
        )
    return pd.DataFrame(rows)


def compute_subgroup_comparisons(
    df: pd.DataFrame, dims: dict[str, Any], min_n: int
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Runs Kruskal-Wallis omnibus tests across defensible grouping variables
    (excluding groups with n < min_n) and Holm-corrected pairwise Mann-Whitney U
    post-hoc tests where omnibus Holm-adjusted p < 0.05.
    """
    outcomes = [("Mean_Gap", "Overall Mean Gap"), ("Mean_Implementation", "Overall Mean Implementation"), ("Mean_Importance", "Overall Mean Importance")] + [
        (f"Gap_{k}", f"Gap: {info['label']}") for k, info in dims.items()
    ]

    groupings = [
        ("Organisation_type", "Organisation Type (excl. Startup n=2)", df[df["Organisation_type"] != "Startup"]),
        ("Organisation_size_numeric_only", "Organisation Size (numeric bands, Blocks 1-2)", df.dropna(subset=["Organisation_size_numeric_only"])),
        ("Role_clean", "Professional Role (harmonised)", df),
        ("Experience_standard_only", "Experience (standard bands, Blocks 1-2)", df.dropna(subset=["Experience_standard_only"])),
        ("AI_use_context_3way", "AI-Use Context (3 broad categories)", df.dropna(subset=["AI_use_context_3way"])),
        ("Organisational_guidance_grouped", "Organisational Guidance (excl. Don't know)", df[df["Organisational_guidance_grouped"] != "Uncertain (Don't know)"]),
        ("AI_ethics_training", "AI Ethics Training", df),
    ]

    omnibus_rows = []
    posthoc_rows = []

    for g_col, g_label, sub_df in groupings:
        vc = sub_df[g_col].value_counts()
        valid_groups = [g for g, cnt in vc.items() if cnt >= min_n]
        excluded_groups = [f"{g} (n={cnt})" for g, cnt in vc.items() if cnt < min_n]
        if len(valid_groups) < 2:
            continue

        filt = sub_df[sub_df[g_col].isin(valid_groups)]
        raw_ps = []
        batch_rows = []

        for out_col, out_label in outcomes:
            arrays = [filt.loc[filt[g_col] == g, out_col].dropna().to_numpy(dtype=float) for g in valid_groups]
            if len(valid_groups) == 2:
                stat, p_val = stats.mannwhitneyu(arrays[0], arrays[1], alternative="two-sided")
                eff = abs(mann_whitney_rank_biserial(arrays[0], arrays[1]))
                test_name = "Mann-Whitney U"
                eff_name = "|rank-biserial r|"
            else:
                stat, p_val = stats.kruskal(*arrays)
                eff = kruskal_epsilon_squared(float(stat), int(sum(len(a) for a in arrays)), len(valid_groups))
                test_name = "Kruskal-Wallis H"
                eff_name = "epsilon_squared"

            group_desc = "; ".join(
                f"{g} (n={len(a)}, M={np.mean(a):.2f}, Med={np.median(a):.2f})"
                for g, a in zip(valid_groups, arrays)
            )
            raw_ps.append(float(p_val))
            batch_rows.append(
                {
                    "Grouping_Variable": g_label,
                    "Outcome": out_label,
                    "Outcome_Col": out_col,
                    "Test": test_name,
                    "Groups_k": len(valid_groups),
                    "Total_N": int(sum(len(a) for a in arrays)),
                    "Statistic": round(float(stat), 3),
                    "p_value": float(f"{p_val:.6g}"),
                    "Effect_Size_Type": eff_name,
                    "Effect_Size": round(float(eff), 3),
                    "Group_Summaries": group_desc,
                    "Excluded_Small_Groups": ", ".join(excluded_groups) if excluded_groups else "None",
                }
            )

        adj_ps = holm_bonferroni(raw_ps)
        for idx, r in enumerate(batch_rows):
            r["p_value_Holm_within_grouping"] = float(f"{adj_ps[idx]:.6g}")
            omnibus_rows.append(r)

            # Pairwise post-hoc if k > 2 and omnibus Holm p < 0.05
            if r["Groups_k"] > 2 and adj_ps[idx] < 0.05:
                out_col = r["Outcome_Col"]
                pair_raw_p = []
                pair_batch = []
                for i in range(len(valid_groups)):
                    for j in range(i + 1, len(valid_groups)):
                        g1, g2 = valid_groups[i], valid_groups[j]
                        a1 = filt.loc[filt[g_col] == g1, out_col].dropna().to_numpy(dtype=float)
                        a2 = filt.loc[filt[g_col] == g2, out_col].dropna().to_numpy(dtype=float)
                        u_val, p_pair = stats.mannwhitneyu(a1, a2, alternative="two-sided")
                        r_rb = mann_whitney_rank_biserial(a1, a2)
                        pair_raw_p.append(float(p_pair))
                        pair_batch.append(
                            {
                                "Grouping_Variable": g_label,
                                "Outcome": r["Outcome"],
                                "Group_1": f"{g1} (n={len(a1)}, M={np.mean(a1):.2f}, Med={np.median(a1):.2f})",
                                "Group_2": f"{g2} (n={len(a2)}, M={np.mean(a2):.2f}, Med={np.median(a2):.2f})",
                                "Mann_Whitney_U": round(float(u_val), 2),
                                "p_value": float(f"{p_pair:.6g}"),
                                "Rank_Biserial_r": round(r_rb, 3),
                            }
                        )
                pair_adj = holm_bonferroni(pair_raw_p)
                for p_idx, pr in enumerate(pair_batch):
                    pr["p_value_Holm"] = float(f"{pair_adj[p_idx]:.6g}")
                    posthoc_rows.append(pr)

    return pd.DataFrame(omnibus_rows), pd.DataFrame(posthoc_rows)


def compute_barriers(df: pd.DataFrame) -> pd.DataFrame:
    n = len(df)
    vc = df["Main_barrier_clean"].value_counts()
    rows = []
    for cat, cnt in vc.items():
        raw_labels = df.loc[df["Main_barrier_clean"] == cat, "Main_barrier"].value_counts()
        raw_str = "; ".join(f"{k} (n={v})" for k, v in raw_labels.items())
        rows.append(
            {
                "Barrier_Category": cat,
                "Count": int(cnt),
                "Valid_N": n,
                "Percentage": round((cnt / n) * 100, 2),
                "Raw_Labels_Included": raw_str,
            }
        )
    return pd.DataFrame(rows)


def compute_governance_crosstabs(df: pd.DataFrame) -> pd.DataFrame:
    sub = df[df["Organisation_type"] != "Startup"]
    rows = []
    for var_col, var_label, drop_uncertain in [
        ("Organisational_guidance_grouped", "Formal Policy/Training Presence (excl. Don't know)", True),
        ("AI_ethics_training", "AI Ethics Training Level", False),
    ]:
        s = sub[sub[var_col] != "Uncertain (Don't know)"] if drop_uncertain else sub
        ct = pd.crosstab(s["Organisation_type"], s[var_col])
        chi2, p_val, dof, _ = stats.chi2_contingency(ct)
        cv = cramers_v(ct)
        for org_type in ct.index:
            row_tot = int(ct.loc[org_type].sum())
            for cat in ct.columns:
                cnt = int(ct.loc[org_type, cat])
                rows.append(
                    {
                        "Analysis": var_label,
                        "Organisation_Type": org_type,
                        "Category": cat,
                        "Count": cnt,
                        "Row_N": row_tot,
                        "Row_Pct": round((cnt / row_tot) * 100, 2) if row_tot else 0.0,
                        "Chi2": round(float(chi2), 3),
                        "df": int(dof),
                        "p_value": float(f"{p_val:.6g}"),
                        "Cramers_V": round(cv, 3),
                    }
                )
    return pd.DataFrame(rows)


def compute_outsourcing_table(df: pd.DataFrame, dims: dict[str, Any]) -> pd.DataFrame:
    sub = df[df["Organisation_type"].isin(["Outsourcing/vendor", "Enterprise/internal IT", "Product organisation"])]
    rows = []
    for org_type in ["Outsourcing/vendor", "Product organisation", "Enterprise/internal IT"]:
        g = sub[sub["Organisation_type"] == org_type]
        row: dict[str, Any] = {"Organisation_Type": org_type, "N": len(g)}
        for dim_key in dims.keys():
            row[f"Gap_{dim_key}_Mean"] = round(float(g[f"Gap_{dim_key}"].mean()), 3)
            row[f"Gap_{dim_key}_Median"] = round(float(g[f"Gap_{dim_key}"].median()), 2)
        row["Mean_Importance"] = round(float(g["Mean_Importance"].mean()), 3)
        row["Mean_Implementation"] = round(float(g["Mean_Implementation"].mean()), 3)
        row["Mean_Gap"] = round(float(g["Mean_Gap"].mean()), 3)
        known_g = g[g["Organisational_guidance_grouped"] != "Uncertain (Don't know)"]
        row["Pct_Formal_Policy_or_Training_Known"] = round(
            float((known_g["Organisational_guidance_grouped"] == "Formal policy and/or training").mean() * 100), 2
        )
        row["Pct_Regular_Formal_Training"] = round(
            float((g["AI_ethics_training"] == "Regular formal training").mean() * 100), 2
        )
        rows.append(row)
    return pd.DataFrame(rows)


def main() -> None:
    cfg = load_config()
    vmap = load_variable_mapping()
    cleaned_dir = ROOT / cfg["paths"]["cleaned_dir"]
    tables_dir = ROOT / cfg["paths"]["tables_dir"]
    tables_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(cleaned_dir / "Survey_Cleaned.csv")
    df_115 = pd.read_csv(cleaned_dir / "Survey_Cleaned_With_Dup_Sensitivity.csv")

    dims = vmap["survey"]["ethical_dimensions"]
    seed = int(cfg["project"]["random_seed"])
    n_boot = int(cfg["statistics"]["bootstrap_iterations"])
    min_n = int(cfg["statistics"]["min_subgroup_n"])

    t01 = compute_demographics(df)
    t01.to_csv(tables_dir / "table01_demographics.csv", index=False)

    t02 = pd.crosstab(df["Role_clean"], df["AI_use_frequency"], margins=True).reset_index()
    t02.to_csv(tables_dir / "table02_ai_adoption_by_role.csv", index=False)

    t03 = compute_likert_summary(df, dims, "importance", seed, n_boot)
    t03.to_csv(tables_dir / "table03_ethical_importance.csv", index=False)

    t04 = compute_likert_summary(df, dims, "implementation", seed, n_boot)
    t04.to_csv(tables_dir / "table04_ethical_implementation.csv", index=False)

    t05 = compute_gap_analysis(df, dims, seed, n_boot)
    t05.to_csv(tables_dir / "table05_importance_implementation_gap.csv", index=False)

    # Sensitivity check n=115 vs n=114
    t05_115 = compute_gap_analysis(df_115, dims, seed, n_boot)
    sens = t05[["Dimension", "Gap_Mean", "Gap_Median", "Wilcoxon_p_Holm", "Rank_Biserial_r"]].merge(
        t05_115[["Dimension", "Gap_Mean", "Gap_Median", "Wilcoxon_p_Holm", "Rank_Biserial_r"]],
        on="Dimension",
        suffixes=("_n114", "_n115"),
    )
    sens["Abs_Mean_Diff"] = (sens["Gap_Mean_n114"] - sens["Gap_Mean_n115"]).abs().round(4)
    sens.to_csv(tables_dir / "table05b_sensitivity_n115_vs_n114.csv", index=False)

    t06 = compute_reliability(df, dims)
    t06.to_csv(tables_dir / "table06_reliability_consistency.csv", index=False)

    t07, t07b = compute_subgroup_comparisons(df, dims, min_n)
    t07.to_csv(tables_dir / "table07_subgroup_comparisons.csv", index=False)
    t07b.to_csv(tables_dir / "table07b_pairwise_posthoc.csv", index=False)

    t08 = compute_barriers(df)
    t08.to_csv(tables_dir / "table08_barriers_analysis.csv", index=False)

    t09 = compute_governance_crosstabs(df)
    t09.to_csv(tables_dir / "table09_governance_and_training.csv", index=False)

    t10 = compute_outsourcing_table(df, dims)
    t10.to_csv(tables_dir / "table10_outsourcing_comparison.csv", index=False)

    # Save structured JSON summary for downstream integration & report generation
    summary = {
        "valid_n": int(len(df)),
        "sensitivity_n": int(len(df_115)),
        "overall_importance_mean": round(float(df["Mean_Importance"].mean()), 3),
        "overall_implementation_mean": round(float(df["Mean_Implementation"].mean()), 3),
        "overall_gap_mean": round(float(df["Mean_Gap"].mean()), 3),
        "overall_gap_sd": round(float(df["Mean_Gap"].std(ddof=1)), 3),
        "overall_gap_median": round(float(df["Mean_Gap"].median()), 3),
        "gap_table": t05.to_dict(orient="records"),
        "importance_table": t03.to_dict(orient="records"),
        "implementation_table": t04.to_dict(orient="records"),
        "reliability_table": t06.to_dict(orient="records"),
        "barriers_table": t08.to_dict(orient="records"),
        "outsourcing_table": t10.to_dict(orient="records"),
        "significant_subgroups": t07[t07["p_value_Holm_within_grouping"] < 0.05].to_dict(orient="records"),
        "posthoc_significant": t07b[t07b["p_value_Holm"] < 0.05].to_dict(orient="records") if len(t07b) else [],
        "max_sensitivity_gap_diff": float(sens["Abs_Mean_Diff"].max()),
    }
    with open(tables_dir / "quantitative_results.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("Stage 03 Quantitative Survey Analysis complete.")
    print(t05[["Dimension", "Importance_Mean", "Implementation_Mean", "Gap_Mean", "Wilcoxon_p_Holm", "Rank_Biserial_r"]].to_string(index=False))
    print(f"\nSignificant subgroup tests (Holm p < 0.05): {len(summary['significant_subgroups'])}")
    if summary["significant_subgroups"]:
        for s in summary["significant_subgroups"]:
            print(f"  - {s['Grouping_Variable']} -> {s['Outcome']}: {s['Test']}={s['Statistic']}, p_holm={s['p_value_Holm_within_grouping']}, eff={s['Effect_Size']}")


if __name__ == "__main__":
    main()
