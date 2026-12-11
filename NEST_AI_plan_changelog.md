# Changelog of the proposal plan

History of [NEST_AI_proposal_plan.md](NEST_AI_proposal_plan.md).

- v2 working title "NEST AI infrastructure", NEST Desktop as MCP server and client
- v2.1 NEST Server API as backend of `nest-mcp` (checked against the source; **replaced in v3.8 by `nest-codium`**)
- v2.2 NESTML Server with per-session compiled models
- v2.3 standard AI/MCP interface concept (WP0)
- v3.1 NEST Desktop provides UI components for MCP clients (MCP Apps)
- **v3 consistency pass**: architecture overview, D1/D3 updated, new D8/D9, objectives and milestones, risks and open questions updated
- **v3.2** more examples (Arbor/TVB, cross-simulator benchmark, Brunel 2000 reproduction, spatial activity), network diagrams in the Senk et al. 2022 notation as an MCP function (`render_network_diagram`, `describe_network`), workflow figure without the session box, new MCP-layer figure (AI host, MCP clients, MCP servers)
- **v3.3** NEST Server (and the other backend servers) reachable only through the MCP server, with OAuth 2.1, scopes and per-session tokens; the full workflow figure is dropped, the MCP-layer figure is the architecture figure
- **v3.4** session script for transparency and reproducibility (human-on-the-loop); examples moved to `usecases/<name>/` with READMEs, the plan keeps a summary table
- **v3.5** NEST Desktop's tools are served by `nest-mcp`, so there are three MCP servers (`nest-mcp`, `nestml-mcp`, `elephant-mcp`); apps in `ai-apps/` (NESTML model builder; NEST Desktop as a fail-safe student environment without chat, with session overview and EBRAINS login figures); new components `activity-stats` and `code-editor`; call documents moved to `calls/`
- **v3.6** backend servers and model builder client moved to `NEST_AI_servers.md` (plan split under 400 lines); workflow changed: the AI host has an LLM agent and an MCP client; the MCP server delivers the ingredients for the Python script (templates, references to models and use cases, documentation) with every tool call, the LLM agent generates the script from that response and writes it into a hard-coded `session.py` in the host session, changes the file only when the user asks, and asks the user to open the graph editor from the server's UI component
- **v3.7** UI components, interface concept and session script moved to `NEST_AI_interface_concept.md`
- **v3.8** `nest-codium` is the backend of `nest-mcp` (D11 decided); NEST Server runs simulations on a remote machine
- **v3.9** option C for D11 (both paths, per run): WP1, WP5, D3, D8, MS1–MS3 and risks updated; session folder like `~/.local/share` (`nestml/`, `nest/` with `modules/`), builds in `/tmp`; comparison in [NEST_AI_desktop_server_vs_codium.md](NEST_AI_desktop_server_vs_codium.md); remote evaluation in [NEST_AI_nest_codium_remote_evaluation.md](NEST_AI_nest_codium_remote_evaluation.md)
- **v3.10** updated for the current `nestml-codium` prototype (115 commits, last 2026-12-04): it is the engine of `nestml-mcp` (validation, check generation, library, docs, language spec, characterisation, versioned workspace); NEST code generation and sessions are still missing; new decision D12 (decided 2026-12-09); D3, O2, MS1, MS2, WP1, WP2, WP5, step 3, the open questions and the compile risk adjusted (the NESTML Server is the source of the compile code, not a service); details in [NEST_AI_servers.md](NEST_AI_servers.md#nestml-codium-as-engine-of-the-nestml-mcp-server)
- **v3.11** workflow written into §0 (new subsection *Workflow*, figure linked): each MCP server sits on a local `<name>-codium` engine and delivers ingredients, not code (result, templates, model and use-case references, an MCP prompt, `ui://` component; docs are MCP resources), the LLM agent writes `session.py`; OpenAPI only for the hosted backends (NEST Server, Elephant); WP0 layering, WP4 (templates, prompts), success criteria (three MCP servers) and the MCP-change risk adjusted.
- **v3.12** (2026-12-11) restructured (long decisions in [NEST_AI_decisions.md](NEST_AI_decisions.md), work packages as lists); O2, MS1, WP1 and WP2 aligned with §0: OpenAPI only for the hosted backends (NEST Server, Elephant Server)
