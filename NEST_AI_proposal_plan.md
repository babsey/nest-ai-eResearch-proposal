# Plan: DFG e-Research-Technologien proposal "NEST AI infrastructure"

*Draft plan v3.5, 2026-11-10.*

*Changes: v2 working title "NEST AI infrastructure", NEST Desktop as MCP server and client · v2.1 NEST Server API as backend of `nest-mcp` (checked against the source) · v2.2 NESTML Server with per-session compiled models · v2.3 standard AI/MCP interface concept (WP0) · v3.1 NEST Desktop provides UI components for MCP clients (MCP Apps) · **v3 consistency pass**: architecture overview, D1/D3 updated, new D8/D9, objectives and milestones, risks and open questions updated · **v3.2** more examples (Arbor/TVB, cross-simulator benchmark, Brunel 2000 reproduction, spatial activity), network diagrams in the Senk et al. 2022 notation as an MCP function (`render_network_diagram`, `describe_network`), workflow figure without the session box, new MCP-layer figure (AI host, MCP clients, MCP servers) · **v3.3** NEST Server (and the other backend servers) reachable only through the MCP server, with OAuth 2.1, scopes and per-session tokens; the full workflow figure is dropped, the MCP-layer figure is the architecture figure · **v3.4** session script for transparency and reproducibility (human-on-the-loop); examples moved to `usecases/<name>/` with READMEs, the plan keeps a summary table · **v3.5** NEST Desktop's tools are served by `nest-mcp`, so there are three MCP servers (`nest-mcp`, `nestml-mcp`, `elephant-mcp`); apps in `ai-apps/` (NESTML model builder; NEST Desktop as a fail-safe student environment without chat, with session overview and EBRAINS login figures); new components `activity-stats` and `code-editor`; call documents moved to `calls/`.*

*Open tasks (what is missing): [NEST_AI_open_tasks.md](NEST_AI_open_tasks.md).*

*Sources: [calls/DFG_12-19_eResearch_guidelines.md](calls/DFG_12-19_eResearch_guidelines.md), [calls/DFG_e-Research-Technologien_Call.md](calls/DFG_e-Research-Technologien_Call.md), `materials/` (NEST Desktop draft, interviews, survey, workshop notes).*

---

## 0 Core idea and architecture

**NEST AI infrastructure** turns the NEST ecosystem (NEST, NESTML, Elephant, NEST Desktop) into an *AI-accessible research infrastructure*. Each tool gets a documented **OpenAPI** service and a **Model Context Protocol (MCP) server** on top of it. Researchers can then build, simulate, inspect and analyse spiking network models with the help of any MCP-capable AI host (Claude Code, Claude Desktop, Codex, JupyterLab/Jupyter AI, VS Code and others), using open models hosted in Germany or commercial ones.

NEST Desktop has three roles:
- **MCP server (through `nest-mcp`):** it exposes its interactive **network graph visualisation**, **parameter editor** and **activity explorer** as tools and resources. An AI host can build or modify a network in the graph, set parameters and open or explain activity plots, while the user watches and controls each step in the GUI.
- **Component provider for MCP clients:** NEST Desktop provides its views as **embeddable UI components** that any MCP client can show inline in the conversation (see below). The user doesn't have to switch to the full NEST Desktop app.
- **MCP client:** a built-in assistant panel that connects to the NEST, NESTML and Elephant MCP servers (and to external ones). In the **fail-safe student environment** for courses this panel is switched off: no chat interface, no free prompts; students use fixed controls and only `nest-mcp` (see *AI apps*).

### NEST Desktop components for MCP clients

NEST Desktop packages its main views as **standalone UI components**. MCP servers return them together with their tool results, so an MCP client shows an interactive network graph or raster plot right in the chat, not just text or JSON.

**Standard used: MCP Apps** (official MCP extension `io.modelcontextprotocol/ui`, SEP-1865, released Nov 2025; built on MCP-UI and the OpenAI Apps SDK):
- UI templates are declared as MCP resources with the `ui://` scheme, as HTML (`text/html;profile=mcp-app`).
- A tool links to its UI template through metadata. The client fetches it with `resources/read` and renders it in a **sandboxed iframe**.
- The component talks to the host over MCP JSON-RPC, so a user action in the component (e.g. change a parameter) can call tools again.
- Clients without MCP Apps support get the plain text/JSON result (graceful fallback).
- Supporting clients reported: Claude (web and desktop), ChatGPT, VS Code/GitHub Copilot, Goose, Postman **[verify current list in the official `ext-apps` repository]**.

| Component (`ui://nest/…`) | Shown with tool | What the user can do in the chat |
|---|---|---|
| `network-graph` | `nest-mcp.create_network`, `nest-mcp.simulate`, `nest-mcp.render_network_diagram` | See nodes and connections in the Senk et al. (2022) notation, drag, select, inspect |
| `parameter-editor` | `nest-mcp.get_defaults`, `nest-mcp.set_parameters` | Change parameters with sliders and units; the change goes back as a tool call |
| `activity-explorer` | `nest-mcp.get_activity` | Raster plot, membrane traces, rates; zoom, select neurons |
| `activity-stats` | `nest-mcp.get_activity` | Rates, CV(ISI), Fano factor and spectral peak per population and state, next to the activity explorer **[verify: which server computes the statistics in the NEST-only student environment]** |
| `simulation-script` | `nest-mcp.simulate`, `nest-mcp.export_script` | View the PyNEST script for the current network (generated by the NEST Desktop code engine); copy or download it, open it in Jupyter. Makes every AI-built simulation transparent and reproducible |
| `code-editor` | `nest-mcp.export_script` | CodeMirror-style editor for the session's PyNEST script with Run and Revert; only allow-listed PyNEST calls run, checked by `nest-mcp` (component name proposed) |
| `analysis-view` | `elephant-mcp.*` | Plots of analysis results (CV, correlations, spectra) |
| `nestml-editor` | `nestml-mcp.validate_model`, `compile_model` | NESTML code with errors marked at the right line; edit and recompile |
| `open-in-nest-desktop` | all | Link that opens the same session in the full NEST Desktop app |

Why this matters:
- **Reuse:** the components come from the existing NEST Desktop code (Vue/TypeScript); they are factored out, not rebuilt.
- **Any client, same look:** researchers see the same validated visualisations whether they work in NEST Desktop, Claude Desktop, VS Code, another chat assistant or (if supported) Jupyter.
- **Human control in every client:** AI results are shown visually and can be checked and changed by the user, not just read as text.
- **Same session:** components read and write the session state (§0, sessions), so a change in a chat component also shows up in the full NEST Desktop and vice versa.
- **Also usable without MCP:** the components are published as a separate package (npm, web components) that other web tools, e.g. EBRAINS services, can embed.

The **infrastructure** part is a hosted, authenticated set of MCP servers (an MCP gateway) on EBRAINS/JSC. Users get it without installing anything, and the same servers can also run locally.

| Component | OpenAPI service | MCP server exposes | Role |
|---|---|---|---|
| NEST | NEST Server (exists) – **authorized backend of `nest-mcp`** | create/connect/simulate, model catalogue, status | Simulation |
| NESTML | NESTML Server (prototype) – **compiles NESTML → C++ → NEST module, held per session** | validate, generate, compile, install models; language docs | Model development |
| Elephant | Elephant Server (planned, NEAO-described) | spike-train and signal analyses, NEAO terms | Analysis |
| NEST Desktop | no service of its own: its tools run in `nest-mcp` on the session's NEST Server | via `nest-mcp`: network graph (nodes, connections), parameter editor, activity explorer, simulation script view, project load/save, code export; **UI components (`ui://` MCP Apps) for other MCP clients** | Visual exploration and human control; component provider; MCP App |

**Workflow of one session** (figure for the proposal: [SVG](figures/nest_ai_mcp_workflow.svg) · [PDF for LaTeX](figures/nest_ai_mcp_workflow.pdf) · [PNG](figures/nest_ai_mcp_workflow.png); backend servers are not shown, they are reachable only through the MCP servers):

