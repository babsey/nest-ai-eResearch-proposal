# NEST AI Infrastructure

- **Call for research and technology:** `calls/DFG_e-Research-Technologien_Call.md`
- **Guidelines and supplementary information:** `calls/DFG_12-19_eResearch_guidelines.md`

Write a proposal about NEST AI infrastructure containing these elements:

- **NESTML:** Markup language for neuron and synapse models
- **NEST:** Simulations tool
- **NEST Desktop:** web-based frontend application
- **Elephant:** Analysis tool kit

IDEA: NEST AI infrastructure provides openAPIs that contains mcp servers and mcp client for various mcp host.

WORKFLOW (plan v3.11 §0 *Workflow*, figure `figures/nest_ai_mcp_workflow.svg`): each MCP server sits on a local `<name>-codium` engine and returns **ingredients, not code** with each tool result (result, templates, model/use-case references, an MCP prompt, `ui://` components); docs are MCP resources; the LLM agent in the AI host writes `session.py` (and `.nestml` files) and changes it only when the user asks; the engines validate, run and replay it. OpenAPI is kept only for the hosted backends (NEST Server for remote runs, Elephant Server).

## Files
- `NEST_AI_proposal_plan.md` - main plan (architecture, §0 Workflow, WP0–WP8, milestones, risks); keep it consistent when adding ideas; the other `NEST_AI_*.md` docs and the deck were updated to the workflow on 2026-12-10
- `NEST_AI_interface_concept.md` - §0 details split from the plan: NEST Desktop UI components for MCP clients (MCP Apps), standard AI/MCP interface concept (WP0), session script, network diagrams (Senk notation)
- `NEST_AI_decisions.md` - full text of the long decisions D1, D3, D8, D11, D12 (plan §1 keeps one line each) · `NEST_AI_plan_changelog.md` - version history of the plan (add new entries there, not in the plan header)
- `NEST_AI_nest_codium_remote_evaluation.md` - evaluation of nest-codium on a remote machine (D11; loopback test only, options A/B/C)
- `NEST_AI_desktop_server_vs_codium.md` - difference between NEST Desktop + NEST Server and NEST Codium (same content as deck page 9)
- `NEST_AI_servers.md` - §0 details split from the plan: `nest-codium` as backend of `nest-mcp` (NEST Server = remote runs), `nestml-codium` as engine of `nestml-mcp` (D12), NESTML Server, MCP client for the NESTML model builder
- `NEST_AI_environment_analysis.md` - environment analysis (proposal §1.2); facts marked **[verify]** are unchecked
- `NEST_AI_needs_analysis.md` (§1.1, requirements A1–A9) · `NEST_AI_questionnaires.md` (Q1–Q4) · `NEST_AI_guideline_evaluation.md` · `NEST_AI_open_tasks.md` (prioritised checklist; update when tasks are done)
- `usecases/<name>/` - one folder per use case: `README.md` (description, data, provenance, reproduction), data scripts (`*.py` → `.npz`), drawing scripts (`make_*.py` → `.svg`), figure; index in `usecases/README.md`; summary table in the plan (§0 Use cases)
- `NEST_AI_prototypes.md` - the one place for prototype paths and repository links; other docs link to it
- `figures/` - architecture figure; `ai-apps/<name>/` - AI apps, MCP clients (`nestml-model-builder/`, `nest-desktop-app/`); same layout as use cases; `latex_template/` - LaTeX proposal template
- `slides/` - `NEST_AI_infrastructure_concept_slides_plan.md` (deck outline) and the exported deck PDF (the deck artifact https://claude.ai/artifact/PP91aRUc5frca29b9XThW7 was rebuilt on 2026-12-09 and has 20 slides since slide 4 (MCP server) was added; pages 10 and 15 are page images there)
- `survey/` - survey 932288: `materials/raw/` (personal raw answers `.csv`/`.xlsx`, gitignored) + `materials/results-survey932288_counts.csv` (aggregates, tracked), `scripts/` (`make_survey_*.py`), `figures/` (charts, final PDF), `old/` (LimeSurvey export PDFs, n = 15 results md, old report)
  - regenerate from the repo root: `.venv-nest/bin/python survey/scripts/make_survey_pdf_counts.py survey/materials/results-survey932288_counts.csv survey/figures survey/materials/raw/results-survey932288.csv` → `survey/figures/results-survey932288.pdf` (named like the raw CSV); `make_survey_counts.py RAW_CSV MD OUT_CSV` rebuilds the counts; the scripts import each other, so keep them in one folder

## Conventions
- Proposal in English, DFG form 53.35 (09/26: §4.1 adds ethics-vote yes/no); Phase 1; write "objectives", never "research questions"
- NEST Desktop and NEST Codium have different data concepts (project vs. script); NEST Desktop was the inspiration for elements of NEST Codium (network graph, parameter editor), not their code (user, 2026-12-11)
- Names: "NESTML model builder" (not neuron builder); AI hosts = Claude Code, Claude Desktop, Codex, Jupyter AI, VS Code, others; NEST Desktop assistant panel and model builder appear only as graphics in figures
- "NEST workspace" = the session's `nest-codium` instance (folder names `nest-codium-workspace` stay); never label a session with the letter "S" (write "the session", `<session>`); session folder mirrors `~/.local/share`: `nestml/{docs,library,models}`, `nest/{docs,scripts,runs,modules}`; NESTML builds in `/tmp`, only the module goes to `nest/modules`
- Terminology: "use case" (`usecases/`, `*_usecase.*`, `make_*_usecase.py`), never "example"; apps/UI mockups live in `ai-apps/`. "NEST example", "FAQ examples" mean other things, keep them
- `nest-mcp` tools: `create_network`, `simulate`, `get_activity` (not `build_network`/`simulate_network`); MCP prompt names in the docs: `balanced_ei_network`, `stdp_synapse`, `explain_raster`; the `nest-codium` prototype already serves the prompts `build_network` (a prompt, not a tool) and `debug_simulation` plus docs/examples/scripts resources, but no script templates yet (checked 2026-12-10, `5d4d5e3`)
- Workflow figure `figures/nest_ai_mcp_workflow.svg`: three MCP servers, colours purple `nestml-mcp`, orange `nest-mcp` (incl. NEST Desktop tools), green `elephant-mcp`; a `<name>-codium` engine box under each (same colour, `elephant-codium` marked planned); the AI host box shows the NEST Desktop "student app" graphic
- `survey/materials/raw/` holds the raw personal survey answers (`results-survey*.xlsx`/`.csv`): gitignored, report only aggregates, ask before reading them
- Figures: label every plot as real (name NEST/Elephant version) or illustrative/synthetic; never present invented numbers as results
- Survey charts: one page per question, group colour by `group_of(qid)` (G01 blue, G02 orange, G03 green, G04 violet, G05 magenta), answers sorted by score, table under the chart in the same order, bold only answers > 35 % of respondents (none on the vertical G04Q20, y-max 5), multiple-choice questions say so on the x-axis; rating scales in `RATING_SORTED` (G04Q20) are ordered 1–7 by scale value, not by count
- Only two prototypes are relevant (user, 2026-12-11): `nest-codium` and `nestml-codium` with their MCP servers, in `../../prototypes/` (`nest-codium-workspace`, `nestml-codium-workspace`); each MCP server may sit on a local `<name>-codium` engine (`elephant-codium` is planned, no prototype); `nest-codium` is the backend of `nest-mcp`, not the NEST Server API (plan **D11**, decided by the user 2026-12-02); NEST Server is how simulations run on a remote machine (and the service behind NEST Desktop today)
- Plan D12 is decided (user, 2026-12-09): `nestml-codium` is the engine of `nestml-mcp`; the compile step (NESTML → C++ → module) is built into `nestml-codium` (`generate/`), not a separate NESTML Server service; the prototype has no NEST build yet (its generation check uses the Python target)
- Plan D11 is decided: `nest-codium` is the backend of `nest-mcp`, NEST Server runs simulations on a remote machine (option C, both per run); how the two connect stays open until `nest-codium` is tested on a real remote host (`NEST_AI_nest_codium_remote_evaluation.md`)

## Environment
- `uv venv .venv-nest --python 3.12 && uv pip install --python .venv-nest/bin/python nest-simulator==3.10.0 elephant==1.2.1 matplotlib` - NEST/Elephant env (gitignored)
- `.venv-nest/bin/python -m py_compile ai-apps/*/*.py usecases/*/*.py survey/scripts/*.py` - smoke check before commits (no test suite exists)
- Commit routine: run the smoke check, then `git add` files by name (never `-A`; leave `survey/materials/raw/` out; `slides/` is tracked since 18b6091, stage its files by name), commit with a message that says the smoke check passed and that no test suite exists
- New use case: create `usecases/<name>/` with README and add a row to the plan's Use cases table; scripts take paths as arguments, run them inside the folder
- After moving/renaming a folder or file: `grep -rn "<old>"`, then fix `NEST_AI_*.md` links, README back-links (`../../NEST_AI_proposal_plan.md#use-cases` / `#ai-apps`), `slides/*_plan.md`, the smoke-check line above, and the use-case counts in `NEST_AI_open_tasks.md` and `NEST_AI_guideline_evaluation.md`; check every relative `](path)` resolves
- Regenerate a figure into `$(mktemp -d)` with its `make_*.py` and `cmp` against the committed SVG to check reproducibility
- After editing a `make_*.py`: regenerate the SVG, then `soffice --headless --convert-to pdf|png` in the figure folder (a hand-edited SVG leaves PDF/PNG stale), `Read` the PNG to check overlap, and `cmp` the figures the edit should not touch. `.venv-nest` has Pillow: crop PNG regions to inspect details
- Large script edits: `s.replace(old, new)` with `assert s.count(old) == 1` in Python; a mismatch aborts before anything is written
- `soffice --headless --convert-to png|pdf file.svg` - render figures; LibreOffice uses only the first font-family (put `DejaVu Sans Mono` first), collapses leading spaces (use U+00A0) and renders SVG `<pattern>` fills (e.g. a dot grid) as black: draw explicit shapes on a white `<rect>`
- Regenerate use-case figures inside their folder: `make_*.py out.svg <npz…>` (args: humam `cc1.0 cc2.5 fc`; jupyter-ai `../mcp-client-chat/nest_ei_network.npz …_g4.npz`; spatial-activity `spatial_waves.npz spatial_frames.png`; multisim, nestml-model-builder none). After a pure text rename, `git diff --stat '*.svg'` should show only the renamed lines
- `figures/nest_ai_mcp_workflow.svg` has no `make_*.py`: edit the SVG directly, validate with `python3 -c "import xml.dom.minidom as m;m.parse(f)"` (no `xmllint`), then `soffice` to pdf and png in separate commands, not chained after the validator
- `images/`, `.claude/` are intentionally untracked unless asked; `slides/` is tracked since 18b6091 (see the slides PDF line below); check `materials/*.pdf` and the slides PDF for personal survey content before committing
- Prototype tests: in `../../prototypes/nest-codium-workspace` run `uv run python -m pytest -q` (plain `uv run pytest` fails with `No module named 'nest_codium'`); about 3 min; real-NEST tests need `NEST_PYTHON` and are skipped otherwise
- nest-codium screenshots: run `HOME=<scratch> uv run nest-codium --no-open --port N` in the prototype, with `<scratch>/.config/nest-simulator/settings.json` (`nest_python`, `isolation: rlimits`) and scripts in `<scratch>/.local/share/nest-simulator/scripts/` (otherwise the Setup panel opens and shows paths); the URL token is printed at start; drive it with `playwright-core` from the prototype's `ui/node_modules` and `~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome`; the right icon rail (x≈1582: findings, parameters, graph, activity) toggles panels; Run needs a dialog click
- nest-codium over HTTP: `create_server().run("streamable-http", host=…, port=…)` works, but the 1.29 MB `app.html` resource fails the SDK client's 1 MiB event limit
- `pkill -f "nest-codium …"` kills your own shell (exit 144): use `pkill -f "[n]est-codium …"` or kill by PID
- Slides PDF (`slides/NEST and AI – Concept.pdf`, 20 pages, six bookmarked sections, outline in `slides/*_plan.md`): all other pages are rasters (1920×1080, JPEG q85) with a text layer, so patch one by compositing: `pdftoppm -r 288` the page, render the figure PDF at 300 dpi, paste, then `PdfWriter(clone_from=...).pages[n].images[0].replace(img, quality=85)`; pages 1 (cover), 2 (need), 3 (core idea), 4 (MCP server), 5 (three tools), 6 (architecture; the figure PDF is merged in with `merge_transformed_page`, so it stays vector), 8 (three roles), 9 (comparison), 10 (NEST Codium), 16 (sessions), 17 (secure access) and 18 (specification) are vector pages made from an SVG (`width="1280" height="720" viewBox="0 0 1920 1080"`, font Lato, `soffice --convert-to pdf` gives 960×540 pt) and swapped in with pypdf; their generator scripts live only in the session scratchpad, so rebuild from the PDF text; re-add the bookmarks after rebuilding (`add_outline_item(title=…, page_number=…)`); pypdf and Pillow are not in `.venv-nest`, use a scratch venv (`uv venv` + `uv pip install pypdf pillow`); `cmp` an untouched page (`pdftoppm -r 40`) to confirm

## Gotchas
- NEST: changing `poisson_generator` rates between `nest.Run()` calls in one `Prepare()/Cleanup()` had no effect → use `nest.Simulate(dt)` per step in closed loops
- NEST structural plasticity needs `nest.EnableStructuralPlasticity()`; growth only happens while rates are below target
- Structural plasticity engram only forms if the network is at homeostatic equilibrium before stimulation (slow growth, long grow phase)
- STN–GPe DBS toy model: measure beta in GPe, not STN (DBS pulses entrain STN and distort its spectrum)
- HuMAM v2.0.2 (INM-6) runs with NEST 3.10 only with `pandas==2.2.3`; it executes external repo code, so ask the user before running it
- GateGuard hooks block the first Bash/Edit of a session until you state facts (files touched, what the change does); a `find … -exec rm -rf` is blocked as destructive (`__pycache__` is gitignored, so skip deleting it); any `git checkout --`/`restore` counts as destructive too: state files, rollback and the user's verbatim instruction in the message right before the call, and if it still blocks, skip the cleanup
- Use absolute paths or `( cd dir && … )` subshells: a bare `cd usecases` leaks into later Bash calls
- Some use cases reuse another use case's data (`jupyter-*` and `benchmark` use `../mcp-client-chat/nest_ei_network.py`; `ai-apps/nest-desktop-app` uses `usecases/brunel-publication/brunel_states.npz` and its own `brunel_state_b_ei.npz`); keep those relative links when moving or renaming folders
- Simulation scripts (NEST runs) are not re-run by the smoke check; only `py_compile` and figure `cmp` are
- Survey n: reports and the needs analysis (v3) use n = 16 from `results-survey932288_counts.csv`; the old LimeSurvey export (`survey/old/Survey_932288_NEST.pdf`) has 15 records and its numbers differ (e.g. "3-5 years" 5 vs 6); the CSV has no respondent id, so the extra row cannot be identified
- Survey numbers live in `NEST_AI_needs_analysis.md` and are mirrored in the plan's "Needs analysis" row, `NEST_AI_open_tasks.md`, `NEST_AI_guideline_evaluation.md` and `slides/*_plan.md`: after a recount update all of them, then `grep -rnE "n = 15|of 15"` outside `survey/old/` and `.claude/`
- Counts CSV bases: `N/A` and `(no answer / not displayed)` rows are not respondents (G05Q47 13 answered, G03Q39 and G03Q40 14); give both "of all 16" and "of those who answered"; free text appears only as "non-empty", so paraphrased quotes cannot be re-checked without the raw CSV (ask first)
- `GXX` is the question-ID prefix, not the topic: G02Q01 is NESTML experience, G03Q01 is Elephant experience, G04Q20 is the AI-framework interest rating; `GROUP_OF` in `make_survey_categories.py` regroups G03Q01 under G04 (Elephant: analysis), G01Q01/Q19/Q37 under G02 (NEST) and G04Q20 under G05 (AI), so use `group_of(qid)`, never `qid[:3]`
- GateGuard: a new file's Write needs a Glob/Grep/`find` search in an earlier turn (not the same batch) plus stated facts; the same applies to a full `Write` over an existing file (state the 4 facts: superseded doc, referenced from, why not edit, verbatim instruction); write the facts as plain text in a message, then retry the call in the next one; even `rm -rf` of a temp dir is blocked, so use `mkdir -p` and overwrite
- `.~lock.<file>#` next to a data file means LibreOffice has it open
- Regenerating survey figures rewrites every SVG/PNG with byte noise (content identical): commit only the figures whose question changed. `.gitignore` currently has no `survey/materials/raw/` rule, so raw answers show as untracked: stage by name, never `git add -A` or `git add survey`
- `figures/nest_ai_mcp_workflow.svg`: a canvas change touches three places (`height`, `viewBox` and the white background `<rect>`); footer lines are one `<text>` each at 16 px spacing; write `&lt;name&gt;` in text, a bare `<name>` breaks the XML
