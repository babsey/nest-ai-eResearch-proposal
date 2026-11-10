"""Survey 932288 (NEST user survey, n=15): one figure per question group G01-G05.

Real data, parsed from survey/materials/Survey_932288_NEST.md (LimeSurvey export).
Answers are sorted by score, highest first (ties keep questionnaire order); rating
scales (RATING_SORTED, G04Q20) are ordered by scale value 1 ... 7.
Groups follow the question-ID prefix; each group has its own colour.

Usage: make_survey_categories.py SURVEY.md OUT_DIR
Writes OUT_DIR/survey_G01.svg ... survey_G05.svg (+ .png), one per group, and
OUT_DIR/survey_questions/survey_<question id>.svg (+ .png), one per question.
"""
import re
import sys
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb

N = 15
BOLD_SHARE = 0.35  # answers above this share of respondents are bold
MULTIPLE_CHOICE = {"G05Q43", "G05Q47"}  # questions flagged as multiple choice in the charts
AXIS_MAX = {"G05Q47": 10}  # per-question x-axis maximum (absolute counts); default N
INK, INK2, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
# name, colour (categorical slots 1,2,3,7,5 of the reference palette)
GROUPS = {
    "G01": ("General", "#2a78d6"),
    "G02": ("NEST: research focus and simulation", "#eb6834"),
    "G03": ("NESTML: models", "#1baf7a"),
    "G04": ("Elephant: analysis", "#6250d6"),
    "G05": ("AI assistance and workflow", "#e87ba4"),
}
# questions whose topic differs from their GXX prefix: G03Q01 asks about Elephant experience,
# G01Q01/Q19/Q37 are NEST questions, G04Q20 is the AI-framework interest rating
GROUP_OF = {"G03Q01": "G04", "G01Q01": "G02", "G01Q19": "G02", "G01Q37": "G02",
            "G04Q20": "G05"}


RATING_SORTED = {"G04Q20"}  # rating scales: ordered by the scale value (1 ... 7), not by count


def rating(label):
    """Scale value of an answer such as "7 - Extremely interested"."""
    m = re.match(r"\s*(\d+)", label)
    return int(m.group(1)) if m else 0


def order_text(qid):
    return "ordered by rating, 1 to 7" if qid in RATING_SORTED else "sorted by score"


def group_of(qid):
    """Group key (G01..G05) used for colour, label and sorting of a question id."""
    return GROUP_OF.get(qid, qid[:3])


SKIP = {"No answer", "Not displayed", "Not completed or Not displayed"}

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "svg.fonttype": "none",
    "axes.edgecolor": GRID, "axes.labelcolor": INK2, "text.color": INK,
    "xtick.color": INK2, "ytick.color": INK, "figure.facecolor": SURFACE,
    "axes.facecolor": SURFACE,
})


def parse(md_path):
    """Return a list of questions: dict(id, text, kind, rows)."""
    questions, cur, header = [], None, None
    for line in Path(md_path).read_text(encoding="utf-8").splitlines():
        m = re.match(r"## (G\d\dQ\w+)\s*$", line)
        if m:
            cur = {"id": m.group(1), "text": "", "kind": None, "rows": [], "cols": [],
                   "header": None, "raw": []}  # raw: every table row as in the md
            questions.append(cur)
            header = None
            continue
        if cur is None:
            continue
        if line.startswith("> "):
            cur["text"] = line[2:].strip()
        elif line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            if header is None:
                header = cells
                continue
            if header[0] == "ID":  # free-text table
                continue
            cur["kind"] = "matrix" if header[0] == "Sub-question" else "single"
            cur["header"] = header
            cur["raw"].append(cells)
            label = re.sub(r"\s*\((?:AO|SQ)\d+\)$", "", cells[0])
            if label in SKIP:
                continue
            if cur["kind"] == "matrix":
                cur["cols"] = [re.sub(r"\s*\(AO\d+\)", "", h) for h in header[1:4]]
                cur["rows"].append((label, [int(c.split()[0]) for c in cells[1:4]]))
            else:
                cur["rows"].append((label, int(cells[1])))
        elif not line.strip():
            header = None
    return questions