![NEST AI infrastructure – AI host, MCP clients and MCP servers](figures/nest_ai_mcp_workflow.svg)

1. The user asks in any AI host. 2. The LLM chooses a tool. 3. The host's MCP client for that server calls the tool. 4. The MCP server returns the result and, where useful, a `ui://` resource. 5. The host renders the component in the chat (MCP Apps). 6. The LLM answers or calls the next tool.

**Architecture overview, text version** (all servers follow the NEST AI interface specification, WP0):

```
 AI hosts: Claude Code · Claude Desktop · Codex · Jupyter AI · VS Code · others   ◄── NEST Desktop UI components (MCP Apps, ui://)
                │ MCP (OAuth via EBRAINS IAM)
                ▼
 ┌────────────────── NEST AI MCP gateway + session manager (WP5) ─────────────────┐
 │     nestml-mcp   nest-mcp (NEST + NEST Desktop tools)      elephant-mcp        │  (WP2, WP3)
 └──────────┬─────────────────────────┬─────────────────────────────┬─────────────┘
            │ REST/OpenAPI + short-lived session token (private network)  (WP1)
            ▼                         ▼                             ▼
      NESTML Server─────►        NEST Server                 Elephant Server
                                (per session)
  NESTML Server compiles models to C++ modules and installs them into the session's NEST Server
  backend servers have no public route: only the MCP servers can reach them
                                      │
                                      └─ NEST Desktop uses the same session id and the same NEST kernel (through nest-mcp) → visible in the GUI
 NEST Desktop assistant (not in the student environment) ──► LLM backend (Blablador / KISSKI / local / commercial)
```

### Use cases

Each use case lives in its own folder under [`usecases/`](usecases/) with a README (what it shows, tools used, data and provenance, how to reproduce), the data script, the drawing script and the figure (SVG, PDF for LaTeX, PNG). **Status** says whether the plots come from real NEST 3.10.0 / Elephant 1.2.1 runs or are illustrative; no invented numbers are presented as results. Environment: `.venv-nest` (see `CLAUDE.md`).

| Use case (folder) | What it shows | Tools, new ideas and consequences for the plan | Status |
|---|---|---|---|
| [MCP client chat](usecases/mcp-client-chat/README.md) | Balanced E/I network in a chat: network graph, activity explorer and Elephant spike correlation as inline components (400 E + 100 I, 5 s) | Four tools (`nest-mcp.create_network`, `nest-mcp.simulate`, `nest-mcp.get_activity`, `elephant-mcp.correlation_coefficient`); four `ui://` components incl. code view (`ui://nest/simulation-script`); script and provenance buttons ([figure](usecases/mcp-client-chat/nest_ai_chat.svg)) | Real NEST + Elephant (rate 17.3/s, CV 1.03, E–E correlation 0.035) |
| [Jupyter AI](usecases/jupyter-ai/README.md) | From NEST Desktop session to notebook: compare g = 8 and g = 4 with the exported script | Works without MCP Apps; notebook reproducible without the AI ([figure](usecases/jupyter-ai/jupyter_ai_usecase.svg)) | Real data; endpoint and config format illustrative |
| [HuMAM](usecases/humam/README.md) | Published large-scale model (34 areas): down-scaled run, functional connectivity vs. fMRI, full-scale run on HPC | **`submit_hpc_job`**, `get_job_status`, `get_job_results` (tool table in §0, WP0 "Long-running jobs", WP2, WP5, MS4/MS5, risks) ([figure](usecases/humam/humam_usecase.svg)) | Real down-scaled run (FC similarity r = 0.06 → 0.33); HPC status illustrative |
| [DBS digital twin](usecases/dbs-twin/README.md) | Clinical perspective: STN–GPe twin calibrated to a patient spectrum, DBS sweep, report for the clinician | Research software, not a medical device (MDR); ethics and GDPR points in §2 (4.1, 2.4); no treatment recommendations by the AI ([figure](usecases/dbs-twin/dbs_twin_usecase.svg)) | Real toy model; patient spectrum synthetic |
| [Robotics](usecases/robotics/README.md) | Braitenberg vehicle as spiking controller, closed loop every 20 ms, deployment targets | **`run_closed_loop`**; finding: changing `poisson_generator` rates between `nest.Run()` calls had no effect → step-wise interface in NEST Server (WP0 "Closed loop and streaming", WP1, WP2, MS3, risks) ([figure](usecases/robotics/robotics_usecase.svg)) | Real closed loop; deployment states illustrative |
| [Structural plasticity](usecases/structural-plasticity/README.md) | Rotter-lab line: homeostatic structural plasticity forms an engram (within-group connectivity 0.039 → 0.064) | New tool `get_connectivity`; parameters need checking with the Rotter lab ([figure](usecases/structural-plasticity/sp_usecase.svg)) | Real, simplified re-implementation |
| [Cortical microcircuit](usecases/microcircuit/README.md) | Potjans & Diesmann (2014), 8 populations, down-scaled to 10 % | `load_project` from a model library, `submit_hpc_job` for full scale; replace the re-implementation by the NEST example code ([figure](usecases/microcircuit/microcircuit_usecase.svg)) | Real, own re-implementation |
| [Arbor and TVB](usecases/multisim/README.md) | Interface spec applied to other simulators (multi-scale TVB–NEST–Arbor) | `tvb-mcp`, `arbor-mcp` proposed; WP0 governance (D9) and dissemination, not Phase 1 work ([figure](usecases/multisim/multisim_usecase.svg)) | All plots illustrative |
| [Cross-simulator benchmark](usecases/benchmark/README.md) | Same task specs on NEST, Brian 2, NEURON, Nengo; generic assistant vs. adapter | WP6 benchmark design (task specs, validator, conditions); other simulators an offer to their communities ([figure](usecases/benchmark/benchmark_usecase.svg)) | Illustrative, except the NEST reference row |
| [Brunel 2000 from a publication](usecases/brunel-publication/README.md) | Paper → implementation → parameters with source → four states → paper vs. simulation | New tool **`find_model`**; **reproduction reports** as a standard export of the interface spec (candidates for WP0, WP4) ([figure](usecases/brunel-publication/publication_usecase.svg)) | Real runs (3 of 4 states match); lookup illustrative; parameters **[verify]** |
| [Spatial activity](usecases/spatial-activity/README.md) | Spatial E/I sheet with an animated activity bump | New component `ui://nest/spatial-activity` (play, scrub, export GIF/MP4); links to the applicants' work on spatiotemporal sequences **[cite]** ([figure](usecases/spatial-activity/spatial_usecase.svg), [GIF](usecases/spatial-activity/spatial_activity.gif)) | Real NEST |
| [Senk notation](usecases/network-notation/README.md) | Network diagrams in the graphical notation of Senk et al. (2022) for three networks of this plan | Basis of `render_network_diagram` and `describe_network` (below) ([figure](usecases/network-notation/notation_usecase.svg)) | Real parameters from the scripts |

The architecture figure stays in [`figures/`](figures/).

### AI apps

Apps built on the MCP servers (the NESTML model builder client and a NEST Desktop student environment that uses only `nest-mcp`, without a chat interface) live in [`ai-apps/`](ai-apps/), not under use cases.

