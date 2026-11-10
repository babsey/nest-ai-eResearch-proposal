"""Survey 932288: one chart + table per question in one PDF, from the counts CSV.

Source: survey/materials/results-survey932288_counts.csv (aggregate counts made by
survey/scripts/make_survey_counts.py from the raw export; n = number of respondents
in that CSV). Page 1 is a cover; then one A4 page per question, grouped by the
GXX prefix of the question id, each group in its own colour. Answers are sorted
by score; the table under the chart has the same order. Bold = score > 35 %.
The consent line and the closing comment box are not questions with answers
and get no page.

With the optional raw CSV, a last page lists the free-text answers of FREE_TEXT
(verbatim, no respondent numbers).

Usage: make_survey_pdf_counts.py COUNTS.csv OUT_DIR [RAW.csv]
Writes OUT_DIR/<name of RAW.csv>.pdf (results-survey932288.pdf); without RAW.csv the
name is the COUNTS.csv name without "_counts".
"""
import csv
import sys
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

import make_survey_categories as sc
import make_survey_pdf as pdfm

SKIP_QUESTIONS = {"G01Q00", "G04Q21"}  # consent line, closing comment box
# free-text boxes shown verbatim on the last page: (question id, "[other]" box?)
FREE_TEXT = [("G04Q21", False), ("G05Q43", True), ("G05Q44", True)]
NO_ANSWER = "(no answer / not displayed)"


def pct(v):
    return f"{float(v):.2f}"


def build_question(qid, rows):
    """Turn the CSV rows of one question into the dict the chart/table code uses."""
    qtype = rows[0]["question_type"]
    q = {"id": qid, "text": rows[0]["question_text"], "cols": [], "rows": [], "raw": []}
    body = [r for r in rows if r["question_type"] == qtype]
    if qtype == "single choice":
        q["kind"] = "single"
        answers = [(r["answer"], int(r["count"]), r["percent_of_respondents"]) for r in body]
        chart = sorted([a for a in answers if a[0] != NO_ANSWER], key=lambda a: -a[1])
        if qid in sc.RATING_SORTED:  # rating scale: by scale value, 1 ... 7
            chart.sort(key=lambda a: sc.rating(a[0]))
        rest = [a for a in answers if a[0] == NO_ANSWER]
        q["rows"] = [(a, c) for a, c, _ in chart]
        q["header"] = ["Answer", "Count", "%"]
        q["raw"] = [[a, str(c), pct(p)] for a, c, p in chart + rest]
    elif qtype == "matrix":
        q["kind"] = "matrix"
        q["cols"] = list(dict.fromkeys(r["answer"] for r in body))
        by_item = {}
        for r in body:
            by_item.setdefault(r["item"], {})[r["answer"]] = (int(r["count"]),
                                                              r["percent_of_respondents"])
        items = sorted(by_item, key=lambda i: -by_item[i][q["cols"][0]][0])
        q["rows"] = [(i, [by_item[i][c][0] for c in q["cols"]]) for i in items]
        q["header"] = ["Sub-question"] + q["cols"]
        q["raw"] = [[i] + [f"{by_item[i][c][0]} ({pct(by_item[i][c][1])} %)"
                           for c in q["cols"]] for i in items]
    elif qtype == "multiple choice":
        q["kind"] = "single"
        by_item = {}
        for r in body:
            by_item.setdefault(r["item"], {})[r["answer"]] = (int(r["count"]),
                                                              r["percent_of_respondents"])
        for r in rows:  # free-text "Other" box: number of non-empty responses
            if r["question_type"] == "free text":
                by_item[r["item"]] = {"Yes": (int(r["count"]), r["percent_of_respondents"])}
        items = sorted(by_item, key=lambda i: -by_item[i]["Yes"][0])
        has_na = any("N/A" in by_item[i] for i in items)
        q["rows"] = [(i, by_item[i]["Yes"][0]) for i in items]
        q["header"] = ["Option", "Yes (selected)", "No"] + (["N/A"] if has_na else []) + ["% Yes"]
        for i in items:
            d = by_item[i]
            cells = [i, str(d["Yes"][0]), str(d["No"][0]) if "No" in d else ""]
            if has_na:
                cells.append(str(d["N/A"][0]) if "N/A" in d else "")
            q["raw"].append(cells + [pct(d["Yes"][1])])
    else:
        return None
    return q


def load_counts(csv_path):
    with open(csv_path, newline="", encoding="utf-8") as f:
        data = list(csv.DictReader(f))
    n = int(data[0]["n_respondents"])
    order, grouped = [], {}
    for r in data:
        if r["question_id"] not in grouped:
            order.append(r["question_id"])
        grouped.setdefault(r["question_id"], []).append(r)
    questions = []
    for qid in order:
        if qid in SKIP_QUESTIONS:
            continue
        # chart type is decided by the first row that is not a free-text count
        rows = sorted(grouped[qid], key=lambda r: r["question_type"] == "free text")
        q = build_question(qid, rows)
        if q:
            q["multi"] = rows[0]["question_type"] == "multiple choice"
            questions.append(q)
    return n, questions