def tint(color, f):
    """Blend colour with white; f=0 -> colour, f=1 -> white."""
    r, g, b = to_rgb(color)
    return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f)


def wrap(s, width):
    return "\n".join(textwrap.wrap(s, width)) or s


def top_idx(vals):
    """Indices of the answers chosen by more than 35 % of the respondents."""
    return {i for i, v in enumerate(vals) if v / N > BOLD_SHARE}


def bold_ticks(ax, idx):
    for i, t in enumerate(ax.get_yticklabels()):
        if i in idx:
            t.set_fontweight("bold")


def draw_single(ax, q, color):
    labels = [wrap(r[0], 46) for r in q["rows"]]
    vals = [r[1] for r in q["rows"]]
    y = range(len(vals))
    top = top_idx(vals)
    ax.barh(y, vals, color=color, height=0.62)
    ax.set_yticks(list(y), labels)
    bold_ticks(ax, top)
    for yi, v in zip(y, vals):
        ax.text(v + 0.25, yi, str(v), va="center", fontsize=8.5,
                color=INK if yi in top else INK2,
                fontweight="bold" if yi in top else "normal")


def draw_matrix(ax, q, color):
    names = [wrap(r[0], 46) for r in q["rows"]]
    tints = [0.0, 0.45, 0.8]
    left = [0] * len(names)
    for k in range(3):
        vals = [r[1][k] for r in q["rows"]]
        ax.barh(range(len(names)), vals, left=left, color=tint(color, tints[k]),
                height=0.62, edgecolor=SURFACE, linewidth=2, label=q["cols"][k])
        for i, v in enumerate(vals):
            if v:
                ax.text(left[i] + v / 2, i, str(v), ha="center", va="center",
                        fontsize=8.5, color="white" if k == 0 else INK)
        left = [a + b for a, b in zip(left, vals)]
    ax.set_yticks(range(len(names)), names)
    bold_ticks(ax, top_idx([r[1][0] for r in q["rows"]]))  # rank by "Active focus"
    ax.legend(ncol=3, fontsize=8, frameon=False, loc="lower left",
              bbox_to_anchor=(0, 1.0), labelcolor=INK2, handlelength=1.2)


def draw_vertical(ax, q, color):
    """Vertical bars for the 1-7 rating scale (rows ordered by scale value 1 ... 7)."""
    rows = q["rows"]
    vals = [r[1] for r in rows]
    xs = range(len(vals))
    ax.bar(xs, vals, color=color, width=0.62)
    ax.set_xticks(list(xs), [wrap(r[0], 14) for r in rows])
    for x, v in zip(xs, vals):  # no bold on this chart
        ax.text(x, v + 0.08, str(v), ha="center", fontsize=8.5, color=INK2)
    ax.set_ylim(0, 5)
    ax.set_yticks([0, 1, 2, 3, 4, 5])
    ax.set_ylabel("respondents")
    ax.set_xlabel("Interest rating (1 = not at all interested, 7 = extremely interested)")
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)


def draw_question(ax, q, color):
    if q["id"] == "G04Q20":
        draw_vertical(ax, q, color)
        ax.set_title(f'{q["id"]}  ' + wrap(q["text"], 100), loc="left", fontsize=9.5,
                     fontweight="bold", color=INK, pad=16)
        return
    (draw_matrix if q["kind"] == "matrix" else draw_single)(ax, q, color)
    ax.invert_yaxis()
    xmax = AXIS_MAX.get(q["id"])
    if xmax:  # axis fitted to the absolute counts
        ax.set_xlim(0, xmax)
        ax.set_xticks(range(0, xmax + 1))
    else:
        ax.set_xlim(0, N)
        ax.set_xticks([0, 5, 10, 15])
    label = "Number of respondents" + (" (absolute)" if xmax else "")
    if q["id"] in MULTIPLE_CHOICE:
        label += "\nMultiple-choice question: several answers per respondent possible"
    ax.set_xlabel(label)
    ax.set_ylabel("Sub-question" if q["kind"] == "matrix" else "Answer option")
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)
    pad = 24 if q["kind"] == "matrix" else 8
    ax.set_title(f'{q["id"]}  ' + wrap(q["text"], 100), loc="left", fontsize=9.5,
                 fontweight="bold", color=INK, pad=pad)


