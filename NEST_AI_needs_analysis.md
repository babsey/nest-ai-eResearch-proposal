# Needs analysis (Bedarfsanalyse): NEST AI infrastructure

*Draft v3.2, 2026-12-10 (v3.2 maps the needs to the new workflow of plan v3.11: the MCP servers deliver templates, references and MCP prompts with every tool result and the LLM agent writes the script from them; tool mapping in §2.2, §2.5, §2.6, A2, A8 and the §7 draft text adjusted; no survey number changed) · v3.1, 2026-12-09 (v3.1 adjusts E5, A2, A4 and the pilot test for plan D11/D12: `nest-codium` and `nestml-codium` are the engines of `nest-mcp` and `nestml-mcp`; no survey number changed) · v3, 2026-11-11 (v2: 2026-11-10, v1: 2026-11-08). v3 recomputes all E3 numbers from the aggregate counts `survey/materials/results-survey932288_counts.csv` (**n = 16**); v2 used the LimeSurvey export with 15 records. For proposal section 1.1 and the Part C attachment "Needs analysis". Related: [plan](NEST_AI_proposal_plan.md) · [environment analysis](NEST_AI_environment_analysis.md) · [guideline evaluation](NEST_AI_guideline_evaluation.md).*

**DFG requirement** (12.19 §2.2.1): *"The academic need for a project must be plausibly demonstrated based on a needs analysis (e.g. surveys, workshops, round tables, analyses, studies, etc.) … The needs analysis is the key element in terms of the rationale of a proposal."* FAQ: needs must come from relevant communities; workshops, surveys, theses and letters of support count; existing information may be reused.

---

## 1 Evidence base

| # | Source | Method | Participants | Date | Status |
|---|---|---|---|---|---|
| E1 | Expert workshops | 4 individual online workshops with prototype demo and structured discussion | 4 prospective users: computational neurophysics/theory · neuro-engineering/education · clinical and industrial neurotechnology · experimental biology/teaching | Jun–Oct 2025 | done (notes) |
| E2 | Online survey 1 (LimeSurvey) | questionnaire on tools, workflows, obstacles, wishes | 12 responses (5 complete, 7 partial) | 2025 | done; relation to E3 unclear, see §6 |
| E3 | **Survey 932288 "NEST"** (workflows, modelling focus, tools, AI) | LimeSurvey, aggregate counts per answer | **16** responses at Bernstein Conference 2026 and an international NEST Workshop; 75 % use NEST regularly | 2026 | done (v3) |
| E4 | Usage data | EBRAINS NEST Desktop service | > 650 students in STEM lab courses (Jan 2024 – Apr 2026) | 2024–26 | done |
| E5 | Applicants' own development | NEST Server, `nest-codium` and `nestml-codium` prototypes (engines of `nest-mcp` and `nestml-mcp`, plan D11/D12; the NESTML Server prototype is the source of the compile step), NEST Desktop, proof-of-concept use cases (NEST 3.10 / Elephant 1.2.1) | — | 2026 | done (see plan §0) |
| E6 | Pilot test generic LLM vs. LLM + NEST AI MCP | 5 benchmark tasks | — | — | **to do** (§5); the concept deck (slides 17–25) already contains pilot runs with NEST Codium in Claude Desktop and Jupyter AI **[transcribe results]** |
| E7 | Letters of support | user groups, infrastructure partners | target 4–6 | — | **to do** (§5) |

All personal data are used only in aggregated form (consent was part of the questionnaire: *"The raw data is not published and is only used in a cumulative form in reports."*). The counts file lists free-text answers only as "non-empty"; the few free-text statements below were paraphrased in v2 and are **not re-checked** against the raw data in v3.

**Limits of E3 (state them in the proposal):** n = 16, recruited at two expert meetings, so the sample is NEST-friendly (75 % regular users) and experienced (81 % have 3 or more years of research experience, 44 % more than 5). Percentages are shares of all 16 respondents unless a base is given; a few questions were skipped (3 respondents on the AI roles, 2 on the NESTML feature and NEST Desktop questions). The data indicate demand in the core NEST community; they do not measure the wider field.

---

## 2 Key findings

### 2.1 Respondents and AI use (E3, n = 16)

