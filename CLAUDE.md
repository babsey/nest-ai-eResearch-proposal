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

## Conventions
- Proposal in English, DFG form 53.35 (09/26: §4.1 adds ethics-vote yes/no); Phase 1; write "objectives", never "research questions"
- Names: "NESTML model builder" (not neuron builder); AI hosts = Claude Code, Claude Desktop, Codex, Jupyter AI, VS Code, others; NEST Desktop assistant panel and model builder appear only as graphics in figures
- `materials/results-survey*.xlsx` are raw personal survey answers: gitignored, report only aggregates, ask before reading them
- Figures: label every plot as real (name NEST/Elephant version) or illustrative/synthetic; never present invented numbers as results

## Environment
- `uv venv .venv-nest --python 3.12 && uv pip install --python .venv-nest/bin/python nest-simulator==3.10.0 elephant==1.2.1 matplotlib` - NEST/Elephant env (gitignored)
- `.venv-nest/bin/python -m py_compile figures/*.py examples/*/*.py` - smoke check before commits (no test suite exists)
- New example: create `examples/<name>/` with README and add a row to the plan's Examples table; scripts take paths as arguments, run them inside the folder
- Regenerate a figure into `$(mktemp -d)` with its `make_*.py` and `cmp` against the committed SVG to check reproducibility
- `soffice --headless --convert-to png|pdf file.svg` - render figures; LibreOffice uses only the first font-family (put `DejaVu Sans Mono` first) and collapses leading spaces (use U+00A0)

## Gotchas
- NEST: changing `poisson_generator` rates between `nest.Run()` calls in one `Prepare()/Cleanup()` had no effect → use `nest.Simulate(dt)` per step in closed loops
- NEST structural plasticity needs `nest.EnableStructuralPlasticity()`; growth only happens while rates are below target
- Structural plasticity engram only forms if the network is at homeostatic equilibrium before stimulation (slow growth, long grow phase)
- STN–GPe DBS toy model: measure beta in GPe, not STN (DBS pulses entrain STN and distort its spectrum)
- HuMAM v2.0.2 (INM-6) runs with NEST 3.10 only with `pandas==2.2.3`; it executes external repo code, so ask the user before running it

