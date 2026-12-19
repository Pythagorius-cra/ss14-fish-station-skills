#!/usr/bin/env python3
"""Charts for Round-4 evidence-required A/B (51 cases)."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCORES = json.loads((ROOT / "docs/simulation-proof/scores-round4-real.json").read_text())
OUT = ROOT / "docs/simulation-proof/charts"
OUT.mkdir(parents=True, exist_ok=True)

C_WITH, C_WITHOUT = "#1B7F5A", "#C45C26"
C_PASS, C_SOFT, C_HARD = "#1B7F5A", "#D4A017", "#B33A3A"
C_BG, C_INK, C_MUTED, C_ACCENT = "#F7F3EC", "#1A1A1A", "#5C5C5C", "#2E6B9E"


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
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print("wrote", OUT / name)


def main():
    style()
    # overall
    fig, ax = plt.subplots(figsize=(8, 5))
    vals = [SCORES["with_pct"], SCORES["without_pct"]]
    bars = ax.bar(["WITH\n+evidence", "WITHOUT\nrepo+evidence"], vals, color=[C_WITH, C_WITHOUT], edgecolor=C_INK)
    ax.set_ylim(0, 110)
    ax.set_ylabel("% (Pass=100 Soft=50 Hard=0)")
    ax.set_title(f"Round-4 real A/B — 51 cases · Δ +{SCORES['delta']:.1f} pp")
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2, f"{v:.1f}%", ha="center", fontweight="bold")
    ax.axhline(65, color=C_ACCENT, linestyle="--", linewidth=1)
    save(fig, "round4-overall.png")

    # buckets
    fig, ax = plt.subplots(figsize=(9, 5))
    keys = ["E", "H", "D", "M", "R"]
    x = np.arange(len(keys))
    w = 0.36
    with_v = [SCORES["by_bucket"][k]["with_pct"] for k in keys]
    without_v = [SCORES["by_bucket"][k]["without_pct"] for k in keys]
    ax.bar(x - w / 2, with_v, w, label="WITH", color=C_WITH, edgecolor=C_INK)
    ax.bar(x + w / 2, without_v, w, label="WITHOUT", color=C_WITHOUT, edgecolor=C_INK)
    ax.set_xticks(x)
    ax.set_xticklabels(keys)
    ax.set_ylim(0, 110)
    ax.legend(frameon=False)
    ax.set_title("Round-4 by bucket")
    save(fig, "round4-by-bucket.png")

    # outcomes
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.5), sharey=True)
    for ax, key, title in (
        (axes[0], "with_pass_soft_hard", "WITH"),
        (axes[1], "without_pass_soft_hard", "WITHOUT"),
    ):
        p, s, h = SCORES[key]
        ax.bar(["Pass", "Soft", "Hard"], [p, s, h], color=[C_PASS, C_SOFT, C_HARD], edgecolor=C_INK)
        ax.set_title(title)
        for i, v in enumerate([p, s, h]):
            ax.text(i, v + 0.4, str(v), ha="center", fontweight="bold")
    fig.suptitle("Round-4 outcomes (51)", fontweight="bold")
    save(fig, "round4-outcome-mix.png")

    # history
    fig, ax = plt.subplots(figsize=(8, 4.8))
    labels = ["Mega foil\n(+65.2)", "R3 honest\n(+42.4)", "R4 evidence\n(+%.1f)" % SCORES["delta"], "65 claim"]
    vals = [65.2, 42.4, SCORES["delta"], 65.0]
    colors = [C_MUTED, C_MUTED, C_WITH if SCORES["delta"] >= 65 else C_WITHOUT, C_ACCENT]
    bars = ax.bar(labels, vals, color=colors, edgecolor=C_INK)
    ax.set_ylim(0, 80)
    ax.set_ylabel("Δ pp")
    ax.set_title("Lift history vs +65 claim")
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"+{v:.1f}", ha="center", fontweight="bold")
    save(fig, "round4-claim-check.png")

    # heatmap
    order = ids = (
        [f"E{i}" for i in range(1, 12)]
        + [f"H{i}" for i in range(1, 13)]
        + [f"D{i}" for i in range(1, 13)]
        + [f"M{i}" for i in range(1, 7)]
        + [f"R{i}" for i in range(1, 11)]
    )
    smap = {"Pass": 2, "Soft": 1, "Hard": 0}
    data = np.array(
        [
            [smap[SCORES["with"][c][0]] for c in order],
            [smap[SCORES["without"][c][0]] for c in order],
        ]
    )
    fig, ax = plt.subplots(figsize=(16, 3.2))
    cmap = plt.matplotlib.colors.ListedColormap([C_HARD, C_SOFT, C_PASS])
    ax.imshow(data, aspect="auto", cmap=cmap, vmin=0, vmax=2)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["WITH", "WITHOUT"])
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels(order, rotation=90, fontsize=7)
    ax.set_title("Round-4 per-case (green=Pass gold=Soft red=Hard)")
    save(fig, "round4-heatmap.png")


if __name__ == "__main__":
    main()
