# Plan: DFG e-Research-Technologien proposal "NEST AI infrastructure"

*Draft plan v3.13, 2026-12-11 (core idea built around NEST Codium).*

*History: [NEST_AI_plan_changelog.md](NEST_AI_plan_changelog.md). Restructured 2026-12-11.*

*Open tasks (what is missing): [NEST_AI_open_tasks.md](NEST_AI_open_tasks.md).*

*Sources: [calls/DFG_12-19_eResearch_guidelines.md](calls/DFG_12-19_eResearch_guidelines.md), [calls/DFG_e-Research-Technologien_Call.md](calls/DFG_e-Research-Technologien_Call.md), `materials/` (NEST Desktop draft, interviews, survey, workshop notes).*

---

## 0 Core idea and architecture

**NEST AI infrastructure** turns the NEST ecosystem (NEST, NESTML) and Elephant into an *AI-accessible research
infrastructure* built around
**NEST Codium**: a workbench in which the **PyNEST script is the single source of truth**. AI hosts (Claude Code,
Claude Desktop, Codex, JupyterLab/Jupyter AI, VS Code and others) reach it through MCP servers and help to write,
check, run, inspect and analyse spiking network models, using open models hosted in Germany or commercial ones.

- **NEST Codium** (`nest-codium` with `nest-mcp`, D11): facts of the installed NEST release, a versioned script
  workspace with validation, approved and isolated runs with a record each, and views derived from the script (code
  editor, network graph, parameter editor, activity explorer). An edit in the graph or the parameters changes the
  script itself.
- **NESTML Codium** (`nestml-codium` with `nestml-mcp`, D12): the same pattern for neuron and synapse models, with
  the `.nestml` file as the source of truth.
- **Analysis:** `elephant-mcp` (`elephant-codium` planned).
- **Remote and hosted backends:** NEST Server (remote runs) and Elephant Server keep documented **OpenAPI**
  interfaces behind the MCP servers.

The servers deliver **ingredients, not code**; the LLM agent in the AI host writes the script (see *Workflow*).

### NEST Codium and NEST Desktop: two data concepts

| | NEST Desktop | NEST Codium |
|---|---|---|
| Source of truth | The project: the network of nodes and connections built in the GUI | The PyNEST script |
| Script | Generated from the project | Written by the agent or the user |
| Graph and parameters | Edit the project | Derived from the script; an edit patches the script |
| History | Projects in the browser app | Script versions and run records |

