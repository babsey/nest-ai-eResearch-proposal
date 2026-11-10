# Needs analysis (Bedarfsanalyse): NEST AI infrastructure

*Draft v1, 2026-11-08. For proposal section 1.1 and the Part C attachment "Needs analysis". Related: [plan](NEST_AI_proposal_plan.md) · [environment analysis](NEST_AI_environment_analysis.md) · [guideline evaluation](NEST_AI_guideline_evaluation.md).*

**DFG requirement** (12.19 §2.2.1): *"The academic need for a project must be plausibly demonstrated based on a needs analysis (e.g. surveys, workshops, round tables, analyses, studies, etc.) … The needs analysis is the key element in terms of the rationale of a proposal."* FAQ: needs must come from relevant communities; workshops, surveys, theses and letters of support count; existing information may be reused.

---

## 1 Evidence base

| # | Source | Method | Participants | Date | Status |
|---|---|---|---|---|---|
| E1 | Expert workshops | 4 individual online workshops with prototype demo and structured discussion | 4 prospective users: computational neurophysics/theory · neuro-engineering/education · clinical and industrial neurotechnology · experimental biology/teaching | Jun–Oct 2025 | done (notes) |
| E2 | Online survey 1 (LimeSurvey) | questionnaire on tools, workflows, obstacles, wishes | 12 responses (5 complete, 7 partial) | 2025 | done |
| E3 | **AI follow-up survey** | targeted questionnaire on AI use and an AI-assisted research platform | **16** responses (draft says 15, see §6) at Bernstein Conference 2026 and an international NEST Workshop | 2026 | done |
| E4 | Usage data | EBRAINS NEST Desktop service | > 650 students in STEM lab courses (Jan 2024 – Apr 2026) | 2024–26 | done |
| E5 | Applicants' own development | NEST Server, NESTML Server prototype, NEST Desktop, proof-of-concept examples (NEST 3.10 / Elephant 1.2.1) | — | 2026 | done (see plan §0) |
| E6 | Pilot test generic LLM vs. LLM + NEST AI MCP | 5 benchmark tasks | — | — | **to do** (§5) |
| E7 | Letters of support | user groups, infrastructure partners | target 4–6 | — | **to do** (§5) |

All personal data are used only in aggregated form (consent was part of the questionnaire, see "LimeSurvey – NEST": *"The raw data is not published and is only used in a cumulative form in reports."*).

---

## 2 Key findings

### 2.1 AI is already part of daily practice (E3)

| Finding | Value | Basis |
|---|---|---|
| Respondents with 3 to > 5 years of research experience | majority | n = 16 |
| Use NEST regularly | > 85 % (≈ 14 of 16) | n = 16 |
| **Use LLMs (e.g. ChatGPT, Claude) in their scientific work** (code, simulation, analysis) | **13 of 16 (81 %)**: 6 regularly, 7 occasionally | n = 16 |
| **Interest in an AI-assisted end-to-end research platform** (prototype, run, visualise, analyse, inspect, validate) | **≥ 5 on a 7-point scale: 75 %** · mean 5.2 · 25 % chose "7 – extremely interested" | n = 16 |

### 2.2 What the AI should do (E3, active LLM users, n = 13)

| Role of the AI assistant | Share | NEST AI component |
|---|---|---|
| Code generation (NESTML equations, model dynamics, simulation scripts) | 69 % (9) | `nestml-mcp`, NESTML model builder client, `export_script` |
| Suggest simulation setups and network parameters | 62 % (8) | `nest-mcp`, `nest-desktop-mcp` (network graph, parameter editor) |
| Recommend analysis pipelines (Elephant methods) | 62 % (8) | `elephant-mcp` with NEAO-described tools |
| Automatic documentation and experiment logging (provenance) | 62 % (8) | provenance in the interface spec (WP0), export with provenance |
| Syntax checking and error debugging (NESTML) | 54 % (7) | `validate_model` with structured errors |
| Contextual help and manual assistance | 54 % (7) | MCP resources: docs, model library, prompts (WP4) |

### 2.3 Obstacles in current workflows (E1, E2, E3)

| Obstacle | Evidence | Addressed by |
|---|---|---|
| Cumbersome edit–compile–test loops | 50 % (E3); "code–compile–error cycle" main roadblock (E2); fast turnaround and debugging essential (E1, theory and neuro-engineering) | session-held NESTML modules, compile cache, structured errors, model builder build loop |
| Installation and dependency problems | 44 % (E3), "installing complex simulator backends is often only successful half the time"; dependency issues (E2); web/cloud strongly preferred (E1) | installation-free hosted gateway; same servers locally |
| Difficult model validation | 38 % (E3); implementation errors in published models, widened by agentic coding (draft §1) | visual verification via NEST Desktop components, standard test protocols, reference comparison |
| Uninformative error messages | E1 (neuro-engineering) | structured error format (WP0) |
| Elephant not user-friendly → ad-hoc scripts | > 90 % use custom Python scripts (E3); NumPy/SciPy instead of Elephant (E2) | `elephant-mcp`: validated methods proposed by the AI |
| Programming barrier for biologists and students | E1 (experimental biology), > 650 students (E4) | AI + graphical components lower the entry barrier |