| Finding | Value | Basis |
|---|---|---|
| Research experience of 3 years or more | 13 of 16 (81 %); more than 5 years: 7 (44 %) | G01Q005 |
| NEST: regular users | 12 of 16 (75 %); 2 occasional, 2 know it but never used it | G01Q01 |
| NESTML: use | 4 regular, 4 occasional (50 % have used it); 6 heard of it, 2 not | G02Q01 |
| Elephant: use | 0 regular, 3 occasional (19 %); 5 heard of it, **8 (50 %) not** | G03Q01 |
| **Use LLMs (e.g. ChatGPT, Claude) in their scientific work** | **13 of 16 (81 %)**: 6 regularly, 7 occasionally; **3 (19 %) have no interest** | G05Q46 |
| **Interest in an AI-assisted tool** (prototype, run, visualise, analyse, inspect, validate) | **≥ 5 on a 7-point scale: 12 of 16 (75 %)** · ≥ 6: 9 (56 %) · "7": 4 (25 %) · mean 5.2 · ≤ 4: 4 (25 %), 1 "not at all interested" | G04Q20 |

### 2.2 What the AI should do (E3, G05Q47)

13 of 16 respondents answered; 3 did not (the same number as the 3 who have no interest in LLMs, but the aggregate counts cannot show whether they are the same people).

| Role of the AI assistant | All 16 | Of the 13 who answered | NEST AI component |
|---|---|---|---|
| Code generation (NESTML equations, model dynamics, simulation scripts) | 9 (56 %) | 69 % | the LLM agent writes the script (`session.py`, `.nestml`) from the templates, references and MCP prompts the servers deliver; `nestml-mcp`, NESTML model builder client |
| Suggest simulation setups and network parameters | 8 (50 %) | 62 % | `nest-mcp` (network graph, parameter editor) |
| Recommend analysis pipelines | 8 (50 %) | 62 % | `elephant-mcp` with NEAO-described tools |
| Automatic documentation and experiment logging (provenance) | 8 (50 %) | 62 % | session script and provenance in the interface spec (WP0) |
| Syntax checking and error debugging | 7 (44 %) | 54 % | `validate_model` with structured errors |
| Contextual help and manual assistance | 7 (44 %) | 54 % | MCP resources (docs, model library, templates, use cases) and MCP prompts per tool step (WP4) |

### 2.3 Obstacles in current workflows (E1, E3 G05Q43, n = 16)

| Obstacle | Evidence | Addressed by |
|---|---|---|
| Cumbersome edit–compile–test loops | **8 (50 %)** (E3); fast turnaround and debugging essential (E1, theory and neuro-engineering) | session-held NESTML modules, compile cache, structured errors, model builder build loop |
| Installation, dependency and version problems | **7 (44 %)** (E3); web/cloud strongly preferred (E1) | local-first servers; hosted gateway as an option (see §2.5) |
| Difficult model validation | **6 (38 %)** (E3); implementation errors in published models, widened by agentic coding | visual verification via NEST Desktop components, standard test protocols, reference comparison |
| Uninformative or cryptic error messages | 4 (25 %) (E3); E1 (neuro-engineering) | structured error format (WP0) |
| Steep onboarding barrier for students and experimental collaborators | 4 (25 %) (E3); E1 (experimental biology), > 650 students (E4) | AI + graphical components lower the entry barrier |
| Exporting raw data or publication-ready figures | 3 (19 %) | `export_script`, figure export in components |
| Disconnected workflows (separate simulation, scripting, plotting tools) | 3 (19 %) | one session across all tools |
| Reproducibility and sharing of workflows | **2 (12.5 %)** | session script (WP0); weak direct demand, see §2.5 |
| Elephant not known or not used; ad-hoc scripts instead | **94 % (15 of 16) regularly use custom Python scripts** (NumPy, SciPy, Matplotlib); 50 % have not heard of Elephant | `elephant-mcp`: the AI proposes validated methods and makes Elephant discoverable |

One respondent added a wish to visualise the motor response in the time domain (closed-loop robotics use case; paraphrase from v2, not re-checked).

### 2.4 Capabilities in demand (E3, n = 16)