The two are therefore **not** two front ends of one session. NEST AI builds on NEST Codium. NEST Desktop stays a
separate application with its own data concept; the link is the **import and export of NEST Desktop data**: a
project is imported as a script (built in the prototype), and a script's network is exported as a project (to be
built; parts of a script that a project cannot express are reported, not dropped silently). NEST Desktop was the inspiration for elements of NEST Codium such as the network graph and the
parameter editor
([prototypes](NEST_AI_prototypes.md#nest-codium)).

### Workflow

One session in six steps ([figure](figures/nest_ai_mcp_workflow.pdf)):

1. The user asks in any AI host.
2. The LLM agent chooses a tool.
3. The host's MCP client for that server calls it (e.g. `create_network`, `simulate`, `get_activity`).
4. The server returns the result and the **ingredients** for the script: templates, model and use-case references, an **MCP prompt** for writing that step and, where useful, a `ui://` component. Documentation is an MCP resource the agent reads when needed.
5. The agent writes the step into `session.py` in the host session and asks the user to open the editor (code, network graph, parameters); it changes the file only when the user asks.
6. The agent answers or calls the next tool.

The server checks and runs the script on its engine; the script is the source of truth and replays without the AI (see *session script* below).

### NEST Codium components for MCP clients

The views of NEST Codium are **web components** (code editor, network graph, parameter editor, activity explorer).
MCP servers offer them as **MCP Apps** (`ui://` resources in a sandboxed iframe, plain-text fallback), so an MCP
client shows them inline in the chat; today the editor does this. Details:
[interface concept](NEST_AI_interface_concept.md#nest-codium-components-for-mcp-clients).

### Network diagrams in the standard notation

`nest-mcp.render_network_diagram` and `describe_network` draw and describe networks in the notation of Senk et al. (2022), so every AI host shows the same diagram. Details: [NEST_AI_interface_concept.md](NEST_AI_interface_concept.md#network-diagrams-in-the-standard-notation-as-an-mcp-function).

### Concept of a standard AI/MCP interface and the session script

WP0 defines layering (MCP servers on codium engines, OpenAPI for hosted backends), what the servers deliver (results, templates, references, prompts, `ui://` components), tool design, schemas, sessions, security, provenance and versioning before the servers are built; the **session script** (human-on-the-loop) makes every AI-assisted run transparent and reproducible by replay. Details: [concept of the standard interface](NEST_AI_interface_concept.md#concept-of-a-standard-aimcp-interface-first-task-of-the-project) and [session script](NEST_AI_interface_concept.md#transparency-and-reproducibility-the-session-script-human-on-the-loop).

### Backend servers and the NESTML model builder client

Details are in [NEST_AI_servers.md](NEST_AI_servers.md):

- [nest-codium as backend of the NEST MCP server](NEST_AI_servers.md#nest-codium-as-backend-of-the-nest-mcp-server): why nest-codium, NEST Server notes as reference (routes, tool table), OAuth-only access, local use, isolation.
- [nestml-codium as engine of the NESTML MCP server](NEST_AI_servers.md#nestml-codium-as-engine-of-the-nestml-mcp-server): what the prototype does today, what is missing, tool mapping (D12).
- [NESTML Server: compile NESTML to C++ and keep the model for the session](NEST_AI_servers.md#nestml-server-compile-nestml-to-c-and-keep-the-model-for-the-session): per-session NEST workspaces, `nestml-mcp` tools; after D12 the NESTML Server code moves into `nestml-codium` and is not a service.
- [MCP client for the NESTML model builder](NEST_AI_servers.md#mcp-client-for-the-nestml-model-builder): describe → draft → validate → confirm → compile → test loop.

### How this fits the call

| Call wording | NEST AI |
|---|---|
| "Technologien … für die Bearbeitung und Auswertung … wissenschaftlich relevanter Informationen" | MCP tools for simulation (NEST Codium: scripts, runs, network graph, parameter editor, activity explorer), model generation (NESTML), analysis (Elephant) |
| "Zugangs- und Authentifizierungsverfahren", "Workflows und Rahmenwerke" | Standard machine interfaces (OpenAPI + MCP) with EBRAINS/Helmholtz AAI |
| Generic, reusable, cross-institutional ("modular, generic structures") | MCP servers work with *any* MCP host |
| Platform / service for central access (FAQ examples) | Hosted MCP gateway with AAI as a single entry point to all MCP servers |
| Standardisation (FAQ examples) | NEST AI interface specification (WP0) |
| Training measures | AI-assisted tutorials, courses, workshops |

### Use cases

Each use case lives in its own folder under [`usecases/`](usecases/) with a README (what it shows, tools used, data and provenance, how to reproduce), the data script, the drawing script and the figure (SVG, PDF for LaTeX, PNG). **Status** says whether the plots come from real NEST 3.10.0 / Elephant 1.2.1 runs or are illustrative; no invented numbers are presented as results. Environment: `.venv-nest` (see `CLAUDE.md`).

| Use case (folder) | What it shows | Tools, new ideas and consequences for the plan | Status |
|---|---|---|---|
| [MCP client chat](usecases/mcp-client-chat/README.md) | Balanced E/I network in a chat: network graph, activity explorer and Elephant spike correlation as inline components (400 E + 100 I, 5 s) | Four tools (`nest-mcp.create_network`, `nest-mcp.simulate`, `nest-mcp.get_activity`, `elephant-mcp.correlation_coefficient`); four `ui://` components incl. code view (`ui://nest/simulation-script`); script and provenance buttons ([figure](usecases/mcp-client-chat/nest_ai_chat.svg)) | Real NEST + Elephant (rate 17.3/s, CV 1.03, E–E correlation 0.035) |
| [Jupyter AI](usecases/jupyter-ai/README.md) | From NEST Desktop session to notebook: compare g = 8 and g = 4 with the session script (`session.py`) | Works without MCP Apps; notebook reproducible without the AI ([figure](usecases/jupyter-ai/jupyter_ai_usecase.svg)) | Real data; endpoint and config format illustrative |
| [HuMAM](usecases/humam/README.md) | Published large-scale model (34 areas): down-scaled run, functional connectivity vs. fMRI, full-scale run on HPC | **`submit_hpc_job`**, `get_job_status`, `get_job_results` (tool table in §0, WP0 "Long-running jobs", WP2, WP5, MS4/MS5, risks) ([figure](usecases/humam/humam_usecase.svg)) | Real down-scaled run (FC similarity r = 0.06 → 0.33); HPC status illustrative |
| [DBS digital twin](usecases/dbs-twin/README.md) | Clinical perspective: STN–GPe twin calibrated to a patient spectrum, DBS sweep, report for the clinician | Research software, not a medical device (MDR); ethics and GDPR points in §2 (4.1, 2.4); no treatment recommendations by the AI ([figure](usecases/dbs-twin/dbs_twin_usecase.svg)) | Real toy model; patient spectrum synthetic |
| [Robotics](usecases/robotics/README.md) | Braitenberg vehicle as spiking controller, closed loop every 20 ms, deployment targets | **`run_closed_loop`**; finding: changing `poisson_generator` rates between `nest.Run()` calls had no effect → step-wise interface in NEST Server (WP0 "Closed loop and streaming", WP1, WP2, MS3, risks) ([figure](usecases/robotics/robotics_usecase.svg)) | Real closed loop; deployment states illustrative |
| [Structural plasticity](usecases/structural-plasticity/README.md) | Rotter-lab line: homeostatic structural plasticity forms an engram (within-group connectivity 0.039 → 0.064) | New tool `get_connectivity`; parameters need checking with the Rotter lab ([figure](usecases/structural-plasticity/sp_usecase.svg)) | Real, simplified re-implementation |
| [Cortical microcircuit](usecases/microcircuit/README.md) | Potjans & Diesmann (2014), 8 populations, down-scaled to 10 % | `load_project` from a model library, `submit_hpc_job` for full scale; replace the re-implementation by the NEST example code ([figure](usecases/microcircuit/microcircuit_usecase.svg)) | Real, own re-implementation |
| [Arbor and TVB](usecases/multisim/README.md) | Interface spec applied to other simulators (multi-scale TVB–NEST–Arbor) | `tvb-mcp`, `arbor-mcp` proposed; WP0 governance (D9) and dissemination, not Phase 1 work ([figure](usecases/multisim/multisim_usecase.svg)) | All plots illustrative |
| [Cross-simulator benchmark](usecases/benchmark/README.md) | Same task specs on NEST, Brian 2, NEURON, Nengo; generic assistant vs. adapter | WP6 benchmark design (task specs, validator, conditions); other simulators an offer to their communities ([figure](usecases/benchmark/benchmark_usecase.svg)) | Illustrative, except the NEST reference row |
| [Brunel 2000 from a publication](usecases/brunel-publication/README.md) | Paper → implementation → parameters with source → four states → paper vs. simulation | New tool **`find_model`**; **reproduction reports** as a standard export of the interface spec (candidates for WP0, WP4) ([figure](usecases/brunel-publication/publication_usecase.svg)) | Real runs (3 of 4 states match); lookup illustrative; parameters **[verify]** |
| [Spatial activity](usecases/spatial-activity/README.md) | Spatial E/I sheet with an animated activity bump | New component `ui://nest/spatial-activity` (play, scrub, export GIF/MP4); links to the applicants' work on spatiotemporal sequences **[cite]** ([figure](usecases/spatial-activity/spatial_usecase.svg), [GIF](usecases/spatial-activity/spatial_activity.gif)) | Real NEST |
| [Senk notation](usecases/network-notation/README.md) | Network diagrams in the graphical notation of Senk et al. (2022) for three networks of this plan | Basis of `render_network_diagram` and `describe_network` (see *Network diagrams*) ([figure](usecases/network-notation/notation_usecase.svg)) | Real parameters from the scripts |

### AI apps

Apps built on the MCP servers (the NESTML model builder client and a NEST Desktop student environment that uses only `nest-mcp`, without a chat interface) live in [`ai-apps/`](ai-apps/), not under use cases.

| AI app (folder) | What it shows | Tools, new ideas and consequences for the plan | Status |
|---|---|---|---|
| [NESTML model builder](ai-apps/nestml-model-builder/README.md) | MCP client in NEST Desktop's NESTML model builder: create and fix neuron models, validate and compile, test simulation (f–I curve); nothing compiles without user confirmation | `nestml-mcp` (validate, compile; library templates and an MCP prompt per step, the agent writes the `.nestml` file), `nest-mcp` (test simulations); knowledge grounding (WP4) | Mockup, illustrative |
| [NEST Desktop app](ai-apps/nest-desktop-app/README.md) | NEST Desktop as a fail-safe student environment (no chat interface, no free prompts; tabs network graph and activity explorer, a separate session overview screen, model tree, code editor tab, session bar) backed only by `nest-mcp`, which allow-lists calls and enforces limits; Brunel 2000 state B shown as raster and rate; a code editor tab (CodeMirror style) in the right panel next to parameter editor and activity stats; session management in plain words (sessions list with join, new, save, reopen, finish; overview of what the student did); login with EBRAINS (OAuth, authorization code + PKCE) | `nest-mcp` tools behind the UI controls (`create_network`, `simulate`, `get_activity`, `export_script`); no Elephant or NESTML server, no chat client needed; no LLM agent: UI edits patch `session.py` through `nest-mcp` | Real NEST 3.10 spikes (Brunel state B, from the brunel use case); interface illustrative |

---

## 1 Strategic decisions to make first (blocking)

| # | Decision | Recommendation | Why |
|---|---|---|---|
| D1 | **How does NEST AI relate to the NEST Desktop proposal?** | Separate proposal; remove the AI part from the NEST Desktop draft or hand it over ([details](NEST_AI_decisions.md#d1)) | No double funding |
| D2 | **Phase** | **Phase 1: application-oriented development and testing** (experimental) | The MCP layer is new, with no running service yet. Phase 1 needs no long-term operation plan, but **does** need a *usage concept*, **risk handling** and **success criteria for the prototype**. Phase 2 is the follow-up proposal. |
| D3 | **Dependency on the consolidated NESTML Server / Elephant Server** | Build on the applicants' own existing code; only the Elephant Server is external ([details](NEST_AI_decisions.md#d3)) | Answers "what if the other proposal fails?" |
| D4 | **Which LLM backend?** | Model-agnostic. The default is **open-weight models on German academic infrastructure** (e.g. Helmholtz Blablador at JSC, GWDG/KISSKI chat AI – *verify current availability*). Commercial hosts are optional via MCP. | Data sovereignty, GDPR, no vendor lock-in, and the operational lessons point to the Wissenschaftsrat recommendation cited in the FAQ. |
| D5 | **Consortium** | Researchers plus an **infrastructure partner** (JSC/FZJ as operator, possibly a computing centre). The DFG explicitly recommends joint applications. | Strengthens the "infrastructure" character and the hosting story. |
| D6 | **Duration and size** | 3 years. Roughly 3–4 FTE-equivalents (see section 6). | No upper limit, but the budget must follow from the work programme. |
| D7 | **Language** | English (53.35 EN form, consistent with the NEST Desktop draft) | Reviewers are international or subject experts. |
| D8 | **Session model** | One NEST workspace per session; one NEST Server instance for remote runs ([details](NEST_AI_decisions.md#d8)) | Drives WP1, WP5 and hosting cost |
| D9 | **Home of the interface specification** | Public repository in the `nest/` GitHub organisation, governed by the NEST Initiative, open licence (CC BY 4.0 for the text, MIT/GPL for reference code) | Gives the standard a neutral, lasting owner (sustainability) and invites other simulators to adopt it. |
| D10 | **NEST Desktop in courses: chat or no chat?** | **[decide]** Offer NEST Desktop as a fail-safe student environment without chat or free prompts (fixed controls, `nest-mcp` only, limits and quotas); keep the assistant panel (WP3 c) as a separate mode for researchers | Students need protection from arbitrary code and unpredictable cost; instructors need predictable behaviour. |
| D11 | **Role of the `nest-codium` prototype** | **Decided 2026-12-02:** `nest-codium` backs `nest-mcp`; option C (local or NEST Server, per run) ([details](NEST_AI_decisions.md#d11)) | Has the UI components, validation and docs grounding |
| D12 | **Role of the `nestml-codium` prototype** | **Decided 2026-12-09:** `nestml-codium` is the engine of `nestml-mcp`, compile step included ([details](NEST_AI_decisions.md#d12)) | Same pattern as D11 |

---

## 2 Mapping DFG requirements to proposal content

*Rated evaluation with gaps and actions: [NEST_AI_guideline_evaluation.md](NEST_AI_guideline_evaluation.md).*

| Requirement (12.19 / FAQ) | What NEST AI must show | Evidence available | Gap → action |
|---|---|---|---|
| **Needs analysis** (the key justification) | Researchers want AI help for modelling, debugging and analysis | Survey: "strong wish for an integrated AI assistant" for complex plasticity models. Interviews: uninformative error messages, NESTML debugging, Elephant "not user-friendly", 90–95 % of code is analysis. Bachelor courses (650+ students) | **Draft v3:** [NEST_AI_needs_analysis.md](NEST_AI_needs_analysis.md). Survey 932288 (Bernstein 2026, NEST Workshop, **n = 16**): 13 of 16 use LLMs, 12 of 16 (75 %) interest ≥ 5 of 7, top AI roles code generation 9, setups, pipelines and logging 8, debugging 7; 12 of 16 modify network architecture, 11 want parameter exploration, only 2 value browser access and 2 a provenance viewer; requirements A1–A9. Still to do: pilot test, AI-concern interviews, larger sample, usage statistics, letters of support. |
| **Environment analysis** | Existing solutions, reuse, why they are insufficient, horizontal and vertical embedding | **Draft v1:** [NEST_AI_environment_analysis.md](NEST_AI_environment_analysis.md). Result: no MCP/AI interface exists for NEST, NESTML, Elephant or NEST Desktop; no neuroscience modelling benchmark for AI | Resolve the [verify] items; search MCP registries and NEST Conference/CNS abstracts |
| **Reuse before new development** | Build on existing APIs and SDKs | `nest-server` 3.0.0rc1, `nest-codium`, `nestml-codium` (with the compile code of the NESTML Server prototype), NESTML toolchain, Elephant, NEAO ontology, MCP SDKs, FastMCP (OpenAPI → MCP), EBRAINS IAM, academic LLM services | Use the architecture overview (§0) as the component and dependency figure |
| **Standards and interoperability** | Open interfaces, PIDs, metadata, licences | — | **NEST AI interface specification (WP0)**, OpenAPI 3.x, MCP spec (versioned), NEAO terms for analysis tools, NESTML as model format, a documented JSON schema for NEST Desktop projects/network graphs, connectivity notation (Senk et al. 2022), PyNN/SONATA (*check*), RO-Crate/provenance for AI-generated workflows, DOIs (Zenodo), FAIR4RS |
| **Research software: relevance** | NEST/NESTML/Elephant are mature and widely used | Citations, user numbers, NEST Initiative, EBRAINS service | Gather numbers: downloads, citations, course participants, EBRAINS usage |
| **Version control, QA** | — | GitHub, CI (nest-server already has unit and functional tests) | Add **AI-specific QA**: conformance tests of every MCP server against the interface spec, benchmark suite of modelling tasks, regression tests of MCP tools, evaluation of hallucination and validity |
| **Risk analysis** (FAQ) | Staff, technical, organisational, content risks | — | See section 4 |
| **Prototype success criteria** (FAQ, Phase 1) | Measurable criteria to judge the prototype | — | See section 3, WP6 |
| **Sustainability / usage concept** | Phase 1: usage concept plus documented, reusable results even if the evaluation is negative | NEST Initiative and EBRAINS maintenance | MCP servers become part of the NEST/NESTML/Elephant repositories (maintained by their communities). Hosted endpoint run by JSC. End-of-life fallback: the packages stay usable locally. |
| **Ethics (4.1, new 09/26 form)** | Ethics committee yes/no; obligations | — | Clinical digital-twin example: research use only, not a medical device (MDR), pseudonymised patient data, no treatment recommendations by the AI (§0, DBS example). User studies → check whether an ethics vote is needed. LLM data handling, GDPR, no training on user data, transparency of AI output |
| **Formal assurances (4.4)** | Two required sentences verbatim | Text in guidelines MD | Copy |
| **Own contribution (5.9)** | Appropriate contribution | — | Staff shares, JSC hosting and GPU time for LLM inference, existing EBRAINS services |
| **No "research questions"** | It's an infrastructure project | — | Phrase as "objectives", "requirements", "technical challenges" |

---

## 3 Draft structure of the proposal (form 53.35)

**Part 1–3 (max. 15 pages)**

1. **Starting point and preliminary work**
   - NEST ecosystem and NEST Desktop on EBRAINS (reuse the text from the NEST Desktop draft, shortened)
   - Shift in research practice: LLM-based assistants are used, but generic assistants produce invalid NEST/NESTML code (*show your own pilot test*)
   - Preliminary work: `nest-server` 3.0 (separate package, auth, RestrictedPython, MPI), NESTML Server prototype (NESTML → C++ → module), NEST Desktop (network graph, parameter editor, activity explorer, code engine) on EBRAINS, **outline of the interface concept** (plan step 4b), **NEST AI MCP proof of concept** (step 3), **`nest-codium` engine and web components** (D11), **`nestml-codium` engine and editor with `nestml-mcp-server`** (D12; validator, generation check, characterisation without NEST)
   - 1.1 Needs analysis → requirements R1…Rn
   - 1.2 Environment analysis (from [NEST_AI_environment_analysis.md](NEST_AI_environment_analysis.md))
2. **Objectives and work programme**
   - 2.1 Duration: 36 months
   - 2.2 Objectives O1–O6 (draft below)
   - 2.3 Work packages, Gantt chart, milestones (draft below), success criteria
   - 2.4 Relevance of sex, gender and diversity (accessibility, lowering barriers for non-programmers, bias in LLM output)
3. **Bibliography**

**Part 4–6 (max. 10 pages)**: ethics; measures for results (FAIR, licences, hosting); formal assurances; people and cooperations; own contribution; requested funds.

**Attachments (Part C)**: needs analysis (survey and workshop report), environment analysis, letters of support, management declaration (12.141) if an infrastructure facility applies.

### Draft objectives

| # | Objective | WPs |
|---|---|---|
| O1 | **Standard:** a community-reviewed, open specification of the AI/MCP interface for the NEST ecosystem | WP0 |
| O2 | **Machine-readable services:** OpenAPI descriptions of the hosted backends (NEST Server for remote runs, Elephant Server), with a session concept shared with the local `<name>-codium` engines | WP1 |
| O3 | **AI access to simulation, model development and analysis:** MCP servers for NEST, NESTML (compiled models held per session) and Elephant | WP2, WP4 |
| O4 | **Human control, transparency and reproducibility in every client:** every AI session leaves a hard-coded, replayable Python script as validation (human-on-the-loop); NEST Desktop as MCP server (AI actions visible and undoable in the GUI), as **provider of interactive UI components for any MCP client** (MCP Apps), and as MCP client (assistant panel) | WP3 |
| O5 | **Hosted, installation-free service:** MCP gateway with sessions and AAI on EBRAINS/JSC, connected to academic LLM services; also runnable locally | WP5 |
| O6 | **Evidence and uptake:** benchmark and user studies to judge the prototype; training material and workshops | WP6, WP7 |

### Draft milestones

| M | Month | Milestone |
|---|---|---|
| MS1 | 6 | Interface spec v0.1; OpenAPI draft for NEST Server; session concept decided (D8) and the `nest-codium` / NEST Server connection decided (D11, after the remote-host test) |
| MS2 | 12 | Interface spec v1.0 after community workshop; `nest-mcp` (on `nest-codium`) and `nestml-mcp` (on `nestml-codium`, with `compile_model`) with sessions running on the test gateway; `nest-codium` served over HTTP behind the gateway |
| MS3 | 18 | `nest-mcp`, first NEST Desktop UI components as MCP Apps (network graph, activity explorer) and assistant panel; `elephant-mcp`; runner backend from `nest-codium` to NEST Server (remote runs); step-wise NEST Server interface and `run_closed_loop` (Braitenberg demo, proof of concept); benchmark v1 |
| MS4 | 24 | Hosted gateway on EBRAINS/JSC open for courses; NESTML model builder client usable in courses; first HPC job (down-scaled HuMAM) submitted and returned through MCP; first user study |
| MS5 | 30 | Full-scale HuMAM run through `submit_hpc_job`; evaluation against the success criteria; interim report |
| MS6 | 36 | Final release of spec and servers; final evaluation; Phase 2 proposal |

### Draft work packages

| WP | Title | Lead (proposal) |
|---|---|---|
| WP0 | **Concept and specification of the standard AI/MCP interface** | Trier + FZJ (all partners review) |
| WP1 | **OpenAPI layer and sessions** | FZJ + Trier |
| WP2 | **MCP servers for NEST, NESTML, Elephant** | FZJ / NEST Initiative |
| WP3 | **NEST Desktop as MCP server and client** | Trier + NESTML team |
| WP4 | **Knowledge and grounding** | Freiburg / NESTML team |
| WP5 | **Hosting, MCP gateway and LLM backend** | JSC (infrastructure partner) |
| WP6 | **Evaluation and benchmark** | Trier (HCI) + Freiburg |
| WP7 | **Training and community** | all |
| WP8 | **Coordination** | Trier |

#### WP0: Concept and specification of the standard AI/MCP interface

- Requirements from needs analysis and benchmark
- Review of existing MCP patterns
- Layering (MCP servers on codium engines, OpenAPI for hosted backends), tool design rules, shared JSON schemas, resources, prompts, sessions, error format, provenance and **session-script format with replay validation (human-on-the-loop)**, security, versioning, governance (see §0).
- Deliverables: spec v0.1 (M6), community review workshop, spec v1.0 (M12), updates until M36

#### WP1: OpenAPI layer and sessions

- Harmonised, versioned OpenAPI specs for the hosted backends: NEST Server (remote runs) and Elephant Server (NEAO-described analyses)
- Compile step built into `nestml-codium` (validate / compile NESTML → C++ → module / install, D12); a local engine, so no OpenAPI spec
- **Session concept shared by all servers** (per-session NEST workspace and NESTML workspace, per-run or per-session NEST Server instance for remote runs, module installed into the NEST that runs the simulation, compile cache, cleanup)
- **`nest-codium` as a service:** HTTP transport, per-user workspaces, slimmer UI resource (the editor page is 1.29 MB), **runner backend that sends a run to a NEST Server** and returns the recorder data (option C, D11)
- Auth: **JWT/OAuth token validation in NEST Server and `nestml-codium`** (audience and session check) as an alternative to the static token
- Sandboxing for both paths (docker for `nest-codium`, RestrictedPython and no `/exec` for NEST Server) behind one allow-list in `nest-mcp`
- **Step-wise simulation interface in NEST Server** (keep the kernel prepared, update stimulus parameters such as generator rates, run Δt, return recorder data), needed for closed-loop use
- First check whether changing inputs between `nest.Run()` calls works with current NEST or needs a kernel change

#### WP2: MCP servers for NEST, NESTML, Elephant

- `nest-mcp` **with `nest-codium` as backend** (tools to build networks, start simulations and fetch activity; see [NEST_AI_servers.md](NEST_AI_servers.md)), `nestml-mcp` **with `nestml-codium` as engine** (tools already in the prototype: `validate_model`, `check_code`, `check_generation`, `get_model`, `save_model`, library and docs tools; still to build: `compile_model` and `list_session_models`, with the build taken from the NESTML Server; compiled models held for the session; D12), `elephant-mcp` (tools, resources such as docs and model library, prompts)
- **Closed-loop tool `run_closed_loop` in `nest-mcp`** (step-wise coupling to robots and other simulators; adapters for the Neurorobotics Platform and ROS 2 as proofs of concept), **HPC job tools in `nest-mcp`** (`submit_hpc_job`, `get_job_status`, `get_job_results`) for large and full-scale models such as HuMAM, with user confirmation before submission
- **Session script writer in all MCP servers** (hard-coded Python/NESTML written to a file during the session, checkpoint replay and comparison)
- Tools for hosted backends generated from or aligned with their OpenAPI specs
- **Import and export of NEST Desktop data** in `nest-mcp` and the NEST Codium workbench: project → script (in the prototype), script → project (new)
- Safe execution limits (validated calls instead of free scripts, time and size limits, quotas)

#### WP3: NEST Desktop as MCP server and client

- (a) NEST Desktop tools in `nest-mcp` (one MCP server for NEST and NEST Desktop): tools for the network graph (add/remove/connect nodes, layout), **`render_network_diagram` and `describe_network` (network diagram in the Senk et al. 2022 notation as an MCP function: SVG, `ui://` component, connectivity table)**, parameter editor (read/set, ranges, units), activity explorer (select recordings, plots, explain activity), project load/save/export
- Live sync so AI changes appear in the open GUI and can be undone.
- (b) **UI components for MCP clients**: factor out network graph, parameter editor, activity explorer, activity stats, simulation script view, code editor, analysis view and NESTML editor as standalone components
- Deliver them as MCP Apps (`ui://` resources) with the tool results of all NEST AI servers
- Also publish as an npm/web-component package
- Test in several clients.
- (c) Assistant panel (MCP client) connecting to all NEST AI servers and external ones
- Human-in-the-loop confirmation
- Plus a **fail-safe student environment** without chat (fixed controls, `nest-mcp` only, session list with join and reopen, plain-language session overview, EBRAINS login; see *AI apps*).
- (d) **MCP client for the NESTML model builder**: side panel in the NESTML editor
- Build loop describe → draft (diff) → validate → confirm → compile → test (single-neuron protocols) → compare → use/export
- Grounding in NESTML docs and model library

#### WP4: Knowledge and grounding

- Curated knowledge base as MCP resources (docs, model catalogue, validated example models, script templates and use cases as starting points, tutorials) and MCP prompts (instructions for each tool step)
- Provenance and citations in answers

#### WP5: Hosting, MCP gateway and LLM backend

- Hosted MCP gateway (single authenticated endpoint for all three servers) on EBRAINS/JSC
- Session manager that starts and stops NEST workspaces, NEST Server instances (remote runs) and NESTML workspaces per session (containers, timeouts, disk quotas)
- Connection to academic LLM services
- **HPC connection**: submit NEST jobs (`nest-server-mpi` or PyNEST) to the JSC/EBRAINS HPC systems on behalf of the user, track them and copy results back into the session (compute budget per user, e.g. via EBRAINS or JSC project allocations)
- AAI: OAuth 2.1 authorization for the gateway (EBRAINS IAM client registration, scopes, token exchange to per-session tokens)
- **Private network for backend servers** (no public route to `nest-codium`, `nestml-codium`, NEST Server, Elephant Server; `nest-codium` over HTTP only behind the gateway, since it has no authentication of its own)
- Logging without personal data
- Cost model

#### WP6: Evaluation and benchmark

- Task benchmark (e.g. "build an adaptive exponential neuron in the NESTML model builder and show its f–I curve", "build an STDP synapse in NESTML", "build a balanced E/I network in NEST Desktop and show its raster plot", "compute CV/correlation with Elephant")
- Metrics
- User studies in courses

#### WP7: Training and community

- Tutorials, course material, workshops (module 52.06), docs, NEST Conference sessions

#### WP8: Coordination

- Releases, reporting, interim evaluation for the Phase 2 proposal

**Prototype success criteria (WP6):** for example interface spec v1.0 published and implemented by all three MCP servers; ≥ X % of benchmark tasks solved with valid, compilable or executable output; time to first working custom model reduced by Y % compared with no assistant; SUS usability ≥ 70 in courses; all three MCP servers usable from ≥ 3 different hosts (e.g. Claude Code, Claude Desktop, Codex); every AI change in NEST Desktop is visible and undoable in the GUI; 100 % of benchmark sessions yield a session script that replays without the AI and reproduces the results within the stated tolerance; NEST Desktop components render in ≥ 2 MCP clients besides NEST Desktop; 0 unsandboxed code executions. *Set X and Y after the pilot test.*

---

## 4 Risk analysis (first draft)

| Risk | Mitigation |
|---|---|
| LLMs produce plausible but wrong models or analyses | Tools validate (NESTML parser, NEST checks); grounding in curated docs; show provenance; human confirmation; benchmark |
| A NESTML neuron compiles but behaves wrongly (e.g. wrong units, unstable dynamics) | Builder always runs standard test protocols (membrane trace, f–I curve) and compares with a reference model; user confirms before the model is used in a network; changes shown as diffs |
| The three MCP servers drift apart (inconsistent tools, schemas, errors) | WP0 interface specification first; conformance tests in CI for every server |
| MCP clients support MCP Apps differently or not at all; the extension changes | Text/JSON fallback for every tool; link to open the session in full NEST Desktop; components as a separate web-component package, so the MCP Apps wrapper stays thin; test matrix of clients |
| MCP standard changes quickly | Thin MCP layer over stable engines (`nest-codium`, `nestml-codium`) and OpenAPI backends; follow spec versions; SDK reuse |
| NEST Desktop proposal not funded (no consolidated NESTML/Elephant servers) | NEST Server, `nest-codium` and `nestml-codium` already exist and are maintained by the applicants; WP1 adds what NEST AI needs (OpenAPI, sessions). Elephant: minimal wrapper inside `elephant-mcp`. Scope is reduced but still works |
| Academic LLM service is unavailable or changes | Model-agnostic design; several backends; local open-weight fallback |
| AI and user edit the same NEST Desktop project at once (conflicting state) | Single source of truth in the project store; AI edits as transactions with preview, confirm and undo; locking while the AI acts |
| NESTML compilation is slow (C++ build takes seconds to minutes) or fails | Compile cache by source hash; validate first (`validate_model` of `nestml-codium`, warm worker 0.4–1.4 s; the Python-target generation check takes a median of 5 s and cannot confirm synapses, so it never replaces the NEST build) so only valid models are compiled; asynchronous compile jobs with status; structured compiler errors back to the AI |
| Compiled modules cannot be unloaded from NEST; name clashes between users | One NEST (a NEST workspace or a remote NEST Server instance) per session; module names unique per session and source hash; restart the session instance for a changed model |
| Many sessions use too much memory, disk or CPU | Session timeouts, disk quotas per workspace, limit on parallel sessions, cleanup on logout |
| AI-started simulations overload NEST Server (very large networks, long runs) | Limits in `nest-mcp` (neurons, connections, simulated time); per-session NEST workspaces and NEST Server instances; queueing; large jobs go to HPC through `submit_hpc_job` |
| Closed loop too slow for real-time robots (HTTP round trip per step, re-preparing the kernel) | Step-wise endpoint keeps the kernel prepared; larger steps; local NEST Server next to the robot; NRP or MUSIC for tight coupling; measure latency in the benchmark |
| HPC jobs from AI use too much compute, fail or wait long in the queue | User confirms every HPC job with an estimate of size and core hours; per-user budget; job status visible in the session; down-scaled run first; HPC access through existing EBRAINS/JSC allocations |
| Security: AI agents trigger arbitrary code or compute | Sandboxed containers, quotas, allow-listed tools; NEST Server reachable only through `nest-mcp` with OAuth scopes and per-session tokens; `/exec` disabled |
| Large results (spike data) are slow through the MCP layer once direct NEST Server access is closed | Return summaries and references (resource URIs, download links with short-lived tokens) instead of raw arrays; streaming for closed loops; measure in the benchmark |
| Staff hiring (AI plus neuroscience) | Early job postings; link to the existing NEST and Elephant teams |
| Session script and live results diverge (threads, versions, non-deterministic parts) | Header with versions and seeds; replay validation with stated tolerances; mismatch shown to the user, never hidden; document known non-reproducible cases |
| The LLM agent changes `session.py` without being asked, or writes code that departs from the templates and does not match the live session | Rule "append only, change on user request" in the MCP server instructions; replay check with blocks that depart from their template marked; user edits marked in the file |
| Low acceptance or mistrust of AI in research and teaching | Transparency (session script), opt-in, evaluation with users, teaching material on critical use |

---

## 5 Writing process (step by step)

| Step | Task | Output | Who | When |
|---|---|---|---|---|
| 1 | Settle D1–D7 with co-applicants (meeting) | Decision memo | SSp, DT, MR, partners | Week 1–2 |
| 2 | **Needs analysis for AI**: short LimeSurvey (reuse the existing instrument) plus 2–3 interviews or one online workshop; analyse the existing survey/interviews for AI-related statements | Needs report (attachment) | SSp | Week 2–6 |
| 3 | **Proof of concept** (uses `nest-server` 3.0, `nest-codium` and `nestml-codium` as they are): minimal `nest-mcp` that starts a simulation through the `nest-codium` engine (local, or on a remote machine through NEST Server); minimal `nestml-mcp` (the `nestml-mcp-server` on `nestml-codium` already validates and checks generation; the compile step, built from the NESTML Server code, is still to add) that compiles one NESTML neuron and installs it into the same session's NEST, then simulates it; and a minimal MCP server for NEST Desktop (create a small network in the graph, set parameters, show activity) plus one host demo; one NEST Desktop component (e.g. activity explorer raster plot) shown as an MCP App inside a chat client; pilot test of a generic LLM vs. LLM+MCP on 5 tasks; decide the role of the `nest-codium` prototype (D11) | Screenshots, numbers for section 1 | Developer | Week 2–6 |
| 4 | Environment analysis (desk research, check facts and citations). **Draft v1 done:** [NEST_AI_environment_analysis.md](NEST_AI_environment_analysis.md); open [verify] items remain | Table plus text (attachment) | SSp | Week 3–5 |
| 4b | **Outline of the standard AI/MCP interface concept** (2–3 pages: layering, tool and schema examples for NEST and NESTML, session model, error format). Goes into section 1 as preliminary work and into section 2 as WP0 | Concept sketch | SSp, DT + NESTML team | Week 4–6 |
| 5 | Architecture figures (**done:** [figures/nest_ai_mcp_workflow.pdf](figures/nest_ai_mcp_workflow.pdf); backend access described in the text), objectives, WP table, Gantt chart | Figures, section 2 | all | Week 5–7 |
| 6 | Full first draft, parts 1–3 (LaTeX, reuse the NEST Desktop template; **section 4.1 per the 09/26 form**) | Draft v1 | lead writer | Week 6–9 |
| 7 | Parts 4–6: ethics, FAIR, sustainability, budget (DFG 60.12 rates), own contribution | Draft v1 complete | all + admin offices | Week 8–10 |
| 8 | Letters of support (EBRAINS, NEST Initiative, course instructors, industry contact), 12.141 declaration if needed | Attachments | partners | Week 6–10 |
| 9 | Internal review against the checklist (section 2) plus one external reader | Review comments | colleague | Week 10–11 |
| 10 | Optional: consult the DFG programme officer with a 2-page sketch (FAQ allows this) | Feedback | lead | Week 4 or 10 |
| 11 | Final edit, page limits (15 + 10), elan submission (CVs 53.200) | Submission | lead | Week 12 |

Submission is possible at any time; there is no deadline.

---

## 6 Budget sketch (to be refined)

| Partner | Staff | Role |
|---|---|---|
| Univ. Trier | 1 postdoc (36 PM) + possibly 1 doctoral researcher (65 %) for HCI evaluation | WP0, WP1 (NEST Desktop API), WP3, WP6, WP8 |
| FZJ (NEST/NESTML/Elephant) | 1 postdoc (36 PM) + 1 doctoral researcher (65 %) | WP0, WP1, WP2, WP4 |
| JSC / infrastructure partner | 0.5 research software engineer, or own contribution | WP5 |
| Univ. Freiburg (or other user group) | 1 doctoral researcher (65 %) or postdoc share | WP4, WP6, WP7 |

Plus travel, workshops (module 52.06), and possibly LLM inference compute (justify it as project-specific; otherwise own contribution). IT allowance for developers is possible (FAQ). External services need 2 quotes.

---

## 7 Open questions / to verify

- Current names, availability and terms of German academic LLM services (Blablador, KISSKI, others)
- ~~Existing MCP servers or AI assistants for neuroscience simulation~~ → none found in the environment analysis (2026-11-08). Still to do: search MCP registries and NEST Conference/CNS abstracts
- EBRAINS plans regarding AI assistants: the Horizon Europe call HORIZON-INFRA-2026-SERV-01-01 asks for AI tools in EBRAINS services. Clarify the boundary and ask for a letter of support
- DFG position on using generative AI *when writing* the proposal (declare it if used)
- Usage statistics for NEST, NESTML, Elephant, NEST Desktop (relevance evidence)
- Whether user studies need an ethics vote at Trier, Freiburg and FZJ
- ~~Current NEST Server endpoints, `/exec` restriction options and session handling~~ → checked 2026-11-08 (see [NEST_AI_servers.md](NEST_AI_servers.md)). Still open: is nest-server 3.0 final planned before submission, and does it get session support or is that new work for NEST AI?
- NESTML compile step: does an installed module survive `ResetKernel` in NEST ≥ 3.10? Typical compile time per model on the target hardware? Status of the NEST plugin system for runtime model loading?
- Move the `nest-codium` and `nestml-codium` prototypes and the NESTML Server prototype (source of the compile code) ([locations](NEST_AI_prototypes.md)) from `babsey/` to the `nest/` GitHub organisation before submission (shows they belong to the community)?
- Current list of MCP clients supporting MCP Apps
- Whether NEST Desktop's current state store can be driven from outside (basis for the NEST Desktop tools in `nest-mcp`)
- Final proposal title and acronym (working title: "NEST AI infrastructure")
