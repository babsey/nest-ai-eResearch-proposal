# NEST AI infrastructure: backend servers and the NESTML model builder client

*Part of the [proposal plan](NEST_AI_proposal_plan.md) (§0), split out to keep the plan under 400 lines. Covers `nest-codium` as the backend of `nest-mcp`, `nestml-codium` as the engine of `nestml-mcp` (NEST Server is the remote-execution path, not the backend), the NESTML Server and the MCP client for the NESTML model builder. Plan version 3.10, 2026-12-09.*

### nest-codium as backend of the NEST MCP server

`nest-mcp` does **not** run NEST itself. It is a thin MCP layer that translates AI tool calls into calls of the **`nest-codium` engine** (`prototypes/nest-codium-workspace`: PyNEST worker, docs, script workspace and validation, runs, web components), which runs the simulation.

A **NEST workspace** is the session's `nest-codium` instance with its own scripts, versions and runs.

**What `nest-mcp` returns (workflow, [figure](figures/nest_ai_mcp_workflow.pdf)):** with the result of every call (`create_network`, `simulate`, `get_activity`, graph and parameter tools) the server delivers the **ingredients** for that step of the script, **not code**: PyNEST **templates** with the allowed calls, **references** to models and use cases (`nest/scripts`, use-case folders), an **MCP prompt** for writing the step (which values to fill in, what to ask, which rules apply) and, where useful, a `ui://` component (graph editor, parameter editor, activity explorer). Documentation (`nest/docs`) is an MCP resource the agent reads when needed. The LLM agent writes the step into `session.py` in the AI host and changes the file only when the user asks; `nest-codium` validates the script statically against the installed NEST, runs it in isolation and replays it ([session script](NEST_AI_interface_concept.md#transparency-and-reproducibility-the-session-script-human-on-the-loop)).

**What the prototype already has for this (checked 2026-12-10, `nest-codium-workspace` `5d4d5e3`, code reading):** MCP prompts `build_network` (guided network building; style and validation asserts chosen by the user) and `debug_simulation`; resources `nest://docs/{api,models,references}`, `nest://examples/{name}` (starting points) and `nest://scripts/…` (scripts, versions, runs, graphs). **Still missing:** PyNEST script templates as resources, ingredients returned with each tool result (not checked whether tool results point to the prompts and resources today), and the WP0 tool names (the prototype's tools are script-centric: `save_script`, `validate_script`, `run_simulation`, `get_spikes`).

**Correction 2026-12-02:** earlier versions named the NEST Server REST API as the backend of `nest-mcp`. The backend is `nest-codium`. **NEST Server stays in the picture as the way to run a simulation on a remote machine** (a server or HPC node reached over REST, as NEST Desktop does today). Direction chosen 2026-12-02: both paths, per run (`nest-codium` on the session's machine, NEST Server for runs on a remote machine); the details are open until `nest-codium` has been tested on a real remote host ([evaluation](NEST_AI_nest_codium_remote_evaluation.md), plan D11). The NEST Server notes below (routes, security settings, tool-to-route table) therefore describe the remote-execution path. Passages that still say "NEST Server" for the session instance, OAuth audience or module install need to be re-read for `nest-codium` plus remote NEST Server (see the open tasks).

```
AI host ──MCP (+ OAuth)──► nest-mcp (──Python API──► nest-codium ──► PyNEST worker ──► NEST kernel ──► results)
                            ▲                                   (local process or session container, no public route)
NEST Desktop (GUI) ─────────┘   MCP + OAuth (hosted mode: NEST Desktop is an MCP client of the gateway)
AI host ◄── result + ingredients (templates, refs, MCP prompt, ui://) ── nest-mcp; the LLM agent writes session.py
```

**NEST Server facts (remote execution of simulations, not the backend of `nest-mcp`; checked 2026-11-08 against the source of [github.com/nest/nest-server](https://github.com/nest/nest-server), `main`):**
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

| MCP tool | former NEST Server call(s); mapping to `nest-codium` to be defined (plan D11) | Purpose |
|---|---|---|
| `list_functions` | `GET /api` | Which PyNEST calls this server allows |
| `list_models` | `/api/Models` | Neuron, synapse and device models available |
| `get_defaults` | `POST /api/GetDefaults` `{"model": …}` | Parameters and units of a model |
| `create_network` | `/api/ResetKernel` → `/api/Create` → `/api/Connect` (recorders attached with `/api/Create` + `/api/Connect`) | Build the network from one specification (populations, connections, inputs, recorders); a draft is implemented by the proof-of-concept server `prototypes/nest-mcp-server_v1` with the finer tools `create_population`, `connect`, `record_spikes` |
| `simulate` | `/api/Simulate` → `/api/GetStatus` | **Start the simulation** for a duration; returns biological time, spike counts and mean rates per population |
| `get_activity` | `/api/GetStatus` on recorders (`events`) | Spike times, membrane potentials (JSON or a reference); proof of concept: `get_spikes` |
| `get_kernel_status` | `/api/GetKernelStatus` | Resolution, time, threads |
| `get_doc` | `/api/<call>?inspect=getdoc` | PyNEST docs for grounding the AI |
| `server_info` | `GET /` | NEST version, MPI |
| `submit_hpc_job` | none: job scheduler of the HPC site (via the gateway), running `nest-server-mpi` or a PyNEST script | Start a large or full-scale simulation (e.g. HuMAM) on HPC; returns a job id |
| `get_job_status`, `get_job_results` | job scheduler; results copied into the session workspace | Follow the job; load spikes and statistics into the session when it finishes |
| `run_closed_loop` | new step-wise endpoint in NEST Server (WP1): set inputs → run Δt → read outputs, kernel stays prepared | Couple a running simulation to an external system (robot, simulator, sensor stream) in fixed steps, e.g. 20 ms |

What NEST AI must add to NEST Server (WP1): an **OpenAPI description** of the routes; **sessions or one instance per user** (the kernel is shared today; needed anyway for NESTML modules, see below); limits for AI-driven calls (neuron count, simulated time). **NEST Server (used for remote runs) is reachable only through `nest-mcp`, with OAuth** (see the next subsection); AI hosts and browsers never see a NEST Server address or token. The existing Python client [nest-client](https://github.com/nest/nest-client) can be reused inside `nest-mcp`.

**Access to the backends only through the MCP server, with OAuth** (updated 2026-12-02 for plan D11, option C)

In the hosted service, **no client talks to a backend directly** (`nest-codium` over HTTP, NEST Server): not AI hosts, not NEST Desktop, not notebooks. The only way in is `nest-mcp` behind the NEST AI MCP gateway, and every request carries an OAuth token. This makes the MCP server the single place where identity, permissions, limits, logging and provenance are enforced.

```
AI host / NEST Desktop ──(1) OAuth 2.1 login (authorization code + PKCE)──► EBRAINS IAM (Keycloak)
        │                                                                        │ access token: audience = gateway,
        │ (2) MCP request + Bearer token                                         │ scopes e.g. nest:read, nest:simulate, nest:hpc
        ▼                                                                        │
 NEST AI MCP gateway / nest-mcp ── (3) validate token (signature, expiry, audience, scopes) ◄───┘
        │ (4) session manager: token exchange (RFC 8693) → short-lived token, audience = the backend of this session (nest-codium or NEST Server)
        ▼
 nest-codium / NEST Server of the session (per session, private container network) ── (5) check token and session id; no public port
```

Figure: [login with EBRAINS](ai-apps/nest-desktop-app/nest_desktop_app_login.svg) (NEST Desktop login screen and the sequence NEST Desktop, EBRAINS IAM, `nest-mcp`, NEST workspace; NEST Server for remote runs in the footer).

| Layer | Rule |
|---|---|
| **Network** | NEST workspaces and NEST Server instances run in a private container network (Kubernetes network policy / firewall). Only `nest-mcp` (and the session manager) may open connections; no public port, no CORS origins. |
| **User → MCP server** | OAuth 2.1 as in the MCP authorization spec: the MCP server is a protected resource; AI hosts discover the authorization server (EBRAINS IAM, later Helmholtz AAI) via protected-resource metadata and log in with authorization code + PKCE. Tokens are bound to the gateway (audience check); token passthrough is not allowed. |
| **Scopes** | Per tool group, e.g. `nest:read` (models, docs, status), `nest:simulate` (build and run within limits), `nest:hpc` (submit HPC jobs, needs user confirmation and budget), `nest:admin` (operators). `nest-mcp` refuses tools whose scope the token lacks. |
| **MCP server → backend** | `nest-mcp` never forwards the user token. For **NEST Server** the session manager issues a **short-lived, per-session token** (OAuth token exchange or client credentials) whose audience is the session's NEST Server; it replaces the static `NESTServerAuth` token in hosted mode, and NEST Server checks it (new in WP1: JWT validation as an alternative to the static token). **`nest-codium` has no authentication of its own** (checked 2026-12-02): locally it runs in the `nest-mcp` process or over stdio; over HTTP it is reachable only from the gateway inside the private network, so the gateway's token check is the only one (open, D11). |
| **Session binding** | The token carries user and session id; a NEST Server instance accepts only tokens for its own session, so one user can't reach another user's kernel. A NEST workspace per session does not exist yet (today one workspace per user); it is new work in WP1 (D8). |
| **Limits and audit** | `nest-mcp` validates every call (allow-listed PyNEST calls, neuron/connection/time limits, quotas); `/exec` stays disabled on NEST Server and `nest-codium` runs scripts in docker; every call is logged with user (pseudonymised), session, tool and arguments, which also feeds provenance. |
| **NEST Desktop** | In hosted mode NEST Desktop uses the backends **through the gateway as an MCP client** with the same OAuth login, so GUI and AI share one session and one access path. |
| **Local use** | On a laptop or in a course container, `nest-mcp` talks to `nest-codium` over stdio (or to a NEST Server on `localhost` with the static token); no OAuth server is needed. Direct REST access to a local NEST Server stays possible for scripts. |

The same pattern applies to the NESTML Server and the Elephant Server (reachable only through `nestml-mcp` and `elephant-mcp`).

Why this design (2026-12-02: `nest-codium` is the backend; NEST Server runs simulations on a remote machine):
- **Reuse of preliminary work.** `nest-codium` exists, is tested (see plan D11) and already has the pieces `nest-mcp` needs: PyNEST access, docs grounding, script workspace with validation against the installed NEST, versioned runs, docker runs.
- **Thin MCP layer.** `nest-mcp` stays glue; the engine has no MCP code in it, so other front ends (the local web workbench, NEST Desktop components) use the same engine.
- **UI components come with the engine.** Code editor, network graph, parameter editor and activity explorer are served as MCP Apps from the same backend.
- **Remote runs through NEST Server.** A simulation that does not fit the local machine runs on a remote machine through NEST Server (REST, token, optionally MPI); `nest-codium` stays the single entry for `nest-mcp`.
- **Local first.** Installation is `pip`/`uv` or a container; no hosted service is needed for offline or course use. The hosted gateway (OAuth, per-session containers) then wraps the same engine.
- **Open: safety model.** `nest-codium` runs scripts in docker with static lint; WP2 asks for an allow-list of calls and limits. The reconciliation is part of WP2 (plan D11).

### nestml-codium as engine of the NESTML MCP server

`nestml-mcp` is a thin MCP layer over the **`nestml-codium` engine** (`prototypes/nestml-codium-workspace`, packages `nestml-codium` and `nestml-mcp-server`, 115 commits, last 2026-12-04), the same pattern as `nest-mcp` on `nest-codium` (plan **D12**, decided by the user 2026-12-09). The engine never imports `mcp` (a boundary test enforces it); `nestml-mcp-server` is stdio glue over the same `WorkbenchCore` as the browser editor.

In the workflow `nestml-mcp` works like `nest-mcp`: with each result (validation errors, generation check, library model) it delivers ingredients, not code: library models as **templates**, **references** to models and docs, an **MCP prompt** for the step (e.g. adding spike-frequency adaptation) and the editor as a `ui://` component. The LLM agent writes the `.nestml` file in the session; nothing is compiled without the user's confirmation.

**State of the prototype (read from its README and plans, 2026-12-09; tests as it reports them, not re-run here):**

| Area | Done | Not built |
|---|---|---|
| Models | versioned workspace (`models/<id>/<id>_v<N>.nestml`, never overwritten, stale base refused with a diff); MCP `list_models`, `get_model`, `save_model`, `list_model_versions` | sessions (one workspace per user today) |
| Validation | pynestml in a warm worker (small model 0.4–0.6 s, 5.6 KB model 1.4 s), line/column findings, `IMPLICIT_UNIT_FACTOR` warnings; MCP `validate_model`, `check_code` | no model lint of its own; "valid" is not "behaves correctly" |
| Generation check | `check_generation` (NESTML **Python target**: generated / model_errors / inconclusive; 25 of 30 official neurons generate, all 10 synapses are `inconclusive`) | **NEST code generation and build, `compile_model`, install into a NEST** (`generate/` is not built) |
| Knowledge | fetched official NESTML models and docs (`fetch_model_library`, `list_library_models`, `get_library_model`, `import_library_model`, `fetch_model_docs`), language spec generated from NESTML (`nestml://spec`) | `search_docs`, `explain_error` |
| Test protocols | characterisation tab without NEST (synaptic response, spike trains, rate against rate, current pulse/ramp/noise, f–I curve with onset current; 24 of 30 official neurons run), charts as SVG, numbers as CSV | synaptic noise; not exposed as MCP tool |
| UI | CodeMirror editor, findings, diagram, Python tab, parameters, settings; `edit_model` returns a loopback link | MCP App delivery (editor inside the AI host) |
| Environment | `get_nestml_environment` (NESTML version, floor `>=9.0`; tested on 9.0.0 and 9.0.1) | HTTP transport, auth, gateway |

**What this means for the plan:**
- Steps 3 and 4 of the build loop (check, test) can start from existing tools; step 5 (compile) is the gap. The characterisation (Python target) can give a first f–I curve **without** the session's NEST, but the proposal's test in `nest-mcp` (NEST itself) stays the reference, because the Python target cannot generate synapses.
- Tool mapping: `nestml-mcp.validate_model` = `validate_model`/`check_code` (exists); `compile_model`, `list_session_models` = new (WP2); `get_model_source` = `get_model` (exists, rename or alias).
- The standalone prototype uses `~/.local/share/nestml-codium/` (README) while the session layout above uses `nestml/{docs,library,models}`; align in WP1.
- Decided (D12): the compile step goes into `nestml-codium` (`generate/`), taken from the NESTML Server code; the separate NESTML Server (Flask, no sessions, no OpenAPI) is not a service of the infrastructure. How a built module reaches a remote NEST Server stays open (D11).

### NESTML Server: compile NESTML to C++ and keep the model for the session

The **NESTML Server** turns a NESTML model into C++ code, builds it into a NEST extension module (shared library) and makes it available to **the NEST that runs the simulation of the same session**: the session's `nest-codium` NEST (local) or its NEST Server (remote run, plan D11 option C). The compiled model stays there for the whole session, so the user or the AI can simulate it as often as needed without recompiling.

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
- `nest.Install()` runs in the NESTML Server's *own* Python process, **not** in the NEST that runs the simulation. For a remote NEST Server the module has to be loaded there, via `POST /api/Install {"module_name": …}` with a shared library path (`LD_LIBRARY_PATH`).
- One global module directory with no sessions, so users can overwrite each other's modules.
- No OpenAPI description, no authentication, no structured error output (needed so the AI can fix NESTML errors).

**Session design (new work, WP1/WP5):**

```
Session (one user or one AI conversation; id shared by nest-mcp, nestml-mcp and NEST Desktop)
├── nestml/                              (like ~/.local/share/nestml)
│     ├── docs/                          (NESTML docs, for grounding the AI)
│     ├── library/                       (NESTML model library: neurons, synapses)
│     └── models/*.nestml                (sources)
└── nest/                                (like ~/.local/share/nest-simulator, own NEST kernel)
      ├── docs/                          (NEST docs, for grounding the AI)
      ├── scripts/                       (versions of session.py, written by the LLM agent)
      ├── runs/                          (run records, recorder data)
      └── modules/<module>.so            (the built module, installed here and loaded once into this NEST)
```

1. `nestml-mcp.validate_model(source)` (`nestml-codium` validator today; `/getSpecs` of the NESTML Server in the old design): syntax and semantic check, structured errors back to the AI.
2. `nestml-mcp.compile_model(source)` → the compile step in `nestml-codium` (`generate/`, D12; `/generateModels` of the NESTML Server in the old design) for the session: NESTML → C++ and the build run in a temporary folder (`/tmp`); only the finished module is copied to `nest/modules/` of the session. `<module>` is unique per session and content hash (e.g. `nestml_<session>_<hash>module`), so there are no collisions.
3. `install` → the module in `nest/modules/` of the session is loaded into the NEST (for a remote run, the module has to be in the `nest/modules/` of the session's NEST Server, mechanism open, D11): `POST /api/Install {"module_name": "nestml_<session>_<hash>module"}`. The model is now in `GetKernelStatus("node_models")` / `/api/Models`.
4. `nest-mcp.simulate(...)` uses the new model like a built-in one. NEST Desktop of the same session shows it in the model list and network graph.
5. **Held for the session:** the module stays loaded in the NEST of the session across `ResetKernel` and repeated simulations **[verify module behaviour on ResetKernel in NEST ≥ 3.10]**. Same source → same hash → no recompilation (cache).
6. **Session end** (logout or timeout): stop the NEST workspace and the NEST Server, delete the session folder. NESTML sources can be exported before that (the C++ can be generated again from them) (FAIR, reproducibility).

Why one NEST (NEST workspace or NEST Server instance) per session: NEST cannot unload an installed module, and a module name can be installed only once per kernel. Changing a model therefore means a new module name or a fresh instance. Per-session instances also remove the shared-kernel problem found in NEST Server (§0, "Not available yet"). If the planned NEST plugin system with runtime (re)loading arrives (mentioned in the NEST Desktop draft, WP1), it can replace this workaround.

### MCP client for the NESTML model builder

Besides the general assistant panel, NEST Desktop gets a **dedicated MCP client inside its NESTML model builder** (the NESTML model editor and Single Neuron Workbench). It is a focused AI assistant for one job: **creating and fixing NESTML neuron models**, from a description to a tested model that can be used in a network.

How it works:
- **Where:** a side panel in the NESTML editor of NEST Desktop, next to the text editor and the visual editor. It is also available as a standalone web component (like the other NEST Desktop components).
- **Connected servers:** `nestml-mcp` (validate, compile), `nest-mcp` (test simulations in the session's NEST), optionally `elephant-mcp` (e.g. firing statistics).
- **Grounding:** NESTML language docs, the NESTML model library and validated example models (WP4) as MCP resources (library models serve as **templates**), plus **MCP prompts** returned with each step, e.g. for "adaptive exponential neuron", "add spike-frequency adaptation", "add a conductance-based synapse".
- **Context:** the client always sends the current NESTML source, the latest validation errors and the latest test results, so the AI works on the model the user sees.

Build loop:

| Step | Who / what | Tool(s) |
|---|---|---|
| 1. Describe | User describes the neuron in words or equations, or picks a base model to modify | — |
| 2. Draft | AI writes or changes the NESTML code from a template and the server's MCP prompt; shown as a **diff** in the editor | `get_model_source`, NESTML resources (templates), MCP prompt |
| 3. Check | NESTML parser validates; structured errors go back to the AI, which fixes them (limited number of rounds) | `nestml-mcp.validate_model` |
| 4. Confirm | User accepts or rejects the change (nothing compiles without confirmation) | — |
| 5. Compile | NESTML → C++ → module, installed into the session's NEST and held for the session | `nestml-mcp.compile_model` |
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