| Capability | Count (share) | Question | Plan |
|---|---|---|---|
| Rapid parameter space exploration and screening | 11 (69 %) | G05Q44 | `simulate` sweeps, HPC jobs |
| Automated performance profiling and bottleneck detection | 9 (56 %) | G05Q44 | not in the plan, see §4 |
| Direct simulation export and execution on HPC clusters | 8 (50 %) | G05Q44 | `submit_hpc_job` (HuMAM, microcircuit use cases) |
| Rapid prototype development for models and analysis | 6 (38 %) | G05Q44 | NESTML model builder, NEST Desktop |
| Import of experimental data for model comparison | 4 (25 %) | G05Q44 | Neo-compatible activity schema (WP0) |
| Instant browser/cloud access without installation | **2 (12.5 %)** | G05Q44 | hosted gateway (WP5) |
| Correlation and synchrony analysis | 12 (75 %) | G04Q42 | `elephant-mcp.correlation_coefficient` (chat use case) |
| Basic spike statistics | 11 (69 %) | G04Q42 | `elephant-mcp` |
| Time-resolved activity (8, 50 %), higher-order correlations (7, 44 %) | 8 / 7 | G04Q42 | activity explorer, Elephant (WP2) |
| Spectral analysis | 6 (38 %) | G04Q42 | `elephant-mcp.welch_psd` (DBS use case) |
| Dimensionality reduction, tuning curves, functional connectivity | 6 / 5 / 5 | G04Q42 | Elephant (later) |
| Interactive data inspection | 10 (63 %) | G05Q45 | activity explorer, analysis view |
| Network visualisation from the simulation script | 9 (56 %) | G05Q45 | `network-graph` component, `render_network_diagram` |
| Interactive plot inspection | 8 (50 %) | G05Q45 | activity explorer |
| Publication-ready vector figure export | 5 (31 %) | G05Q45 | figure export in components |
| Interactive **provenance** inspection | **2 (12.5 %)** | G05Q45 | `simulation-script` component (see §2.5) |

Model sizes planned for the next three years (G01Q19): small prototypes (< 1 000 neurons) 4 (25 %), medium 1 000–50 000 neurons 3 (19 %), **large-scale > 50 000 neurons 6 (38 %)**, multi-scale co-simulation 3 (19 %). Large-scale and co-simulation together: 9 of 16 (56 %).

Qualitative statement (E3, earlier wave; not re-checked): *"NEST Desktop and NESTML would be a great combination to test and develop new models with support of LLMs."* Additional E1 and E2 demands (validated model catalogue for clinical and industrial users; STDP, structural plasticity, astrocytes, heterosynaptic interactions; 160 000-neuron models) remain qualitative.

### 2.5 Modelling focus and what the numbers mean for priorities (E3)

| Topic | Result | Reading |
|---|---|---|
| What respondents change from standard implementations (G03Q38) | network connectivity/architecture **9 (56 %)**; custom neuron or synapse models 3 (19 %); both 3 (19 %); neither 1 | 12 of 16 (75 %) modify networks, 6 of 16 (38 %) models: **network building and parameter handling matter more than NESTML model writing** |
| Active focus areas (G02Q36) | point neurons 14 (88 %); plasticity (STDP, short-term) 11 (69 %); theory-driven networks 6 (38 %); spatial networks 6 (38 %); structural plasticity 5 (31 %); connectome-based 3 (19 %); astrocytes/biophysical 3 (19 %); multi-compartment 2 (12.5 %) | planned for the future: astrocytes/biophysical 8, connectome-based 8, multi-compartment 7, structural plasticity 5: growth areas where NESTML is needed |
| Role of learning and plasticity (G01Q37) | central focus 8 (50 %); applied component 2; planned 5 (31 %); not relevant 1 | plasticity models stay a core use case (STDP builder, structural plasticity use case) |
| Most important when describing custom models (G03Q39, 14 answered) | differential equations 11 (79 % of 14); clear syntax error reporting 8 (57 %); ready-to-use community templates 8 (57 %); complex synapse state variables 6 (43 %); **fast compilation and iterative testing 4 (29 %)** | grounding with templates and structured errors matter (the servers deliver templates with every tool result); compile speed is a secondary request |
| Interest in custom models in NEST Desktop via NESTML (G03Q40, 14 shown) | yes 8 (57 %), don't know 6, no 0 | supports the model builder client, no rejection |

Three observations that change emphasis in the plan:

