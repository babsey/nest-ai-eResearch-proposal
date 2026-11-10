# Needs analysis (Bedarfsanalyse): NEST AI infrastructure

*Draft v2, 2026-11-10 (v1: 2026-11-08). v2 replaces the E3 numbers by the LimeSurvey statistics export `survey/old/Survey_932288_NEST.pdf` (N = 15, aggregates only) and adds modelling focus, tool use and priorities. For proposal section 1.1 and the Part C attachment "Needs analysis". Related: [plan](NEST_AI_proposal_plan.md) · [environment analysis](NEST_AI_environment_analysis.md) · [guideline evaluation](NEST_AI_guideline_evaluation.md).*

**DFG requirement** (12.19 §2.2.1): *"The academic need for a project must be plausibly demonstrated based on a needs analysis (e.g. surveys, workshops, round tables, analyses, studies, etc.) … The needs analysis is the key element in terms of the rationale of a proposal."* FAQ: needs must come from relevant communities; workshops, surveys, theses and letters of support count; existing information may be reused.

---

## 1 Evidence base

| # | Source | Method | Participants | Date | Status |
|---|---|---|---|---|---|
| E1 | Expert workshops | 4 individual online workshops with prototype demo and structured discussion | 4 prospective users: computational neurophysics/theory · neuro-engineering/education · clinical and industrial neurotechnology · experimental biology/teaching | Jun–Oct 2025 | done (notes) |
| E2 | Online survey 1 (LimeSurvey) | questionnaire on tools, workflows, obstacles, wishes | 12 responses (5 complete, 7 partial) | 2025 | done; its numbers are **not** in the 2026 export, see §6 |
| E3 | **Survey 932288 "NEST"** (workflows, modelling focus, tools, AI) | LimeSurvey statistics export, 27 pages, aggregates only | **15** responses at Bernstein Conference 2026 and an international NEST Workshop; 80 % use NEST regularly | 2026 | done (v2) |
| E4 | Usage data | EBRAINS NEST Desktop service | > 650 students in STEM lab courses (Jan 2024 – Apr 2026) | 2024–26 | done |
| E5 | Applicants' own development | NEST Server, NESTML Server prototype, NEST Desktop, proof-of-concept examples (NEST 3.10 / Elephant 1.2.1) | — | 2026 | done (see plan §0) |
| E6 | Pilot test generic LLM vs. LLM + NEST AI MCP | 5 benchmark tasks | — | — | **to do** (§5) |
| E7 | Letters of support | user groups, infrastructure partners | target 4–6 | — | **to do** (§5) |

All personal data are used only in aggregated form (consent was part of the questionnaire: *"The raw data is not published and is only used in a cumulative form in reports."*). The export contains two single free-text answers; they are paraphrased, not quoted.

**Limits of E3 (state them in the proposal):** N = 15, recruited at two expert meetings, so the sample is NEST-friendly (80 % regular users) and experienced (80 % have 3 or more years of research experience, 47 % more than 5). Percentages are shares of all 15 respondents unless a base is given; a few questions were skipped (3 respondents on the AI roles and NESTML feature questions, 2 not shown the NEST Desktop question). The data indicate demand in the core NEST community; they do not measure the wider field.

---

## 2 Key findings

### 2.1 Respondents and AI use (E3, n = 15)

| Finding | Value | Basis |
|---|---|---|
| Research experience of 3 years or more | 12 of 15 (80 %); more than 5 years: 7 (47 %) | G01Q005 |
| NEST: regular users | 12 of 15 (80 %); 1 occasional, 2 know it but never used it | G01Q01 |
| NESTML: use | 3 regular, 4 occasional (47 % have used it); 6 heard of it, 2 not | G02Q01 |
| Elephant: use | 0 regular, 3 occasional (20 %); 5 heard of it, **7 (47 %) not** | G03Q01 |
| **Use LLMs (e.g. ChatGPT, Claude) in their scientific work** | **12 of 15 (80 %)**: 5 regularly, 7 occasionally; **3 (20 %) have no interest** | G05Q46 |
| **Interest in an AI-assisted tool** (prototype, run, visualise, analyse, inspect, validate) | **≥ 5 on a 7-point scale: 11 of 15 (73 %)** · ≥ 6: 8 (53 %) · "7": 4 (27 %) · mean 5.1 · ≤ 4: 4 (27 %), 1 "not at all interested" | G04Q20 |

