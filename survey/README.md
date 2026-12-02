# Survey 932288: NEST community survey

LimeSurvey survey on how researchers use NEST, NESTML and Elephant and what they expect from AI support
(needs analysis, proposal §1.1). **n = 16** respondents (captured 10.11.2026).

- Results as text: [survey932288_summary.md](survey932288_summary.md)
- Charts, one page per question: [figures/results-survey932288.pdf](figures/results-survey932288.pdf);
  single charts in `figures/survey_questions/`
- Aggregated counts (tracked): [materials/results-survey932288_counts.csv](materials/results-survey932288_counts.csv)
- Interpretation: [../NEST_AI_needs_analysis.md](../NEST_AI_needs_analysis.md)

## Layout

| Path | Content |
|---|---|
| `materials/raw/` | Personal raw answers (`.csv`/`.xlsx`). **Not published**: report only aggregates |
| `materials/` | Aggregated counts CSV |
| `scripts/` | `make_survey_*.py`; they import each other, keep them in one folder |
| `figures/` | Charts and the final PDF |
| `old/` | Earlier LimeSurvey export PDFs (15 records, numbers differ), old report |

## Regenerate

From the repo root:

```bash
.venv-nest/bin/python survey/scripts/make_survey_pdf_counts.py \
  survey/materials/results-survey932288_counts.csv survey/figures \
  survey/materials/raw/results-survey932288.csv
```

This writes `survey/figures/results-survey932288.pdf`. `make_survey_counts.py RAW_CSV MD OUT_CSV` rebuilds the
counts. Regenerating rewrites every chart file with byte noise: commit only the figures whose question changed.

## Notes

- Question-ID prefixes (`G01`…) are not topics; use `group_of(qid)` in `make_survey_categories.py`.
- In the counts CSV, `N/A` and `(no answer / not displayed)` are not respondents.