1. **Hosted access is not the main driver.** Only 2 of 16 value instant browser/cloud access, although 7 of 16 report installation problems. Present installation relief as a benefit of local-first MCP servers (pip, container), with the hosted gateway as a test service for courses (E4: > 650 students) and not as the headline. A local engine such as the `nest-codium` prototype fits this reading (plan D11).
2. **Provenance is wanted as logging, not as a viewer.** 8 of 16 want automatic experiment logging by the AI; only 2 want interactive provenance inspection and 2 name reproducibility as a pain point. The session script supports the logging need; justify it mainly by trust in AI output (A3) and by the data quality argument in §2.6, not by a stated reproducibility need.
3. **Network building comes before model writing.** Connectivity changes (75 %), parameter exploration (69 %) and network visualisation (56 %) outrank NESTML work (38 %). `nest-mcp` and the network graph and parameter components come first; the NESTML model builder client second.

### 2.6 The new risk created by AI (draft §1, E3)

Researchers, especially less experienced ones, increasingly generate simulation and analysis code with agentic coding tools (81 % of respondents already use LLMs). The gap between the intended model and its implementation widens, and errors get harder to find (38 % already name model validation as a pain point). Generic AI assistants have no access to validated tools, cannot check NESTML or NEST input, and give no provenance. **The need is therefore not "more AI", but AI that works through validated, standard interfaces, writes code from checked templates instead of from memory, and whose results the researcher can check visually**: the core idea of NEST AI. Dissent exists: 3 of 16 have no interest in LLMs and 1 is "not at all interested" in an AI-assisted tool, so opt-in use and a human-on-the-loop design are part of the concept.

---

## 3 Target groups and usage scenarios

| Target group | Size indicator | Main need | Usage scenario (figure) |
|---|---|---|---|
| Students and teachers | > 650 students in courses (E4) | no installation, guidance, learning NESTML | MCP client with network graph and activity explorer ([chat use case](usecases/mcp-client-chat/nest_ai_chat.svg)) |
| Network modellers (largest group in E3) | 12 of 16 modify network architecture; 69 % want parameter exploration | build, vary and inspect networks | [network notation](usecases/network-notation/notation_usecase.svg), [chat use case](usecases/mcp-client-chat/nest_ai_chat.svg) |
| Model developers (theory) | E1; 6 of 16 modify neuron/synapse models | new neuron/synapse models, fast debug loop | [NESTML model builder](ai-apps/nestml-model-builder/nestml_model_builder.svg) |
| Analysts / experimentalists | E1, E3 (75 % correlation analysis; 15 of 16 use own scripts; 50 % do not know Elephant) | validated analysis without scripting | Elephant via MCP, [Jupyter AI](usecases/jupyter-ai/jupyter_ai_usecase.svg) |
| Large-scale modellers | E1, E3 (9 of 16 plan > 50 000 neurons or co-simulation; 50 % HPC export) | HPC, multi-area models | [HuMAM](usecases/humam/humam_usecase.svg), [microcircuit](usecases/microcircuit/microcircuit_usecase.svg) |
| Plasticity researchers (e.g. Rotter lab) | E3 (11 of 16 active in plasticity, 5 in structural plasticity) | mechanisms beyond built-in models | [structural plasticity](usecases/structural-plasticity/sp_usecase.svg) |
| Neuro-engineering, robotics | E1, E3 (co-simulation 19 %) | closed loop, neuromorphic targets | [robotics](usecases/robotics/robotics_usecase.svg) |
| Clinical and industrial users | E1 | validated models, devices | [DBS twin](usecases/dbs-twin/dbs_twin_usecase.svg) (outlook) |
| Infrastructure operators (EBRAINS, JSC) | — | standard interfaces, sessions, AAI | hosted gateway (WP5) |

---

## 4 Requirements derived for NEST AI

The NEST Desktop draft lists R1–R4 (model development, analysis, infrastructure, assistance). For NEST AI, R4 is broken down into concrete, traceable requirements:

| ID | Requirement | Evidence | Objective / WP |
|---|---|---|---|
| A1 | **Standard AI interface** to NEST, NESTML, Elephant and NEST Desktop that works with the AI tools researchers already use | E3: 13 of 16 (81 %) use LLMs, 12 of 16 (75 %) interested in an AI-assisted tool | O1, O3 · WP0, WP2 |
| A2 | **Validated execution:** what the AI produces is checked before and while it runs: it calls tested tools (`nest-codium` with remote runs on NEST Server, `nestml-codium` with NESTML's parser and generation check, Elephant), and a script it writes from the servers' templates is validated and replayed (allowed calls, limits); errors come back in structured form | E1; E3: debugging 7 (44 %), validation pain 6 (38 %), cryptic errors 4 (25 %) | O2, O3 · WP1, WP2 |
| A3 | **Human verification:** every AI change is visible, checkable and undoable in graphical components | draft §1 (agentic coding), E1; E3: interactive data inspection 10 (63 %), network view 9 (56 %) | O4 · WP3 |
| A4 | **Model development with AI:** draft, check, compile and test NESTML models in one session; today `nestml-codium` already checks (parser, generation check) and tests (characterisation without NEST), compile into the session's NEST is to be built (D12) | E3: code generation 9 (56 %), custom models in NEST Desktop 8 of 14 yes, 0 no; 6 of 16 modify models | O3, O4 · WP2, WP3 |
| A5 | **Analysis guidance:** the AI proposes and runs validated Elephant methods | E3: pipelines 8 (50 %), correlation 12 (75 %), 15 of 16 custom scripts, 50 % unaware of Elephant | O3 · WP2, WP4 |
| A6 | **Provenance by default:** every AI action recorded and exportable (as a script and log, not as a separate viewer) | E3: experiment logging 8 (50 %); provenance viewer 2 (12.5 %) | O1 · WP0 |
| A7 | **Easy start and scalable:** local installation without dependency trouble (the local `nest-codium` prototype needs PyNEST and a docker image with NEST's libraries, so a packaged image is part of this requirement), hosted test service for courses, path to HPC | E1; E3: installation pain 7 (44 %), HPC 8 (50 %), 9 of 16 large-scale or co-simulation; browser access valued by 2 (12.5 %) | O5 · WP5 |
| A8 | **Grounding and help:** docs, model library, script templates and use cases as MCP resources, MCP prompts per tool step; the servers deliver them with each tool result, so the agent writes code from checked templates, not from memory | E1 (model catalogue); E3: contextual help 7 (44 %), community templates 8 (50 %) | O3 · WP4 |
| A9 | **Network building and parameter exploration** as the primary workflow | E3: connectivity modification 12 of 16 (75 %), parameter exploration 11 (69 %), setups 8 (50 %) | O3, O4 · WP2, WP3 |

**Not covered by the plan yet:** automated performance profiling and bottleneck detection (9 of 16, 56 %; second most requested feature). Decide whether to add a `profile_simulation` tool (timers and memory from NEST kernel status, spike-communication statistics) to `nest-mcp` or to leave it out; see the open tasks.

**Priority implied by E3:** A9, A2, A3 and A5 first; A4 (model builder) second; A7 hosted operation as a test service.

---

## 5 Remaining data collection (before submission)

*Instruments: [NEST_AI_questionnaires.md](NEST_AI_questionnaires.md) (Q1 main survey, Q2 pilot test feedback, Q3 interview guide, Q4 infrastructure partners).*

| Step | Purpose | Method | Output | When |
|---|---|---|---|---|
| 1 | Fix the survey numbers | **done (v3):** n = 16 from `results-survey932288_counts.csv`; all percentages recomputed | corrected tables | done |
| 2 | **Pilot test** (E6) | 5 tasks (e.g. build E/I network, write STDP synapse in NESTML, compute correlations, find a parameter error, export script); generic LLM vs. LLM + NEST AI proof-of-concept MCP servers **[name which: `nest-mcp-server_v1` or the `nest-codium` prototype (plan D11), and for NESTML the `nestml-mcp-server` on `nestml-codium` (plan D12)]**; measure valid output, time, number of corrections | quantitative evidence for A1–A5, A9 and baseline for success criteria X/Y | weeks 2–6 |
| 3 | Short interviews on AI concerns (4–6) | trust, validation, data privacy (which data may go to which LLM), preferred AI hosts, teaching use; include the respondents without LLM interest | qualitative evidence for A3, A6, legal section | weeks 3–5 |
| 4 | Usage statistics (E4 extended) | EBRAINS NEST Desktop sessions, PyPI/conda downloads of NEST, NESTML, Elephant, nest-server; citations | relevance evidence | week 3 |
| 5 | Letters of support (E7) | course leaders, NEST Initiative, EBRAINS, JSC, NRP / neuromorphic groups, HuMAM team, clinical partner | attachment | weeks 6–10 |
| 6 | Larger sample (Q1) | broaden beyond the NEST workshop audience (target ≥ 60 responses), ask AI host preference and AI concerns | evidence beyond n = 16 | weeks 2–8 |

The aggregates are in `survey/materials/results-survey932288_counts.csv` (charts: `survey/figures/results-survey932288.pdf`). The raw answer files `survey/materials/raw/results-survey932288*.xlsx`/`.csv` contain personal data: they are not tracked; only aggregates go into reports.

---

## 6 Issues found in the NEST Desktop draft and in earlier numbers

- **Sample size: n = 16 is the base from v3 on.** v2 used the LimeSurvey export with 15 records (`survey/old/Survey_932288_NEST.pdf`). The counts file has 16; the raw CSV has no respondent id, so the additional record cannot be identified. The v1 figures ("13 of 16", 75 % interest, 69 %, 62 %) agree with the n = 16 counts, so they were not wrong, only unlabelled. All E3 numbers in this document are recomputed from the counts file.
- **Changes against v2 (n = 15 → 16):** experience ≥ 3 years 80 → 81 %; regular NEST users 80 → 75 %; LLM use 12 → 13 (81 %); interest ≥ 5: 73 → 75 %; code generation 60 → 56 % of all; setups 53 → 50 %; pipelines and logging 47 → 50 %; debugging and help 40 → 44 %; edit–compile–test 47 → 50 %; installation 40 → 44 %; validation 33 → 38 %; parameter exploration 67 → 69 %; HPC 47 → 50 %; profiling 60 → 56 %; correlation 73 → 75 %; spectral 40 → 38 %; network modification 73 → 75 %; large-scale or co-simulation 53 → 56 %; browser access and provenance viewer 1 → 2; Elephant unknown 47 → 50 %. No conclusion of v2 changes.
- **Open question about E2:** v1 attributed workflow, plasticity and "AI helper" statements to the 12-response survey E2. The 2026 survey already contains the workflow, plasticity, tool and AI questions. Confirm whether E2 is a separate earlier wave or the same survey; if separate, report it as its own source with its own n.
- **The NEST Desktop draft (`part_one.tex`, now only in the zip) must be corrected** to the same numbers; the NEST Desktop proposal and this one must report identical survey numbers.
- **Bases of percentages:** state the base for each list (all 16, or those who answered: 13 on AI roles, 14 on custom-model features and NEST Desktop interest).
- **Duplicated paragraphs:** the paragraphs on experimental biologists/teachers and on the first online survey appear twice in `part_one.tex`. Delete one copy.
- **Typo:** "enngage" in the introduction.
- **Wording:** "decisively confirm" is strong for n = 16; DFG reviewers prefer "support" or "indicate".
- **Claims to drop or soften in this proposal:** "Elephant is not user-friendly" (the survey shows it is unknown or unused: 50 % have not heard of it, 0 regular users); "installation-free hosted access is demanded" (2 of 16); "reproducibility is a pain point" (2 of 16).

---

## 7 Draft text for proposal section 1.1 (English)

> **Needs analysis.** We combined four expert workshops (2025) with users from theory, neuro-engineering, clinical and industrial neurotechnology, and experimental biology with a survey of 16 NEST users at the Bernstein Conference 2026 and an international NEST workshop (75 % regular NEST users, 81 % with at least three years of research experience). AI is already part of daily practice: 13 of 16 respondents use large language models for code, simulation or analysis, and 12 of 16 rated their interest in an AI-assisted tool for prototyping, running, analysing and validating simulations at 5 or more on a 7-point scale; three have no interest in LLMs. Respondents want the AI to generate model and simulation code (9 of 16), suggest simulation setups (8), recommend analysis pipelines (8), document experiments automatically (8) and help with debugging (7). The main obstacles in their workflows are slow edit–compile–test loops (8 of 16), installation and version problems (7) and model validation (6). Most respondents change the network architecture of their models (12 of 16) and want fast parameter exploration (11), visual inspection of data (10) and of the network (9), and HPC execution (8); 15 of 16 write their own analysis scripts, and 8 have never heard of the Elephant toolkit.
>
> This creates a specific need: researchers already let AI tools write their models, but these tools work without access to validated simulators, compilers and analysis methods and without a way for the researcher to check the result. NEST AI addresses this by giving any AI assistant a standard, validated interface to NEST, NESTML, Elephant and NEST Desktop that supplies checked templates and instructions for every step, so the assistant writes a script the researcher can read, replay and change, and by showing every AI action in graphical components the researcher can inspect and undo. The survey comes from a small, NEST-experienced sample; a pilot comparison of a generic assistant with an assistant using the NEST AI prototype on five modelling tasks [result], a broader user survey [result] and letters of support from [groups] complete the evidence.