### 2.2 What the AI should do (E3, G05Q47)

12 of 15 respondents answered; 3 did not (the same number as the 3 who have no interest in LLMs, but the aggregate export cannot show whether they are the same people).

| Role of the AI assistant | All 15 | Of the 12 who answered | NEST AI component |
|---|---|---|---|
| Code generation (NESTML equations, model dynamics, simulation scripts) | 9 (60 %) | 75 % | `nestml-mcp`, NESTML model builder client, `export_script` |
| Suggest simulation setups and network parameters | 8 (53 %) | 67 % | `nest-mcp`, `nest-desktop-mcp` (network graph, parameter editor) |
| Recommend analysis pipelines | 7 (47 %) | 58 % | `elephant-mcp` with NEAO-described tools |
| Automatic documentation and experiment logging (provenance) | 7 (47 %) | 58 % | session script and provenance in the interface spec (WP0) |
| Syntax checking and error debugging | 6 (40 %) | 50 % | `validate_model` with structured errors |
| Contextual help and manual assistance | 6 (40 %) | 50 % | MCP resources: docs, model library, prompts (WP4) |

### 2.3 Obstacles in current workflows (E1, E3 G05Q43, n = 15)

| Obstacle | Evidence | Addressed by |
|---|---|---|
| Cumbersome edit–compile–test loops | **7 (47 %)** (E3); fast turnaround and debugging essential (E1, theory and neuro-engineering) | session-held NESTML modules, compile cache, structured errors, model builder build loop |
| Installation, dependency and version problems | **6 (40 %)** (E3); web/cloud strongly preferred (E1) | local-first servers; hosted gateway as an option (see §2.5) |
| Difficult model validation | **5 (33 %)** (E3); implementation errors in published models, widened by agentic coding | visual verification via NEST Desktop components, standard test protocols, reference comparison |
| Uninformative or cryptic error messages | 4 (27 %) (E3); E1 (neuro-engineering) | structured error format (WP0) |
| Steep onboarding barrier for students and experimental collaborators | 4 (27 %) (E3); E1 (experimental biology), > 650 students (E4) | AI + graphical components lower the entry barrier |
| Exporting raw data or publication-ready figures | 3 (20 %) | `export_script`, figure export in components |
| Disconnected workflows (separate simulation, scripting, plotting tools) | 2 (13 %) | one session across all tools |
| Reproducibility and sharing of workflows | **1 (7 %)** | session script (WP0); weak direct demand, see §2.5 |
| Elephant not known or not used; ad-hoc scripts instead | **93 % (14 of 15) regularly use custom Python scripts** (NumPy, SciPy, Matplotlib); 47 % have not heard of Elephant | `elephant-mcp`: the AI proposes validated methods and makes Elephant discoverable |

One respondent added a wish to visualise the motor response in the time domain (closed-loop robotics example).

### 2.4 Capabilities in demand (E3, n = 15)