def figure_single(q, out):
    """One figure for a single question, coloured by its group."""
    name, color = GROUPS[group_of(q["id"])]
    h = max(len(q["rows"]), 3) * 0.36 + 2.6
    if q["id"] == "G04Q20":
        h = 5.6
    fig, ax = plt.subplots(figsize=(10, h))
    draw_question(ax, q, color)
    fig.text(0.02, 1 - 0.2 / h, f'{group_of(q["id"])}: {name}', ha="left", va="top",
             fontsize=11, fontweight="bold", color=color)
    note = "" if q["id"] == "G04Q20" else "; bold = score > 35 %"
    fig.text(0.02, 1 - 0.5 / h, f"Real data: LimeSurvey 932288, n = {N}. Respondents per "
             f"answer; {order_text(q['id'])}{note}.", ha="left", va="top",
             fontsize=8.5, color=INK2)
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.8 / h))
    pos = ax.get_position()
    ax._left_title.set_x((0.02 - pos.x0) / pos.width)
    fig.savefig(out / f'survey_{q["id"]}.svg', format="svg")
    fig.savefig(out / f'survey_{q["id"]}.png', dpi=130)
    plt.close(fig)


def figure_for(group, qs, out):
    name, color = GROUPS[group]
    heights = [max(len(q["rows"]), 3) * 0.36 + 1.3 for q in qs]
    fig, axs = plt.subplots(len(qs), 1, figsize=(10, sum(heights) + 1.2),
                            gridspec_kw={"height_ratios": heights}, squeeze=False)
    for ax, q in zip(axs[:, 0], qs):
        draw_question(ax, q, color)
    h = fig.get_figheight()
    fig.text(0.02, 1 - 0.2 / h, f"{group}: {name}", ha="left", va="top",
             fontsize=14, fontweight="bold")
    fig.text(0.02, 1 - 0.6 / h,
             f"Real data: LimeSurvey 932288, n = {N}. Number of respondents per answer; "
             "sorted by score; bold = score > 35 %.", ha="left", va="top",
             fontsize=9, color=INK2)
    fig.tight_layout(rect=(0, 0, 1, 1 - 1.0 / h), h_pad=2.2)
    for ax in axs[:, 0]:  # align question titles to the figure's left edge
        pos = ax.get_position()
        ax._left_title.set_x((0.02 - pos.x0) / pos.width)
    fig.savefig(out / f"survey_{group}.svg", format="svg")
    fig.savefig(out / f"survey_{group}.png", dpi=130)
    plt.close(fig)


def load(md_path):
    """Parse the md and sort each question's answers by score, highest first."""
    questions = parse(md_path)
    for q in questions:  # stable sort: ties keep questionnaire order
        key = (lambda r: -r[1][0]) if q["kind"] == "matrix" else (lambda r: -r[1])
        q["rows"].sort(key=key)
        if q["id"] in RATING_SORTED:
            q["rows"].sort(key=lambda r: rating(r[0]))
        # raw table rows: same order as the chart, "No answer"/"Not displayed" last
        pos = {r[0]: i for i, r in enumerate(q["rows"])}
        q["raw"].sort(key=lambda c: pos.get(re.sub(r"\s*\((?:AO|SQ)\d+\)$", "", c[0]),
                                            len(pos)))
    return questions


def main(md_path, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    questions = load(md_path)
    per_q = out / "survey_questions"
    per_q.mkdir(exist_ok=True)
    for q in questions:
        figure_single(q, per_q)
    for group in GROUPS:
        qs = [q for q in questions if group_of(q["id"]) == group]
        if qs:
            figure_for(group, qs, out)
            print(group, [q["id"] for q in qs])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
