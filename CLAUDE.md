# NEST AI Infrastructure

- **Call for research and technology:** `DFG_e-Research-Technologien_Call.md`
- **Guidelines and supplementary information:** `DFG_12-19_eResearch_guidelines.md`

Write a proposal about NEST AI infrastructure containing these elements:

- **NESTML:** Markup language for neuron and synapse models
- **NEST:** Simulations tool
- **NEST Desktop:** web-based frontend application
- **Elephant:** Analysis tool kit

IDEA: NEST AI infrastructure provides openAPIs that contains mcp servers and mcp client for various mcp host.

## Files
- `NEST_AI_proposal_plan.md` - main plan (architecture, WP0–WP8, milestones, risks); keep it consistent when adding ideas
- `NEST_AI_environment_analysis.md` - environment analysis (proposal §1.2); facts marked **[verify]** are unchecked
- `NEST_AI_needs_analysis.md` (§1.1, requirements A1–A8) · `NEST_AI_questionnaires.md` (Q1–Q4) · `NEST_AI_guideline_evaluation.md` · `NEST_AI_open_tasks.md` (prioritised checklist; update when tasks are done)
- `examples/<name>/` - one folder per example: `README.md` (description, data, provenance, reproduction), data scripts (`*.py` → `.npz`), drawing scripts (`make_*.py` → `.svg`), figure; index in `examples/README.md`; summary table in the plan (§0 Examples)
- `figures/` - architecture figure and NESTML model builder figure; `template/` - LaTeX proposal template
- `survey/` - survey 932288: `materials/raw/` (personal raw answers `.csv`/`.xlsx`, gitignored) + `materials/results-survey932288_counts.csv` (aggregates, tracked), `scripts/` (`make_survey_*.py`), `figures/` (charts, final PDF), `old/` (LimeSurvey export PDFs, n = 15 results md, old report)
  - regenerate from the repo root: `.venv-nest/bin/python survey/scripts/make_survey_pdf_counts.py survey/materials/results-survey932288_counts.csv survey/figures survey/materials/raw/results-survey932288.csv` → `survey/figures/results-survey932288.pdf` (named like the raw CSV); `make_survey_counts.py RAW_CSV MD OUT_CSV` rebuilds the counts; the scripts import each other, so keep them in one folder
  - `make_survey_categories.py`, `make_survey_pdf.py`, `make_survey_results.py` take the n = 15 results md (now `survey/old/Survey_932288_NEST.md`) as an argument

## Conventions
- Proposal in English, DFG form 53.35 (09/26: §4.1 adds ethics-vote yes/no); Phase 1; write "objectives", never "research questions"
- Names: "NESTML model builder" (not neuron builder); AI hosts = Claude Code, Claude Desktop, Codex, Jupyter AI, VS Code, others; NEST Desktop assistant panel and model builder appear only as graphics in figures
- `survey/materials/raw/` holds the raw personal survey answers (`results-survey*.xlsx`/`.csv`): gitignored, report only aggregates, ask before reading them
- Figures: label every plot as real (name NEST/Elephant version) or illustrative/synthetic; never present invented numbers as results
- Survey charts: one page per question, group colour by `group_of(qid)` (G01 blue, G02 orange, G03 green, G04 violet, G05 magenta), answers sorted by score, table under the chart in the same order, bold only answers > 35 % of respondents (none on the vertical G04Q20, y-max 5), multiple-choice questions say so on the x-axis; rating scales in `RATING_SORTED` (G04Q20) are ordered 1–7 by scale value, not by count

## Environment
- `uv venv .venv-nest --python 3.12 && uv pip install --python .venv-nest/bin/python nest-simulator==3.10.0 elephant==1.2.1 matplotlib` - NEST/Elephant env (gitignored)
- `.venv-nest/bin/python -m py_compile figures/*.py examples/*/*.py` - smoke check before commits (no test suite exists)
- New example: create `examples/<name>/` with README and add a row to the plan's Examples table; scripts take paths as arguments, run them inside the folder
- Regenerate a figure into `$(mktemp -d)` with its `make_*.py` and `cmp` against the committed SVG to check reproducibility
- `soffice --headless --convert-to png|pdf file.svg` - render figures; LibreOffice uses only the first font-family (put `DejaVu Sans Mono` first) and collapses leading spaces (use U+00A0)
- `images/`, `slides/`, `.claude/` are intentionally untracked unless asked; check `materials/*.pdf` for personal survey content before committing

## Gotchas
- NEST: changing `poisson_generator` rates between `nest.Run()` calls in one `Prepare()/Cleanup()` had no effect → use `nest.Simulate(dt)` per step in closed loops
- NEST structural plasticity needs `nest.EnableStructuralPlasticity()`; growth only happens while rates are below target
- Structural plasticity engram only forms if the network is at homeostatic equilibrium before stimulation (slow growth, long grow phase)
- STN–GPe DBS toy model: measure beta in GPe, not STN (DBS pulses entrain STN and distort its spectrum)
- HuMAM v2.0.2 (INM-6) runs with NEST 3.10 only with `pandas==2.2.3`; it executes external repo code, so ask the user before running it
- GateGuard hooks block the first Bash/Edit of a session until you state facts (files touched, what the change does); a `find … -exec rm -rf` is blocked as destructive (`__pycache__` is gitignored, so skip deleting it); any `git checkout --`/`restore` counts as destructive too: state files, rollback and the user's verbatim instruction in the message right before the call, and if it still blocks, skip the cleanup
- Use absolute paths or `( cd dir && … )` subshells: a bare `cd examples` leaks into later Bash calls
- Some examples reuse another example's data (`jupyter-*` and `benchmark` use `../mcp-client-chat/nest_ei_network.py`); keep those relative links when moving or renaming folders
- Simulation scripts (NEST runs) are not re-run by the smoke check; only `py_compile` and figure `cmp` are
- Survey n differs: the LimeSurvey export (`survey/old/Survey_932288_NEST.pdf`, used by the needs analysis) has 15 records, the raw CSV has 16 and its counts differ (e.g. "3-5 years" 6 vs 5); the CSV has no respondent id, so the extra row cannot be identified. Keep reports on n = 15 until the user decides; `results-survey932288_counts.csv` uses n = 16
- `GXX` is the question-ID prefix, not the topic: G02Q01 is NESTML experience, G03Q01 is Elephant experience, G04Q20 is the AI-framework interest rating; `GROUP_OF` in `make_survey_categories.py` regroups G03Q01 under G04 (Elephant: analysis), G01Q01/Q19/Q37 under G02 (NEST) and G04Q20 under G05 (AI), so use `group_of(qid)`, never `qid[:3]`
- GateGuard: a new file's Write needs a Glob/Grep/`find` search in an earlier turn (not the same batch) plus stated facts; even `rm -rf` of a temp dir is blocked, so use `mkdir -p` and overwrite
- `.~lock.<file>#` next to a data file means LibreOffice has it open
- Regenerating survey figures rewrites every SVG/PNG with byte noise (content identical): commit only the figures whose question changed. `.gitignore` currently has no `survey/materials/raw/` rule, so raw answers show as untracked: stage by name, never `git add -A` or `git add survey`
