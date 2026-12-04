#!/usr/bin/env python3
"""
Stage 09: Publication-Grade Manuscript Assets & Verified Statistical Audit
===========================================================================
Generates improved, unclipped PNG figures in Manuscript_Assets/ without altering
any original files in Dataset/ or Results/. Also computes and exports a verified
JSON summary (manuscript_verified_stats.json) covering H1-H5, HC3 robust OLS
models, and robustness checks (n=115, 3-regime wave check, ceiling-exclusion n=96).
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib_cache")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats
import statsmodels.formula.api as smf

from utils import ROOT, bootstrap_mean_ci, mann_whitney_rank_biserial, rank_biserial_paired


PALETTE = {
    "primary": "#1f4e79",
    "secondary": "#2e8b57",
    "accent": "#c0392b",
    "amber": "#d97706",
    "muted": "#64748b",
    "likert": ["#b91c1c", "#ef4444", "#cbd5e1", "#60a5fa", "#1d4ed8"],
}


def setup_style() -> None:
    sns.set_theme(style="whitegrid", font_scale=1.0)
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": "#cbd5e1",
            "axes.linewidth": 0.8,
            "grid.color": "#e2e8f0",
            "grid.linestyle": "--",
            "grid.alpha": 0.7,
            "font.family": "sans-serif",
            "axes.titleweight": "bold",
        }
    )


def save_png(fig: plt.Figure, out_dir: Path, stem: str, dpi: int = 300) -> None:
    fig.savefig(out_dir / f"{stem}.png", dpi=dpi, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)


def make_fig01(out_dir: Path) -> None:
    fig, ax = plt.subplots(figsize=(13.2, 5.8))
    ax.set_xlim(0, 13.2)
    ax.set_ylim(0, 5.8)
    ax.axis("off")

    def box(x: float, y: float, w: float, h: float, title: str, body: str, fc: str, ec: str) -> None:
        rect = mpatches.FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.12", facecolor=fc, edgecolor=ec, linewidth=1.5
        )
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h - 0.24, title, ha="center", va="top", fontsize=9.4, fontweight="bold", color=ec)
        ax.text(x + w / 2, y + h / 2 - 0.16, body, ha="center", va="center", fontsize=8.1, color="#1e293b", linespacing=1.35)

    # Row 1: Executed Quantitative Strand
    box(
        0.2, 3.25, 2.85, 1.85,
        "1a. Survey Ingestion & Cleaning",
        "Survey_Raw.csv (N = 115, 21 cols)\n36 unquoted-comma rows repaired\n1 exact duplicate (BD-S025) excluded\nValid primary sample: n = 114 (0% missing)\n3 coding regimes harmonised",
        "#eff6ff", "#1f4e79"
    )
    box(
        3.55, 3.25, 3.05, 1.85,
        "2a. Quantitative Inference (RQ1-RQ5)",
        "Paired Wilcoxon & t-tests (Holm-adj.)\nRank-biserial r, Cohen's dz, 95% CIs\nMann-Whitney U & Kruskal-Wallis H\nSpearman rho & chi-square (Cramer's V)\nHC3 robust OLS models (n = 102)",
        "#eff6ff", "#1f4e79"
    )
    box(
        7.15, 3.25, 2.85, 1.85,
        "3. Robustness & Validity Checks",
        "Duplicate sensitivity: n = 115\n(max gap delta = 0.005)\nAcross-regime check: H = 1.85, p = 0.397\nCeiling-response exclusion: n = 96\n(mean gap = 1.333 vs 1.351)",
        "#f0fdf4", "#2e8b57"
    )
    box(
        10.55, 2.0, 2.45, 2.1,
        "4. Empirical Synthesis",
        "RQ1-RQ5 Evaluation\nH1-H5 Verdict Matrix\nEvidence-Based\nOrganisational & Policy\nImplications",
        "#fdf2f8", "#9d174d"
    )

    # Row 2: Qualitative Provenance Audit
    box(
        0.2, 0.55, 4.45, 1.85,
        "1b. Planned Qualitative Strand & Provenance Audit",
        "Interview_Raw.csv inspected (15 records: SYN-I01..SYN-I15)\nColumns explicitly labelled *_Synthetic (1-sentence summaries)\nAUDIT DECISION: Quarantined from empirical inference;\nnot treated as verbatim human participant interviews",
        "#fef2f2", "#b91c1c"
    )
    box(
        5.25, 0.55, 4.75, 1.85,
        "2b. Honest Reframing & Proposition Formulation",
        "Manuscript framed as a quantitative practitioner survey (n = 114)\nPlanned interviews (n = 20-30) & artifact audits reported as unexecuted\nLiterature-grounded mechanisms formulated as testable\npropositions for genuine follow-up fieldwork",
        "#fffbeb", "#b45309"
    )

    arrow_kw = dict(arrowstyle="->", color="#475569", lw=1.6)
    ax.annotate("", xy=(3.48, 4.18), xytext=(3.12, 4.18), arrowprops=arrow_kw)
    ax.annotate("", xy=(7.08, 4.18), xytext=(6.67, 4.18), arrowprops=arrow_kw)
    ax.annotate("", xy=(10.48, 3.35), xytext=(10.07, 4.00), arrowprops=arrow_kw)
    ax.annotate("", xy=(5.18, 1.48), xytext=(4.72, 1.48), arrowprops=arrow_kw)
    ax.annotate("", xy=(10.48, 2.65), xytext=(10.07, 1.75), arrowprops=arrow_kw)

    ax.set_title("Figure 1. Research Design, Survey Cleaning Pipeline, and Data Provenance Audit", fontsize=12.2, pad=10)
    save_png(fig, out_dir, "fig01_study_design_and_provenance_workflow")


def make_fig04(imp_tbl: pd.DataFrame, impl_tbl: pd.DataFrame, gap_tbl: pd.DataFrame, out_dir: Path) -> None:
    order = gap_tbl.sort_values("Gap_Mean", ascending=True)["Dimension"].tolist()
    imp = imp_tbl.set_index("Dimension").loc[order].reset_index()
    impl = impl_tbl.set_index("Dimension").loc[order].reset_index()

    fig, axes = plt.subplots(1, 2, figsize=(14.5, 5.2), sharey=True)
    for ax, tbl, panel_title in [
        (axes[0], imp, "A. Perceived Importance (n = 114)"),
        (axes[1], impl, "B. Reported Organisational Implementation (n = 114)"),
    ]:
        left = np.zeros(len(tbl))
        for score, color in zip(range(1, 6), PALETTE["likert"]):
            pcts = (tbl[f"Count_{score}"] / tbl["Valid_N"]) * 100.0
            ax.barh(tbl["Dimension"], pcts, left=left, color=color, label=f"{score}")
            for idx, p in enumerate(pcts):
                if p >= 7.0:
                    ax.text(
                        left[idx] + p / 2.0,
                        idx,
                        f"{p:.0f}%",
                        ha="center",
                        va="center",
                        color="white" if score in (1, 2, 5) else "#0f172a",
                        fontsize=8.3,
                        fontweight="bold",
                    )
            left += pcts.to_numpy()

        for idx, row in tbl.iterrows():
            ax.text(101.8, idx, f"M={row['Mean']:.2f} (Med={row['Median']:.0f})", va="center", fontsize=8.4, color="#1e293b")

        ax.set_xlim(0, 134)
        ax.set_xticks([0, 20, 40, 60, 80, 100])
        ax.set_xlabel("Percentage of Respondents (%)")
        ax.set_title(panel_title, fontsize=10.8)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        ["1 (Very Low)", "2 (Low)", "3 (Moderate)", "4 (High)", "5 (Very High)"],
        title="Likert Rating Scale (1–5)",
        ncol=5,
        loc="lower center",
        bbox_to_anchor=(0.52, -0.06),
        frameon=True,
    )
    fig.suptitle("Figure 4. Likert Response Distributions for Perceived Importance and Reported Implementation (n = 114)", fontsize=12.4, fontweight="bold", y=1.01)
    fig.tight_layout(rect=[0, 0.06, 1, 0.98])
    save_png(fig, out_dir, "fig04_importance_vs_implementation_distributions")


def make_fig05(gap_tbl: pd.DataFrame, out_dir: Path) -> None:
    g = gap_tbl.sort_values("Gap_Mean", ascending=True).reset_index(drop=True)
    fig, axes = plt.subplots(1, 2, figsize=(13.8, 5.3), sharey=True, gridspec_kw={"width_ratios": [1.18, 1.05]})

    y = np.arange(len(g))
    axes[0].hlines(y, g["Implementation_Mean"], g["Importance_Mean"], color="#94a3b8", lw=2.8, zorder=1)
    axes[0].scatter(g["Implementation_Mean"], y, color=PALETTE["accent"], s=95, label="Reported Implementation (Mean)", zorder=3)
    axes[0].scatter(g["Importance_Mean"], y, color=PALETTE["primary"], s=95, label="Perceived Importance (Mean)", zorder=3)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(g["Dimension"])
    axes[0].set_xlim(1.0, 5.25)
    axes[0].set_xlabel("Mean Likert Score (1–5 Scale)")
    axes[0].set_title(f"A. Mean Importance vs Implementation (n = {int(g['Paired_N'].iloc[0])})")
    axes[0].legend(loc="lower left", frameon=True, fontsize=8.5)
    for idx, row in g.iterrows():
        axes[0].text(row["Implementation_Mean"] - 0.12, idx, f"{row['Implementation_Mean']:.2f}", ha="right", va="center", fontsize=8.5, color=PALETTE["accent"])
        axes[0].text(row["Importance_Mean"] + 0.09, idx, f"{row['Importance_Mean']:.2f}", ha="left", va="center", fontsize=8.5, color=PALETTE["primary"])

    xerr_low = g["Gap_Mean"] - g["Gap_CI95_Low"]
    xerr_high = g["Gap_CI95_High"] - g["Gap_Mean"]
    axes[1].barh(y, g["Gap_Mean"], xerr=[xerr_low, xerr_high], color=PALETTE["amber"], alpha=0.92, capsize=4)
    axes[1].set_xlabel("Mean Gap (Importance − Implementation, 95% Bootstrap CI)")
    axes[1].set_title("B. Paired Gap & Rank-Biserial r (All p_holm < 0.001)")
    axes[1].set_xlim(0, 2.55)
    for idx, row in g.iterrows():
        axes[1].text(row["Gap_CI95_High"] + 0.05, idx, f"+{row['Gap_Mean']:.2f} (r={row['Rank_Biserial_r']:.2f})", va="center", fontsize=8.5)

    fig.suptitle("Figure 5. Paired Importance–Implementation Gaps Across Five Ethical AI Dimensions (n = 114)", fontsize=12.4, fontweight="bold", y=1.01)
    fig.tight_layout()
    save_png(fig, out_dir, "fig05_importance_implementation_gaps")


def make_fig06(df: pd.DataFrame, out_dir: Path) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(15.2, 5.2), sharey=True)

    # Panel A: Organisational Guidance (n=104, excl Don't know)
    s1 = df[df["Organisational_guidance_grouped"] != "Uncertain (Don't know)"]
    order1 = ["Formal policy and/or training", "No formal policy/training"]
    sns.boxplot(data=s1, x="Organisational_guidance_grouped", y="Mean_Gap", order=order1, ax=axes[0], color="#bbf7d0", width=0.5, showfliers=False)
    sns.stripplot(data=s1, x="Organisational_guidance_grouped", y="Mean_Gap", order=order1, ax=axes[0], color=PALETTE["secondary"], alpha=0.6, size=4.2, jitter=0.18)
    axes[0].set_title("A. By Formal Governance (n = 104)\n(M-W U = 522.0, p_holm < 0.0001, |r| = 0.613)")
    axes[0].set_xlabel("")
    axes[0].set_ylabel("Composite Mean Gap (5-Dimension Average)")
    axes[0].set_xticks([0, 1])
    axes[0].set_xticklabels(["Formal Policy /\nTraining (n = 54)", "No Formal\nGuidance (n = 50)"])

    # Panel B: AI Ethics Training (n=114)
    order2 = ["Regular formal training", "Occasional awareness session", "Self-learning only", "No training"]
    sns.boxplot(data=df, x="AI_ethics_training", y="Mean_Gap", order=order2, ax=axes[1], color="#fde68a", width=0.55, showfliers=False)
    sns.stripplot(data=df, x="AI_ethics_training", y="Mean_Gap", order=order2, ax=axes[1], color="#b45309", alpha=0.6, size=4.2, jitter=0.18)
    axes[1].set_title("B. By AI Ethics Training (n = 114)\n(K-W H = 26.21, p_holm < 0.0001, eps^2 = 0.211)")
    axes[1].set_xlabel("")
    axes[1].set_ylabel("")
    axes[1].set_xticks([0, 1, 2, 3])
    axes[1].set_xticklabels(["Regular\n(n = 16)", "Occasional\n(n = 48)", "Self-learn\n(n = 30)", "None\n(n = 20)"])

    # Panel C: Organisation Type (n=112, excl Startup n=2)
    s3 = df[df["Organisation_type"] != "Startup"]
    order3 = ["Enterprise/internal IT", "Outsourcing/vendor", "Product organisation"]
    sns.boxplot(data=s3, x="Organisation_type", y="Mean_Gap", order=order3, ax=axes[2], color="#bfdbfe", width=0.55, showfliers=False)
    sns.stripplot(data=s3, x="Organisation_type", y="Mean_Gap", order=order3, ax=axes[2], color=PALETTE["primary"], alpha=0.6, size=4.2, jitter=0.18)
    axes[2].set_title("C. By Organisation Type (n = 112)\n(K-W H = 19.01, p_holm = 0.0005, eps^2 = 0.156)")
    axes[2].set_xlabel("")
    axes[2].set_ylabel("")
    axes[2].set_xticks([0, 1, 2])
    axes[2].set_xticklabels(["Enterprise /\nInternal IT (n = 54)", "Outsourcing /\nVendor (n = 32)", "Product Org.\n(n = 26)"])

    fig.suptitle("Figure 6. Ethical AI Implementation Gaps by Governance, Training, and Organisation Type", fontsize=12.4, fontweight="bold", y=1.01)
    fig.tight_layout()
    save_png(fig, out_dir, "fig06_gaps_by_governance_training_orgtype")


def make_fig07(df: pd.DataFrame, bar_tbl: pd.DataFrame, out_dir: Path) -> None:
    b = bar_tbl.sort_values("Count", ascending=True).reset_index(drop=True)
    fig, axes = plt.subplots(1, 2, figsize=(14.4, 5.6), gridspec_kw={"width_ratios": [1.35, 0.85]})

    colors = [
        PALETTE["accent"] if cat in ("Delivery pressure & tight deadlines", "Financial & resource constraints") else PALETTE["primary"]
        for cat in b["Barrier_Category"]
    ]
    axes[0].barh(b["Barrier_Category"], b["Count"], color=colors)
    axes[0].set_xlabel("Respondents Selecting Primary Barrier (n)")
    axes[0].set_title(f"A. Primary Reported Implementation Barriers (n = {len(df)})")
    for i, (_, row) in enumerate(b.iterrows()):
        axes[0].text(row["Count"] + 0.35, i, f"{int(row['Count'])} ({row['Percentage']:.1f}%)", va="center", fontsize=8.3)
    axes[0].set_xlim(0, b["Count"].max() * 1.28)

    # Panel B: H4 comparison
    df_h4 = df.copy()
    df_h4["Barrier_Group"] = np.where(
        df_h4["Main_barrier_clean"].isin(["Delivery pressure & tight deadlines", "Financial & resource constraints"]),
        "Delivery Pressure /\nResource Constraints\n(n = 35)",
        "Other Primary\nBarriers\n(n = 79)",
    )
    order_h4 = ["Delivery Pressure /\nResource Constraints\n(n = 35)", "Other Primary\nBarriers\n(n = 79)"]
    sns.boxplot(data=df_h4, x="Barrier_Group", y="Mean_Gap", order=order_h4, ax=axes[1], palette=["#fecaca", "#dbeafe"], width=0.48, showfliers=False)
    sns.stripplot(data=df_h4, x="Barrier_Group", y="Mean_Gap", order=order_h4, ax=axes[1], color="#1e293b", alpha=0.55, size=4.2, jitter=0.16)
    axes[1].set_title("B. Mean Gap by Primary Barrier Category\n(M-W U = 1827.0, p = 0.0061, r_rb = 0.322)")
    axes[1].set_xlabel("")
    axes[1].set_ylabel("Composite Mean Gap (5-Dimension Average)")

    fig.suptitle("Figure 7. Primary Implementation Barriers and Associated Implementation Gaps (n = 114)", fontsize=12.4, fontweight="bold", y=1.01)
    fig.tight_layout()
    save_png(fig, out_dir, "fig07_implementation_barriers_and_gaps")


def compute_verified_stats(df: pd.DataFrame, df115: pd.DataFrame) -> dict[str, Any]:
    imp_all = df["Mean_Importance"].to_numpy(dtype=float)
    impl_all = df["Mean_Implementation"].to_numpy(dtype=float)
    gap_all = df["Mean_Gap"].to_numpy(dtype=float)

    w_h1, p_h1 = stats.wilcoxon(imp_all, impl_all)
    t_h1, tp_h1 = stats.ttest_rel(imp_all, impl_all)
    sh_w, sh_p = stats.shapiro(gap_all)
    ci_low, ci_high = bootstrap_mean_ci(gap_all, n_boot=5000, seed=42)
    rb_h1 = rank_biserial_paired(gap_all)
    dz_h1 = float(gap_all.mean() / gap_all.std(ddof=1))

    # H2
    s_gov = df[df["Organisational_guidance_grouped"] != "Uncertain (Don't know)"]
    g_yes = s_gov[s_gov["Organisational_guidance_grouped"] == "Formal policy and/or training"]
    g_no = s_gov[s_gov["Organisational_guidance_grouped"] == "No formal policy/training"]
    u2, p2 = stats.mannwhitneyu(g_yes["Mean_Gap"], g_no["Mean_Gap"], alternative="two-sided")
    r2 = mann_whitney_rank_biserial(g_yes["Mean_Gap"].to_numpy(), g_no["Mean_Gap"].to_numpy())

    # H3
    order_tr = {"No training": 0, "Self-learning only": 1, "Occasional awareness session": 2, "Regular formal training": 3}
    rho3_impl, prho3_impl = stats.spearmanr(df["AI_ethics_training"].map(order_tr), df["Mean_Implementation"])
    rho3_gap, prho3_gap = stats.spearmanr(df["AI_ethics_training"].map(order_tr), df["Mean_Gap"])

    # H4
    dp_rc = df["Main_barrier_clean"].isin(["Delivery pressure & tight deadlines", "Financial & resource constraints"])
    u4, p4 = stats.mannwhitneyu(df.loc[dp_rc, "Mean_Gap"], df.loc[~dp_rc, "Mean_Gap"], alternative="two-sided")
    r4 = mann_whitney_rank_biserial(df.loc[dp_rc, "Mean_Gap"].to_numpy(), df.loc[~dp_rc, "Mean_Gap"].to_numpy())

    # Multivariable HC3 OLS (n=102)
    sub = df[(df["Organisational_guidance_grouped"] != "Uncertain (Don't know)") & (df["Organisation_type"] != "Startup")].copy()
    sub["Formal_Gov"] = (sub["Organisational_guidance_grouped"] == "Formal policy and/or training").astype(int)
    sub["Barrier_PressRes"] = sub["Main_barrier_clean"].isin(["Delivery pressure & tight deadlines", "Financial & resource constraints"]).astype(int)

    ols_gap = smf.ols(
        'Mean_Gap ~ Formal_Gov + C(AI_ethics_training, Treatment(reference="No training")) + '
        'C(Organisation_type, Treatment(reference="Enterprise/internal IT")) + Barrier_PressRes',
        data=sub,
    ).fit(cov_type="HC3")

    ols_impl = smf.ols(
        'Mean_Implementation ~ Formal_Gov + C(AI_ethics_training, Treatment(reference="No training")) + '
        'C(Organisation_type, Treatment(reference="Enterprise/internal IT")) + Barrier_PressRes',
        data=sub,
    ).fit(cov_type="HC3")

    # Robustness checks
    h_reg, p_reg = stats.kruskal(*[grp["Mean_Gap"] for _, grp in df.groupby("Survey_regime")])
    no_sl = df[~df["Flag_straightline_importance"]]

    def ols_dict(mod) -> dict[str, Any]:
        ci = mod.conf_int()
        terms = []
        for k in mod.params.index:
            terms.append(
                {
                    "term": k,
                    "coef": round(float(mod.params[k]), 4),
                    "se_hc3": round(float(mod.bse[k]), 4),
                    "z": round(float(mod.tvalues[k]), 3),
                    "p": float(f"{mod.pvalues[k]:.6g}"),
                    "ci95_low": round(float(ci.loc[k, 0]), 4),
                    "ci95_high": round(float(ci.loc[k, 1]), 4),
                }
            )
        return {
            "n": int(mod.nobs),
            "r2": round(float(mod.rsquared), 4),
            "adj_r2": round(float(mod.rsquared_adj), 4),
            "f_stat": round(float(mod.fvalue), 3),
            "f_p": float(f"{mod.f_pvalue:.6g}"),
            "terms": terms,
        }

    return {
        "h1_overall": {
            "n": int(len(df)),
            "importance_mean": round(float(imp_all.mean()), 3),
            "importance_sd": round(float(imp_all.std(ddof=1)), 3),
            "importance_median": round(float(np.median(imp_all)), 2),
            "implementation_mean": round(float(impl_all.mean()), 3),
            "implementation_sd": round(float(impl_all.std(ddof=1)), 3),
            "implementation_median": round(float(np.median(impl_all)), 2),
            "gap_mean": round(float(gap_all.mean()), 3),
            "gap_sd": round(float(gap_all.std(ddof=1)), 3),
            "gap_ci95": [round(ci_low, 3), round(ci_high, 3)],
            "gap_median": round(float(np.median(gap_all)), 2),
            "shapiro_w": round(float(sh_w), 4),
            "shapiro_p": float(f"{sh_p:.6g}"),
            "wilcoxon_w": round(float(w_h1), 2),
            "wilcoxon_p": float(f"{p_h1:.6g}"),
            "rank_biserial_r": round(float(rb_h1), 3),
            "paired_t": round(float(t_h1), 3),
            "paired_t_p": float(f"{tp_h1:.6g}"),
            "cohens_dz": round(dz_h1, 3),
            "pct_positive_gap": round(float((gap_all > 0).mean() * 100), 2),
        },
        "h2_governance": {
            "formal_n": int(len(g_yes)),
            "formal_gap_mean": round(float(g_yes["Mean_Gap"].mean()), 3),
            "formal_gap_sd": round(float(g_yes["Mean_Gap"].std(ddof=1)), 3),
            "formal_gap_median": round(float(g_yes["Mean_Gap"].median()), 2),
            "no_formal_n": int(len(g_no)),
            "no_formal_gap_mean": round(float(g_no["Mean_Gap"].mean()), 3),
            "no_formal_gap_sd": round(float(g_no["Mean_Gap"].std(ddof=1)), 3),
            "no_formal_gap_median": round(float(g_no["Mean_Gap"].median()), 2),
            "mann_whitney_u": round(float(u2), 2),
            "p": float(f"{p2:.6g}"),
            "rank_biserial_r": round(float(r2), 3),
        },
        "h3_training": {
            "spearman_rho_impl": round(float(rho3_impl), 3),
            "spearman_p_impl": float(f"{prho3_impl:.6g}"),
            "spearman_rho_gap": round(float(rho3_gap), 3),
            "spearman_p_gap": float(f"{prho3_gap:.6g}"),
        },
        "h4_barriers": {
            "press_res_n": int(dp_rc.sum()),
            "press_res_gap_mean": round(float(df.loc[dp_rc, "Mean_Gap"].mean()), 3),
            "press_res_gap_sd": round(float(df.loc[dp_rc, "Mean_Gap"].std(ddof=1)), 3),
            "press_res_gap_median": round(float(df.loc[dp_rc, "Mean_Gap"].median()), 2),
            "other_n": int((~dp_rc).sum()),
            "other_gap_mean": round(float(df.loc[~dp_rc, "Mean_Gap"].mean()), 3),
            "other_gap_sd": round(float(df.loc[~dp_rc, "Mean_Gap"].std(ddof=1)), 3),
            "other_gap_median": round(float(df.loc[~dp_rc, "Mean_Gap"].median()), 2),
            "mann_whitney_u": round(float(u4), 2),
            "p": float(f"{p4:.6g}"),
            "rank_biserial_r": round(float(r4), 3),
        },
        "ols_hc3_mean_gap": ols_dict(ols_gap),
        "ols_hc3_mean_implementation": ols_dict(ols_impl),
        "robustness": {
            "n115_overall_gap_mean": round(float(df115["Mean_Gap"].mean()), 3),
            "regime_kruskal_h": round(float(h_reg), 3),
            "regime_kruskal_p": round(float(p_reg), 4),
            "excl_ceiling_importance_n": int(len(no_sl)),
            "excl_ceiling_gap_mean": round(float(no_sl["Mean_Gap"].mean()), 3),
        },
    }


def main() -> None:
    setup_style()
    assets_dir = ROOT / "Manuscript_Assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(ROOT / "Results/02_Cleaned_Data/Survey_Cleaned.csv")
    df115 = pd.read_csv(ROOT / "Results/02_Cleaned_Data/Survey_Cleaned_With_Dup_Sensitivity.csv")
    imp_tbl = pd.read_csv(ROOT / "Results/07_Tables/table03_ethical_importance.csv")
    impl_tbl = pd.read_csv(ROOT / "Results/07_Tables/table04_ethical_implementation.csv")
    gap_tbl = pd.read_csv(ROOT / "Results/07_Tables/table05_importance_implementation_gap.csv")
    bar_tbl = pd.read_csv(ROOT / "Results/07_Tables/table08_barriers_analysis.csv")

    make_fig01(assets_dir)
    make_fig04(imp_tbl, impl_tbl, gap_tbl, assets_dir)
    make_fig05(gap_tbl, assets_dir)
    make_fig06(df, assets_dir)
    make_fig07(df, bar_tbl, assets_dir)

    verified = compute_verified_stats(df, df115)
    with open(assets_dir / "manuscript_verified_stats.json", "w", encoding="utf-8") as f:
        json.dump(verified, f, indent=2)

    print("Manuscript assets and verified stats generated successfully in Manuscript_Assets/.")


if __name__ == "__main__":
    main()
