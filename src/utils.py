#!/usr/bin/env python3
"""
Shared utilities for the Ethical AI Use in Bangladeshi Software Production Systems pipeline.
"""

from __future__ import annotations

import csv
import hashlib
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats
import yaml


ROOT = Path(__file__).resolve().parent.parent


def load_config() -> dict[str, Any]:
    with open(ROOT / "config" / "analysis_config.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_variable_mapping() -> dict[str, Any]:
    with open(ROOT / "config" / "variable_mapping.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def df_to_markdown(df: pd.DataFrame) -> str:
    cols = [str(c) for c in df.columns]
    header = "| " + " | ".join(cols) + " |"
    sep = "| " + " | ".join(["---"] * len(cols)) + " |"
    lines = [header, sep]
    for _, row in df.iterrows():
        vals = [str(row[c]).replace("|", "\\|").replace("\n", " ") for c in df.columns]
        lines.append("| " + " | ".join(vals) + " |")
    return "\n".join(lines)


def read_survey_raw_repaired(path: Path) -> tuple[pd.DataFrame, list[dict[str, Any]]]:
    """
    Deterministically parses Survey_Raw.csv, repairing the known unquoted-comma
    defect in Organisational_guidance without modifying the source file.
    """
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))

    header = rows[0]
    expected_cols = len(header)
    parsed: list[list[str]] = []
    repairs: list[dict[str, Any]] = []

    for line_num, row in enumerate(rows[1:], start=2):
        if len(row) == expected_cols:
            parsed.append(row)
        elif len(row) == expected_cols + 1 and row[19] == "Yes" and row[20].startswith(" "):
            rejoined = row[19] + "," + row[20]
            parsed.append(row[:19] + [rejoined, row[21]])
            repairs.append(
                {
                    "line_number": line_num,
                    "Response_ID": row[0],
                    "raw_field_count": len(row),
                    "reconstructed_Organisational_guidance": rejoined,
                }
            )
        else:
            raise ValueError(
                f"Unexpected malformed row at line {line_num}: expected {expected_cols} fields, got {len(row)}"
            )

    df = pd.DataFrame(parsed, columns=header)
    df = df.replace(r"^\s*$", pd.NA, regex=True)
    return df, repairs


def holm_bonferroni(p_values: list[float]) -> list[float]:
    """Applies Holm-Bonferroni step-down correction to a list of p-values."""
    m = len(p_values)
    if m == 0:
        return []
    indexed = sorted(enumerate(p_values), key=lambda x: x[1])
    adjusted = [0.0] * m
    running_max = 0.0
    for rank, (orig_idx, p) in enumerate(indexed):
        adj = min(1.0, p * (m - rank))
        running_max = max(running_max, adj)
        adjusted[orig_idx] = running_max
    return adjusted


def bootstrap_mean_ci(
    values: np.ndarray, ci: float = 0.95, n_boot: int = 5000, seed: int = 42
) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    arr = np.asarray(values, dtype=float)
    arr = arr[~np.isnan(arr)]
    if len(arr) == 0:
        return (np.nan, np.nan)
    idx = rng.integers(0, len(arr), size=(n_boot, len(arr)))
    means = arr[idx].mean(axis=1)
    alpha = 1.0 - ci
    return (float(np.percentile(means, 100 * alpha / 2)), float(np.percentile(means, 100 * (1 - alpha / 2))))


def cronbach_alpha(df_items: pd.DataFrame) -> float:
    x = df_items.dropna().to_numpy(dtype=float)
    k = x.shape[1]
    if k < 2 or x.shape[0] < 2:
        return float("nan")
    item_vars = x.var(axis=0, ddof=1)
    total_var = x.sum(axis=1).var(ddof=1)
    if total_var == 0:
        return float("nan")
    return float((k / (k - 1)) * (1.0 - item_vars.sum() / total_var))


def rank_biserial_paired(diff: np.ndarray) -> float:
    """
    Matched-pairs rank-biserial correlation r = (W+ - W-) / (W+ + W-)
    computed on non-zero differences.
    """
    d = np.asarray(diff, dtype=float)
    d = d[(~np.isnan(d)) & (d != 0)]
    if len(d) == 0:
        return 0.0
    ranks = stats.rankdata(np.abs(d))
    w_pos = ranks[d > 0].sum()
    w_neg = ranks[d < 0].sum()
    return float((w_pos - w_neg) / (w_pos + w_neg))


def kruskal_epsilon_squared(h_stat: float, n: int, k: int) -> float:
    """Tomczak & Tomczak (2014) epsilon-squared effect size for Kruskal-Wallis."""
    if n <= k:
        return float("nan")
    return float(max(0.0, (h_stat - k + 1) / (n - k)))


def mann_whitney_rank_biserial(x: np.ndarray, y: np.ndarray) -> float:
    """Rank-biserial correlation for two independent samples: r = 1 - 2U/(n1*n2)."""
    u_stat, _ = stats.mannwhitneyu(x, y, alternative="two-sided")
    n1, n2 = len(x), len(y)
    if n1 == 0 or n2 == 0:
        return float("nan")
    # Signed r: positive when x tends to be larger than y
    return float((2.0 * u_stat) / (n1 * n2) - 1.0)


def cramers_v(contingency: pd.DataFrame) -> float:
    chi2, _, _, _ = stats.chi2_contingency(contingency)
    n = contingency.to_numpy().sum()
    r, k = contingency.shape
    denom = min(r - 1, k - 1)
    if n == 0 or denom <= 0:
        return float("nan")
    return float(np.sqrt(chi2 / (n * denom)))
