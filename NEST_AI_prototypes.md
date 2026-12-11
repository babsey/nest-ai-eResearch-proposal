# Prototypes

The one place for where the prototypes are. Other documents link here instead of giving paths or repository URLs.
The proposal builds on two prototypes, each an engine with its MCP server. Paths are relative to this repository's
root; the folders are outside this repository. Versions: 2026-12-11.

| Prototype | Engine and MCP server packages | Location | Version | Role |
|---|---|---|---|---|
| [nest-codium](#nest-codium) | `nest-codium`, `nest-mcp-server` | `../../prototypes/nest-codium-workspace` | `5d4d5e3` | `nest-mcp` (D11) |
| [nestml-codium](#nestml-codium) | `nestml-codium`, `nestml-mcp-server` | `../../prototypes/nestml-codium-workspace` | `8113c1b` | `nestml-mcp` (D12) |

## nest-codium

The engine and web workbench for PyNEST, with `nest-mcp-server` as thin glue that exposes it to an MCP host. The
engine has no MCP dependency; the server decides what is a tool, a resource or a prompt.

**What it does today**

- Reads the facts of the installed NEST release (models, parameters, docs, examples) through a worker subprocess.
  Without NEST, docs and search still work, but scripts are not marked validated.
- Keeps a versioned script workspace and validates scripts statically, including `nest.*` arguments and parameter
  values. The script is the only source of truth.
- Runs a script only as approved, isolated by docker by default. Each run keeps the script, a record (hash, NEST
  version, limits, isolation, approval, status), the log and the data.
- Draws the network from the script text or from what a run built. Graph and parameter edits patch the script
  (graph editing reaches plain top-level statements only).
- Has four UI components (code editor, network graph, parameter editor, activity explorer) in a local web app on
  loopback with an access token; the editor also runs inside an MCP host as an MCP App.
- Is exposed to AI hosts by [nest-mcp-server](#nest-mcp-server).

**NEST Desktop as inspiration:** NEST Desktop inspired elements of NEST Codium such as the network graph and the
parameter editor; they are built on the script, not taken over as code. NEST Codium also draws the graph in the
notation NEST Desktop uses and uses its logo.

**Import and export of NEST Desktop data:** import is built (a project becomes a plain PyNEST script; MCP
`save_script` and the workbench's import). Export of a script as a NEST Desktop project is not built.

**Still needed for the proposal:** sessions, HTTP transport behind the gateway with authentication, a runner that
sends a run to a NEST Server, and export to NEST Desktop projects.

See [D11](NEST_AI_decisions.md#d11), [servers](NEST_AI_servers.md#nest-codium-as-backend-of-the-nest-mcp-server) and
the [remote evaluation](NEST_AI_nest_codium_remote_evaluation.md).

## nest-mcp-server

The MCP server of `nest-codium`: thin glue over the engine, over stdio, for Claude Code, Claude Desktop or another
MCP host. The engine does the work; the server only decides what is a tool, a resource or a prompt.

**Tools for the AI model (22)**

| Purpose | Tools |
|---|---|
| NEST facts | `get_nest_environment`, `list_models`, `get_model_schema`, `search_docs`, `search_examples` |
| Scripts | `save_script`, `edit_script`, `check_code`, `validate_script`, `list_script_versions`, `explain_error` |
| Runs | `run_simulation`, `cancel_run`, `get_run_summary`, `get_log_tail` |
| Results | `get_spikes`, `get_rates`, `get_traces`, `get_isi`, `get_population_stats` |
| Network and UI | `extract_network_data`, `get_ui_state` |

- **Resources:** NEST docs and examples (`nest://docs/...`, `nest://examples/...`, `nest://pages/...`), scripts
  and their versions, run records and network graphs (`nest://scripts/...`).
- **Prompts:** `build_network`, `debug_simulation`.
- **MCP App:** `edit_script` shows the editor inline in the conversation. The page has 21 more tools
  (`workbench_*`) that only it can call, not the model; with the 22 above that makes 43.

**Still needed for the proposal:** the tools `create_network`, `simulate` and `get_activity` (today's tools work on
scripts), tool results that deliver the ingredients (templates, references, prompt, `ui://` component), script
templates, and HTTP transport with sessions and authentication.

## nestml-codium

The engine and web editor for NESTML, modelled on nest-codium but not dependent on it, with `nestml-mcp-server` over
the same core. The engine has no MCP dependency.

**What it does today**

- Keeps versioned models and never overwrites a version.
- Validates with NESTML's own parser in a warm worker (line and column findings, warnings for silent unit factors).
- Checks code generation with the Python target. It cannot generate any official synapse and 5 neurons, which count
  as inconclusive, not as errors.
- Fetches the official model library and docs, and serves a language specification generated from NESTML.
- Characterises a neuron model without NEST (responses to spikes and currents, f-I curve, parameter screening):
  24 of the 30 official neurons run.
- Has a CodeMirror editor (findings, parameters, diagram and characterisation panels) on loopback with a token.
- Is exposed to AI hosts by [nestml-mcp-server](#nestml-mcp-server).

**NESTML Server:** the former separate service moves into `nestml-codium` (D12), which takes over its compile
code. Repository: <https://github.com/babsey/nestml-server> (v1.0, checked 2026-11-08); details in
[servers](NEST_AI_servers.md#nestml-server-compile-nestml-to-c-and-keep-the-model-for-the-session).

**Still needed for the proposal:** building a NEST module (D12) and sessions.

**Tests** (from its README): 135 Python tests, 43 UI unit tests, 95 browser checks, on NESTML 9.0.0 and 9.0.1.

See [D12](NEST_AI_decisions.md#d12) and
[servers](NEST_AI_servers.md#nestml-codium-as-engine-of-the-nestml-mcp-server).

## nestml-mcp-server

The MCP server of `nestml-codium`, over stdio, on the same core as the browser editor.

**Tools (16)**

| Purpose | Tools |
|---|---|
| Environment and editor | `get_nestml_environment`, `edit_model` (link to the editor), `get_ui_state` |
| Models | `list_models`, `get_model`, `save_model`, `list_model_versions` |
| Checks | `check_code`, `validate_model`, `check_generation`, `search_syntax` |
| Library and docs | `fetch_model_library`, `list_library_models`, `get_library_model`, `import_library_model`, |
| | `fetch_model_docs` |

- **Resources:** saved models and versions (`nestml://models/...`), model and language docs (`nestml://docs/...`),
  the language specification (`nestml://spec`) and the official library (`nestml://library/...`).
- **Prompts:** `write_neuron`, `debug_model`.

**Still needed for the proposal:** `compile_model` and `list_session_models` (D12), tool results that deliver the
ingredients, the editor as an MCP App, and HTTP transport with sessions and authentication.