### 2.4 Capabilities in demand (E2, E3)

| Capability | Share (E3, n = 16) | Plan |
|---|---|---|
| Rapid parameter space exploration | 69 % (11) | `simulate_network` sweeps, HPC jobs |
| Correlation and synchrony analysis | 75 % (12) | `elephant-mcp.correlation_coefficient` (chat example) |
| Spectral analysis | 50 % (8) | `elephant-mcp.welch_psd` (DBS example) |
| Time-resolved activity characterisation | 50 % (8) | activity explorer, Elephant |
| Higher-order correlations | 50 % (8) | Elephant (WP2) |
| Direct export to HPC | 50 % (8) | `submit_hpc_job` (HuMAM, microcircuit examples) |
| Large networks (> 50 000 neurons; E2: 160 000 neurons, millions of synapses), multi-scale co-simulation | qualitative | HPC route, closed loop / NRP |
| New mechanisms: STDP, structural plasticity, astrocytes, heterosynaptic interactions | E2 | NESTML model builder; structural plasticity example |
| Strong wish for an AI helper for complex plasticity models | E2 | NESTML model builder client |
| Validated, documented model catalogue (clinical, industry) | E1 | grounding resources (WP4), model library, DBS twin outlook |

Qualitative quote (E3): *"NEST Desktop and NESTML would be a great combination to test and develop new models with support of LLMs."*

### 2.5 The new risk created by AI (draft §1, E3)

Researchers, especially less experienced ones, increasingly generate simulation and analysis code with agentic coding tools. The gap between the intended model and its implementation widens, and errors get harder to find. Generic AI assistants have no access to validated tools, cannot check NESTML or NEST input, and give no provenance. **The need is therefore not "more AI", but AI that works through validated, standard interfaces and whose results the researcher can check visually** — the core idea of NEST AI.

---

## 3 Target groups and usage scenarios

| Target group | Size indicator | Main need | Usage scenario (figure) |
|---|---|---|---|
| Students and teachers | > 650 students in courses (E4) | no installation, guidance, learning NESTML | MCP client with network graph and activity explorer ([chat example](examples/mcp-client-chat/nest_ai_chat_example.svg)) |
| Model developers (theory) | E1, E3 | new neuron/synapse models, fast debug loop | [NESTML model builder](figures/nestml_model_builder.svg) |
| Analysts / experimentalists | E1, E2, E3 (75 % want correlation analysis) | validated analysis without scripting | Elephant via MCP, [Jupyter AI](examples/jupyter-ai/jupyter_ai_example.svg) |
| Large-scale modellers | E2, E3 (50 % HPC export) | HPC, multi-area models | [HuMAM](examples/humam/humam_example.svg), [microcircuit](examples/microcircuit/microcircuit_example.svg) |
| Plasticity researchers (e.g. Rotter lab) | E2 (structural plasticity, STDP) | mechanisms beyond built-in models | [structural plasticity](examples/structural-plasticity/sp_example.svg) |
| Neuro-engineering, robotics | E1, E3 (co-simulation) | closed loop, neuromorphic targets | [robotics](examples/robotics/robotics_example.svg) |
| Clinical and industrial users | E1 | validated models, devices | [DBS twin](examples/dbs-twin/dbs_twin_example.svg) (outlook) |
| Infrastructure operators (EBRAINS, JSC) | — | standard interfaces, sessions, AAI | hosted gateway (WP5) |

---

## 4 Requirements derived for NEST AI

The NEST Desktop draft lists R1–R4 (model development, analysis, infrastructure, assistance). For NEST AI, R4 is broken down into concrete, traceable requirements:

