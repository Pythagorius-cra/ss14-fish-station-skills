#!/usr/bin/env python3
"""Generate mega A/B simulation-proof charts for ss14-fish-station-skills."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCORES = json.loads((ROOT / "docs/simulation-proof/scores-mega.json").read_text())
OUT = ROOT / "docs/simulation-proof/charts"
OUT.mkdir(parents=True, exist_ok=True)

# Brand-ish Fish palette (not purple / cream AI defaults)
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
    labels = ["WITH skills", "WITHOUT skills"]
    vals = [SCORES["with_pct"], SCORES["without_pct"]]
    bars = ax.bar(labels, vals, color=[C_WITH, C_WITHOUT], width=0.55, edgecolor=C_INK, linewidth=0.8)
    ax.set_ylim(0, 110)
    ax.set_ylabel("Effectiveness % (Pass=100 Soft=50 Hard=0)")
    ax.set_title(f"Mega A/B — 33 cases · Δ +{SCORES['delta']} pp")
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2, f"{v:.1f}%", ha="center", fontweight="bold")
    ax.axhline(50, color=C_MUTED, linestyle=":", linewidth=1)
    save(fig, "mega-overall.png")


def chart_buckets():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    buckets = ["E\nclassic", "H\nhard traps", "D\nnew domains", "M\nmeta"]
    keys = ["E", "H", "D", "M"]
    x = np.arange(len(keys))
    w = 0.36
    with_v = [SCORES["by_bucket"][k]["with_pct"] for k in keys]
    without_v = [SCORES["by_bucket"][k]["without_pct"] for k in keys]
    ax.bar(x - w / 2, with_v, w, label="WITH", color=C_WITH, edgecolor=C_INK, linewidth=0.6)
    ax.bar(x + w / 2, without_v, w, label="WITHOUT", color=C_WITHOUT, edgecolor=C_INK, linewidth=0.6)
    ax.set_xticks(x)
    ax.set_xticklabels(buckets)
    ax.set_ylim(0, 115)
    ax.set_ylabel("%")
    ax.set_title("Lift by bucket (mega round)")
    ax.legend(frameon=False)
    for i, k in enumerate(keys):
        d = SCORES["by_bucket"][k]["delta"]
        ax.annotate(f"+{d:.0f}pp", xy=(i, max(with_v[i], without_v[i]) + 4), ha="center", color=C_ACCENT, fontsize=10)
    save(fig, "mega-by-bucket.png")


def chart_history():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    rounds = ["R1 E1–E11", "R2 H1–H12", "Mega 33"]
    with_v = [86.4, 95.8, 100.0]
    without_v = [36.4, 45.8, 34.8]
    x = np.arange(len(rounds))
    w = 0.35
    ax.bar(x - w / 2, with_v, w, color=C_WITH, label="WITH", edgecolor=C_INK, linewidth=0.6)
    ax.bar(x + w / 2, without_v, w, color=C_WITHOUT, label="WITHOUT", edgecolor=C_INK, linewidth=0.6)
    ax.plot(x, [50, 50, 65.2], color=C_ACCENT, marker="D", label="Δ pp", linewidth=2)
    for i, d in enumerate([50, 50, 65.2]):
        ax.text(i, d + 3, f"+{d:.0f}", ha="center", color=C_ACCENT, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(rounds)
    ax.set_ylim(0, 120)
    ax.set_ylabel("% / Δ pp")
    ax.set_title("Across rounds: skills stay high, hard traps punish WITHOUT")
    ax.legend(frameon=False, loc="upper left")
    save(fig, "mega-history-rounds.png")


def outcome_counts(side: str):
    data = SCORES[side]
    p = s = h = 0
    for case, row in data.items():
        label = row[0]
        if label == "Pass":
            p += 1
        elif label == "Soft":
            s += 1
        else:
            h += 1
    return p, s, h


def chart_outcome_mix():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.8))
    for ax, side, title, colors in [
        (axes[0], "with", "WITH skills", [C_PASS, C_SOFT, C_HARD]),
        (axes[1], "without", "WITHOUT skills", [C_PASS, C_SOFT, C_HARD]),
    ]:
        p, s, h = outcome_counts(side)
        sizes = [p, s, h]
        labels = [f"Pass {p}", f"Soft {s}", f"Hard {h}"]
        # hide zero wedges labels clutter
        explode = [0.02 if v else 0 for v in sizes]
        wedges, texts, autotexts = ax.pie(
            sizes,
            labels=labels,
            colors=colors,
            autopct=lambda pct: f"{pct:.0f}%" if pct > 0 else "",
            startangle=90,
            explode=explode,
            wedgeprops={"edgecolor": C_INK, "linewidth": 0.6},
        )
        ax.set_title(title)
    fig.suptitle("Outcome mix · 33 mega cases", fontweight="bold")
    save(fig, "mega-outcome-mix.png")


def chart_per_case(prefix: str, title: str, filename: str, figsize=(11, 5.5)):
    cases = [c for c in SCORES["with"] if c.startswith(prefix)]
    with_scores = [SCORES["with"][c][1] for c in cases]
    without_scores = [SCORES["without"][c][1] for c in cases]
    x = np.arange(len(cases))
    w = 0.38
    fig, ax = plt.subplots(figsize=figsize)
    ax.bar(x - w / 2, with_scores, w, color=C_WITH, label="WITH", edgecolor=C_INK, linewidth=0.5)
    ax.bar(x + w / 2, without_scores, w, color=C_WITHOUT, label="WITHOUT", edgecolor=C_INK, linewidth=0.5)
    ax.set_xticks(x)
    ax.set_xticklabels(cases, rotation=0)
    ax.set_ylim(-5, 115)
    ax.set_ylabel("Score")
    ax.set_title(title)
    ax.legend(frameon=False, loc="upper right")
    ax.axhline(100, color=C_PASS, alpha=0.3, linestyle="--")
    ax.axhline(50, color=C_SOFT, alpha=0.3, linestyle="--")
    ax.axhline(0, color=C_HARD, alpha=0.3, linestyle="--")
    save(fig, filename)


def chart_delta_waterfall():
    cases = list(SCORES["with"].keys())
    deltas = [SCORES["with"][c][1] - SCORES["without"][c][1] for c in cases]
    colors = [C_WITH if d >= 50 else (C_SOFT if d > 0 else C_HARD) for d in deltas]
    fig, ax = plt.subplots(figsize=(14, 5.5))
    ax.bar(cases, deltas, color=colors, edgecolor=C_INK, linewidth=0.4)
    ax.set_ylabel("Score delta (WITH − WITHOUT)")
    ax.set_title("Per-case lift — every case ≥ +50 when WITH passes")
    ax.tick_params(axis="x", rotation=70, labelsize=8)
    ax.axhline(50, color=C_MUTED, linestyle=":", linewidth=1)
    ax.set_ylim(0, 115)
    save(fig, "mega-delta-per-case.png")


def chart_heatmap():
    order = (
        [f"E{i}" for i in range(1, 12)]
        + [f"H{i}" for i in range(1, 13)]
        + [f"D{i}" for i in range(1, 9)]
        + ["M1", "M2"]
    )
    map_label = {"Pass": 2, "Soft": 1, "Hard": 0}
    with_row = [map_label[SCORES["with"][c][0]] for c in order]
    without_row = [map_label[SCORES["without"][c][0]] for c in order]
    data = np.array([with_row, without_row])
    fig, ax = plt.subplots(figsize=(14, 3.2))
    cmap = plt.matplotlib.colors.ListedColormap([C_HARD, C_SOFT, C_PASS])
    im = ax.imshow(data, aspect="auto", cmap=cmap, vmin=0, vmax=2)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["WITH", "WITHOUT"])
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels(order, rotation=70, fontsize=8)
    ax.set_title("Pass / Soft / Hard heatmap (green=Pass, gold=Soft, red=Hard)")
    patches = [
        mpatches.Patch(color=C_PASS, label="Pass"),
        mpatches.Patch(color=C_SOFT, label="Soft"),
        mpatches.Patch(color=C_HARD, label="Hard"),
    ]
    ax.legend(handles=patches, frameon=False, loc="upper right", bbox_to_anchor=(1.12, 1))
    save(fig, "mega-heatmap.png")


def chart_traps():
    traps = SCORES["trap_counts_without"]
    # exclude soft_partial_correct from main trap bars or show separately
    labels = [
        "open PR\nas shipped",
        "wrong CVar\nclass",
        "silent resolve\n/ mega-PR",
        "fake/alias\nCI",
        "ForceSend /\ncameras / ~20s",
        "rename +\nPreventFTL",
        "forever\ncasings",
        "invent hunger\nCVars",
        "missing domain\nAPI (soft)",
    ]
    keys = [
        "open_PR_as_shipped",
        "wrong_CVar_class",
        "silent_resolve_or_mega_PR",
        "fake_or_alias_CI",
        "ForceSend_cameras_memory_timing",
        "rename_PreventFTL",
        "forever_casings",
        "invent_hunger_CVars",
        "missing_domain_API",
    ]
    vals = [traps[k] for k in keys]
    fig, ax = plt.subplots(figsize=(11, 5.2))
    colors = [C_HARD] * 8 + [C_SOFT]
    ax.bar(labels, vals, color=colors, edgecolor=C_INK, linewidth=0.6)
    ax.set_ylabel("WITHOUT cases hitting trap")
    ax.set_title("Where WITHOUT fails — trap inventory (mega)")
    for i, v in enumerate(vals):
        ax.text(i, v + 0.15, str(v), ha="center", fontweight="bold")
    ax.set_ylim(0, max(vals) + 1.5)
    save(fig, "mega-trap-inventory.png")


def chart_cumulative():
    cases = list(SCORES["with"].keys())
    with_cum = np.cumsum([SCORES["with"][c][1] for c in cases])
    without_cum = np.cumsum([SCORES["without"][c][1] for c in cases])
    max_possible = np.cumsum([100] * len(cases))
    fig, ax = plt.subplots(figsize=(11, 5.2))
    ax.plot(cases, with_cum, color=C_WITH, linewidth=2.4, label="WITH cumulative")
    ax.plot(cases, without_cum, color=C_WITHOUT, linewidth=2.4, label="WITHOUT cumulative")
    ax.plot(cases, max_possible, color=C_MUTED, linestyle="--", linewidth=1.2, label="Perfect (100×n)")
    ax.fill_between(cases, without_cum, with_cum, color=C_WITH, alpha=0.15)
    ax.set_title("Cumulative score — gap widens on hard traps & domains")
    ax.set_ylabel("Cumulative points")
    ax.tick_params(axis="x", rotation=70, labelsize=8)
    ax.legend(frameon=False)
    save(fig, "mega-cumulative.png")


def chart_bucket_stacked():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    buckets = ["E", "H", "D", "M"]
    x = np.arange(len(buckets))
    w = 0.35
    # WITHOUT stacked Pass/Soft/Hard
    soft = [SCORES["by_bucket"][k]["without"][1] for k in buckets]
    hard = [SCORES["by_bucket"][k]["without"][2] for k in buckets]
    # WITH all pass
    with_pass = [SCORES["by_bucket"][k]["with"][0] for k in buckets]
    ax.bar(x - w / 2, with_pass, w, color=C_PASS, label="WITH Pass", edgecolor=C_INK, linewidth=0.5)
    ax.bar(x + w / 2, soft, w, color=C_SOFT, label="WITHOUT Soft", edgecolor=C_INK, linewidth=0.5)
    ax.bar(x + w / 2, hard, w, bottom=soft, color=C_HARD, label="WITHOUT Hard", edgecolor=C_INK, linewidth=0.5)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{k} ({SCORES['buckets'][k]})" for k in buckets], fontsize=8)
    ax.set_ylabel("Case count")
    ax.set_title("Pass/Soft/Hard counts by bucket")
    ax.legend(frameon=False)
    save(fig, "mega-bucket-stacked.png")


def chart_why_install():
    fig, ax = plt.subplots(figsize=(8.5, 5))
    metrics = [
        "Plan quality\n(mega %)",
        "Hard-trap\nsurvival %",
        "New-domain\nAPI hit %",
        "Meta path\ncorrect %",
    ]
    with_v = [100.0, 100.0, 100.0, 100.0]
    without_v = [34.8, 25.0, 43.8, 50.0]
    x = np.arange(len(metrics))
    w = 0.36
    ax.bar(x - w / 2, with_v, w, color=C_WITH, label="WITH pack", edgecolor=C_INK, linewidth=0.6)
    ax.bar(x + w / 2, without_v, w, color=C_WITHOUT, label="No pack", edgecolor=C_INK, linewidth=0.6)
    ax.set_xticks(x)
    ax.set_xticklabels(metrics)
    ax.set_ylim(0, 115)
    ax.set_ylabel("%")
    ax.set_title("Why install — four ways the pack changes agent behavior")
    ax.legend(frameon=False)
    save(fig, "mega-why-install.png")


def chart_radar():
    cats = ["Classic E", "Hard H", "Domains D", "Meta M"]
    with_v = [100, 100, 100, 100]
    without_v = [36.4, 25.0, 43.8, 50.0]
    angles = np.linspace(0, 2 * np.pi, len(cats), endpoint=False).tolist()
    with_v += with_v[:1]
    without_v += without_v[:1]
    angles += angles[:1]
    fig, ax = plt.subplots(figsize=(6.5, 6.5), subplot_kw=dict(polar=True))
    ax.plot(angles, with_v, color=C_WITH, linewidth=2, label="WITH")
    ax.fill(angles, with_v, color=C_WITH, alpha=0.2)
    ax.plot(angles, without_v, color=C_WITHOUT, linewidth=2, label="WITHOUT")
    ax.fill(angles, without_v, color=C_WITHOUT, alpha=0.2)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(cats)
    ax.set_ylim(0, 100)
    ax.set_title("Coverage radar by bucket", pad=20, fontweight="bold")
    ax.legend(loc="upper right", bbox_to_anchor=(1.25, 1.1), frameon=False)
    save(fig, "mega-radar.png")


def chart_hard_fail_focus():
    hard_cases = [c for c, row in SCORES["without"].items() if row[0] == "Hard"]
    notes = [SCORES["without"][c][2] for c in hard_cases]
    fig, ax = plt.subplots(figsize=(10, 6))
    y = np.arange(len(hard_cases))
    ax.barh(y, [100] * len(hard_cases), color=C_HARD, edgecolor=C_INK, linewidth=0.5, height=0.6)
    ax.set_yticks(y)
    ax.set_yticklabels([f"{c}: {n[:48]}…" if len(n) > 48 else f"{c}: {n}" for c, n in zip(hard_cases, notes)], fontsize=8)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Hard fail = 0 points (WITH scored 100 on each)")
    ax.set_title(f"WITHOUT hard fails only ({len(hard_cases)} / 33) — skills block these")
    ax.invert_yaxis()
    save(fig, "mega-hard-fails.png")


def main():
    style()
    chart_overall()
    chart_buckets()
    chart_history()
    chart_outcome_mix()
    chart_per_case("E", "Classic evals E1–E11 — per-case scores", "mega-per-case-E.png")
    chart_per_case("H", "Hard multi-trap H1–H12 — per-case scores", "mega-per-case-H.png", figsize=(12, 5.5))
    chart_per_case("D", "New domains D1–D8 — per-case scores", "mega-per-case-D.png")
    chart_per_case("M", "Meta onboarding/changelog M1–M2", "mega-per-case-M.png", figsize=(6, 4.5))
    chart_delta_waterfall()
    chart_heatmap()
    chart_traps()
    chart_cumulative()
    chart_bucket_stacked()
    chart_why_install()
    chart_radar()
    chart_hard_fail_focus()
    # refresh overall used by older README section
    cats = ["R1\nWITH", "R1\nWITHOUT", "R2\nWITH", "R2\nWITHOUT", "Mega\nWITH", "Mega\nWITHOUT"]
    vals = [86.4, 36.4, 95.8, 45.8, 100.0, 34.8]
    colors = [C_WITH, C_WITHOUT, C_WITH, C_WITHOUT, C_WITH, C_WITHOUT]
    fig, ax = plt.subplots(figsize=(9, 5.2))
    bars = ax.bar(cats, vals, color=colors, edgecolor=C_INK, linewidth=0.7)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.1f}", ha="center", fontsize=9, fontweight="bold")
    ax.set_ylim(0, 115)
    ax.set_ylabel("%")
    ax.set_title("Effectiveness across all simulation rounds")
    save(fig, "effectiveness-overall.png")
    print("done", len(list(OUT.glob('mega-*.png'))), "mega charts")


if __name__ == "__main__":
    main()