| AI app (folder) | What it shows | Tools, new ideas and consequences for the plan | Status |
|---|---|---|---|
| [NESTML model builder](ai-apps/nestml-model-builder/README.md) | MCP client in NEST Desktop's NESTML model builder: create and fix neuron models, validate and compile, test simulation (f–I curve); nothing compiles without user confirmation | `nestml-mcp` (validate, compile), `nest-mcp` (test simulations); knowledge grounding (WP4) | Mockup, illustrative |
| [NEST Desktop app](ai-apps/nest-desktop-app/README.md) | NEST Desktop as a fail-safe student environment (no chat interface, no free prompts; tabs network graph and activity explorer, a separate session overview screen, model tree, code editor tab, session bar) backed only by `nest-mcp`, which allow-lists calls and enforces limits; Brunel 2000 state B shown as raster and rate; a code editor tab (CodeMirror style) in the right panel next to parameter editor and activity stats; session management in plain words (sessions list with join, new, save, reopen, finish; overview of what the student did); login with EBRAINS (OAuth, authorization code + PKCE) | `nest-mcp` tools behind the UI controls (`create_network`, `simulate`, `get_activity`, `export_script`); no Elephant or NESTML server, no chat client needed | Real NEST 3.10 spikes (Brunel state B, from the brunel use case); interface illustrative |

### Network diagrams in the standard notation as an MCP function

The `network-graph` component (NEST Desktop and MCP Apps) and the AI-generated network descriptions follow the notation of Senk et al. (2022), *Connectivity concepts in neuronal network modeling*, PLoS Comput Biol 18(9): e1010086 (nodes by type and population/unit, edges solid = deterministic and dashed = probabilistic, connectivity rule and parameter-type labels; details and figure in [usecases/network-notation](usecases/network-notation/README.md)). WP3 renders the network graph in this notation, and WP0 uses the same concepts (rule, constraints, parameter types) in the JSON schema for network descriptions, so the AI, the graph and the exported script describe connectivity identically.

The diagram is not drawn by each client but produced by the MCP layer, so every AI host shows the same, correct notation:

| Tool | Input | Output |
|---|---|---|
| `nest-mcp.render_network_diagram` | `session_id` (current network) **or** a network description in the WP0 JSON schema: populations (type E/I/generic, size, unit or population), devices (stimulating/recording), projections (rule δ/Ω/p/K_in/K_out/N_syn, autapses, multapses, weight and delay as constant, distribution or function of distance/time); options: layout, colour scheme, language of labels | SVG in Senk notation (for chats, papers, reports), the `ui://nest/network-graph` component (interactive, MCP Apps), and a text/LaTeX table of the same connectivity |
| `nest-mcp.describe_network` | `session_id` | the network description in the WP0 JSON schema (the input of the tool above), so the AI can read, check and edit connectivity as data |

Benefits: the AI never invents its own diagram style; the diagram is generated from the same data that builds the simulation (no mismatch between figure and model); it can be embedded in provenance and reproduction reports and in publications; non-NEST adapters (Brian, NEURON, Arbor, TVB) can reuse the renderer through the shared schema. Reference implementation: [make_notation_usecase.py](usecases/network-notation/make_notation_usecase.py) already contains the node, edge and label drawing functions and can be turned into the renderer.

### How this fits the call

| Call wording | NEST AI |
|---|---|
| "Technologien … für die Bearbeitung und Auswertung … wissenschaftlich relevanter Informationen" | MCP tools for simulation (NEST), interactive network graph visualization with parameter editor and activity explorer (NEST Desktop), model generation (NESTML), analysis (Elephant) |
| "Zugangs- und Authentifizierungsverfahren", "Workflows und Rahmenwerke" | Standard machine interfaces (OpenAPI + MCP) with EBRAINS/Helmholtz AAI |
| Generic, reusable, cross-institutional ("modular, generic structures") | MCP servers work with *any* MCP host |
| Platform / service for central access (FAQ examples) | Hosted MCP gateway with AAI as a single entry point to all four tools |
| Standardisation (FAQ examples) | NEST AI interface specification (WP0) |
| Training measures | AI-assisted tutorials, courses, workshops |

### Concept of a standard AI/MCP interface (first task of the project)

Before the individual MCP servers are built, we need a **common concept for the AI/MCP interface of the whole NEST ecosystem**. Without it, `nest-mcp`, `nestml-mcp` and `elephant-mcp` would grow as three unrelated tool sets. With it, they form one coherent, documented standard that other simulators and tools can adopt. This concept is itself a project result: an **"NEST AI interface specification"**, versioned, openly licensed and reviewed by the community.

What the concept must define:

| Topic | Questions to answer |
|---|---|
| **Layering** | What belongs in the OpenAPI service layer (stable, human- and machine-usable) and what belongs in the MCP layer (AI-oriented tools, resources, prompts)? Rule: MCP is a thin layer over OpenAPI. |
| **Tool design** | Granularity (one `simulate` tool vs. many PyNEST-like calls), naming conventions, required vs. optional parameters, units, defaults, idempotency, which tools change state and need user confirmation |
| **Data model and schemas** | Shared JSON schemas for network descriptions, rendered by the MCP function `render_network_diagram` (nodes, connections, connectivity notation after Senk et al. 2022), models and parameters, activity data (spikes, analog signals; Neo-compatible), analysis results (NEAO terms) |
| **Resources** | Which documentation, model catalogues, example networks and tutorials are exposed as MCP resources; their URIs and versions |
| **UI components** | Which NEST Desktop components exist as MCP Apps (`ui://` resources); which tool links to which component; data contract between tool result and component; what user actions in a component may call tools; text fallback for clients without MCP Apps |
| **Prompts** | Reusable prompt templates (e.g. "build a balanced E/I network", "write an STDP synapse in NESTML", "explain this raster plot") |
| **Sessions and state** | One session id across all servers; lifetime, ownership, what is held per session (NEST kernel, NESTML modules, NEST Desktop project), export before cleanup |
| **Errors and feedback** | Structured error format (type, location in NESTML source, message, hint), so the AI can correct itself |
| **Provenance and reproducibility** | Every AI action recorded (tool, arguments, versions, model hash); **session script** written to a file during the session as hard-coded, replayable validation under human-on-the-loop control (see below); export as script, NESTML files and project (RO-Crate) |
| **Security and limits** | Authentication (OAuth 2.1 via EBRAINS IAM, as in the MCP authorization spec), scopes per tool, backend servers reachable only through their MCP server (token exchange to short-lived per-session tokens, no token passthrough), size and time limits, no free code execution |
| **Closed loop and streaming** | How inputs are fed in and outputs read out step by step (step size, data formats for sensor and motor signals, latency limits); when the AI may change the loop and when it must ask; how coupling to the Neurorobotics Platform, ROS 2 or MUSIC is described |
| **Long-running jobs (HPC)** | How a tool starts an asynchronous job and reports status and results (job id, polling or notifications); which compute budget a user may spend; user confirmation before an HPC job is submitted |
| **Versioning and compatibility** | Version of the interface spec vs. NEST/NESTML/Elephant versions; capability discovery (`server_info`, `list_functions`); deprecation rules |
| **Host independence** | Test matrix: the same servers must work in Claude Code, Claude Desktop, Codex, Jupyter AI, VS Code and others |
| **Governance** | Who maintains the spec after the project (NEST Initiative), how changes are proposed (e.g. enhancement proposals on GitHub), alignment with MCP spec releases |

How we will develop it:
1. **Requirements** from the needs analysis and the benchmark tasks (which tasks must the AI be able to do?).
2. **Review of existing patterns:** MCP spec and best practices, ToolUniverse/SMCP, Jupyter MCP, FastMCP OpenAPI mapping, the NEST Server and NESTML Server APIs.
3. **Draft spec v0.1** (month 6), validated with the proof-of-concept servers.
4. **Community review** at a workshop (NEST Conference, module 52.06) and as a public GitHub discussion.
5. **Spec v1.0** (month 12), then implemented by all three MCP servers. Updates are driven by the evaluation (WP6) until month 36.

How this fits the call:
- It's a **standardisation** task (FAQ examples: "Standardisierung").
- It provides **open interfaces** and interoperability (12.19 §2.2.1).
- It produces a **generic, reusable structure** beyond the applicants' institutions.

### Transparency and reproducibility: the session script (human-on-the-loop)