| ID | Requirement | Evidence | Objective / WP |
|---|---|---|---|
| A1 | **Standard AI interface** to NEST, NESTML, Elephant and NEST Desktop that works with the AI tools researchers already use (81 % use LLMs) | E3 §2.1 | O1, O3 · WP0, WP2 |
| A2 | **Validated execution:** the AI calls tested tools (NEST Server, NESTML toolchain, Elephant) instead of writing free code; errors come back in structured form | E1, E3 (54 % debugging, 38 % validation) | O2, O3 · WP1, WP2 |
| A3 | **Human verification:** every AI change is visible, checkable and undoable in graphical components | draft §1 (agentic coding), E1 | O4 · WP3 |
| A4 | **Model development with AI:** draft, check, compile and test NESTML models in one session | E2, E3 (69 % code generation) | O3, O4 · WP2, WP3 |
| A5 | **Analysis guidance:** the AI proposes and runs validated Elephant methods | E2, E3 (62 % pipelines, 75 % correlation) | O3 · WP2, WP4 |
| A6 | **Provenance by default:** every AI action recorded and exportable | E3 (62 % documentation) | O1 · WP0 |
| A7 | **Installation-free and scalable:** hosted service, local option, path to HPC | E1, E2, E3 (44 % installation, 50 % HPC) | O5 · WP5 |
| A8 | **Grounding and help:** docs, model library and prompts as AI resources | E1 (model catalogue), E3 (54 % help) | O3 · WP4 |

---

## 5 Remaining data collection (before submission)

*Instruments: [NEST_AI_questionnaires.md](NEST_AI_questionnaires.md) (Q1 main survey, Q2 pilot test feedback, Q3 interview guide, Q4 infrastructure partners).*

| Step | Purpose | Method | Output | When |
|---|---|---|---|---|
| 1 | Fix the survey numbers | recount E3 raw data (N = 15 or 16?), check percentages | corrected table | week 1 |
| 2 | **Pilot test** (E6) | 5 tasks (e.g. build E/I network, write STDP synapse in NESTML, compute correlations, find a parameter error, export script); generic LLM vs. LLM + NEST AI proof-of-concept MCP servers; measure valid output, time, number of corrections | quantitative evidence for A1–A5 and baseline for success criteria X/Y | weeks 2–6 |
| 3 | Short interviews on AI concerns (4–6) | trust, validation, data privacy (which data may go to which LLM), preferred AI hosts, teaching use | qualitative evidence for A3, A6, legal section | weeks 3–5 |
| 4 | Usage statistics (E4 extended) | EBRAINS NEST Desktop sessions, PyPI/conda downloads of NEST, NESTML, Elephant, nest-server; citations | relevance evidence | week 3 |
| 5 | Letters of support (E7) | course leaders, NEST Initiative, EBRAINS, JSC, NRP / neuromorphic groups, HuMAM team, clinical partner | attachment | weeks 6–10 |

The survey instruments and raw data are no longer in the project folder (`LimeSurvey – NEST.pdf`, `results-survey932288*.xlsx` are in the trash of the drafting machine); keep raw data outside the repository and only report aggregates.

---

## 6 Issues found in the NEST Desktop draft (needs assessment)

- **Sample size of the AI survey:** the text says *N = 15* twice, but also *"13 of 16"*, and all other percentages (38, 44, 50, 69, 75 %) correspond to whole numbers only for n = 16. Likely **N = 16**; recount and correct.
- **Bases of percentages:** the AI-role percentages refer to the 13 active LLM users, the others to all respondents. State the base for each list.
- **Duplicated paragraphs:** the paragraphs on experimental biologists/teachers and on the first online survey appear twice in `part_one.tex` (once with *"For experimental biologists and teachers"*, once with *"For \emph{experimental biologists and teachers}"*). Delete one copy.
- **Typo:** "enngage" in the introduction.
- **Wording:** "decisively confirm" is strong for n = 16; DFG reviewers prefer "support" or "indicate".

---

## 7 Draft text for proposal section 1.1 (English)

> **Needs analysis.** We combined four expert workshops (2025) with users from theory, neuro-engineering, clinical and industrial neurotechnology, and experimental biology; an online survey on modelling workflows (12 responses); and a targeted follow-up survey on AI-assisted modelling at the Bernstein Conference 2026 and an international NEST workshop (N = 16 [check]). AI is already part of daily practice: 13 of 16 respondents use large language models for code, simulation or analysis, and 75 % rated their interest in an AI-assisted platform for prototyping, running, analysing and validating simulations at 5 or more on a 7-point scale. Respondents want the AI to generate model and simulation code (69 % of LLM users), suggest simulation setups (62 %), recommend analysis pipelines (62 %), document experiments automatically (62 %) and help with debugging (54 %). At the same time, the main obstacles in their workflows are slow edit–compile–test loops (50 %), installation problems (44 %) and model validation (38 %), and most still write their own analysis scripts.
>
> This creates a specific need: researchers already let AI tools write their models, but these tools work without access to validated simulators, compilers and analysis methods and without a way for the researcher to check the result. NEST AI addresses this by giving any AI assistant a standard, validated interface to NEST, NESTML, Elephant and NEST Desktop, and by showing every AI action in graphical components the researcher can inspect and undo. A pilot comparison of a generic assistant with an assistant using the NEST AI prototype on five modelling tasks [result] and letters of support from [groups] confirm the demand.
