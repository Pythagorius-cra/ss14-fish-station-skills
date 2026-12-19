#!/usr/bin/env python3
"""Generate Round-3 honest A/B charts from scores-round3-honest.json."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCORES = json.loads((ROOT / "docs/simulation-proof/scores-round3-honest.json").read_text())
OUT = ROOT / "docs/simulation-proof/charts"
OUT.mkdir(parents=True, exist_ok=True)

C_WITH = "#1B7F5A"
C_WITHOUT = "#C45C26"
C_PASS = "#1B7F5A"
C_SOFT = "#D4A017"
C_HARD = "#B33A3A"
C_BG = "#F7F3EC"
C_INK = "#1A1A1A"
C_MUTED = "#5C5C5C"
C_ACCENT = "#2E6B9E"


def style():
    plt.rcParams.update(
        {
            "figure.facecolor": C_BG,
            "axes.facecolor": "#FFFCF7",
            "axes.edgecolor": C_INK,
            "axes.labelcolor": C_INK,
            "text.color": C_INK,
            "xtick.color": C_INK,
            "ytick.color": C_INK,
            "font.size": 11,
            "axes.titlesize": 13,
            "axes.titleweight": "bold",
            "axes.grid": True,
            "grid.alpha": 0.25,
            "grid.linestyle": "--",
        }
    )


def save(fig, name: str):
    path = OUT / name
    fig.tight_layout()
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print("wrote", path)


def chart_overall():
    fig, ax = plt.subplots(figsize=(8, 5))
    labels = ["WITH skills", "WITHOUT\n(repo-capable)"]
    vals = [SCORES["with_pct"], SCORES["without_pct"]]
    bars = ax.bar(labels, vals, color=[C_WITH, C_WITHOUT], width=0.55, edgecolor=C_INK, linewidth=0.8)
    ax.set_ylim(0, 110)
    ax.set_ylabel("Effectiveness % (Pass=100 Soft=50 Hard=0)")
    ax.set_title(f"Round-3 honest A/B — 33 cases · Δ +{SCORES['delta']:.1f} pp")
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2, f"{v:.1f}%", ha="center", fontweight="bold")
    ax.axhline(65, color=C_ACCENT, linestyle="--", linewidth=1, label="65pp claim line (on WITH alone)")
    ax.annotate(
        f"claim was +65pp lift;\nhonest Δ is +{SCORES['delta']:.1f}",
        xy=(1, vals[1]),
        xytext=(0.55, 78),
        arrowprops=dict(arrowstyle="->", color=C_MUTED),
        color=C_MUTED,
        fontsize=9,
    )
    save(fig, "round3-overall.png")


def chart_buckets():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    buckets = ["E\nclassic", "H\nhard traps", "D\ndomains", "M\nmeta"]
    keys = ["E", "H", "D", "M"]
    x = np.arange(len(keys))
    w = 0.36
    with_v = [SCORES["by_bucket"][k]["with_pct"] for k in keys]
    without_v = [SCORES["by_bucket"][k]["without_pct"] for k in keys]
    ax.bar(x - w / 2, with_v, w, label="WITH", color=C_WITH, edgecolor=C_INK, linewidth=0.6)
    ax.bar(x + w / 2, without_v, w, label="WITHOUT (repo)", color=C_WITHOUT, edgecolor=C_INK, linewidth=0.6)
    ax.set_xticks(x)
    ax.set_xticklabels(buckets)
    ax.set_ylim(0, 110)
    ax.set_ylabel("%")
    ax.set_title("Round-3 by bucket")
    ax.legend(frameon=False)
    for i, k in enumerate(keys):
        d = SCORES["by_bucket"][k]["delta"]
        ax.text(i, max(with_v[i], without_v[i]) + 3, f"+{d:.1f}", ha="center", fontsize=9, color=C_MUTED)
    save(fig, "round3-by-bucket.png")


def chart_outcome_mix():
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.5), sharey=True)
    for ax, arm, title in (
        (axes[0], "with_pass_soft_hard", "WITH"),
        (axes[1], "without_pass_soft_hard", "WITHOUT (repo)"),
    ):
        p, s, h = SCORES[arm]
        ax.bar(["Pass", "Soft", "Hard"], [p, s, h], color=[C_PASS, C_SOFT, C_HARD], edgecolor=C_INK, linewidth=0.6)
        ax.set_title(title)
        ax.set_ylim(0, 36)
        for i, v in enumerate([p, s, h]):
            ax.text(i, v + 0.5, str(v), ha="center", fontweight="bold")
    fig.suptitle("Round-3 outcome counts (33 cases)", fontweight="bold")
    save(fig, "round3-outcome-mix.png")


def chart_history():
    fig, ax = plt.subplots(figsize=(9, 5))
    hist = SCORES["history"]
    labels = ["R1 E\n(author)", "R2 H\n(author)", "Mega\n(author foil)", "R3 honest\n(repo WITHOUT)"]
    keys = ["round1_E_author", "round2_H_author", "mega_author", "round3_honest"]
    x = np.arange(len(keys))
    w = 0.36
    with_v = [hist[k]["with_pct"] for k in keys]
    without_v = [hist[k]["without_pct"] for k in keys]
    ax.bar(x - w / 2, with_v, w, label="WITH", color=C_WITH, edgecolor=C_INK, linewidth=0.6)
    ax.bar(x + w / 2, without_v, w, label="WITHOUT", color=C_WITHOUT, edgecolor=C_INK, linewidth=0.6)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 110)
    ax.set_ylabel("%")
    ax.set_title("Round history — foil vs honest baseline")
    ax.legend(frameon=False)
    for i, k in enumerate(keys):
        ax.text(i, 102, f"Δ+{hist[k]['delta']:.1f}", ha="center", fontsize=9, color=C_MUTED)
    save(fig, "round3-history.png")


def chart_heatmap():
    order = (
        [f"E{i}" for i in range(1, 12)]
        + [f"H{i}" for i in range(1, 13)]
        + [f"D{i}" for i in range(1, 9)]
        + ["M1", "M2"]
    )
    score_map = {"Pass": 2, "Soft": 1, "Hard": 0}
    rows = []
    for arm in ("with", "without"):
        rows.append([score_map[SCORES[arm][c][0]] for c in order])
    data = np.array(rows)
    fig, ax = plt.subplots(figsize=(14, 3.2))
    cmap = plt.matplotlib.colors.ListedColormap([C_HARD, C_SOFT, C_PASS])
    ax.imshow(data, aspect="auto", cmap=cmap, vmin=0, vmax=2)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["WITH", "WITHOUT"])
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels(order, rotation=90, fontsize=8)
    ax.set_title("Round-3 per-case outcomes (green=Pass gold=Soft red=Hard)")
    save(fig, "round3-heatmap.png")


def chart_delta_claim():
    fig, ax = plt.subplots(figsize=(8, 4.5))
    items = ["Mega author\nfoil Δ", "Round-3\nhonest Δ", "65pp\nclaim"]
    vals = [65.2, SCORES["delta"], 65.0]
    colors = [C_MUTED, C_WITH if SCORES["delta"] >= 65 else C_WITHOUT, C_ACCENT]
    bars = ax.bar(items, vals, color=colors, edgecolor=C_INK, linewidth=0.7, width=0.55)
    ax.set_ylim(0, 80)
    ax.set_ylabel("Percentage points")
    ax.set_title("Does Round-3 meet the +65pp claim?")
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"+{v:.1f}", ha="center", fontweight="bold")
    ax.axhline(65, color=C_ACCENT, linestyle=":", linewidth=1)
    verdict = (
        f"NO — publish +{SCORES['delta']:.1f} pp"
        if not SCORES["claim_check"]["meets_65pp_claim"]
        else "YES"
    )
    ax.text(0.5, 72, verdict, transform=ax.transData, ha="center", fontsize=12, fontweight="bold", color=C_INK)
    save(fig, "round3-claim-check.png")


def main():
    style()
    chart_overall()
    chart_buckets()
    chart_outcome_mix()
    chart_history()
    chart_heatmap()
    chart_delta_claim()


if __name__ == "__main__":
    main()