**Guarantee:** every result an AI produces through NEST AI can be reproduced **without the AI**. During the session the MCP servers write the Python code of everything they execute to a file in the session workspace (`/sessions/S/script/session.py`, plus `.nestml` files for models). The AI cannot change this file; the servers write it, not the model.

How it works:
1. **Written during the session, not afterwards.** Each state-changing or computing tool call (build network, set parameters, compile model, simulate, analyse) appends the equivalent PyNEST / NESTML / Elephant statements to the script before it returns. The script grows in step with the session and the user can open it at any time (NEST Desktop component `simulation-script`, or the file in the editor of Claude Code, VS Code or Jupyter).
2. **Hard-coded.** Only literal values: parameters, seeds, resolution, thread count, model and file hashes, library versions in a header (NEST, NESTML, Elephant, Neo, Python, interface spec). No hidden defaults, no prompts, no LLM calls, no network access; the script runs with plain `python session.py` in a clean environment.
3. **Validation by replay.** At checkpoints the script is replayed in a fresh NEST kernel and the results are compared with those of the live session (spike-count and rate checks, hashes of recorded data, analysis values within stated tolerances). A mismatch is reported as a failed validation and shown next to the result. Where bitwise equality is not possible (different thread counts or versions), the tolerance and the reason are stated.
4. **Human-on-the-loop.** The human is not asked to confirm every step; they see the script and the validation status live, can pause, edit, reject or roll back to any checkpoint, and must confirm only the risky steps (HPC job submission, overwriting a model, large resource use). Reviewed and approved checkpoints are marked in the script (comment block with time, user, status). Edits by the human are written into the same script, so the script is always the single record of what was done.
5. **Export.** The script, the NESTML files, the validation report and the environment description are exported together as one RO-Crate, the basis of the reproduction reports (e.g. Brunel 2000 example) and for citing in a publication.

Why this matters: LLM output is not deterministic and hard to audit; the script is deterministic and reviewable by any researcher. It turns the AI into an author of ordinary, inspectable code and builds trust (risk "mistrust of AI in research"). It is also the safeguard that makes "no free code execution" acceptable: the AI calls validated tools, the tools produce the code.

Open points: how to log closed-loop sessions (sensor input is recorded as data file, then replayed); handling of interactive actions in NEST Desktop (the code engine already generates the PyNEST script); size of recorded data in the crate (references and hashes instead of raw arrays).

### NEST Server API as backend of the NEST MCP server

`nest-mcp` does **not** run NEST itself. It is a thin MCP layer that translates AI tool calls into requests to the existing **NEST Server REST API**, which starts and runs the simulation. NEST Desktop uses the same API today.

```
AI host ──MCP (+ OAuth)──► nest-mcp (──HTTP/REST + session token──► NEST Server ──► NEST kernel ──► results (JSON))
                            ▲                                   (private network, no public route)
NEST Desktop (GUI) ─────────┘   MCP + OAuth (hosted mode: NEST Desktop is an MCP client of the gateway)
```

