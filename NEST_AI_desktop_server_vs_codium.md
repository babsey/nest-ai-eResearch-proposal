# NEST Desktop + NEST Server and NEST Codium: what is different

*2026-12-02, updated 2026-12-10 for the new workflow (plan v3.11). Part of plan [D11](NEST_AI_proposal_plan.md).
Sources: [NEST_AI_servers.md](NEST_AI_servers.md)
(NEST Server, checked 2026-11-08 against `nest/nest-server`), [NEST_AI_nest_codium_remote_evaluation.md](NEST_AI_nest_codium_remote_evaluation.md)
(`nest-codium` checked 2026-12-02, code reading and a loopback test), slide 9 of the concept deck. The NEST Desktop
column is taken from the plan and was **not re-checked against the app**; facts marked **[verify]** are unchecked.*

## In one sentence

**NEST Desktop + NEST Server** is a web GUI on top of a stateless REST service that runs NEST, usually on another
machine. **NEST Codium** is a local, script-centred workbench that writes files and runs NEST itself; an MCP server
sits on top of it. In the NEST AI workflow Codium is the engine under `nest-mcp`: the server delivers the ingredients,
the LLM agent writes the script, Codium checks and runs it.

## Comparison

| | NEST Desktop + NEST Server | NEST Codium (prototype) |
|---|---|---|
| **What it is** | Web app in the browser; it talks to NEST Server over REST | Local engine (PyNEST worker, docs, script workspace, runs) with a web workbench; the MCP server is a thin layer on top |
| **Source of truth** | The GUI project; a script is exported from it | The Python script; graph and parameters are read from it, and edits patch the script |
| **Before a run** | No checks in the service; errors come back from NEST after the run **[verify]** | Static checks against the installed NEST (model names, parameters, connection rules), docs grounding |
| **Runs on** | A NEST Server on a remote machine (EBRAINS; `nest-server-mpi` for MPI) | The user's machine, one script in one subprocess; docker isolation by default; one MPI rank |
| **State** | Stateless service: it writes no files; the kernel state lives in memory and is shared per instance | Writes files: scripts and versions, run records, recorder data (per-user folder, `~/.local/share/nest-simulator/`) |
| **Users and sessions** | One kernel per server instance, no sessions, no per-user isolation (new work in WP1) | One workspace per user, no sessions; a session token is only a handle |
| **Security** | Token header `NESTServerAuth`, CORS limited to localhost, `/exec` off by default, RestrictedPython | No authentication of its own; the workbench listens on `127.0.0.1` with an access token; runs isolated by docker (`rlimits` is no sandbox) |
| **Interface** | REST routes (`/api/<call>` runs a PyNEST function); no OpenAPI description yet | Python engine; 43 MCP tools (script-centric: `save_script`, `validate_script`, `run_simulation`, `get_spikes`); the editor runs inline as an MCP App |
| **AI access** | None yet; its tools are planned in `nest-mcp` | MCP over stdio today; HTTP works but has no authentication and the 1.29 MB UI resource exceeds the 1 MiB event limit of the SDK client |
| **Large runs** | Yes, on a remote machine with MPI | No MPI, no HPC |
| **Status** | Exists and is run on EBRAINS; `nest-server` 3.0.0rc1 | Prototype, about 1350 tests (mostly against a fake NEST) |

## What this means for NEST AI

- The two do not replace each other: Codium gives validation and script-centred editing locally, NEST Server gives
  remote and large runs.
- Plan D11 (decided 2026-12-02): `nest-codium` is the backend of `nest-mcp`; NEST Server runs simulations on a remote
  machine. Option C: both, chosen per run.
- **Fit with the workflow** ([figure](figures/nest_ai_mcp_workflow.pdf), plan §0 *Workflow*): Codium's script-centred
  design is what the workflow needs. With each tool result `nest-mcp` delivers templates, references to models and
  use cases, an MCP prompt and a `ui://` component; the LLM agent writes `session.py`, and Codium validates it against
  the installed NEST, runs it in isolation and replays it. NEST Desktop supplies the graph editor, parameter editor
  and activity explorer the agent offers; NEST Server runs the same script on a remote machine.
- Already there for the workflow (prototype `5d4d5e3`, 2026-12-10, code reading): two MCP prompts (`build_network`,
  a guided network-building workflow, and `debug_simulation`) and resources for docs (`nest://docs/api`,
  `nest://docs/models`, `nest://docs/references`), examples as starting points (`nest://examples/{name}`) and the
  session's scripts, versions, runs and graphs.
- Still to build: script templates as resources, the ingredients returned with each tool result (the prompts and
  resources exist on their own; whether tool results point to them was not checked), and the mapping of the 43
  script-centric tools to `create_network`, `simulate`, `get_activity` (proof of concept,
  [open tasks](NEST_AI_open_tasks.md)).
- Differences that need work: sessions (neither has them), authentication for Codium over HTTP, the safety models (docker
  versus RestrictedPython), and a runner that hands a Codium run to a NEST Server.

## Open

- How `nest-codium` connects to NEST Server (runner backend, results, modules): open until Codium is tested on a real
  remote host.
- Re-check the NEST Desktop column against the app.