| Capability | Count (share) | Question | Plan |
|---|---|---|---|
| Rapid parameter space exploration and screening | 10 (67 %) | G05Q44 | `simulate_network` sweeps, HPC jobs |
| Automated performance profiling and bottleneck detection | 9 (60 %) | G05Q44 | not in the plan, see §4 |
| Direct simulation export and execution on HPC clusters | 7 (47 %) | G05Q44 | `submit_hpc_job` (HuMAM, microcircuit examples) |
| Rapid prototype development for models and analysis | 6 (40 %) | G05Q44 | NESTML model builder, NEST Desktop |
| Import of experimental data for model comparison | 3 (20 %) | G05Q44 | Neo-compatible activity schema (WP0) |
| Instant browser/cloud access without installation | **1 (7 %)** | G05Q44 | hosted gateway (WP5) |
| Correlation and synchrony analysis | 11 (73 %) | G04Q42 | `elephant-mcp.correlation_coefficient` (chat example) |
| Basic spike statistics | 10 (67 %) | G04Q42 | `elephant-mcp` |
| Time-resolved activity, higher-order correlations | 7 each (47 %) | G04Q42 | activity explorer, Elephant (WP2) |
| Spectral analysis | 6 (40 %) | G04Q42 | `elephant-mcp.welch_psd` (DBS example) |
| Dimensionality reduction, functional connectivity, tuning curves | 5 / 4 / 4 | G04Q42 | Elephant (later) |
| Interactive data inspection | 9 (60 %) | G05Q45 | activity explorer, analysis view |
| Network visualisation from the simulation script | 8 (53 %) | G05Q45 | `network-graph` component, `render_network_diagram` |
| Interactive plot inspection | 7 (47 %) | G05Q45 | activity explorer |
| Publication-ready vector figure export | 5 (33 %) | G05Q45 | figure export in components |
| Interactive **provenance** inspection | **1 (7 %)** | G05Q45 | `simulation-script` component (see §2.5) |

Model sizes planned for the next three years (G01Q19): small prototypes (< 1 000 neurons) 4 (27 %), medium 1 000–50 000 neurons 3 (20 %), **large-scale > 50 000 neurons 5 (33 %)**, multi-scale co-simulation 3 (20 %). Large-scale and co-simulation together: 8 of 15 (53 %).

Qualitative statement (E3, earlier wave): *"NEST Desktop and NESTML would be a great combination to test and develop new models with support of LLMs."* Additional E1 and E2 demands (validated model catalogue for clinical and industrial users; STDP, structural plasticity, astrocytes, heterosynaptic interactions; 160 000-neuron models) remain qualitative.

### 2.5 Modelling focus and what the numbers mean for priorities (E3)

| Topic | Result | Reading |
|---|---|---|
| What respondents change from standard implementations (G03Q38) | network connectivity/architecture **8 (53 %)**; custom neuron or synapse models 3 (20 %); both 3 (20 %); neither 1 | 11 of 15 (73 %) modify networks, 6 of 15 (40 %) models: **network building and parameter handling matter more than NESTML model writing** |
| Active focus areas (G02Q36) | point neurons 13 (87 %); plasticity (STDP, short-term) 10 (67 %); theory-driven networks 6 (40 %); spatial networks 5 (33 %); structural plasticity 4 (27 %); connectome-based 3 (20 %); multi-compartment 2; astrocytes/biophysical 2 | planned for the future: astrocytes/biophysical 8, connectome-based 7, multi-compartment 6, structural plasticity 5: growth areas where NESTML is needed |
| Role of learning and plasticity (G01Q37) | central focus 7 (47 %); applied component 2; planned 5 (33 %); not relevant 1 | plasticity models stay a core use case (STDP builder, structural plasticity example) |
| Most important when describing custom models (G03Q39, 12 answered) | differential equations 10 (67 %); clear syntax error reporting 8 (53 %); ready-to-use community templates 7 (47 %); complex synapse state variables 5 (33 %); **fast compilation and iterative testing 3 (20 %)** | grounding with templates and structured errors matter; compile speed is a secondary request |
| Interest in custom models in NEST Desktop via NESTML (G03Q40, 13 shown) | yes 7 (47 %), don't know 6, no 0 | supports the model builder client, no rejection |

Three observations that change emphasis in the plan:

