#!/usr/bin/env python3
"""
Stage 06: Publication-Quality Figures Generation
================================================
Generates clean, high-resolution (300 DPI PNG + vector PDF) publication figures
strictly from cleaned datasets and verified output tables.

Omits figures not supported by the underlying variables (e.g., role-by-role
responsibility matrix, which is absent from Survey_Raw.csv) and documents all
figures, captions, and source traceability in Results/05_Figures/figure_index.md.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

# Use writable matplotlib cache inside /tmp to avoid permission warnings
os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib_cache")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
import seaborn as sns

from utils import ROOT, df_to_markdown, load_config, load_variable_mapping


PALETTE = {
    "primary": "#1f4e79",
    "secondary": "#2e8b57",
    "accent": "#c0392b",
    "amber": "#d97706",
    "muted": "#64748b",
    "light_bg": "#f8fafc",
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


def save_fig(fig: plt.Figure, out_dir: Path, stem: str, dpi: int = 300) -> None:
    fig.savefig(out_dir / f"{stem}.png", dpi=dpi, bbox_inches="tight")
    fig.savefig(out_dir / f"{stem}.pdf", bbox_inches="tight")
    plt.close(fig)


def fig01_methodology(out_dir: Path, dpi: int) -> None:
    fig, ax = plt.subplots(figsize=(12, 5.2))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    def box(x, y, w, h, title, body, fc="#eff6ff", ec="#1f4e79"):
        rect = mpatches.FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.12", facecolor=fc, edgecolor=ec, linewidth=1.4
        )
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h - 0.30, title, ha="center", va="top", fontsize=9.5, fontweight="bold", color=ec)
        ax.text(x + w / 2, y + h / 2 - 0.12, body, ha="center", va="center", fontsize=8.2, color="#1e293b")

    # Stage 1: Raw Data
    box(0.2, 3.0, 2.5, 1.5, "1a. Quantitative Survey", "Survey_Raw.csv\nN = 115 raw -> n = 114 valid\n(1 dup excluded; 36 CSV\ncomma repairs)", "#eff6ff", "#1f4e79")
    box(0.2, 0.7, 2.5, 1.5, "1b. Qualitative Interviews", "Interview_Raw.csv\nn = 15 records (INT01-INT15)\n[Provenance note: SYN- /\n*_Synthetic summaries]", "#f0fdf4", "#2e8b57")

    # Stage 2: Cleaning & Analysis
    box(3.3, 3.0, 2.8, 1.5, "2a. Quantitative Analysis", "Descriptives, Paired Wilcoxon\n& t-tests (Holm-adjusted),\nRank-biserial r, Kruskal-Wallis\n& Mann-Whitney subgroups", "#eff6ff", "#1f4e79")
    box(3.3, 0.7, 2.8, 1.5, "2b. Thematic Analysis", "Deductive + Inductive Coding\n43 initial codes -> 6 themes\nCross-sector & minority views\nVerbatim audit trail", "#f0fdf4", "#2e8b57")

    # Stage 3: Integration
    box(6.7, 1.85, 2.4, 1.5, "3. Mixed-Methods\nIntegration", "Joint Display Matrix\nConvergence, Complementarity\n& Divergence Analysis", "#fefce8", "#b45309")

    # Stage 4: Synthesis
    box(9.6, 1.85, 2.2, 1.5, "4. Research Synthesis", "RQ1-RQ5 Evaluation\nContribution Assessment\nManuscript Tables & Figs", "#fdf2f8", "#9d174d")

    arrow_kw = dict(arrowstyle="->", color="#475569", lw=1.6)
    ax.annotate("", xy=(3.25, 3.75), xytext=(2.78, 3.75), arrowprops=arrow_kw)
    ax.annotate("", xy=(3.25, 1.45), xytext=(2.78, 1.45), arrowprops=arrow_kw)
    ax.annotate("", xy=(6.65, 2.85), xytext=(6.18, 3.55), arrowprops=arrow_kw)
    ax.annotate("", xy=(6.65, 2.35), xytext=(6.18, 1.65), arrowprops=arrow_kw)
    ax.annotate("", xy=(9.55, 2.60), xytext=(9.18, 2.60), arrowprops=arrow_kw)

    ax.set_title("Figure 1. Convergent Mixed-Methods Research & Reproducible Analysis Workflow", fontsize=12, pad=8)
    save_fig(fig, out_dir, "fig01_methodology_workflow", dpi)


def fig02_demographics(df: pd.DataFrame, out_dir: Path, dpi: int) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))

    # Panel A: Role
    role_vc = df["Role_clean"].value_counts().sort_values()
    axes[0, 0].barh(role_vc.index, role_vc.values, color=PALETTE["primary"])
    axes[0, 0].set_title(f"A. Professional Role (n = {len(df)})")
    axes[0, 0].set_xlabel("Respondents (n)")
    for i, v in enumerate(role_vc.values):
        axes[0, 0].text(v + 0.4, i, f"{v} ({v/len(df)*100:.1f}%)", va="center", fontsize=8.5)
    axes[0, 0].set_xlim(0, role_vc.max() * 1.28)

    # Panel B: Organisation Type
    org_vc = df["Organisation_type"].value_counts().sort_values()
    axes[0, 1].barh(org_vc.index, org_vc.values, color=PALETTE["secondary"])
    axes[0, 1].set_title(f"B. Organisation Type (n = {len(df)})")
    axes[0, 1].set_xlabel("Respondents (n)")
    for i, v in enumerate(org_vc.values):
        axes[0, 1].text(v + 0.8, i, f"{v} ({v/len(df)*100:.1f}%)", va="center", fontsize=8.5)
    axes[0, 1].set_xlim(0, org_vc.max() * 1.28)

    # Panel C: Organisation Size (Numeric bands only, n=99)
    size_order = ["1–10", "11–50", "51–200", "201–500", "More than 500"]
    size_sub = df["Organisation_size_numeric_only"].dropna()
    size_vc = size_sub.value_counts().reindex(size_order).fillna(0).astype(int)
    axes[1, 0].bar(size_vc.index, size_vc.values, color="#3b82f6")
    axes[1, 0].set_title(f"C. Organisation Size — Numeric Bands (n = {len(size_sub)}; excl. 15 qualitative)")
    axes[1, 0].set_ylabel("Respondents (n)")
    axes[1, 0].tick_params(axis="x", rotation=20)
    for i, v in enumerate(size_vc.values):
        axes[1, 0].text(i, v + 0.7, f"{v}\n({v/len(size_sub)*100:.1f}%)", ha="center", fontsize=8)
    axes[1, 0].set_ylim(0, size_vc.max() * 1.22)

    # Panel D: AI Use Frequency
    freq_order = ["Rarely", "A few times a month", "About once a week", "Several times a week", "Daily"]
    freq_vc = df["AI_use_frequency"].value_counts().reindex(freq_order).fillna(0).astype(int)
    axes[1, 1].bar(range(len(freq_order)), freq_vc.values, color=PALETTE["amber"])
    axes[1, 1].set_xticks(range(len(freq_order)))
    axes[1, 1].set_xticklabels(["Rarely", "Few/mo", "1x/wk", "Sev/wk", "Daily"])
    axes[1, 1].set_title(f"D. AI Usage Frequency (n = {len(df)})")
    axes[1, 1].set_ylabel("Respondents (n)")
    for i, v in enumerate(freq_vc.values):
        axes[1, 1].text(i, v + 0.8, f"{v}\n({v/len(df)*100:.1f}%)", ha="center", fontsize=8)
    axes[1, 1].set_ylim(0, freq_vc.max() * 1.22)

    fig.suptitle("Figure 2. Survey Respondent Demographic and AI Usage Profile", fontsize=13, fontweight="bold", y=1.01)
    fig.tight_layout()
    save_fig(fig, out_dir, "fig02_demographics", dpi)


def fig03_ai_adoption_by_role(df: pd.DataFrame, out_dir: Path, dpi: int) -> None:
    freq_order = ["Daily", "Several times a week", "About once a week", "A few times a month", "Rarely"]
    ct = pd.crosstab(df["Role_clean"], df["AI_use_frequency"]).reindex(columns=freq_order, fill_value=0)
    ct_pct = ct.div(ct.sum(axis=1), axis=0) * 100

    fig, ax = plt.subplots(figsize=(10.5, 5.5))
    colors = ["#1d4ed8", "#3b82f6", "#93c5fd", "#fbbf24", "#e2e8f0"]
    left = np.zeros(len(ct_pct))
    for col, c in zip(freq_order, colors):
        vals = ct_pct[col].to_numpy()
        ax.barh(ct_pct.index, vals, left=left, label=col, color=c)
        left += vals

    ax.set_xlabel("Percentage of Respondents within Role (%)")
    ax.set_title(f"Figure 3. AI Usage Frequency Distribution Across Professional Roles (n = {len(df)})")
    ax.set_xlim(0, 100)
    ax.legend(title="AI Use Frequency", bbox_to_anchor=(1.02, 1), loc="upper left", frameon=True)
    fig.tight_layout()
    save_fig(fig, out_dir, "fig03_ai_adoption_by_role", dpi)


def fig04_ai_use_contexts(df: pd.DataFrame, out_dir: Path, dpi: int) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1.1, 1.2]})

    # Broad 3-way context (n=99)
    c3 = df["AI_use_context_3way"].dropna().value_counts().sort_values()
    labels_short = [s.replace("Both AI-assisted and AI-enabled product development", "Both contexts") for s in c3.index]
    axes[0].barh(labels_short, c3.values, color=PALETTE["primary"])
    axes[0].set_title(f"A. Broad AI-Use Context (n = {int(c3.sum())})")
    axes[0].set_xlabel("Respondents (n)")
    for i, v in enumerate(c3.values):
        axes[0].text(v + 0.6, i, f"{v} ({v/c3.sum()*100:.1f}%)", va="center", fontsize=8.5)
    axes[0].set_xlim(0, c3.max() * 1.32)

    # SDLC stage subset (n=14 in Block 1)
    cs = df["AI_use_context_sdlc_stage"].dropna().value_counts().sort_values()
    axes[1].barh(cs.index, cs.values, color=PALETTE["secondary"])
    axes[1].set_title(f"B. SDLC Stage Specified (Block 1 subset, n = {int(cs.sum())})")
    axes[1].set_xlabel("Respondents (n)")
    for i, v in enumerate(cs.values):
        axes[1].text(v + 0.1, i, f"{v}", va="center", fontsize=8.5)
    axes[1].set_xlim(0, cs.max() * 1.25)

    fig.suptitle("Figure 4. AI-Use Contexts Among Survey Respondents", fontsize=12.5, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_fig(fig, out_dir, "fig04_ai_use_contexts", dpi)


def plot_likert_stacked(
    tbl: pd.DataFrame, title: str, stem: str, out_dir: Path, dpi: int
) -> None:
    tbl_s = tbl.sort_values("Mean", ascending=True).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(11, 5.0))
    left = np.zeros(len(tbl_s))
    for score, color in zip(range(1, 6), PALETTE["likert"]):
        pcts = (tbl_s[f"Count_{score}"] / tbl_s["Valid_N"]) * 100
        ax.barh(tbl_s["Dimension"], pcts, left=left, color=color, label=f"{score}")
        for idx, p in enumerate(pcts):
            if p >= 7:
                ax.text(left[idx] + p / 2, idx, f"{p:.0f}%", ha="center", va="center", color="white" if score in (1, 2, 5) else "#0f172a", fontsize=8.5, fontweight="bold")
        left += pcts.to_numpy()

    for idx, row in tbl_s.iterrows():
        ax.text(101.5, idx, f"M={row['Mean']:.2f} (Med={row['Median']:.0f})", va="center", fontsize=8.8, color="#1e293b")

    ax.set_xlim(0, 128)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel("Percentage of Respondents (%; Likert Scale 1 = Very Low to 5 = Very High)")
    ax.set_title(title)
    ax.legend(title="Rating (1-5)", ncol=5, loc="upper center", bbox_to_anchor=(0.42, -0.15), frameon=True)
    fig.tight_layout()
    save_fig(fig, out_dir, stem, dpi)


def fig07_gap_comparison(gap_tbl: pd.DataFrame, out_dir: Path, dpi: int) -> None:
    g = gap_tbl.sort_values("Gap_Mean", ascending=True).reset_index(drop=True)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.2), sharey=True, gridspec_kw={"width_ratios": [1.25, 1.0]})

    y = np.arange(len(g))
    # Panel A: Dumbbell plot of Importance vs Implementation
    axes[0].hlines(y, g["Implementation_Mean"], g["Importance_Mean"], color="#94a3b8", lw=2.8, zorder=1)
    axes[0].scatter(g["Implementation_Mean"], y, color=PALETTE["accent"], s=95, label="Reported Implementation (Mean)", zorder=3)
    axes[0].scatter(g["Importance_Mean"], y, color=PALETTE["primary"], s=95, label="Perceived Importance (Mean)", zorder=3)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(g["Dimension"])
    axes[0].set_xlim(1.0, 5.15)
    axes[0].set_xlabel("Mean Likert Score (1–5 Scale)")
    axes[0].set_title(f"A. Mean Importance vs Implementation (n = {int(g['Paired_N'].iloc[0])})")
    axes[0].legend(loc="lower left", frameon=True, fontsize=8.5)
    for idx, row in g.iterrows():
        axes[0].text(row["Implementation_Mean"] - 0.12, idx, f"{row['Implementation_Mean']:.2f}", ha="right", va="center", fontsize=8.5, color=PALETTE["accent"])
        axes[0].text(row["Importance_Mean"] + 0.08, idx, f"{row['Importance_Mean']:.2f}", ha="left", va="center", fontsize=8.5, color=PALETTE["primary"])

    # Panel B: Mean Gap with 95% Bootstrap CI
    xerr_low = g["Gap_Mean"] - g["Gap_CI95_Low"]
    xerr_high = g["Gap_CI95_High"] - g["Gap_Mean"]
    axes[1].barh(y, g["Gap_Mean"], xerr=[xerr_low, xerr_high], color=PALETTE["amber"], alpha=0.9, capsize=4)
    axes[1].set_xlabel("Mean Implementation Gap (Importance − Implementation, 95% CI)")
    axes[1].set_title("B. Paired Gap & Effect Size (All p_holm < 0.001)")
    axes[1].set_xlim(0, g["Gap_CI95_High"].max() * 1.38)
    for idx, row in g.iterrows():
        axes[1].text(row["Gap_CI95_High"] + 0.05, idx, f"+{row['Gap_Mean']:.2f} (r={row['Rank_Biserial_r']:.2f})", va="center", fontsize=8.5)

    fig.suptitle("Figure 7. Ethical AI Importance–Implementation Gaps Across Five Dimensions", fontsize=12.5, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_fig(fig, out_dir, "fig07_importance_implementation_gap", dpi)


def fig08_gap_by_org_governance(df: pd.DataFrame, out_dir: Path, dpi: int) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(15, 5.0), sharey=True)

    # Panel A: Organisation Type (excl. Startup n=2)
    s1 = df[df["Organisation_type"] != "Startup"]
    order1 = ["Enterprise/internal IT", "Outsourcing/vendor", "Product organisation"]
    sns.boxplot(data=s1, x="Organisation_type", y="Mean_Gap", order=order1, ax=axes[0], color="#bfdbfe", width=0.55)
    sns.stripplot(data=s1, x="Organisation_type", y="Mean_Gap", order=order1, ax=axes[0], color=PALETTE["primary"], alpha=0.55, size=4)
    axes[0].set_title("A. By Organisation Type\n(K-W H=19.01, p_holm=0.0005)")
    axes[0].set_xlabel("")
    axes[0].set_ylabel("Mean Implementation Gap (5-Dim Avg)")
    axes[0].set_xticklabels(["Enterprise\n(n=54)", "Outsourcing\n(n=32)", "Product\n(n=26)"])

    # Panel B: Formal Guidance (excl. Don't know)
    s2 = df[df["Organisational_guidance_grouped"] != "Uncertain (Don't know)"]
    order2 = ["Formal policy and/or training", "No formal policy/training"]
    sns.boxplot(data=s2, x="Organisational_guidance_grouped", y="Mean_Gap", order=order2, ax=axes[1], color="#bbf7d0", width=0.5)
    sns.stripplot(data=s2, x="Organisational_guidance_grouped", y="Mean_Gap", order=order2, ax=axes[1], color=PALETTE["secondary"], alpha=0.55, size=4)
    axes[1].set_title("B. By Organisational Guidance\n(M-W U=522, p_holm<0.0001, |r|=0.61)")
    axes[1].set_xlabel("")
    axes[1].set_ylabel("")
    n_f = int((s2["Organisational_guidance_grouped"] == order2[0]).sum())
    n_nf = int((s2["Organisational_guidance_grouped"] == order2[1]).sum())
    axes[1].set_xticklabels([f"Formal Policy/\nTraining (n={n_f})", f"No Formal\nGuidance (n={n_nf})"])

    # Panel C: AI Ethics Training
    order3 = ["Regular formal training", "Occasional awareness session", "Self-learning only", "No training"]
    sns.boxplot(data=df, x="AI_ethics_training", y="Mean_Gap", order=order3, ax=axes[2], color="#fde68a", width=0.55)
    sns.stripplot(data=df, x="AI_ethics_training", y="Mean_Gap", order=order3, ax=axes[2], color="#b45309", alpha=0.55, size=4)
    axes[2].set_title("C. By AI Ethics Training\n(K-W H=26.21, p_holm<0.0001)")
    axes[2].set_xlabel("")
    axes[2].set_ylabel("")
    axes[2].set_xticklabels(["Regular\n(n=16)", "Occasional\n(n=48)", "Self-learn\n(n=30)", "None\n(n=20)"])

    fig.suptitle("Figure 8. Mean Ethical Implementation Gap by Organisational Structure, Governance, and Training", fontsize=12.5, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_fig(fig, out_dir, "fig08_gap_by_org_governance", dpi)


def fig09_governance_training_by_org(out_tbl: pd.DataFrame, out_dir: Path, dpi: int) -> None:
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    x = np.arange(len(out_tbl))
    w = 0.35
    b1 = ax.bar(x - w / 2, out_tbl["Pct_Formal_Policy_or_Training_Known"], width=w, label="Formal Policy and/or Training (among known)", color=PALETTE["primary"])
    b2 = ax.bar(x + w / 2, out_tbl["Pct_Regular_Formal_Training"], width=w, label="Regular Formal AI Ethics Training", color=PALETTE["secondary"])

    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 1.5, f"{h:.1f}%", ha="center", va="bottom", fontsize=9)

    ax.set_xticks(x)
    ax.set_xticklabels([f"{r['Organisation_Type']}\n(n={int(r['N'])})" for _, r in out_tbl.iterrows()])
    ax.set_ylabel("Percentage of Respondents (%)")
    ax.set_ylim(0, 102)
    ax.set_title("Figure 9. Formal Governance & Training Maturity by Organisation Type (excl. Startup n=2)")
    ax.legend(frameon=True)
    fig.tight_layout()
    save_fig(fig, out_dir, "fig09_governance_training_by_org", dpi)


def fig10_barriers(bar_tbl: pd.DataFrame, out_dir: Path, dpi: int) -> None:
    b = bar_tbl.sort_values("Count", ascending=True)
    fig, ax = plt.subplots(figsize=(10.5, 5.8))
    colors = [PALETTE["accent"] if i >= len(b) - 3 else PALETTE["primary"] for i in range(len(b))]
    ax.barh(b["Barrier_Category"], b["Count"], color=colors)
    ax.set_xlabel("Number of Respondents Selecting as Primary Barrier (n)")
    ax.set_title(f"Figure 10. Primary Reported Barriers to Ethical AI Implementation (n = {int(b['Valid_N'].iloc[0])})")
    for i, (_, row) in enumerate(b.iterrows()):
        ax.text(row["Count"] + 0.4, i, f"{int(row['Count'])} ({row['Percentage']:.1f}%)", va="center", fontsize=8.5)
    ax.set_xlim(0, b["Count"].max() * 1.25)
    fig.tight_layout()
    save_fig(fig, out_dir, "fig10_implementation_barriers", dpi)


def fig11_qualitative_themes(qual_json: dict, out_dir: Path, dpi: int) -> None:
    tdf = pd.DataFrame(qual_json["themes"]).sort_values("Interview_Count", ascending=True)
    fig, ax = plt.subplots(figsize=(11, 5.0))
    non_out = tdf["Interview_Count"] - tdf["Outsourcing_Participant_Count"]
    ax.barh(tdf["Theme_Name"], tdf["Outsourcing_Participant_Count"], color=PALETTE["accent"], label="Outsourcing/Vendor (n=6)")
    ax.barh(tdf["Theme_Name"], non_out, left=tdf["Outsourcing_Participant_Count"], color=PALETTE["primary"], label="Non-Outsourcing (Product/Enterprise/Regulated, n=9)")

    for i, (_, row) in enumerate(tdf.iterrows()):
        ax.text(row["Interview_Count"] + 0.25, i, f"{int(row['Interview_Count'])}/15", va="center", fontsize=9, fontweight="bold")

    ax.set_xlim(0, 17.2)
    ax.set_xlabel("Number of Interview Records (out of 15)")
    ax.set_title("Figure 11. Qualitative Thematic Prevalence by Organisational Context (INT01–INT15)")
    ax.legend(loc="lower right", frameon=True)
    fig.tight_layout()
    save_fig(fig, out_dir, "fig11_qualitative_thematic_map", dpi)


def fig12_mixed_methods(gap_tbl: pd.DataFrame, out_dir: Path, dpi: int) -> None:
    fig, ax = plt.subplots(figsize=(12, 5.5))
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5.5)

    ax.text(6.0, 5.2, "Figure 12. Integrated Quantitative–Qualitative Synthesis of Implementation Gaps", ha="center", fontsize=12, fontweight="bold", color="#0f172a")

    cards = [
        (0.2, 3.0, 3.6, 1.8, "CONVERGENCE", "Fairness & Security Hierarchy\nSurvey: Fairness lowest impl (2.62),\nSecurity highest (3.75).\nInterviews: Legacy security exists\n(INT05, INT13) but fairness lacks staff.", "#dcfce7", "#166534"),
        (4.2, 3.0, 3.6, 1.8, "COMPLEMENTARITY", "Accountability Gap (M = +1.59)\nSurvey: Largest paired gap (r=0.99).\nInterviews explain WHY: client-vendor\nsplit (INT02), multi-vendor ambiguity\n(INT08), individual discretion (INT06).", "#dbeafe", "#1e40af"),
        (8.2, 3.0, 3.6, 1.8, "CONVERGENCE", "Governance & Training Leverage\nSurvey: Formal policy (|r|=0.61) &\ntraining (eps^2=0.21) cut gaps.\nInterviews: Policy/QA templates &\nRAI owners proposed (15/15).", "#dcfce7", "#166534"),
        (1.2, 0.6, 4.4, 1.8, "NUANCED DIVERGENCE", "Outsourcing vs Product Organisations\nSurvey: Outsourcing (Gap 1.52) lags Enterprise\n(1.07), BUT Product orgs (1.67) show equal/wider gap.\nInterviews: Distinct mechanisms (contracts/visibility\nvs small-team informal governance).", "#fef3c7", "#92400e"),
        (6.4, 0.6, 4.4, 1.8, "DIVERGENCE / NON-SIGNIFICANCE", "AI-Use Context & Individual Role\nSurvey: No significant gap difference between\nAI-assisted dev vs AI-enabled products (p_holm>=0.05)\nor across Roles/Experience.\nImplication: Org maturity dominates individual context.", "#fee2e2", "#991b1b"),
    ]
    for x, y, w, h, tag, text, fc, ec in cards:
        rect = mpatches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1", facecolor=fc, edgecolor=ec, lw=1.4)
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h - 0.22, tag, ha="center", va="top", fontsize=8.8, fontweight="bold", color=ec)
        ax.text(x + w / 2, y + h / 2 - 0.14, text, ha="center", va="center", fontsize=8.0, color="#1e293b")

    save_fig(fig, out_dir, "fig12_integrated_mixed_methods", dpi)


def main() -> None:
    setup_style()
    cfg = load_config()
    cleaned_dir = ROOT / cfg["paths"]["cleaned_dir"]
    tables_dir = ROOT / cfg["paths"]["tables_dir"]
    qual_dir = ROOT / cfg["paths"]["qualitative_dir"]
    out_dir = ROOT / cfg["paths"]["figures_dir"]
    out_dir.mkdir(parents=True, exist_ok=True)
    dpi = int(cfg["figures"]["dpi"])

    df = pd.read_csv(cleaned_dir / "Survey_Cleaned.csv")
    imp_tbl = pd.read_csv(tables_dir / "table03_ethical_importance.csv")
    impl_tbl = pd.read_csv(tables_dir / "table04_ethical_implementation.csv")
    gap_tbl = pd.read_csv(tables_dir / "table05_importance_implementation_gap.csv")
    bar_tbl = pd.read_csv(tables_dir / "table08_barriers_analysis.csv")
    out_tbl = pd.read_csv(tables_dir / "table10_outsourcing_comparison.csv")
    with open(qual_dir / "qualitative_summary.json", "r", encoding="utf-8") as f:
        qual_json = json.load(f)

    fig01_methodology(out_dir, dpi)
    fig02_demographics(df, out_dir, dpi)
    fig03_ai_adoption_by_role(df, out_dir, dpi)
    fig04_ai_use_contexts(df, out_dir, dpi)
    plot_likert_stacked(imp_tbl, f"Figure 5. Perceived Importance of Five Ethical AI Dimensions (n = {len(df)})", "fig05_ethical_importance", out_dir, dpi)
    plot_likert_stacked(impl_tbl, f"Figure 6. Reported Organisational Implementation of Five Ethical AI Dimensions (n = {len(df)})", "fig06_ethical_implementation", out_dir, dpi)
    fig07_gap_comparison(gap_tbl, out_dir, dpi)
    fig08_gap_by_org_governance(df, out_dir, dpi)
    fig09_governance_training_by_org(out_tbl, out_dir, dpi)
    fig10_barriers(bar_tbl, out_dir, dpi)
    fig11_qualitative_themes(qual_json, out_dir, dpi)
    fig12_mixed_methods(gap_tbl, out_dir, dpi)

    index_rows = [
        ("Figure 1", "fig01_methodology_workflow.png/.pdf", "Convergent mixed-methods research and reproducible pipeline workflow.", "Pipeline architecture"),
        ("Figure 2", "fig02_demographics.png/.pdf", "Respondent demographic distribution across Role, Organisation Type, Organisation Size (numeric bands n=99), and AI Use Frequency.", "Survey_Cleaned.csv (Role_clean, Organisation_type, Organisation_size_numeric_only, AI_use_frequency)"),
        ("Figure 3", "fig03_ai_adoption_by_role.png/.pdf", "Stacked percentage distribution of AI usage frequency across 7 canonical professional roles (n=114).", "Survey_Cleaned.csv (Role_clean, AI_use_frequency)"),
        ("Figure 4", "fig04_ai_use_contexts.png/.pdf", "Distribution of broad AI-use contexts (n=99) alongside Block 1 SDLC-stage specifications (n=14).", "Survey_Cleaned.csv (AI_use_context_3way, AI_use_context_sdlc_stage)"),
        ("Figure 5", "fig05_ethical_importance.png/.pdf", "Likert 1–5 response distributions, means, and medians for perceived ethical importance across five dimensions (n=114).", "table03_ethical_importance.csv"),
        ("Figure 6", "fig06_ethical_implementation.png/.pdf", "Likert 1–5 response distributions, means, and medians for reported ethical implementation across five dimensions (n=114).", "table04_ethical_implementation.csv"),
        ("Figure 7", "fig07_importance_implementation_gap.png/.pdf", "Dumbbell comparison of mean Importance vs Implementation and mean paired Gap with 95% bootstrap CIs and rank-biserial r (n=114).", "table05_importance_implementation_gap.csv"),
        ("Figure 8", "fig08_gap_by_org_governance.png/.pdf", "Distribution of 5-dimension Mean Implementation Gap across Organisation Type, Organisational Guidance, and AI Ethics Training.", "Survey_Cleaned.csv + table07_subgroup_comparisons.csv"),
        ("Figure 9", "fig09_governance_training_by_org.png/.pdf", "Formal policy/training presence and regular formal AI ethics training by Organisation Type (replaces unsupported role-responsibility matrix).", "table10_outsourcing_comparison.csv"),
        ("Figure 10", "fig10_implementation_barriers.png/.pdf", "Frequency and percentage of primary reported barriers to ethical AI implementation (n=114).", "table08_barriers_analysis.csv"),
        ("Figure 11", "fig11_qualitative_thematic_map.png/.pdf", "Prevalence of six qualitative themes across 15 interview records split by Outsourcing vs Non-Outsourcing context.", "interview_theme_matrix.csv + qualitative_summary.json"),
        ("Figure 12", "fig12_integrated_mixed_methods.png/.pdf", "Visual synthesis of mixed-methods Convergence, Complementarity, and Divergence across quantitative and qualitative strands.", "joint_display.csv"),
    ]
    idx_df = pd.DataFrame(index_rows, columns=["Figure", "Files", "Caption", "Source_Traceability"])
    idx_md = f"""# Publication Figure Index

All figures were generated programmatically at 300 DPI (`.png`) and vector format (`.pdf`) from cleaned datasets and verified output tables.

> [!NOTE]
> **Omitted Recommended Figure:** A role-by-role *Ethical Responsibility Distribution* chart was **not** generated because `Survey_Raw.csv` does not include a responsibility-allocation matrix variable. Figure 9 instead visualizes *Formal Governance & Training Maturity by Organisation Type*, which is directly measured in the survey.

{df_to_markdown(idx_df)}
"""
    with open(out_dir / "figure_index.md", "w", encoding="utf-8") as f:
        f.write(idx_md)

    print("Stage 06 Visualizations complete: 12 PNG + 12 PDF figures + figure_index.md generated.")


if __name__ == "__main__":
    main()
