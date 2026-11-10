"""Survey 932288 (NEST user survey, n=15): all question charts in one PDF.

Real data, parsed from survey/materials/Survey_932288_NEST.md (LimeSurvey export).
Page 1 is a cover; then one A4 page per question (grouped G01-G05), with the
chart on top and its raw data table below (all table rows of the md, sorted like
the chart; "No answer" / "Not displayed" rows last).

Usage: make_survey_pdf.py SURVEY.md OUT_DIR   (writes OUT_DIR/survey_report.pdf)
"""
import sys
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

import make_survey_categories as sc

W, H = 8.27, 11.69  # A4 portrait, inches
MARGIN = 0.6
LINE = 0.15  # table line height (inches)
CHAR = 0.07  # approx. character width at 8 pt (inches)


def fy(inch):
    """Inches from the top of the page -> figure fraction."""
    return 1 - inch / H


def col_widths(q):
    total = W - 2 * MARGIN
    if q["kind"] == "matrix" or len(q["header"]) > 3:
        first = 2.0 if q["kind"] == "matrix" else 3.6  # wide option text vs. short labels
        rest = (total - first) / (len(q["header"]) - 1)
        return [first] + [rest] * (len(q["header"]) - 1)
    return [total - 2.0, 1.0, 1.0]


def wrapped(cells, widths):
    out = []
    for c, w in zip(cells, widths):
        out.append(textwrap.wrap(c, max(int((w - 0.15) / CHAR), 6)) or [""])
    return out


def draw_table(fig, q, top):
    """Draw the raw-data table starting `top` inches from the page top."""
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")
    widths = col_widths(q)
    xs = [MARGIN]
    for w in widths:
        xs.append(xs[-1] + w)
    ax.text(MARGIN, top, "Raw data", fontsize=9.5, fontweight="bold", va="top",
            color=sc.INK)
    y = top + 0.28
    for r, cells in enumerate([q["header"]] + q["raw"]):
        cols = wrapped(cells, widths)
        n = max(len(c) for c in cols)
        for i, lines in enumerate(cols):
            for j, text in enumerate(lines):
                if i == 0:
                    ax.text(xs[i] + 0.05, y + 0.03 + j * LINE, text, fontsize=8, va="top",
                            fontweight="bold" if r == 0 else "normal", color=sc.INK)
                else:
                    ax.text(xs[i + 1] - 0.08, y + 0.03 + j * LINE, text, fontsize=8,
                            va="top", ha="right", color=sc.INK,
                            fontweight="bold" if r == 0 else "normal")
        y += n * LINE + 0.07
        ax.plot([MARGIN, xs[-1]], [y - 0.02] * 2,
                color=sc.INK if r == 0 else sc.GRID, linewidth=0.8 if r == 0 else 0.6)
    return y


def table_height(q):
    widths = col_widths(q)
    h = 0.28
    for cells in [q["header"]] + q["raw"]:
        h += max(len(c) for c in wrapped(cells, widths)) * LINE + 0.07
    return h


def question_page(q, page, total):
    group = sc.group_of(q["id"])
    name, color = sc.GROUPS[group]
    fig = plt.figure(figsize=(W, H), facecolor=sc.SURFACE)
    fig.text(MARGIN / W, fy(0.45), f"{group}: {name}", fontsize=12, fontweight="bold",
             color=color, va="top")
    fig.text(MARGIN / W, fy(0.75), f"Real data: LimeSurvey 932288, n = {sc.N}. Chart: "
             f"respondents per answer, {sc.order_text(q['id'])}. Table: raw data, same order as the chart.",
             fontsize=7.5, color=sc.INK2, va="top")
    title = textwrap.wrap(f'{q["id"]}  {q["text"]}', 78)
    fig.text(MARGIN / W, fy(1.1), "\n".join(title), fontsize=10.5, fontweight="bold",
             color=sc.INK, va="top", linespacing=1.3)
    head_end = 1.1 + len(title) * 0.21 + 0.25

    vertical = q["id"] == "G04Q20"
    tbl_h = table_height(q)
    legend_room = 0.45 if q["kind"] == "matrix" else 0.1
    avail = H - 0.7 - tbl_h - 0.5 - head_end - legend_room - 0.5
    want = (4.0 if vertical else max(len(q["rows"]), 3) * 0.4 + 0.8)
    chart_h = min(avail, want)
    top = head_end + legend_room
    left, width = (0.09, 0.86) if vertical else (0.50, 0.45)
    ax = fig.add_axes([left, fy(top + chart_h), width, chart_h / H])
    sc.draw_question(ax, q, color)
    ax._left_title.set_text("")  # the question is already the page heading
    if not vertical:
        ax.tick_params(axis="y", labelsize=8.5)
    draw_table(fig, q, top + chart_h + 0.75)
    fig.text(0.5, fy(H - 0.35), f"{page} / {total}", fontsize=8, color=sc.INK2, ha="center")
    return fig


def cover_page(questions, total):
    fig = plt.figure(figsize=(W, H), facecolor=sc.SURFACE)
    fig.text(MARGIN / W, fy(1.2), "NEST user survey 932288", fontsize=20,
             fontweight="bold", color=sc.INK, va="top")
    fig.text(MARGIN / W, fy(1.75), f"Results of all questions, n = {sc.N} respondents "
             "(LimeSurvey export). Real data.", fontsize=10, color=sc.INK2, va="top")
    fig.text(MARGIN / W, fy(2.05), "One page per question: chart (answers sorted by score, "
             "answers above 35 % in bold)\nand the raw data table.", fontsize=10,
             color=sc.INK2, va="top")
    y = 3.0
    for group, (name, color) in sc.GROUPS.items():
        ids = [q["id"] for q in questions if sc.group_of(q["id"]) == group]
        fig.patches.append(plt.Rectangle((MARGIN / W, fy(y + 0.2)), 0.02, 0.2 / H * 1.0,
                                         transform=fig.transFigure, color=color))
        fig.text((MARGIN + 0.35) / W, fy(y), f"{group}  {name}", fontsize=11,
                 fontweight="bold", color=sc.INK, va="top")
        fig.text((MARGIN + 0.35) / W, fy(y + 0.3), ", ".join(ids), fontsize=9,
                 color=sc.INK2, va="top")
        y += 0.95
    fig.text(0.5, fy(H - 0.35), f"1 / {total}", fontsize=8, color=sc.INK2, ha="center")
    return fig


def main(md_path, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    # group G01..G05; within a group keep questionnaire order
    questions = sorted(sc.load(md_path), key=lambda q: sc.group_of(q["id"]))
    total = len(questions) + 1
    plt.rcParams.update({"pdf.fonttype": 42, "font.family": "DejaVu Sans"})
    with PdfPages(out / "survey_report.pdf",
                  metadata={"Title": "NEST user survey 932288: results"}) as pdf:
        fig = cover_page(questions, total)
        pdf.savefig(fig)
        plt.close(fig)
        for n, q in enumerate(questions, start=2):
            fig = question_page(q, n, total)
            pdf.savefig(fig)
            plt.close(fig)
    print(out / "survey_report.pdf", total, "pages")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