**NEST Server facts (checked 2026-11-08 against the source of [github.com/nest/nest-server](https://github.com/nest/nest-server), `main`):**
- NEST Server is now a **separate package**: `pip install nest-server`, version **3.0.0rc1** (Beta), Python ≥ 3.11, requires `nest-simulator>=3.10`, Flask + gunicorn, GPL-2.0-or-later. Commands: `nest-server start` (default `127.0.0.1:52425`) and `nest-server-mpi start -n N`. Docker: `nest/nest-simulator` image with `NEST_CONTAINER_MODE="nest-server"`. Maintained by S. Spreizer (authors Spreizer, Eppler, Terhorst). **This counts as preliminary work of the applicants.**
- **Routes:**

| Route | Method | Function |
|---|---|---|
| `/` | GET | NEST version and MPI flag, e.g. `{"mpi":false,"nest":"3.10.0"}` |
| `/api` | GET | List of all callable PyNEST functions |
| `/api/<call>` | GET, POST | Run a PyNEST function; arguments as JSON (args/kwargs); JSON response. `?inspect=getdoc` / `?inspect=getsource` return docs and source |
| `/exec` | GET, POST | Run a Python script, `{"source": "<script>", "return": "<var>"}`. **Off by default** (HTTP 403) |

- **Security settings** (environment variables):

| Variable | Default | Effect |
|---|---|---|
| `NEST_SERVER_ACCESS_TOKEN` | random token printed at start | Fixed access token |
| `NEST_SERVER_DISABLE_AUTH` | auth **on** | Every request needs the header `NESTServerAuth: <token>`, otherwise 403 |
| `NEST_SERVER_CORS_ORIGINS` | localhost only | Allowed browser origins |
| `NEST_SERVER_ENABLE_EXEC_CALL` | **off** | Enables `/exec` |
| `NEST_SERVER_DISABLE_RESTRICTION` | RestrictedPython **on** | `/exec` code runs in RestrictedPython |
| `NEST_SERVER_MODULES` | `import nest` | Modules `/exec` scripts may import |
| `NEST_SERVER_LOGGER_LEVEL` | `INFO` | Log level |

- **Not available yet:** no OpenAPI/Swagger description, and no sessions or per-user isolation (one NEST kernel per server instance; state persists between requests).

Draft tool set (simulation tools go through `/api/<call>`, so `/exec` can stay disabled; the HPC job tools use the job scheduler instead):

| MCP tool | NEST Server call(s) | Purpose |
|---|---|---|
| `list_functions` | `GET /api` | Which PyNEST calls this server allows |
| `list_models` | `/api/Models` | Neuron, synapse and device models available |
| `get_defaults` | `POST /api/GetDefaults` `{"model": …}` | Parameters and units of a model |
| `create_network` | `/api/ResetKernel` → `/api/Create` → `/api/Connect` (recorders attached with `/api/Create` + `/api/Connect`) | Build the network from one specification (populations, connections, inputs, recorders); a draft is implemented by the proof-of-concept server `proof-of-concept/nest-mcp-server` with the finer tools `create_population`, `connect`, `record_spikes` |
| `simulate` | `/api/Simulate` → `/api/GetStatus` | **Start the simulation** for a duration; returns biological time, spike counts and mean rates per population |
| `get_activity` | `/api/GetStatus` on recorders (`events`) | Spike times, membrane potentials (JSON or a reference); proof of concept: `get_spikes` |
| `get_kernel_status` | `/api/GetKernelStatus` | Resolution, time, threads |
| `get_doc` | `/api/<call>?inspect=getdoc` | PyNEST docs for grounding the AI |
| `server_info` | `GET /` | NEST version, MPI |
| `submit_hpc_job` | none: job scheduler of the HPC site (via the gateway), running `nest-server-mpi` or a PyNEST script | Start a large or full-scale simulation (e.g. HuMAM) on HPC; returns a job id |
| `get_job_status`, `get_job_results` | job scheduler; results copied into the session workspace | Follow the job; load spikes and statistics into the session when it finishes |
| `run_closed_loop` | new step-wise endpoint in NEST Server (WP1): set inputs → run Δt → read outputs, kernel stays prepared | Couple a running simulation to an external system (robot, simulator, sensor stream) in fixed steps, e.g. 20 ms |

What NEST AI must add to NEST Server (WP1): an **OpenAPI description** of the routes; **sessions or one instance per user** (the kernel is shared today; needed anyway for NESTML modules, see below); limits for AI-driven calls (neuron count, simulated time). **NEST Server is reachable only through `nest-mcp`, with OAuth** (see the next subsection); AI hosts and browsers never see a NEST Server address or token. The existing Python client [nest-client](https://github.com/nest/nest-client) can be reused inside `nest-mcp`.

**Access to NEST Server only through the MCP server, with OAuth**

In the hosted service, **no client talks to NEST Server directly**: not AI hosts, not NEST Desktop, not notebooks. The only way in is `nest-mcp` behind the NEST AI MCP gateway, and every request carries an OAuth token. This makes the MCP server the single place where identity, permissions, limits, logging and provenance are enforced.

```
AI host / NEST Desktop ──(1) OAuth 2.1 login (authorization code + PKCE)──► EBRAINS IAM (Keycloak)
        │                                                                        │ access token: audience = gateway,
        │ (2) MCP request + Bearer token                                         │ scopes e.g. nest:read, nest:simulate, nest:hpc
        ▼                                                                        │
 NEST AI MCP gateway / nest-mcp ── (3) validate token (signature, expiry, audience, scopes) ◄───┘
        │ (4) session manager: token exchange (RFC 8693) → short-lived token, audience = NEST Server of this session
        ▼
 NEST Server (per session, private container network) ── (5) checks token and session id; no public port
```

Figure: [login with EBRAINS](ai-apps/nest-desktop-app/nest_desktop_app_login.svg) (NEST Desktop login screen and the sequence NEST Desktop, EBRAINS IAM, `nest-mcp`, NEST Server).

| Layer | Rule |
|---|---|
| **Network** | NEST Server instances run in a private container network (Kubernetes network policy / firewall). Only `nest-mcp` (and the session manager) may open connections; no public port, no CORS origins. |
| **User → MCP server** | OAuth 2.1 as in the MCP authorization spec: the MCP server is a protected resource; AI hosts discover the authorization server (EBRAINS IAM, later Helmholtz AAI) via protected-resource metadata and log in with authorization code + PKCE. Tokens are bound to the gateway (audience check); token passthrough is not allowed. |
| **Scopes** | Per tool group, e.g. `nest:read` (models, docs, status), `nest:simulate` (build and run within limits), `nest:hpc` (submit HPC jobs, needs user confirmation and budget), `nest:admin` (operators). `nest-mcp` refuses tools whose scope the token lacks. |
| **MCP server → NEST Server** | `nest-mcp` never forwards the user token. The session manager issues a **short-lived, per-session token** (OAuth token exchange or client credentials) whose audience is the session's NEST Server; it replaces the static `NESTServerAuth` token in hosted mode. NEST Server checks it (new in WP1: JWT validation as an alternative to the static token). |
| **Session binding** | The token carries user and session id; a NEST Server instance accepts only tokens for its own session, so one user can't reach another user's kernel. |
| **Limits and audit** | `nest-mcp` validates every call (allow-listed PyNEST calls, neuron/connection/time limits, quotas); `/exec` stays disabled; every call is logged with user (pseudonymised), session, tool and arguments, which also feeds provenance. |
| **NEST Desktop** | In hosted mode NEST Desktop uses NEST Server **through the gateway as an MCP client** with the same OAuth login, so GUI and AI share one session and one access path. |
| **Local use** | On a laptop or in a course container, `nest-mcp` and NEST Server run on `localhost`; the static token (or stdio transport) is enough and no OAuth server is needed. Direct REST access stays possible for local scripts. |

The same pattern applies to the NESTML Server and the Elephant Server (reachable only through `nestml-mcp` and `elephant-mcp`).

Why this design:
- **Reuse, not new development.** NEST Server is mature, documented and already run on EBRAINS for NEST Desktop. This is the DFG's "reuse first" principle.
- **Isolation and security.** The simulation runs in the NEST Server container, not in the AI host or MCP process, and that container is reachable only through `nest-mcp` with OAuth. NEST Server's existing protection (token authentication, CORS limited to localhost, `/exec` off by default, RestrictedPython and a module allow-list if `/exec` is ever enabled) plus MCP-side validation, time and size limits and quotas keep AI-triggered runs safe.
- **One backend and one access path for humans and AI.** NEST Desktop and AI hosts use the same server instance, both through the MCP gateway with the same login. Simulations started by the AI can be shown in NEST Desktop's activity explorer, and vice versa. This is the basis for `nest-mcp` (WP3).
- **Scalability and hosting.** NEST Server instances can be started per user or session on EBRAINS/JSC, and later on HPC, without changing `nest-mcp`.
- **Version independence.** The MCP layer depends on the NEST Server API contract (OpenAPI, WP1), not on PyNEST internals.
- **Local use.** The same `nest-mcp` can point to a local NEST Server (`pip`/container), so no hosted service is needed for offline or course use.

### NESTML Server: compile NESTML to C++ and keep the model for the session

The **NESTML Server** turns a NESTML model into C++ code, builds it into a NEST extension module (shared library) and makes it available to **the NEST Server of the same session**. The compiled model stays there for the whole session, so the user or the AI can simulate it as often as needed without recompiling.

**Prototype (checked 2026-11-08, [github.com/babsey/nestml-server](https://github.com/babsey/nestml-server), v1.0, authors Eppler and Spreizer):** Flask service, default port `52426` (`NESTML_SERVER_HOST`, `NESTML_SERVER_PORT`), module directory `NESTML_MODULES_PATH`.

| Route | Method | Function |
|---|---|---|
| `/` | GET | Versions (NESTML, NEST) |
| `/generateModels` | POST | Write NESTML scripts → `pynestml.generate_nest_target()` (NESTML → C++ → build) → `nest.Install(module)` |
| `/getSpecs` | POST | Parse a NESTML script, return parameters and state variables |
| `/getJSON` | POST | NESTML model as JSON |
| `/models`, `/modules` | GET | Models and built modules (`.so`) |
| `/module/<module>/models`, `/module/<module>/installed`, `/module/<module>/model/<name>` | GET | Models, generated C++ files and NESTML source of a module |

**Gaps in the prototype that NEST AI closes:**
- `nest.Install()` runs in the NESTML Server's *own* Python process, **not** in the NEST Server that runs the simulation. The NEST Server has to load the module itself, via `POST /api/Install {"module_name": …}` with a shared library path (`LD_LIBRARY_PATH`).
- One global module directory with no sessions, so users can overwrite each other's modules.
- No OpenAPI description, no authentication, no structured error output (needed so the AI can fix NESTML errors).

**Session design (new work, WP1/WP5):**

```
Session S (one user or one AI conversation; id shared by nest-mcp, nestml-mcp and NEST Desktop)
├── NEST Server instance S            (own NEST kernel)
├── workspace /sessions/S/
│     ├── models/*.nestml              (sources)
│     ├── target/*.cpp, *.h            (generated C++)
│     └── lib/<module_S_hash>.so       (built module)
└── installed modules: [module_S_hash]  → loaded once into NEST Server S
```

1. `nestml-mcp.validate_model(source)` → `/getSpecs`: syntax and semantic check, structured errors back to the AI.
2. `nestml-mcp.compile_model(source)` → `/generateModels` for session S: NESTML → C++ → `.so` in `/sessions/S/lib/`. Module name is unique per session and content hash (e.g. `nestml_<S>_<hash>module`), so there are no collisions.
3. `install` → NEST Server S: `POST /api/Install {"module_name": "nestml_<S>_<hash>module"}`. The model is now in `GetKernelStatus("node_models")` / `/api/Models`.
4. `nest-mcp.simulate(...)` uses the new model like a built-in one. NEST Desktop of the same session shows it in the model list and network graph.
5. **Held for the session:** the module stays loaded in NEST Server S across `ResetKernel` and repeated simulations **[verify module behaviour on ResetKernel in NEST ≥ 3.10]**. Same source → same hash → no recompilation (cache).
6. **Session end** (logout or timeout): stop NEST Server S, delete `/sessions/S/`. NESTML sources and generated C++ can be exported before that (FAIR, reproducibility).

Why one NEST Server instance per session: NEST cannot unload an installed module, and a module name can be installed only once per kernel. Changing a model therefore means a new module name or a fresh instance. Per-session instances also remove the shared-kernel problem found in NEST Server (§0, "Not available yet"). If the planned NEST plugin system with runtime (re)loading arrives (mentioned in the NEST Desktop draft, WP1), it can replace this workaround.

### MCP client for the NESTML model builder

Besides the general assistant panel, NEST Desktop gets a **dedicated MCP client inside its NESTML model builder** (the NESTML model editor and Single Neuron Workbench). It is a focused AI assistant for one job: **creating and fixing NESTML neuron models**, from a description to a tested model that can be used in a network.

How it works:
- **Where:** a side panel in the NESTML editor of NEST Desktop, next to the text editor and the visual editor. It is also available as a standalone web component (like the other NEST Desktop components).
- **Connected servers:** `nestml-mcp` (validate, compile), `nest-mcp` (test simulations in the session's NEST Server), optionally `elephant-mcp` (e.g. firing statistics).
- **Grounding:** NESTML language docs, the NESTML model library and validated example models (WP4) as MCP resources, plus prompt templates such as "adaptive exponential neuron", "add spike-frequency adaptation", "add a conductance-based synapse".
- **Context:** the client always sends the current NESTML source, the latest validation errors and the latest test results, so the AI works on the model the user sees.

Build loop:

| Step | Who / what | Tool(s) |
|---|---|---|
| 1. Describe | User describes the neuron in words or equations, or picks a base model to modify | — |
| 2. Draft | AI writes or changes the NESTML code; shown as a **diff** in the editor | `get_model_source`, NESTML resources |
| 3. Check | NESTML parser validates; structured errors go back to the AI, which fixes them (limited number of rounds) | `nestml-mcp.validate_model` |
| 4. Confirm | User accepts or rejects the change (nothing compiles without confirmation) | — |
| 5. Compile | NESTML → C++ → module, installed into the session's NEST Server and held for the session | `nestml-mcp.compile_model` |
| 6. Test | Standard single-neuron protocols: current steps → membrane trace, f–I curve, response to input spikes; shown in the activity explorer | `nest-mcp.simulate`, `get_activity` |
| 7. Compare | AI and user compare with the expected behaviour or a reference model (e.g. the built-in `iaf_psc_exp`) | `nest-mcp`, `elephant-mcp` |
| 8. Use | Model saved to the session's model list and usable in the network graph; NESTML file exported with provenance (prompt, AI model, versions, hash) | `nest-mcp`, export |

**Interface example** (mockup for the proposal: [SVG](ai-apps/nestml-model-builder/nestml_model_builder.svg) · [PDF for LaTeX](ai-apps/nestml-model-builder/nestml_model_builder.pdf) · [PNG](ai-apps/nestml-model-builder/nestml_model_builder.png); generated by [make_nestml_model_builder.py](ai-apps/nestml-model-builder/make_nestml_model_builder.py)):

![NESTML model builder with AI client – example](ai-apps/nestml-model-builder/nestml_model_builder.svg)

The example: the user asks to add spike-frequency adaptation to an exponential integrate-and-fire neuron.
- **Left:** neuron models of the session (built-in and session models).
- **Centre:** the NESTML code with the AI change as a diff (green added, red removed). `V_peak` was added after the validation error.
- **Bottom:** test results. The membrane trace for an 800 pA step shows adaptation (inter-spike interval grows from 23 to 67 ms). The f–I curve compares the new model with the same model without adaptation (28 vs. 83 spikes/s at 1000 pA).
- **Right:** the MCP client: request, AI answer, tool calls (`validate_model`, `compile_model`, `simulate`), the confirmation step, next actions (add to network graph, export with provenance), and the progress of the 8-step build loop.

The plots are computed with the AdEx equations and parameters shown in the code (Euler, dt = 0.05 ms), not drawn by hand.

Why a dedicated client:
- **Needs analysis:** the survey asks for an AI assistant for complex (plasticity) models. The interviews name NESTML debugging, uninformative error messages and the need for a fast turnaround.
- **Focused and testable:** a narrow task with a clear end point (valid, compiled, tested model) is easier to benchmark than a general chat.
- **Learning:** students see the NESTML code, the errors and the fixes step by step, so the client also teaches the language.
- **Synapses later:** the same pattern works for a NESTML synapse builder (e.g. an STDP window as the test protocol).

Boundary with the NEST Desktop proposal: the NESTML editor and Single Neuron Workbench themselves are built there. NEST AI adds the **MCP client** inside them and the MCP servers behind it.

---

## 1 Strategic decisions to make first (blocking)

| # | Decision | Recommendation | Why |
|---|---|---|---|
| D1 | **How does NEST AI relate to the NEST Desktop proposal?** That draft already contains requirement R4 "AI assistance" and a WP2 task "prototype an AI assistant". | Make NEST AI a **separate proposal** and **remove R4 / the AI task from the NEST Desktop draft**, or explicitly hand it over. | Double funding is excluded (FAQ). Two proposals with a clean boundary: NEST Desktop proposal = new GUI features (workbenches, Elephant views) + consolidation of the NESTML and Elephant servers themselves; NEST AI infrastructure = machine/AI interface layer: interface spec (WP0), OpenAPI descriptions, **sessions across NEST Server and NESTML Server** (per-session instances, module install into the session's NEST Server), MCP servers, NEST Desktop MCP server, assistant panel and the MCP client inside the NESTML model builder (the builder GUI itself stays in the NEST Desktop proposal), gateway. **Write the boundary into both proposals in the same words.** |
| D2 | **Phase** | **Phase 1: application-oriented development and testing** (experimental) | The MCP layer is new, with no running service yet. Phase 1 needs no long-term operation plan, but **does** need a *usage concept*, **risk handling** and **success criteria for the prototype**. Phase 2 is the follow-up proposal. |
| D3 | **Dependency on NESTML Server / Elephant Server** (consolidation planned in the NEST Desktop proposal) | Build on **what exists today and is the applicants' own work**: `nest-server` 3.0.0rc1 and the NESTML Server prototype (both maintained by S. Spreizer). Only the Elephant Server is a real external dependency; fallback: a minimal Elephant wrapper inside `elephant-mcp`. | Reviewers will ask what happens if the other proposal fails. With both servers already existing, the answer is strong. Put it in the risk analysis. |
| D4 | **Which LLM backend?** | Model-agnostic. The default is **open-weight models on German academic infrastructure** (e.g. Helmholtz Blablador at JSC, GWDG/KISSKI chat AI – *verify current availability*). Commercial hosts are optional via MCP. | Data sovereignty, GDPR, no vendor lock-in, and the operational lessons point to the Wissenschaftsrat recommendation cited in the FAQ. |
| D5 | **Consortium** | Researchers plus an **infrastructure partner** (JSC/FZJ as operator, possibly a computing centre). The DFG explicitly recommends joint applications. | Strengthens the "infrastructure" character and the hosting story. |
| D6 | **Duration and size** | 3 years. Roughly 3–4 FTE-equivalents (see section 6). | No upper limit, but the budget must follow from the work programme. |
| D7 | **Language** | English (53.35 EN form, consistent with the NEST Desktop draft) | Reviewers are international or subject experts. |
| D8 | **Session model** | One NEST Server instance (container) per session, plus a NESTML workspace; session id shared by all MCP servers and NEST Desktop | NEST cannot unload modules and today shares one kernel per instance. This decision drives WP1, WP5 and the hosting cost, so settle it early. |
| D9 | **Home of the interface specification** | Public repository in the `nest/` GitHub organisation, governed by the NEST Initiative, open licence (CC BY 4.0 for the text, MIT/GPL for reference code) | Gives the standard a neutral, lasting owner (sustainability) and invites other simulators to adopt it. |
| D10 | **NEST Desktop in courses: chat or no chat?** | **[decide]** Offer NEST Desktop as a fail-safe student environment without chat or free prompts (fixed controls, `nest-mcp` only, limits and quotas); keep the assistant panel (WP3 c) as a separate mode for researchers | Students need protection from arbitrary code and unpredictable cost; instructors need predictable behaviour. |

---

## 2 Mapping DFG requirements to proposal content

*Rated evaluation with gaps and actions: [NEST_AI_guideline_evaluation.md](NEST_AI_guideline_evaluation.md).*

| Requirement (12.19 / FAQ) | What NEST AI must show | Evidence available | Gap → action |
|---|---|---|---|
| **Needs analysis** (the key justification) | Researchers want AI help for modelling, debugging and analysis | Survey: "strong wish for an integrated AI assistant" for complex plasticity models. Interviews: uninformative error messages, NESTML debugging, Elephant "not user-friendly", 90–95 % of code is analysis. Bachelor courses (650+ students) | **Draft v1:** [NEST_AI_needs_analysis.md](NEST_AI_needs_analysis.md). Survey 932288 (Bernstein 2026, NEST Workshop, **N = 15**, v2 of the needs analysis): 12 of 15 use LLMs, 11 of 15 (73 %) interest ≥ 5 of 7, top AI roles code generation 9, setups 8, pipelines and logging 7, debugging 6; 11 of 15 modify network architecture, 10 want parameter exploration, only 1 values browser access and 1 a provenance viewer; requirements A1–A9. Still to do: pilot test, AI-concern interviews, larger sample, usage statistics, letters of support. |
| **Environment analysis** | Existing solutions, reuse, why they are insufficient, horizontal and vertical embedding | **Draft v1:** [NEST_AI_environment_analysis.md](NEST_AI_environment_analysis.md). Result: no MCP/AI interface exists for NEST, NESTML, Elephant or NEST Desktop; no neuroscience modelling benchmark for AI | Resolve the [verify] items; search MCP registries and NEST Conference/CNS abstracts |
| **Reuse before new development** | Build on existing APIs and SDKs | `nest-server` 3.0.0rc1, NESTML Server prototype, NESTML toolchain, Elephant, NEAO ontology, MCP SDKs, FastMCP (OpenAPI → MCP), EBRAINS IAM, academic LLM services | Use the architecture overview (§0) as the component and dependency figure |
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
   - Preliminary work: `nest-server` 3.0 (separate package, auth, RestrictedPython, MPI), NESTML Server prototype (NESTML → C++ → module), NEST Desktop (network graph, parameter editor, activity explorer, code engine) on EBRAINS, **outline of the interface concept** (plan step 4b), **NEST AI MCP proof of concept** (step 3)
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
| O2 | **Machine-readable services:** OpenAPI descriptions of NEST Server, NESTML Server, Elephant Server and NEST Desktop, with a shared session concept | WP1 |
| O3 | **AI access to simulation, model development and analysis:** MCP servers for NEST, NESTML (compiled models held per session) and Elephant | WP2, WP4 |
| O4 | **Human control, transparency and reproducibility in every client:** every AI session leaves a hard-coded, replayable Python script as validation (human-on-the-loop); NEST Desktop as MCP server (AI actions visible and undoable in the GUI), as **provider of interactive UI components for any MCP client** (MCP Apps), and as MCP client (assistant panel) | WP3 |
| O5 | **Hosted, installation-free service:** MCP gateway with sessions and AAI on EBRAINS/JSC, connected to academic LLM services; also runnable locally | WP5 |
| O6 | **Evidence and uptake:** benchmark and user studies to judge the prototype; training material and workshops | WP6, WP7 |

### Draft milestones

| M | Month | Milestone |
|---|---|---|
| MS1 | 6 | Interface spec v0.1; OpenAPI drafts for NEST Server and NESTML Server; session concept decided |
| MS2 | 12 | Interface spec v1.0 after community workshop; `nest-mcp` and `nestml-mcp` with sessions running on the test gateway |
| MS3 | 18 | `nest-mcp`, first NEST Desktop UI components as MCP Apps (network graph, activity explorer) and assistant panel; `elephant-mcp`; step-wise NEST Server interface and `run_closed_loop` (Braitenberg demo); benchmark v1 |
| MS4 | 24 | Hosted gateway on EBRAINS/JSC open for courses; NESTML model builder client usable in courses; first HPC job (down-scaled HuMAM) submitted and returned through MCP; first user study |
| MS5 | 30 | Full-scale HuMAM run through `submit_hpc_job`; evaluation against the success criteria; interim report |
| MS6 | 36 | Final release of spec and servers; final evaluation; Phase 2 proposal |

### Draft work packages

| WP | Title | Content | Lead (proposal) |
|---|---|---|---|
| WP0 | **Concept and specification of the standard AI/MCP interface** | Requirements from needs analysis and benchmark; review of existing MCP patterns; layering (OpenAPI vs. MCP), tool design rules, shared JSON schemas, resources, prompts, sessions, error format, provenance and **session-script format with replay validation (human-on-the-loop)**, security, versioning, governance (see §0). Deliverables: spec v0.1 (M6), community review workshop, spec v1.0 (M12), updates until M36 | Trier + FZJ (all partners review) |
| WP1 | **OpenAPI layer and sessions** | Harmonised, versioned OpenAPI specs for NEST Server, NESTML Server (validate / compile NESTML → C++ → module / install), Elephant (NEAO-described analyses); **session concept shared by all servers** (per-session NEST Server instance and NESTML workspace, module installed into the session's NEST Server, compile cache, cleanup); auth: **JWT/OAuth token validation in NEST Server and NESTML Server** (audience and session check) as an alternative to the static token; sandboxing; **step-wise simulation interface in NEST Server** (keep the kernel prepared, update stimulus parameters such as generator rates, run Δt, return recorder data), needed for closed-loop use; first check whether changing inputs between `nest.Run()` calls works with current NEST or needs a kernel change | FZJ + Trier |
| WP2 | **MCP servers for NEST, NESTML, Elephant** | `nest-mcp` **with NEST Server API as backend** (tools to build networks, start simulations and fetch activity; see §0), `nestml-mcp` (tools `validate_model`, `compile_model`, `list_session_models`, `get_model_source`; NESTML Server as backend; compiled models held for the session), `elephant-mcp` (tools, resources such as docs and model library, prompts); **closed-loop tool `run_closed_loop` in `nest-mcp`** (step-wise coupling to robots and other simulators; adapters for the Neurorobotics Platform and ROS 2 as proofs of concept), **HPC job tools in `nest-mcp`** (`submit_hpc_job`, `get_job_status`, `get_job_results`) for large and full-scale models such as HuMAM, with user confirmation before submission; **session script writer in all MCP servers** (hard-coded Python/NESTML written to a file during the session, checkpoint replay and comparison); generated from or aligned with OpenAPI; safe execution limits (validated calls instead of free scripts, time and size limits, quotas) | FZJ / NEST Initiative |
| WP3 | **NEST Desktop as MCP server and client** | (a) NEST Desktop tools in `nest-mcp` (one MCP server for NEST and NEST Desktop): tools for the network graph (add/remove/connect nodes, layout), **`render_network_diagram` and `describe_network` (network diagram in the Senk et al. 2022 notation as an MCP function: SVG, `ui://` component, connectivity table)**, parameter editor (read/set, ranges, units), activity explorer (select recordings, plots, explain activity), project load/save/export; live sync so AI changes appear in the open GUI and can be undone. (b) **UI components for MCP clients**: factor out network graph, parameter editor, activity explorer, activity stats, simulation script view, code editor, analysis view and NESTML editor as standalone components; deliver them as MCP Apps (`ui://` resources) with the tool results of all NEST AI servers; also publish as an npm/web-component package; test in several clients. (c) Assistant panel (MCP client) connecting to all NEST AI servers and external ones; human-in-the-loop confirmation; plus a **fail-safe student environment** without chat (fixed controls, `nest-mcp` only, session list with join and reopen, plain-language session overview, EBRAINS login; see *AI apps*). (d) **MCP client for the NESTML model builder**: side panel in the NESTML editor; build loop describe → draft (diff) → validate → confirm → compile → test (single-neuron protocols) → compare → use/export; grounding in NESTML docs and model library | Trier + NESTML team |
| WP4 | **Knowledge and grounding** | Curated knowledge base (docs, model catalogue, validated example models, tutorials) as MCP resources; provenance and citations in answers | Freiburg / NESTML team |
| WP5 | **Hosting, MCP gateway and LLM backend** | Hosted MCP gateway (single authenticated endpoint for all three servers) on EBRAINS/JSC; session manager that starts and stops NEST Server instances and NESTML workspaces per session (containers, timeouts, disk quotas); connection to academic LLM services; **HPC connection**: submit NEST jobs (`nest-server-mpi` or PyNEST) to the JSC/EBRAINS HPC systems on behalf of the user, track them and copy results back into the session (compute budget per user, e.g. via EBRAINS or JSC project allocations); AAI: OAuth 2.1 authorization for the gateway (EBRAINS IAM client registration, scopes, token exchange to per-session tokens); **private network for backend servers** (no public route to NEST Server, NESTML Server, Elephant Server); logging without personal data; cost model | JSC (infrastructure partner) |
| WP6 | **Evaluation and benchmark** | Task benchmark (e.g. "build an adaptive exponential neuron in the NESTML model builder and show its f–I curve", "build an STDP synapse in NESTML", "build a balanced E/I network in NEST Desktop and show its raster plot", "compute CV/correlation with Elephant"); metrics; user studies in courses | Trier (HCI) + Freiburg |
| WP7 | **Training and community** | Tutorials, course material, workshops (module 52.06), docs, NEST Conference sessions | all |
| WP8 | **Coordination** | Releases, reporting, interim evaluation for the Phase 2 proposal | Trier |

**Prototype success criteria (WP6):** for example interface spec v1.0 published and implemented by all three MCP servers; ≥ X % of benchmark tasks solved with valid, compilable or executable output; time to first working custom model reduced by Y % compared with no assistant; SUS usability ≥ 70 in courses; all four MCP servers usable from ≥ 3 different hosts (e.g. Claude Code, Claude Desktop, Codex); every AI change in NEST Desktop is visible and undoable in the GUI; 100 % of benchmark sessions yield a session script that replays without the AI and reproduces the results within the stated tolerance; NEST Desktop components render in ≥ 2 MCP clients besides NEST Desktop; 0 unsandboxed code executions. *Set X and Y after the pilot test.*

---

## 4 Risk analysis (first draft)

| Risk | Mitigation |
|---|---|
| LLMs produce plausible but wrong models or analyses | Tools validate (NESTML parser, NEST checks); grounding in curated docs; show provenance; human confirmation; benchmark |
| A NESTML neuron compiles but behaves wrongly (e.g. wrong units, unstable dynamics) | Builder always runs standard test protocols (membrane trace, f–I curve) and compares with a reference model; user confirms before the model is used in a network; changes shown as diffs |
| The three MCP servers drift apart (inconsistent tools, schemas, errors) | WP0 interface specification first; conformance tests in CI for every server |
| MCP clients support MCP Apps differently or not at all; the extension changes | Text/JSON fallback for every tool; link to open the session in full NEST Desktop; components as a separate web-component package, so the MCP Apps wrapper stays thin; test matrix of clients |
| MCP standard changes quickly | Thin MCP layer over a stable OpenAPI core; follow spec versions; SDK reuse |
| NEST Desktop proposal not funded (no consolidated NESTML/Elephant servers) | NEST Server and the NESTML Server prototype already exist and are maintained by the applicants; WP1 adds what NEST AI needs (OpenAPI, sessions). Elephant: minimal wrapper inside `elephant-mcp`. Scope is reduced but still works |
| Academic LLM service is unavailable or changes | Model-agnostic design; several backends; local open-weight fallback |
| AI and user edit the same NEST Desktop project at once (conflicting state) | Single source of truth in the project store; AI edits as transactions with preview, confirm and undo; locking while the AI acts |
| NESTML compilation is slow (C++ build takes seconds to minutes) or fails | Compile cache by source hash; validate first (`/getSpecs`) so only valid models are compiled; asynchronous compile jobs with status; structured compiler errors back to the AI |
| Compiled modules cannot be unloaded from NEST; name clashes between users | One NEST Server instance per session; module names unique per session and source hash; restart the session instance for a changed model |
| Many sessions use too much memory, disk or CPU | Session timeouts, disk quotas per workspace, limit on parallel sessions, cleanup on logout |
| AI-started simulations overload NEST Server (very large networks, long runs) | Limits in `nest-mcp` (neurons, connections, simulated time); per-session NEST Server instances; queueing; large jobs go to HPC through `submit_hpc_job` |
| Closed loop too slow for real-time robots (HTTP round trip per step, re-preparing the kernel) | Step-wise endpoint keeps the kernel prepared; larger steps; local NEST Server next to the robot; NRP or MUSIC for tight coupling; measure latency in the benchmark |
| HPC jobs from AI use too much compute, fail or wait long in the queue | User confirms every HPC job with an estimate of size and core hours; per-user budget; job status visible in the session; down-scaled run first; HPC access through existing EBRAINS/JSC allocations |
| Security: AI agents trigger arbitrary code or compute | Sandboxed containers, quotas, allow-listed tools; NEST Server reachable only through `nest-mcp` with OAuth scopes and per-session tokens; `/exec` disabled |
| Large results (spike data) are slow through the MCP layer once direct NEST Server access is closed | Return summaries and references (resource URIs, download links with short-lived tokens) instead of raw arrays; streaming for closed loops; measure in the benchmark |
| Staff hiring (AI plus neuroscience) | Early job postings; link to the existing NEST and Elephant teams |
| Session script and live results diverge (threads, versions, non-deterministic parts) | Header with versions and seeds; replay validation with stated tolerances; mismatch shown to the user, never hidden; document known non-reproducible cases |
| Low acceptance or mistrust of AI in research and teaching | Transparency (session script), opt-in, evaluation with users, teaching material on critical use |

---

## 5 Writing process (step by step)

| Step | Task | Output | Who | When |
|---|---|---|---|---|
| 1 | Settle D1–D7 with co-applicants (meeting) | Decision memo | SSp, DT, MR, partners | Week 1–2 |
| 2 | **Needs analysis for AI**: short LimeSurvey (reuse the existing instrument) plus 2–3 interviews or one online workshop; analyse the existing survey/interviews for AI-related statements | Needs report (attachment) | SSp | Week 2–6 |
| 3 | **Proof of concept** (uses `nest-server` 3.0 and the NESTML Server prototype as they are): minimal `nest-mcp` that starts a simulation through a running NEST Server (local container or EBRAINS instance); minimal `nestml-mcp` that compiles one NESTML neuron via the NESTML Server prototype and installs it into the same session's NEST Server, then simulates it; and a minimal MCP server for NEST Desktop (create a small network in the graph, set parameters, show activity) plus one host demo; one NEST Desktop component (e.g. activity explorer raster plot) shown as an MCP App inside a chat client; pilot test of a generic LLM vs. LLM+MCP on 5 tasks | Screenshots, numbers for section 1 | Developer | Week 2–6 |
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
- ~~Current NEST Server endpoints, `/exec` restriction options and session handling~~ → checked 2026-11-08 (see §0). Still open: is nest-server 3.0 final planned before submission, and does it get session support or is that new work for NEST AI?
- NESTML Server: does an installed module survive `ResetKernel` in NEST ≥ 3.10? Typical compile time per model on the target hardware? Status of the NEST plugin system for runtime model loading?
- Move the NESTML Server prototype from `babsey/` to the `nest/` GitHub organisation before submission (shows it belongs to the community)?
- How easily NEST Desktop views (network graph, parameter editor, activity explorer) can be factored out as standalone components; current list of MCP clients supporting MCP Apps
- Whether NEST Desktop's current state store can be driven from outside (basis for the NEST Desktop tools in `nest-mcp`)
- Final proposal title and acronym (working title: "NEST AI infrastructure")
