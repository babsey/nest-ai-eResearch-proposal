# NEST AI: components for MCP clients and the standard interface concept

*Split from [NEST_AI_proposal_plan.md](NEST_AI_proposal_plan.md) §0 (v3.7). Contains the NEST Desktop UI components for MCP clients, the concept of the standard AI/MCP interface (WP0) and the session script. Backend servers: [NEST_AI_servers.md](NEST_AI_servers.md).*

---

## NEST Codium components for MCP clients

NEST Codium has its main views as **standalone UI components**. MCP servers return them together with their tool results, so an MCP client shows an interactive network graph or raster plot right in the chat, not just text or JSON.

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
| `simulation-script` | `nest-mcp.create_network`, `nest-mcp.simulate`, `nest-mcp.get_activity` | View the PyNEST script the agent wrote (the content of the host's `session.py`); copy or download it, open it in Jupyter. Makes every AI-built simulation transparent and reproducible |
| `code-editor` | `nest-mcp.export_script` | CodeMirror-style editor for the session's PyNEST script with Run and Revert; only allow-listed PyNEST calls run, checked by `nest-mcp` (component name proposed) |
| `analysis-view` | `elephant-mcp.*` | Plots of analysis results (CV, correlations, spectra) |
| `nestml-editor` | `nestml-mcp.validate_model`, `compile_model` | NESTML code with errors marked at the right line; edit and recompile |
| `open-in-nest-codium` | all | Link that opens the same script in the NEST Codium workbench (name proposed) |

Why this matters:
- **Origin:** NEST Desktop was the inspiration for elements such as the network graph and the parameter editor; the components are NEST Codium's own and work on the script.
- **Any client, same look:** researchers see the same validated visualisations whether they work in the NEST Codium workbench, Claude Desktop, VS Code, another chat assistant or (if supported) Jupyter.
- **Human control in every client:** AI results are shown visually and can be checked and changed by the user, not just read as text.
- **Same script:** components read and patch the session's script, so a change in a chat component also shows up in the workbench and vice versa.
- **Also usable without MCP:** the components are published as a separate package (npm, web components) that other web tools, e.g. EBRAINS services, can embed.

The **infrastructure** part is a hosted, authenticated set of MCP servers (an MCP gateway) on EBRAINS/JSC. Users get it without installing anything, and the same servers can also run locally.

| Component | Engine (local) and hosted backend | MCP server exposes | Role |
|---|---|---|---|
| NEST | `nest-codium` (prototype exists) – **engine and backend of `nest-mcp`** (D11); NEST Server (REST/OpenAPI) for remote runs | create/connect/simulate, model catalogue, status | Simulation |
| NESTML | `nestml-codium` (prototype exists) – **engine of `nestml-mcp`** (D12): validates and, once built in, **compiles NESTML → C++ → NEST module, held per session** (compile code from the NESTML Server prototype) | validate, generate, compile, install models; language docs | Model development |
| Elephant | `elephant-codium` (planned); Elephant Server (planned, NEAO-described, OpenAPI) for hosted analyses | spike-train and signal analyses, NEAO terms | Analysis |
| NEST Desktop | no service of its own: its tools run in `nest-mcp` on the session's NEST workspace (`nest-codium`) | via `nest-mcp`: network graph (nodes, connections), parameter editor, activity explorer, simulation script view, project load/save, code export; **UI components (`ui://` MCP Apps) for other MCP clients** | Visual exploration and human control; component provider; MCP App |

**Workflow of one session** (figure for the proposal: [SVG](figures/nest_ai_mcp_workflow.svg) · [PDF for LaTeX](figures/nest_ai_mcp_workflow.pdf) · [PNG](figures/nest_ai_mcp_workflow.png); a local `<name>-codium` engine under each MCP server; hosted backends are not shown, they are reachable only through the MCP servers):

![NEST AI infrastructure – AI host, MCP clients and MCP servers](figures/nest_ai_mcp_workflow.svg)

1. The user types a prompt into an AI host. The host has two parts, an **LLM agent** and an **MCP client**, which pass tool calls and results back and forth. 2. The LLM agent chooses a tool. 3. The MCP client calls the MCP server and gets the result back; the `nest-mcp` server offers three tools, `create_network`, `simulate` and `get_activity`. 4. With every call the server returns the result and the **ingredients for the script**: code templates, references to models and use cases, and a **prompt** (MCP prompt for writing that step; documentation is an MCP resource), and, where useful, a `ui://` resource. 5. The LLM agent **generates the Python script from this response and writes it into a hard-coded file** (`session.py`) in the AI host session; it **changes this file only when the user asks**; at the same time it sees the UI component offered by the server and **asks the user whether to open the graph editor** of the network (MCP Apps); the user confirms and the host renders it. 6. The LLM agent answers or calls the next tool.

**Architecture overview, text version** (all servers follow the NEST AI interface specification, WP0):

```
 AI hosts: Claude Code · Claude Desktop · Codex · Jupyter AI · VS Code · others   ◄── NEST Desktop UI components (MCP Apps, ui://)
   LLM agent writes session.py from the ingredients; one MCP client per server
                │ MCP (OAuth via EBRAINS IAM)            ▲ result, templates, refs, prompt, ui://
                ▼                                        │
 ┌────────────────── NEST AI MCP gateway + session manager (WP5) ─────────────────┐
 │     nestml-mcp   nest-mcp (NEST + NEST Desktop tools)      elephant-mcp        │  (WP2, WP3)
 └──────────┬─────────────────────────┬─────────────────────────────┬─────────────┘
            │ local engine, no MCP in it (D11, D12)                 │
            ▼                         ▼                             ▼
      nestml-codium ─module──►    nest-codium                elephant-codium
   validate, compile (D12)    PyNEST worker, workspace,         (planned)
                              validation, runs (per session)
                                      │ REST/OpenAPI + short-lived session token (private network)  (WP1)
                                      ▼
                       NEST Server (remote runs, per run; D11 option C) · Elephant Server (hosted analyses)
  backend servers have no public route: only the MCP servers can reach them
  NEST Desktop uses the same session id and the same NEST workspace (through nest-mcp) → visible in the GUI
 NEST Desktop assistant (not in the student environment) ──► LLM backend (Blablador / KISSKI / local / commercial)
```

---

## Concept of a standard AI/MCP interface (first task of the project)

Before the individual MCP servers are built, we need a **common concept for the AI/MCP interface of the whole NEST ecosystem**. Without it, `nest-mcp`, `nestml-mcp` and `elephant-mcp` would grow as three unrelated tool sets. With it, they form one coherent, documented standard that other simulators and tools can adopt. This concept is itself a project result: an **"NEST AI interface specification"**, versioned, openly licensed and reviewed by the community.

What the concept must define:

| Topic | Questions to answer |
|---|---|
| **Layering** | What runs in the local engine (`<name>-codium`: validation, runs, workspace), what in the hosted backends with OpenAPI interfaces (NEST Server for remote runs, Elephant Server), and what in the MCP layer (AI-oriented tools, resources, prompts, `ui://` components)? Rules: the MCP server is a thin layer over its engine; it delivers ingredients, not code; the LLM agent writes the script. |
| **Tool design** | Granularity (one `simulate` tool vs. many PyNEST-like calls), naming conventions, required vs. optional parameters, units, defaults, idempotency, which tools change state and need user confirmation (bind the confirmation to what is approved, e.g. the hash of the script or job passed back by the user: an agent client can answer a confirmation request by itself, so the answer alone is no proof that a person approved) |
| **Data model and schemas** | Shared JSON schemas for network descriptions, rendered by the MCP function `render_network_diagram` (nodes, connections, connectivity notation after Senk et al. 2022), models and parameters, activity data (spikes, analog signals; Neo-compatible), analysis results (NEAO terms) |
| **Resources** | Which script templates, use cases (starting points), model catalogues, documentation, example networks and tutorials are exposed as MCP resources; their URIs and versions |
| **UI components** | Which NEST Desktop components exist as MCP Apps (`ui://` resources); which tool links to which component; data contract between tool result and component; what user actions in a component may call tools; text fallback for clients without MCP Apps |
| **Prompts** | MCP prompts returned with each tool step: how to write that step from a template (which values to fill in, what to ask the user, which rules apply), e.g. `balanced_ei_network`, `stdp_synapse`, `explain_raster` |
| **Sessions and state** | One session id across all servers; lifetime, ownership, what is held per session (NEST kernel, NESTML modules, NEST Desktop project), export before cleanup |
| **Errors and feedback** | Structured error format (type, location in NESTML source, message, hint), so the AI can correct itself |
| **Provenance and reproducibility** | Every AI action recorded (tool, arguments, versions, model hash); **session script** written by the LLM agent from templates, references and prompts delivered by the MCP servers, kept as a hard-coded file during the session, replayable as validation under human-on-the-loop control (see below); export as script, NESTML files and project (RO-Crate) |
| **Security and limits** | Authentication (OAuth 2.1 via EBRAINS IAM, as in the MCP authorization spec), scopes per tool, backend servers reachable only through their MCP server (token exchange to short-lived per-session tokens, no token passthrough), size and time limits, no free code execution |
| **Closed loop and streaming** | How inputs are fed in and outputs read out step by step (step size, data formats for sensor and motor signals, latency limits); when the AI may change the loop and when it must ask; how coupling to the Neurorobotics Platform, ROS 2 or MUSIC is described |
| **Long-running jobs (HPC)** | How a tool starts an asynchronous job and reports status and results (job id, polling or notifications); which compute budget a user may spend; user confirmation before an HPC job is submitted (bound to the job specification, see *Tool design*) |
| **Versioning and compatibility** | Version of the interface spec vs. NEST/NESTML/Elephant versions; capability discovery (`server_info`, `list_functions`); deprecation rules |
| **Host independence** | Test matrix: the same servers must work in Claude Code, Claude Desktop, Codex, Jupyter AI, VS Code and others |
| **Governance** | Who maintains the spec after the project (NEST Initiative), how changes are proposed (e.g. enhancement proposals on GitHub), alignment with MCP spec releases |

How we will develop it:
1. **Requirements** from the needs analysis and the benchmark tasks (which tasks must the AI be able to do?).
2. **Review of existing patterns:** MCP spec and best practices, ToolUniverse/SMCP, Jupyter MCP, FastMCP OpenAPI mapping, the `nest-codium` and `nestml-codium` prototypes, the NEST Server API and the NESTML Server compile code.
3. **Draft spec v0.1** (month 6), validated with the proof-of-concept servers.
4. **Community review** at a workshop (NEST Conference, module 52.06) and as a public GitHub discussion.
5. **Spec v1.0** (month 12), then implemented by all three MCP servers. Updates are driven by the evaluation (WP6) until month 36.

How this fits the call:
- It's a **standardisation** task (FAQ examples: "Standardisierung").
- It provides **open interfaces** and interoperability (12.19 §2.2.1).
- It produces a **generic, reusable structure** beyond the applicants' institutions.

## Transparency and reproducibility: the session script (human-on-the-loop)

**Guarantee:** every result an AI produces through NEST AI can be reproduced **without the AI**. The server supplies the ingredients, the LLM agent writes the script from them, and the user decides about every change to the file.

**Who does what:**
- **MCP server delivers ingredients.** With the result of `create_network`, `simulate` and `get_activity` (and the NESTML and Elephant tools) it returns what the agent needs to write the code of that step: **templates** (parameterised PyNEST / NESTML / Elephant code with the allowed calls), **references to models and use cases** (ids and URIs in the model library and the checked reference scripts) and a **prompt** (an MCP prompt that tells the agent how to turn the template into the code of that step: which values to fill in, what to ask the user, which rules apply). Documentation is not part of the response: it is an MCP resource the agent reads when it needs it. The server does not write the script.
- **MCP client passes the response on** to the LLM agent.
- **LLM agent generates and writes the file.** It fills the templates with the user's parameters and writes the script into a hard-coded Python file, `session.py` (plus `.nestml` files for models), in the AI host session (project folder in Claude Code and VS Code, a file next to the notebook in Jupyter AI). **It changes, reorders or rewrites the file only when the user asks for it.** Changes the user asks for go into the same file.
- **LLM agent asks the user to open the UI.** It sees the UI component in the server result and asks the user whether to open the **graph editor** (`network-graph`); the agent does not open it on its own. Once the user agrees, the host renders the component and the user sees and can edit the network while the script grows.

How it works:
1. **Written during the session, not afterwards.** After each state-changing or computing call (build network, set parameters, compile model, simulate, analyse) the agent appends the matching PyNEST / NESTML / Elephant statements before it answers. The user can open the file at any time (editor of the host, or the `simulation-script` component).
2. **Hard-coded.** Only literal values: parameters, seeds, resolution, thread count, model and file hashes, library versions in a header (NEST, NESTML, Elephant, Neo, Python, interface spec). No hidden defaults, no prompts, no LLM calls, no network access; the script runs with plain `python session.py` in a clean environment. Each block names the template or use case it came from (id and version), so a reviewer can compare it with the reference.
3. **Validation by replay.** Because the agent, not the server, writes the code, the script is checked: at checkpoints `nest-mcp` replays the script in a fresh NEST kernel (allow-listed calls only, size and time limits) and compares the results with those of the live session (spike-count and rate checks, hashes of recorded data, analysis values within stated tolerances). Blocks that depart from their template are marked. A mismatch is shown next to the result, never hidden. Where bitwise equality is not possible (different thread counts or versions), the tolerance and the reason are stated.
4. **Human-on-the-loop.** The human is not asked to confirm every step; they see the script and the validation status live, can pause, edit, reject or roll back to any checkpoint, and must confirm only the risky steps (HPC job submission, overwriting a model, large resource use). Approved checkpoints are marked in the script (comment block with time, user, status).
5. **Export.** The script, the NESTML files, the validation report and the environment description are exported together as one RO-Crate, the basis of the reproduction reports (e.g. Brunel 2000 use case) and for citing in a publication.

Why this matters: LLM output is not deterministic and hard to audit; the script is deterministic once written and reviewable by any researcher. The agent writes from checked templates and use cases instead of from memory, which keeps the code close to documented practice, and replay shows whether the code does what the live session did. This builds trust (risk "mistrust of AI in research") and supports "no free code execution": the AI calls validated tools, and only allow-listed code is replayed.

Open points: how the agent is bound to the rule "change only on request" (instruction in the host, e.g. `CLAUDE.md`/`AGENTS.md` or an MCP prompt, plus the replay check); where the file lives in hosts without file access (e.g. Claude Desktop); how to log closed-loop sessions (sensor input is recorded as data file, then replayed); handling of interactive actions in NEST Desktop (the code engine already generates the PyNEST script); size of recorded data in the crate (references and hashes instead of raw arrays).

---

## Network diagrams in the standard notation as an MCP function

The `network-graph` component (NEST Desktop and MCP Apps) and the AI-generated network descriptions follow the notation of Senk et al. (2022), *Connectivity concepts in neuronal network modeling*, PLoS Comput Biol 18(9): e1010086 (nodes by type and population/unit, edges solid = deterministic and dashed = probabilistic, connectivity rule and parameter-type labels; details and figure in [usecases/network-notation](usecases/network-notation/README.md)). WP3 renders the network graph in this notation, and WP0 uses the same concepts (rule, constraints, parameter types) in the JSON schema for network descriptions, so the AI, the graph and the exported script describe connectivity identically.

The diagram is not drawn by each client but produced by the MCP layer, so every AI host shows the same, correct notation:

| Tool | Input | Output |
|---|---|---|
| `nest-mcp.render_network_diagram` | `session_id` (current network) **or** a network description in the WP0 JSON schema: populations (type E/I/generic, size, unit or population), devices (stimulating/recording), projections (rule δ/Ω/p/K_in/K_out/N_syn, autapses, multapses, weight and delay as constant, distribution or function of distance/time); options: layout, colour scheme, language of labels | SVG in Senk notation (for chats, papers, reports), the `ui://nest/network-graph` component (interactive, MCP Apps), and a text/LaTeX table of the same connectivity |
| `nest-mcp.describe_network` | `session_id` | the network description in the WP0 JSON schema (the input of the tool above), so the AI can read, check and edit connectivity as data |

Benefits: the AI never invents its own diagram style; the diagram is generated from the same data that builds the simulation (no mismatch between figure and model); it can be embedded in provenance and reproduction reports and in publications; non-NEST adapters (Brian, NEURON, Arbor, TVB) can reuse the renderer through the shared schema. Reference implementation: [make_notation_usecase.py](usecases/network-notation/make_notation_usecase.py) already contains the node, edge and label drawing functions and can be turned into the renderer.