1. **Hosted access is not the main driver.** Only 1 of 15 values instant browser/cloud access, although 6 of 15 report installation problems. Present installation relief as a benefit of local-first MCP servers (pip, container), with the hosted gateway as a test service for courses (E4: > 650 students) and not as the headline.
2. **Provenance is wanted as logging, not as a viewer.** 7 of 15 want automatic experiment logging by the AI; only 1 wants interactive provenance inspection and 1 names reproducibility as a pain point. The session script supports the logging need; justify it mainly by trust in AI output (A3) and by the data quality argument in §2.6, not by a stated reproducibility need.
3. **Network building comes before model writing.** Connectivity changes (73 %), parameter exploration (67 %) and network visualisation (53 %) outrank NESTML work (40 %). `nest-mcp`, `nest-desktop-mcp` and the network graph and parameter components come first; the NESTML model builder client second.

### 2.6 The new risk created by AI (draft §1, E3)

Researchers, especially less experienced ones, increasingly generate simulation and analysis code with agentic coding tools (80 % of respondents already use LLMs). The gap between the intended model and its implementation widens, and errors get harder to find (33 % already name model validation as a pain point). Generic AI assistants have no access to validated tools, cannot check NESTML or NEST input, and give no provenance. **The need is therefore not "more AI", but AI that works through validated, standard interfaces and whose results the researcher can check visually**: the core idea of NEST AI. Dissent exists: 3 of 15 have no interest in LLMs and one respondent does not want an integrated tool, so opt-in use and a human-on-the-loop design are part of the concept.

---

## 3 Target groups and usage scenarios

| Target group | Size indicator | Main need | Usage scenario (figure) |
|---|---|---|---|
| Students and teachers | > 650 students in courses (E4) | no installation, guidance, learning NESTML | MCP client with network graph and activity explorer ([chat example](examples/mcp-client-chat/nest_ai_chat_example.svg)) |
| Network modellers (largest group in E3) | 11 of 15 modify network architecture; 67 % want parameter exploration | build, vary and inspect networks | [network notation](examples/network-notation/notation_example.svg), [chat example](examples/mcp-client-chat/nest_ai_chat_example.svg) |
| Model developers (theory) | E1; 6 of 15 modify neuron/synapse models | new neuron/synapse models, fast debug loop | [NESTML model builder](figures/nestml_model_builder.svg) |
| Analysts / experimentalists | E1, E3 (73 % correlation analysis; 14 of 15 use own scripts; 47 % do not know Elephant) | validated analysis without scripting | Elephant via MCP, [Jupyter AI](examples/jupyter-ai/jupyter_ai_example.svg) |
| Large-scale modellers | E1, E3 (8 of 15 plan > 50 000 neurons or co-simulation; 47 % HPC export) | HPC, multi-area models | [HuMAM](examples/humam/humam_example.svg), [microcircuit](examples/microcircuit/microcircuit_example.svg) |
| Plasticity researchers (e.g. Rotter lab) | E3 (10 of 15 active in plasticity, 4 in structural plasticity) | mechanisms beyond built-in models | [structural plasticity](examples/structural-plasticity/sp_example.svg) |
| Neuro-engineering, robotics | E1, E3 (co-simulation 20 %) | closed loop, neuromorphic targets | [robotics](examples/robotics/robotics_example.svg) |
| Clinical and industrial users | E1 | validated models, devices | [DBS twin](examples/dbs-twin/dbs_twin_example.svg) (outlook) |
| Infrastructure operators (EBRAINS, JSC) | — | standard interfaces, sessions, AAI | hosted gateway (WP5) |

---

## 4 Requirements derived for NEST AI

The NEST Desktop draft lists R1–R4 (model development, analysis, infrastructure, assistance). For NEST AI, R4 is broken down into concrete, traceable requirements:

