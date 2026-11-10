"""Aggregate the raw LimeSurvey answers (one row per respondent) into counts.

Reads survey/materials/raw/results-survey932288.csv (personal data, never copied) and
writes one CSV with a count per answer for every question. Free-text answers
are only counted, never copied. The Markdown results file supplies the answer
options, so options nobody chose appear with count 0.

Usage: make_survey_counts.py RAW.csv SURVEY.md OUT.csv
Output columns: question_id, question_type, question_text, item, answer, count,
percent_of_respondents, n_respondents
"""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

import make_survey_categories as sc  # parses the md (answer options per question)

HEADER = re.compile(r"^(G\d\dQ\w+?)(?:\[(\w+)\])?\.\s+(.*)$", re.S)
YES_NO = {"Yes", "No", "N/A", ""}
NO_ANSWER = "(no answer / not displayed)"


def split_header(h):
    """-> (question_id, subquestion code or None, question text, item label)."""
    m = HEADER.match(h.strip())
    if not m:
        raise ValueError(f"unexpected column header: {h[:50]!r}")
    qid, sub, rest = m.groups()
    item = ""
    if rest.endswith("]") and " [" in rest:
        rest, item = rest[:-1].rsplit(" [", 1)
    return qid, sub, rest.strip(), item.strip()


def main(raw_path, md_path, out_path):
    with open(raw_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)
    n = len(rows)
    md = {q["id"]: q for q in sc.parse(md_path)}

    cols = {}  # question id -> list of (column index, sub, text, item)
    for i, h in enumerate(header):
        qid, sub, text, item = split_header(h)
        cols.setdefault(qid, []).append((i, sub, text, item))

    out = []

    def emit(qid, qtype, text, item, answer, count):
        out.append([qid, qtype, text, item, answer, count,
                    round(100 * count / n, 2), n])

    for qid, items in cols.items():
        text = items[0][2]
        values = {i: [r[i].strip() for r in rows] for i, *_ in items}
        if qid == "G01Q00":  # consent line
            emit(qid, "consent", "Consent to data use", "", "I do consent",
                 sum(v != "" for v in values[items[0][0]]))
            continue
        if qid == "G04Q21":  # closing free-text comment box
            emit(qid, "free text", "Closing comment", "", "non-empty response",
                 sum(v != "" for v in values[items[0][0]]))
            continue
        for i, sub, _, item in items:  # "other" free-text boxes: count only
            if sub == "other":
                emit(qid, "free text", text, "Other (free text)", "non-empty response",
                     sum(v != "" for v in values[i]))
        data = [(i, sub, item) for i, sub, _, item in items if sub != "other"]
        if not data:
            continue
        sub_cols = [d for d in data if d[1]]
        all_yes_no = sub_cols and all(set(values[i]) <= YES_NO for i, _, _ in sub_cols)
        if all_yes_no:  # multiple choice: one Yes/No(/N/A) tally per option
            for i, _, item in sub_cols:
                c = Counter(values[i])
                for ans in ("Yes", "No") + (("N/A",) if c["N/A"] else ()):
                    emit(qid, "multiple choice", text, item, ans, c[ans])
        elif sub_cols:  # matrix: same answer scale for every sub-question
            scale = md[qid]["cols"] if qid in md else []
            for i, _, item in sub_cols:
                c = Counter(values[i])
                for ans in scale + [a for a in c if a and a not in scale]:
                    emit(qid, "matrix", text, item, ans, c[ans])
        else:  # single choice: options from the md, plus anything else observed
            i = data[0][0]
            c = Counter(values[i])
            opts = [re.sub(r"\s*\((?:AO|SQ)\d+\)$", "", r[0]) for r in md[qid]["raw"]
                    if r[0] not in sc.SKIP] if qid in md else []
            opts += [a for a in c if a and a not in opts]
            for ans in opts:
                emit(qid, "single choice", text, "", ans, c[ans])
            if c[""]:
                emit(qid, "single choice", text, "", NO_ANSWER, c[""])

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["question_id", "question_type", "question_text", "item", "answer",
                    "count", "percent_of_respondents", "n_respondents"])
        w.writerows(out)
    print(f"{out_path}: {len(out)} rows, {len(cols)} questions, n = {n} respondents")


if __name__ == "__main__":
    main(*sys.argv[1:4])