def load_free_text(raw_path):
    """Verbatim non-empty answers of FREE_TEXT columns: [(qid, label, question, [answers])].

    Answers are listed without respondent numbers, so they cannot be linked to rows.
    """
    with open(raw_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)
    found = []
    for qid, other in FREE_TEXT:
        prefix = f"{qid}[other]. " if other else f"{qid}. "
        i = next(k for k, h in enumerate(header) if h.startswith(prefix))
        text = header[i][len(prefix):].strip()
        if other and text.endswith("]"):
            text = text[:-1].rsplit(" [", 1)[0].strip()
        if "Before submitting, " in text:  # drop the thank-you lead-in of the last box
            text = text.split("Before submitting, ", 1)[1]
            text = text[0].upper() + text[1:]
            text = text.split("  We greatly")[0].strip()
        answers = [" ".join(r[i].split()) for r in rows if r[i].strip()]
        found.append((qid, "Other (free text)" if other else "Closing comment", text, answers))
    return found


def free_text_page(entries, page, total):
    """Last page: the free-text answers, verbatim, grouped by question."""
    W, H, M = pdfm.W, pdfm.H, pdfm.MARGIN
    fig = plt.figure(figsize=(W, H), facecolor=sc.SURFACE)
    fig.text(M / W, pdfm.fy(0.45), "Free-text answers", fontsize=14, fontweight="bold",
             color=sc.INK, va="top")
    fig.text(M / W, pdfm.fy(0.8), "Source: raw survey export. Answers are verbatim and "
             "not linked to respondents.", fontsize=8, color=sc.INK2, va="top")
    y = 1.3
    for qid, label, question, answers in entries:
        color = sc.GROUPS[sc.group_of(qid)][1]
        fig.patches.append(plt.Rectangle((M / W, pdfm.fy(y + 0.2)), 0.012, 0.2 / H,
                                         transform=fig.transFigure, color=color))
        title = textwrap.wrap(f"{qid}  {question}", 80)
        fig.text((M + 0.2) / W, pdfm.fy(y), "\n".join(title), fontsize=9.5,
                 fontweight="bold", color=sc.INK, va="top", linespacing=1.3)
        y += len(title) * 0.2 + 0.1
        fig.text((M + 0.2) / W, pdfm.fy(y), f"{label}: {len(answers)} answer"
                 f"{'' if len(answers) == 1 else 's'}", fontsize=8, color=sc.INK2, va="top")
        y += 0.28
        for a in answers:
            lines = textwrap.wrap(a, 92)
            fig.text((M + 0.45) / W, pdfm.fy(y), "•", fontsize=9, color=color, va="top")
            fig.text((M + 0.65) / W, pdfm.fy(y), "\n".join(lines), fontsize=9,
                     color=sc.INK, va="top", linespacing=1.35)
            y += len(lines) * 0.17 + 0.14
        y += 0.3
    fig.text(0.5, pdfm.fy(H - 0.35), f"{page} / {total}", fontsize=8, color=sc.INK2,
             ha="center")
    return fig


def main(csv_path, out_dir, raw_path=None):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    n, questions = load_counts(csv_path)
    sc.N = n  # axis maximum and 35 % bold rule use the respondents in this CSV
    sc.MULTIPLE_CHOICE = {q["id"] for q in questions if q["multi"]}
    questions.sort(key=lambda q: sc.group_of(q["id"]))  # stable: survey order within a group
    free = load_free_text(raw_path) if raw_path else []
    total = len(questions) + 1 + (1 if free else 0)
    plt.rcParams.update({"pdf.fonttype": 42, "font.family": "DejaVu Sans"})
    # PDF is named like the raw material: results-survey932288.csv -> results-survey932288.pdf
    stem = Path(raw_path).stem if raw_path else Path(csv_path).stem.removesuffix("_counts")
    path = out / f"{stem}.pdf"
    with PdfPages(path, metadata={"Title": f"NEST user survey 932288: results (n={n})"}) as pdf:
        fig = pdfm.cover_page(questions, total)
        pdf.savefig(fig)
        plt.close(fig)
        for page, q in enumerate(questions, start=2):
            fig = pdfm.question_page(q, page, total)
            pdf.savefig(fig)
            plt.close(fig)
        if free:
            fig = free_text_page(free, total, total)
            pdf.savefig(fig)
            plt.close(fig)
    print(path, total, "pages, n =", n)


if __name__ == "__main__":
    main(*sys.argv[1:4])
