"""Survey 932288 (NEST user survey, n=15): key results as a six-panel figure.

Real data, transcribed from survey/materials/Survey_932288_NEST.md (LimeSurvey export).
Bars keep the questionnaire order (not sorted by count).

Usage: make_survey_results.py OUT_DIR   (writes survey_results.svg and .png)
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

N = 15
BLUE = "#2a78d6"  # categorical slot 1, light surface
RAMP = ["#dbe8f8", "#a9c8ee", "#6aa0e0", "#2a78d6"]  # single-hue sequential
INK, INK2, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "svg.fonttype": "none",
    "axes.edgecolor": GRID, "axes.labelcolor": INK2, "text.color": INK,
    "xtick.color": INK2, "ytick.color": INK, "figure.facecolor": SURFACE,
    "axes.facecolor": SURFACE,
})

# (label, count) in questionnaire order
PAIN = [
    ("Edit–compile–test loops", 7),
    ("Installation / dependencies", 6),
    ("Disconnected workflows", 2),
    ("Cryptic error messages", 4),
    ("Exporting data / figures", 3),
    ("Onboarding barrier", 4),
    ("Reproducibility / sharing", 1),
    ("Validating my model", 5),
]
FEATURES = [
    ("Parameter space exploration", 10),
    ("HPC export / execution", 7),
    ("Import experimental data", 3),
    ("Browser / cloud access", 1),
    ("Performance profiling", 9),
    ("Rapid prototyping", 6),
]
AI_ROLES = [
    ("Code generation", 9),
    ("Suggest setups / parameters", 8),
    ("Suggest analysis pipelines", 7),
    ("Syntax check / debugging", 6),
    ("Documentation / logging", 7),
    ("Interactive help / manual", 6),
]
ANALYSIS = [
    ("Basic spike statistics", 10),
    ("Tuning curves", 4),
    ("Time-resolved activity", 7),
    ("Correlation and synchrony", 11),
    ("Higher-order correlation", 7),
    ("Decoding", 3),
    ("Dimensionality reduction", 5),
    ("Spectral analysis", 6),
    ("Causality analysis", 3),
    ("Functional connectivity", 4),
    ("Spike sorting", 1),
]
# Experience: not heard / heard, not used / occasionally / regularly
EXPERIENCE = [
    ("NEST", [0, 2, 1, 12]),
    ("NESTML", [2, 6, 4, 3]),
    ("Elephant", [7, 5, 3, 0]),
]
EXP_LEGEND = ["Not heard of it", "Heard, not used", "Used occasionally", "Use regularly"]
# Interest in an AI-assisted single framework, rating 1 (not at all) .. 7 (extremely)
INTEREST = [1, 1, 1, 1, 3, 4, 4]


def style(ax, title):
    ax.set_title(title, loc="left", fontsize=10, fontweight="bold", color=INK, pad=8)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)


def hbars(ax, rows, title):
    labels = [r[0] for r in rows]
    vals = [r[1] for r in rows]
    y = range(len(rows))
    ax.barh(y, vals, color=BLUE, height=0.62)
    ax.set_yticks(list(y), labels)
    ax.invert_yaxis()
    ax.set_xlim(0, N)
    ax.set_xticks([0, 5, 10, 15])
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for yi, v in zip(y, vals):
        ax.text(v + 0.25, yi, f"{v}", va="center", fontsize=8.5, color=INK2)
    style(ax, title)


def experience(ax):
    names = [e[0] for e in EXPERIENCE]
    left = [0] * len(EXPERIENCE)
    for k in range(4):
        vals = [e[1][k] for e in EXPERIENCE]
        ax.barh(names, vals, left=left, color=RAMP[k], height=0.6,
                edgecolor=SURFACE, linewidth=2, label=EXP_LEGEND[k])
        for i, v in enumerate(vals):
            if v:
                ax.text(left[i] + v / 2, i, str(v), ha="center", va="center",
                        fontsize=8.5, color="white" if k >= 2 else INK)
        left = [a + b for a, b in zip(left, vals)]
    ax.invert_yaxis()
    ax.set_xlim(0, N)
    ax.set_xticks([0, 5, 10, 15])
    ax.legend(ncol=2, fontsize=8, frameon=False, loc="upper center",
              bbox_to_anchor=(0.45, -0.1), labelcolor=INK2, handlelength=1.2)
    style(ax, "Experience with the tools")


def interest(ax):
    xs = list(range(1, 8))
    ax.bar(xs, INTEREST, color=BLUE, width=0.62)
    ax.set_xticks(xs, ["1\nnot at all", "2", "3", "4\nneutral", "5", "6", "7\nextremely"])
    ax.set_ylim(0, 5)
    ax.set_yticks([0, 1, 2, 3, 4, 5])
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for x, v in zip(xs, INTEREST):
        ax.text(x, v + 0.12, str(v), ha="center", fontsize=8.5, color=INK2)
    ax.set_ylabel("respondents")
    style(ax, "Interest in an AI-assisted single framework")


def main(out_dir):
    out = Path(out_dir)
    fig, axs = plt.subplots(3, 2, figsize=(13, 13.5))
    experience(axs[0, 0])
    interest(axs[0, 1])
    hbars(axs[1, 0], PAIN, "Major pain points (multiple choice)")
    hbars(axs[1, 1], FEATURES, "Most valued tool features (multiple choice)")
    hbars(axs[2, 0], AI_ROLES, "Desired roles for AI assistance (multiple choice)")
    hbars(axs[2, 1], ANALYSIS, "Analysis methods used or wanted (multiple choice)")
    fig.suptitle("NEST user survey: key results", x=0.02, ha="left",
                 fontsize=14, fontweight="bold")
    fig.text(0.02, 0.945,
             f"Real data: LimeSurvey 932288, n = {N} respondents. Bars show counts "
             "and keep questionnaire order.",
             fontsize=9, color=INK2)
    fig.tight_layout(rect=(0, 0, 1, 0.94), h_pad=3, w_pad=3)
    fig.savefig(out / "survey_results.svg", format="svg")
    fig.savefig(out / "survey_results.png", dpi=150)


if __name__ == "__main__":
    main(sys.argv[1])
