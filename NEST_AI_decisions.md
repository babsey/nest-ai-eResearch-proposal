# Strategic decisions: details

Full text of the long entries in [NEST_AI_proposal_plan.md §1](NEST_AI_proposal_plan.md#1-strategic-decisions-to-make-first-blocking).

## D1

**Decision to make:** **How does NEST AI relate to the NEST Desktop proposal?** That draft already contains requirement R4 "AI assistance" and a WP2 task "prototype an AI assistant".

**Recommendation / decision**

- Make NEST AI a **separate proposal** and **remove R4 / the AI task from the NEST Desktop draft**, or explicitly hand it over.

**Why**

- Double funding is excluded (FAQ).
- Two proposals with a clean boundary: NEST Desktop proposal = new GUI features (workbenches, Elephant views) + consolidation of the NESTML and Elephant servers themselves
- NEST AI infrastructure = machine/AI interface layer: interface spec (WP0), OpenAPI descriptions, **sessions across NEST Server and NESTML Server** (per-session instances, module install into the session's NEST Server), MCP servers, NEST Desktop MCP server, assistant panel and the MCP client inside the NESTML model builder (the builder GUI itself stays in the NEST Desktop proposal), gateway.
- **Write the boundary into both proposals in the same words.**

## D3

**Decision to make:** **Dependency on the consolidated NESTML Server / Elephant Server** (consolidation planned in the NEST Desktop proposal)

**Recommendation / decision**

- Build on **what exists today and is the applicants' own work**: the `nest-codium` prototype (backend of `nest-mcp`), the `nestml-codium` prototype (engine of `nestml-mcp`: editor, validator, library, characterisation), `nest-server` 3.0.0rc1 (runs on a remote machine)
- All applicants' own work (`nest-server` maintained by S. Spreizer).
- The NESTML Server prototype is no dependency after D12: its compile code moves into `nestml-codium`.
- Only the Elephant Server is a real external dependency
- Fallback: a minimal Elephant wrapper inside `elephant-mcp`.

**Why**

- Reviewers will ask what happens if the other proposal fails.
- With the backends already existing, the answer is strong
- `nest-codium` still needs the work of D11 (sessions, HTTP, runner for NEST Server).
- Put it in the risk analysis.

## D8

**Decision to make:** **Session model**

**Recommendation / decision**

- One **NEST workspace per session** (local process or session container, option C of D11), plus a NESTML workspace
- Session id shared by all MCP servers and NEST Desktop.
- A run that must go to a remote machine uses **one NEST Server instance per run or session** there.

**Why**

- NEST cannot unload modules and a NEST kernel is shared per instance
- `nest-codium` today has one workspace per user and no sessions (evaluation).
- This decision drives WP1, WP5 and the hosting cost, so settle it early with D11.

## D11

**Decision to make:** **Role of the `nest-codium` prototype** ([prototype](NEST_AI_prototypes.md#nest-codium), checked 2026-12-02)

**Recommendation / decision**

- **Decided 2026-12-02 (user): `nest-codium` is the backend of `nest-mcp`**, not the NEST Server API
- **NEST Server is how simulations run on a remote machine** (and the service behind NEST Desktop today).
- It is also preliminary work for WP3 b and WP4.
- **Direction chosen 2026-12-02 (user): option C, both paths, chosen per run:** `nest-codium` on the machine of the session (option A) and runs sent to a NEST Server on a remote machine (option B), see the evaluation.
- **Still open:** how the two connect in detail (runner backend, results, safety model)
- First evaluation (2026-12-02, code and loopback test only): [NEST_AI_nest_codium_remote_evaluation.md](NEST_AI_nest_codium_remote_evaluation.md)
- A real remote host is still to be tested.
- **Still to do:** reconcile its script-centric tools (`save_script`, `validate_script`, `run_simulation`, `get_spikes`) with the WP0 tools `create_network`, `simulate`, `get_activity`.

**Why**

- It has what WP3 b and WP4 need: four UI components (code editor, network graph, parameter editor, activity explorer; the editor runs inline in Claude Desktop), validation against the installed NEST, docs grounding, versioned scripts with run records.
- Suite: 2084 passed, 2 failed (dirty tree), 118 skipped, mostly against a fake NEST.
- It has **no** sessions, OAuth or gateway, and its safety model (arbitrary scripts in docker, static lint) differs from the allow-list of calls in WP2
- Settle the sessions part with D8 before the interface spec v0.1.

## D12

**Decision to make:** **Role of the `nestml-codium` prototype** ([prototype](NEST_AI_prototypes.md#nestml-codium): engine, CodeMirror editor, `nestml-mcp-server`) **[decided by the user 2026-12-09]**

**Recommendation / decision**

- Decided: same pattern as D11: `nestml-codium` is the engine of `nestml-mcp` (validate, check generation, library, docs, language spec, characterisation, versions).
- The compile step (NESTML → C++ → module in `nest/modules/` of the session) is **not built**: add it to `nestml-codium` (`generate/`, from the NESTML Server code) so the NESTML Server needs no separate service.
- Remote runs load the module through NEST Server (open with D11).

**Why**

- The prototype has 135 Python tests, 95 browser checks and runs on NESTML 9.0.0/9.0.1, but its code generation uses the Python target, not NEST, and it has no sessions or HTTP gateway yet.
- Decided without waiting for the remote test (the compile step is the same locally and remotely)
- How the module reaches a remote NEST Server stays open with D11, and the module install question (`ResetKernel`) stays open.
