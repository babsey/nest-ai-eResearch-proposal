# Evaluation: nest-codium on a remote machine

*2026-12-02. Part of plan [D11](NEST_AI_proposal_plan.md#1-strategic-decisions-to-make-first-blocking).
Prototype: [`nest-codium`](NEST_AI_prototypes.md#nest-codium) (MCP SDK 2.3.0, Python 3.14). Method: code and docs
reading plus one local test. **No real remote machine was used**: the HTTP test ran on loopback
(`127.0.0.1`) as a stand-in, so network, firewall, latency and multi-host behaviour are untested.
Updated 2026-12-10 for the new workflow (section below); the test results are unchanged.*

## Result in one paragraph

`nest-codium` can run on another machine and be used over MCP streamable HTTP, but only as **one engine
per machine and user**: the prototype has no remote entry point, no authentication, no sessions and no
link to NEST Server. It does not need NEST Server to run simulations, since it starts its own PyNEST worker.
So NEST Server and `nest-codium` are two **separate ways to run NEST**, and the plan has to say how they
relate (open question below).

## What was tested

| Check | Result |
|---|---|
| `create_server().run("streamable-http", host, port)` with a scratch `HOME` and `NEST_PYTHON` of the NEST 3.10 venv | starts; the SDK client connects, `list_tools` returns 43 tools, `get_nest_environment` answers |
| MCP App resource `ui://nest/code-editor.html` over HTTP | listed; **reading it failed in the Python SDK client: "Server-sent event exceeded the 1048576 byte limit"**. The page is one file of 1.29 MB (`static/app.html`). Claude Desktop and other hosts were not tried |
| Shipped entry point `nest-mcp-server` | stdio only (`main()` calls `run()` with the default transport); HTTP needs a new option |

## Findings from the code

1. **Transport.** The SDK supports `stdio`, `sse` and `streamable-http`; the prototype configures only
   stdio. **No authentication** is configured on the HTTP transport, so a remote instance needs a
   reverse proxy or the planned OAuth gateway (WP5) in front.
2. **MCP App works through tools.** The editor in the iframe asks for everything through MCP tools, not
   through the loopback HTTP API (`server_app.py`), so the MCP App needs no extra port on the remote
   machine. The 1 MiB event limit above is the risk.
3. **Stand-alone workbench is loopback only.** The web workbench listens on `127.0.0.1`, needs an access
   token, and answers only to `localhost` or names in `allowed_hosts`. Remote use means an SSH tunnel
   or proxy with `allowed_hosts` set; that is intended (the docs mention "a tunnel").
4. **The remote machine needs the full stack.** NEST is a local subprocess (`NEST_PYTHON`), the default
   isolation is docker (`--network none`, read-only, host NEST mounted read-only, the image is never
   pulled and must exist), `rlimits` is no sandbox. So: NEST, docker, a local image, docs cache.
5. **One user, one workspace.** Scripts, versions and runs live in the per-user data folder
   (`~/.local/share/nest-codium/`). There are no sessions or user separation; a session token is only
   a handle ("whoever knows the token can amend the working version", LIMITATIONS).
6. **No MPI, no HPC.** Runs assume one MPI rank; a run is one script in one subprocess. Large or
   full-scale models (HuMAM) are out of reach; that is where NEST Server (`nest-server-mpi`) or a job
   scheduler still matters.
7. **No NEST Server code.** A search of the packages finds no use of NEST Server (only a test image
   name in a plan file).
8. **Tools are script-centric** (`save_script`, `validate_script`, `run_simulation`, `get_spikes`), not
   `create_network`, `simulate`, `get_activity`; the tool names of WP0 are not served yet. Checked again
   2026-12-10 (`5d4d5e3`, code reading): the server already has MCP prompts (`build_network`, `debug_simulation`)
   and resources for docs, examples and scripts; script templates as resources do not exist yet.

## What this means for the open question

Three ways to connect the two; none is built or tested:

| Option | What it needs | Good | Open |
|---|---|---|---|
| A. `nest-codium` on the remote machine, `nest-mcp` connects over HTTP | HTTP option, auth proxy, shrink or stream the 1.3 MB app, per-user workspace | uses the prototype as it is; the UI components work | sessions, quotas and OAuth are new work; no MPI |
| B. `nest-codium` local, runs go to a NEST Server on the remote machine | a NEST Server runner (new isolation/runner backend) that sends the script or calls over REST | remote compute and MPI through an existing service; local UI and validation | validation needs NEST locally; `/exec` is off by default and RestrictedPython limits scripts; results must come back as recorder files |
| C. both, chosen per run | A and B | covers courses (A) and large runs (B) | most work; two safety models |

**Direction chosen 2026-12-02 (user): C.** The details below are still to be worked out.

## The new workflow and the remote question (2026-12-10)

In the workflow of plan v3.11 ([figure](figures/nest_ai_mcp_workflow.pdf)) `nest-mcp` returns the ingredients with each
tool result (templates, references, an MCP prompt, a `ui://` component) and the LLM agent writes `session.py` **in the
AI host**; the engine validates, runs and replays that file. For the options this means:

- **A (`nest-codium` remote):** the script written in the host has to reach the remote workspace with each change
  (as a tool argument or a file sync), and results come back over MCP. Templates, prompts and docs are small; the
  1.29 MB `ui://` editor stays the transfer risk.
- **B (runs on NEST Server):** the agent's script must stay within what NEST Server accepts (`/exec` off,
  RestrictedPython). Writing from server templates with the allowed calls helps here; local validation in
  `nest-codium` checks the script before it is sent.
- **C (both):** one `session.py` for both paths; the per-run choice must not change the script, only where it runs.

Not tested: none of this was run; it follows from the workflow and the findings above.

## Next steps to settle it

1. Run the same test on a real remote host (SSH, then a container on EBRAINS/JSC): start with HTTP and
   a token proxy, and try the MCP App from Claude Desktop and one more host.
2. Add an HTTP option to `nest-mcp-server` and split or lazily load `app.html` (below 1 MiB per event).
3. Prototype a NEST Server runner behind the `Runner` interface (`execution/runner.py`) and compare it
   with A on one Brunel run and one larger run (time, result transfer, errors).
4. ~~Update WP1, WP5, D3 and D8 for option C~~ (done 2026-12-02: two paths, two safety models, one `nest-mcp`
   interface).
5. On the remote host, run one workflow end to end: the agent writes `session.py` in the host, the remote
   `nest-codium` validates and runs it (A), then the same file on a NEST Server (B); note what has to be
   transferred per change and whether the script needs changes for B.