| ID | Requirement | Evidence | Objective / WP |
|---|---|---|---|
| A1 | **Standard AI interface** to NEST, NESTML, Elephant and NEST Desktop that works with the AI tools researchers already use | E3: 12 of 15 (80 %) use LLMs, 11 of 15 (73 %) interested in an AI-assisted tool | O1, O3 · WP0, WP2 |
| A2 | **Validated execution:** the AI calls tested tools (NEST Server, NESTML toolchain, Elephant) instead of writing free code; errors come back in structured form | E1; E3: debugging 6 (40 %), validation pain 5 (33 %), cryptic errors 4 (27 %) | O2, O3 · WP1, WP2 |
| A3 | **Human verification:** every AI change is visible, checkable and undoable in graphical components | draft §1 (agentic coding), E1; E3: interactive data inspection 9 (60 %), network view 8 (53 %) | O4 · WP3 |
| A4 | **Model development with AI:** draft, check, compile and test NESTML models in one session | E3: code generation 9 (60 %), custom models in NEST Desktop 7 of 13 yes, 0 no; 6 of 15 modify models | O3, O4 · WP2, WP3 |
| A5 | **Analysis guidance:** the AI proposes and runs validated Elephant methods | E3: pipelines 7 (47 %), correlation 11 (73 %), 14 of 15 custom scripts, 47 % unaware of Elephant | O3 · WP2, WP4 |
| A6 | **Provenance by default:** every AI action recorded and exportable (as a script and log, not as a separate viewer) | E3: experiment logging 7 (47 %); provenance viewer 1 (7 %) | O1 · WP0 |
| A7 | **Easy start and scalable:** local installation without dependency trouble, hosted test service for courses, path to HPC | E1; E3: installation pain 6 (40 %), HPC 7 (47 %), 8 of 15 large-scale or co-simulation; browser access valued by 1 (7 %) | O5 · WP5 |
| A8 | **Grounding and help:** docs, model library and prompts as AI resources | E1 (model catalogue); E3: contextual help 6 (40 %), community templates 7 (47 %) | O3 · WP4 |
| A9 | **Network building and parameter exploration** as the primary workflow (new in v2) | E3: connectivity modification 11 of 15 (73 %), parameter exploration 10 (67 %), setups 8 (53 %) | O3, O4 · WP2, WP3 |

**Not covered by the plan yet:** automated performance profiling and bottleneck detection (9 of 15, 60 %; second most requested feature). Decide whether to add a `profile_simulation` tool (timers and memory from NEST kernel status, spike-communication statistics) to `nest-mcp` or to leave it out; see the open tasks.

**Priority implied by E3:** A9, A2, A3 and A5 first; A4 (model builder) second; A7 hosted operation as a test service.

---

## 5 Remaining data collection (before submission)

*Instruments: [NEST_AI_questionnaires.md](NEST_AI_questionnaires.md) (Q1 main survey, Q2 pilot test feedback, Q3 interview guide, Q4 infrastructure partners).*

| Step | Purpose | Method | Output | When |
|---|---|---|---|---|
| 1 | Fix the survey numbers | **done (v2):** N = 15 from the LimeSurvey export; all percentages recomputed | corrected tables | done |
| 2 | **Pilot test** (E6) | 5 tasks (e.g. build E/I network, write STDP synapse in NESTML, compute correlations, find a parameter error, export script); generic LLM vs. LLM + NEST AI proof-of-concept MCP servers; measure valid output, time, number of corrections | quantitative evidence for A1–A5, A9 and baseline for success criteria X/Y | weeks 2–6 |
| 3 | Short interviews on AI concerns (4–6) | trust, validation, data privacy (which data may go to which LLM), preferred AI hosts, teaching use; include the respondents without LLM interest | qualitative evidence for A3, A6, legal section | weeks 3–5 |
| 4 | Usage statistics (E4 extended) | EBRAINS NEST Desktop sessions, PyPI/conda downloads of NEST, NESTML, Elephant, nest-server; citations | relevance evidence | week 3 |
| 5 | Letters of support (E7) | course leaders, NEST Initiative, EBRAINS, JSC, NRP / neuromorphic groups, HuMAM team, clinical partner | attachment | weeks 6–10 |
| 6 | Larger sample (Q1) | broaden beyond the NEST workshop audience (target ≥ 60 responses), ask AI host preference and AI concerns | evidence beyond N = 15 | weeks 2–8 |

`survey/old/Survey_932288_NEST.pdf` (aggregates) is in the project folder. The raw answer files `survey/materials/raw/results-survey932288*.xlsx` contain personal data: they are gitignored; only aggregates go into reports.

---

## 6 Issues found in the NEST Desktop draft and in earlier numbers

- **Sample size resolved:** the LimeSurvey export reports **15 records**. The earlier "13 of 16" and the percentages derived from n = 16 (38, 44, 50, 69, 75, 81 %) do **not** match this export. All E3 numbers in this document are now recomputed from the export.
- **Changes against v1:** LLM use 12 of 15 (80 %, v1: 13 of 16); interest ≥ 5: 73 % (v1: 75 %); code generation 60 % of all (v1: 69 % of LLM users); setups 53 % (62 %); pipelines and logging 47 % (62 %); debugging 40 % (54 %); edit–compile–test 47 % (50 %); installation 40 % (44 %); validation 33 % (38 %); parameter exploration 67 % (69 %); HPC 47 % (50 %); correlation 73 % (75 %); spectral 40 % (50 %); time-resolved and higher-order 47 % (50 %).
- **Open question about E2:** v1 attributed workflow, plasticity and "AI helper" statements to the 12-response survey E2. The 2026 export already contains the workflow, plasticity, tool and AI questions in one survey. Confirm whether E2 is a separate earlier wave or the same survey; if separate, report it as its own source with its own N.
- **The NEST Desktop draft (`part_one.tex`, now only in the zip) must be corrected** to the same numbers; the NEST Desktop proposal and this one must report identical survey numbers.
- **Bases of percentages:** state the base for each list (all 15, or the 12 who answered the AI-role question).
- **Duplicated paragraphs:** the paragraphs on experimental biologists/teachers and on the first online survey appear twice in `part_one.tex`. Delete one copy.
- **Typo:** "enngage" in the introduction.
- **Wording:** "decisively confirm" is strong for n = 15; DFG reviewers prefer "support" or "indicate".
- **Claims to drop or soften in this proposal:** "Elephant is not user-friendly" (the survey shows it is unknown or unused: 47 % have not heard of it, 0 regular users); "installation-free hosted access is demanded" (1 of 15); "reproducibility is a pain point" (1 of 15).

---

## 7 Draft text for proposal section 1.1 (English)

> **Needs analysis.** We combined four expert workshops (2025) with users from theory, neuro-engineering, clinical and industrial neurotechnology, and experimental biology with a survey of 15 NEST users at the Bernstein Conference 2026 and an international NEST workshop (80 % regular NEST users, 80 % with at least three years of research experience). AI is already part of daily practice: 12 of 15 respondents use large language models for code, simulation or analysis, and 11 of 15 rated their interest in an AI-assisted tool for prototyping, running, analysing and validating simulations at 5 or more on a 7-point scale; three have no interest in LLMs. Respondents want the AI to generate model and simulation code (9 of 15), suggest simulation setups (8), recommend analysis pipelines (7), document experiments automatically (7) and help with debugging (6). The main obstacles in their workflows are slow edit–compile–test loops (7 of 15), installation and version problems (6) and model validation (5). Most respondents change the network architecture of their models (11 of 15) and want fast parameter exploration (10), visual inspection of data (9) and of the network (8), and HPC execution (7); 14 of 15 write their own analysis scripts, and 7 have never heard of the Elephant toolkit.
>
> This creates a specific need: researchers already let AI tools write their models, but these tools work without access to validated simulators, compilers and analysis methods and without a way for the researcher to check the result. NEST AI addresses this by giving any AI assistant a standard, validated interface to NEST, NESTML, Elephant and NEST Desktop, and by showing every AI action in graphical components the researcher can inspect and undo. The survey comes from a small, NEST-experienced sample; a pilot comparison of a generic assistant with an assistant using the NEST AI prototype on five modelling tasks [result], a broader user survey [result] and letters of support from [groups] complete the evidence.
