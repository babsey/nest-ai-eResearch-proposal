# Environment analysis (Umfeldanalyse): NEST AI infrastructure

*Draft v1.2, 2026-12-10 (v1.2: sections 1, 3, 4.1, 5, 6 and 8 follow the new workflow of plan v3.11: the MCP servers deliver ingredients, the LLM agent writes the script; OpenAPI only for hosted backends) · v1.1, 2026-12-09 (v1.1: sections 2, 5 and 6 follow plan D11 and D12; the rest is the desk research of 2026-11-08). For proposal section 1.2 and the Part C attachment "Environment analysis". Related: [NEST_AI_proposal_plan.md](NEST_AI_proposal_plan.md).*

> **Status:** desk research from web searches on 2026-11-08. Items marked **[verify]** come from secondary sources or need checking against the primary source before they go into the proposal. Sources are listed in section 9.

What the DFG asks for (12.19 §2.2.1, FAQ "Was ist eine Umfeldanalyse?"):
1. Show that **no adequate solution exists** for the need.
2. Show which **technical and organisational solutions can be reused**, and how new work differs from them.
3. Name **software dependencies**.
4. Show **horizontal** (neighbouring infrastructures) and **vertical** (local → regional → national → international) embedding.

---

## 1 Summary (proposal-ready draft text)

The NEST ecosystem provides mature, widely used, open-source tools for spiking network simulation (NEST), model description and code generation (NESTML), activity analysis (Elephant) and visual exploration (NEST Desktop). All four are part of the EBRAINS research infrastructure. Their interfaces, however, are built for human programmers (Python APIs) or human users (GUI). They are not built for the AI assistants that researchers and students increasingly use.

The Model Context Protocol (MCP) has become the open, vendor-neutral standard for connecting AI applications to tools and data. Since December 2025 it has been governed by the Agentic AI Foundation under the Linux Foundation. MCP servers already exist for neighbouring domains, for example biomedical databases (BioMCP), large scientific tool hubs (ToolUniverse) and notebook environments (Jupyter AI and Jupyter MCP servers). Our search found **no MCP server or comparable standardised AI interface for NEST, NESTML, Elephant or any other spiking network simulator**, and **no benchmark for AI-assisted computational neuroscience modelling**. Generic coding assistants can write NEST scripts, but they write them from memory, cannot validate models against the NESTML toolchain, run them on a managed simulation backend, or show the results in a visual environment the user controls.

NEST AI infrastructure closes this gap by **reusing** existing components wherever possible: the `nest-codium` engine (the backend of the NEST MCP server; NEST Server runs simulations on a remote machine, as it already does for NEST Desktop), the `nestml-codium` engine (the backend of the NESTML MCP server), the NESTML toolchain, Elephant and its NEAO ontology, NEST Desktop, the official MCP SDKs and OpenAPI-to-MCP generators, EBRAINS IAM and German academic LLM services. New development is limited to the domain-specific layer: MCP tool design together with the **ingredients** each tool returns (script templates, references to models and use cases, MCP prompts, `ui://` components), so the assistant writes a replayable script instead of guessing code; OpenAPI specifications for the hosted backends, a NEST Desktop project/state API with live synchronisation, grounding resources and a task benchmark. This layer is what generic tools cannot provide.

---

## 2 The NEST ecosystem (basis to build on)

| Component | What it is | Interface today | Gap for AI use | Licence |
|---|---|---|---|---|
| **NEST** | Simulator for large spiking networks; highly scalable | Python API (PyNEST); **NEST Server** REST API, now a separate package `nest-server` 3.0.0rc1 (Flask; routes `/`, `/api`, `/api/<call>`, `/exec`; token header `NESTServerAuth`; `/exec` off by default, RestrictedPython) used by NEST Desktop; the applicants' prototype `nest-codium` uses neither: a local PyNEST worker process, static validation and docker-isolated runs (no REST, no OAuth) | No OpenAPI description (checked in source, 2026-11-08); no sessions (one shared kernel per instance); no MCP | GPL-2.0+ |
| **NESTML** | DSL plus code generator for neuron and synapse models (Linssen et al. 2025) | Python toolchain (`generate_nest_target`: NESTML → C++ → NEST module); **NESTML Server prototype** ([babsey/nestml-server](https://github.com/babsey/nestml-server), Flask, port 52426, routes `/generateModels`, `/getSpecs`, `/models`, `/modules`); **`nestml-codium` prototype** (applicants' own: versioned workspace, pynestml validator, generation check with the Python target, official model library and docs, language spec, characterisation without NEST, CodeMirror editor, `nestml-mcp-server`; no NEST build yet) | Installs modules into its own NEST process, not into NEST Server; no sessions (one global module directory); no OpenAPI, no auth; errors not structured for programmatic use; after D12 its compile code moves into `nestml-codium` | GPL-2.0 |
| **Elephant** | Electrophysiology analysis toolkit | Python library; Elephant Server planned (NEST Desktop proposal), NEAO ontology | No service API yet; analyses not exposed as described tools | BSD-3 |
| **NEST Desktop** | Web GUI: network graph, parameter editor, activity explorer, code engine | Browser GUI (Vue/TypeScript) talking to NEST Server | Cannot be controlled from outside; no project schema or state API | MIT |

**Relevance evidence to collect:** citations, downloads (PyPI/conda), EBRAINS usage, course numbers (650+ students in NEST Desktop courses, Jan 2024–Apr 2026, from the NEST Desktop draft).

---

## 3 AI interface standards

| Standard / technology | Status | Use in NEST AI | Assessment |
|---|---|---|---|
| **Model Context Protocol (MCP)** | Open spec; donated by Anthropic to the **Agentic AI Foundation (AAIF)** under the Linux Foundation in Dec 2025 (co-founders Anthropic, Block, OpenAI; supported by Google, Microsoft, AWS and others). Versioned spec releases (2025-03-26, Nov 2025) **[verify current version]**. OAuth-based authorisation in the spec. | Protocol between AI hosts and the NEST AI servers; tools, resources (templates, docs, use cases) and prompts are all MCP primitives | **Reuse.** Vendor-neutral, broad adoption, open governance. Matches the DFG's requirement for open interfaces and international standards. |
| **MCP Apps** (extension `io.modelcontextprotocol/ui`, SEP-1865, Nov 2025) | Official MCP extension for interactive UIs, built on MCP-UI and the OpenAI Apps SDK. Servers declare `ui://` HTML resources; tools link to them; clients render them in sandboxed iframes and fall back to text if unsupported. Reported clients: Claude, ChatGPT, VS Code/Copilot, Goose, Postman **[verify]**. Checked by the applicants (nest-codium editor, 2026-11-17): Claude Desktop renders it inline, Claude Code gets only a link, no other host was tried; the widget is one file of about 1 MB, which a host may refuse; a local stdio server gets no app tools in Desktop | Delivers NEST Desktop components (network graph, parameter editor, activity explorer, NESTML editor) inside any supporting MCP client | **Reuse.** Standard way to show NEST Desktop views outside NEST Desktop, with no client-specific code. |
| **OpenAPI 3.x** | Established standard for REST APIs | Contract for the hosted backends (NEST Server for remote runs, Elephant Server); the MCP servers themselves sit on local `<name>-codium` engines through their Python API | **Reuse.** Keeps the hosted services independent of MCP if the protocol changes. |
| **Agent Client Protocol (ACP)** | Protocol connecting editors and notebooks to coding agents (used by Jupyter AI v3) **[verify]** | Not needed; relevant only for host integration | **Watch.** It complements MCP rather than replacing it. |
| **OpenAI-compatible chat API** | De-facto API for LLM backends (also used by Blablador and KISSKI) | Connects the NEST Desktop MCP client to LLM backends | **Reuse.** Allows switching models without changing code. |
| **OIDC / OAuth 2.0** | EBRAINS IAM (Keycloak), Helmholtz AAI | Authentication for the hosted MCP gateway | **Reuse.** |

---

## 4 Existing comparable solutions and why they are not enough

### 4.1 Scientific MCP servers in other domains

| Solution | What it does | Why it does not cover the need |
|---|---|---|
| **ToolUniverse** (Zitnik Lab, Harvard) | Hub with hundreds to over a thousand scientific tools behind MCP ("Scientific MCP", SMCP); used for "AI scientist" agents | Focus is biomedical and drug discovery. No spiking network simulation or neuron model compilation. **Shows the pattern works** and is a possible horizontal integration target. |
| **BioMCP** (GenomOncology, and others) | MCP access to biomedical databases (trials, literature, variants) | Data access, not simulation. Not neuroscience modelling. |
| **LLM agent for chemical process simulation** (arXiv 2601.11650) | FastMCP server wraps a process simulator's Python API as fixed tools, connected to an AI desktop host | **Closest architectural analogue** (simulator → MCP tools → any host) in another domain. It supports our approach. Difference: its tools return results only; NEST AI tools also return templates and prompts, so the agent writes a script the researcher can replay without the AI. |
| **Domain simulation benchmarks** (CFDLLMBench, MooseAgent, PHITSBench, LAMMPS evaluations) **[verify individually]** | Measure whether LLMs produce valid simulation input in physics and engineering | There is no equivalent for computational neuroscience. This motivates the NEST AI benchmark (WP6). |

### 4.2 Notebook and IDE AI integrations

| Solution | What it does | Why it does not cover the need |
|---|---|---|
| **Jupyter AI v3** (Project Jupyter) | Agentic AI in JupyterLab; built-in Jupyter MCP server; custom MCP servers via config; ACP agents **[verify release status]** | A generic host. It knows nothing about NEST, NESTML or Elephant semantics. **Integration target:** NEST AI servers plug into it, giving EBRAINS Lab (Jupyter) users the same tools. |
| **Jupyter MCP servers / jupyter-mcp-tools** (third-party) | Let AI hosts operate notebooks | Generic notebook control, with no domain validation. |
| **General coding assistants** (IDE copilots, chat assistants) | Write Python code, including PyNEST scripts | No validation against NESTML or NEST, no managed execution, no provenance, version mismatches. Code runs on the user's own install, which is exactly the barrier NEST Desktop removes. |

### 4.3 Neuroscience-specific AI

| Solution | What it does | Why it does not cover the need |
|---|---|---|
| **BrainGPT** (Luo et al. 2024, *Nat. Hum. Behav.*) **[verify citation]** | LLM that predicts neuroscience experimental outcomes | Knowledge prediction, not tool use or simulation. |
| **EBRAINS AI plans** | The Horizon Europe call HORIZON-INFRA-2026-SERV-01-01 (EBRAINS services, €32 M, deadline 16 June 2026) asks for AI tools integrated into EBRAINS services, including simulation and analysis, and neuroscience foundation models. EBRAINS 10-year roadmap 2026–2036 includes AI. | We found **no deployed EBRAINS AI assistant**. This is an **opportunity and a risk**: NEST AI can become the NEST-specific building block for EBRAINS AI services (vertical embedding), but the boundary must be clear to avoid double funding. **Action:** ask EBRAINS for a letter of support and check whether a consortium for this call includes NEST tools. |
| **Literature on LLMs generating NEST or NESTML code** | — | **None found** in our search. Run a targeted search (Google Scholar, NEST Conference 2025/26, CNS*2026) before submission. Our own pilot test (plan step 3) then counts as preliminary work, as do the `nest-codium` prototype (it validates scripts against the installed NEST; rules checked on NEST 3.10; over the 112 official examples it reports 3 error-level findings, all genuine) and the `nestml-codium` prototype (it validates NESTML with pynestml and checks code generation; over the 40 official NESTML models its generation check with the Python target accepts 25 of 30 neurons and cannot confirm any synapse, and its characterisation runs 24 of the 30 official neurons without NEST; read from its documentation, not re-run) and the concept deck (slides 17–25) shows pilot runs. |

### 4.4 Graphical front-ends for neuronal simulators (from `eResearch_analyse.docx`)

| Tool | Scope | AI/MCP interface |
|---|---|---|
| NetPyNE-UI (NEURON) | Data-driven multiscale circuits | None known **[verify]** |
| Nengo GUI | Nengo framework only | None known |
| The Virtual Brain (TVB) | Whole-brain / mean-field level | None known **[verify]** |
| Neuronify | Educational, less scientific | None |
| NeuroBlox | Commercial modelling (Julia) | **[verify]** |

None of these lets an external AI host operate the visual model **with the user watching and in control**, which is the core idea of `nest-mcp`. None of them provides its views as components that an AI client can embed (e.g. via MCP Apps).

---

## 5 Reuse vs. new development

| Building block | Reuse (existing) | New development (justified) |
|---|---|---|
| Simulation backend | NEST, **`nest-codium` as the backend of `nest-mcp`** (D11, decided 2026-12-02: PyNEST worker, docs, scripts, runs); **NEST Server** runs simulations on a remote machine, as it already does for NEST Desktop on EBRAINS (both paths per run; the connection stays open until the remote-host test) | OpenAPI spec, mapping of MCP tools to `nest-codium` calls (and to NEST Server calls for remote runs), sandboxing and quotas for AI-driven calls |
| Model compilation | NESTML toolchain (`generate_nest_target`), **`nestml-codium` as the engine of `nestml-mcp`** (D12, decided 2026-12-09: validation, generation check, library, docs and characterisation exist; the compile step is built into it from the NESTML Server code), NEST `Install` (local, or via NEST Server `/api/Install` for remote runs) | **Session concept**: per-session workspace and NEST, module installed into the session's NEST and held for the session, compile cache by source hash, cleanup; structured, machine-readable validation feedback |
| Analysis | Elephant, NEAO ontology; Elephant Server (if the NEST Desktop proposal is funded) | MCP tool descriptions mapped to NEAO terms; minimal server wrapper as a fallback |
| Visual environment | NEST Desktop (Vue/TypeScript views); MCP Apps extension and SDK for embedding UIs in MCP clients | Project/state API, `nest-mcp`, live sync and undo, assistant panel; **NEST Desktop views factored out as standalone components and delivered as MCP Apps (`ui://`) to other MCP clients**, also as an npm/web-component package |
| MCP layer | Official MCP Python and TypeScript SDKs; **FastMCP** (generates MCP servers from OpenAPI 3.0/3.1 via `FastMCP.from_openapi()`). Version note: the applicants' prototype uses MCP Python SDK v2 (`mcp>=2,<3`, `from mcp.server.mcpserver import MCPServer`), where the SDK's built-in v1 `FastMCP` no longer exists; the standalone `fastmcp` package is separate, so check `from_openapi()` against the chosen SDK version **[verify]** | Domain-specific tool design and the ingredients each tool returns (script templates, references, MCP prompts per tool step, `ui://` components); generated tools are refined by hand |
| Hosts | Claude Code, Claude Desktop, Codex, Jupyter AI, VS Code and other MCP clients | None (integration and testing only) |
| LLM backend | **Helmholtz Blablador** (JSC; OpenAI-compatible API; access conditions **[verify]**); **GWDG/KISSKI Chat AI** (self-hosted open models such as Llama 3.3 70B, Qwen3 32B, Gemma 3 27B; OpenAI-compatible API at `chat-ai.academiccloud.de/v1`; API access on application) **[verify current models/terms]** | None. NEST AI does **not** train or host its own foundation model. |
| Authentication | EBRAINS IAM (Keycloak, OIDC/OAuth 2.0, scopes, groups); Helmholtz AAI **[verify]** | OAuth client registration for the MCP gateway |
| Grounding | NEST, NESTML and Elephant docs, tutorials, NESTML model library, EBRAINS Knowledge Graph | Curated, versioned MCP resources (incl. script templates and use cases as starting points), MCP prompts, a citation/provenance format |
| Evaluation | Generic agent benchmark methods (e.g. ScienceAgentBench) | **First** task benchmark for AI-assisted spiking network modelling |

---

## 6 Software dependencies

```
AI hosts (Claude Code, Claude Desktop, Codex, Jupyter AI, VS Code, others): LLM agent writes session.py
        │  MCP (Streamable HTTP / stdio), OAuth via EBRAINS IAM
        ▼
NEST AI MCP gateway ── nest-mcp ─────────► nest-codium ──► NEST (remote runs: NEST Server)
   (FastMCP / MCP SDK) ─ nestml-mcp ────► nestml-codium ─► NESTML toolchain ─► NEST modules
                     ─ elephant-mcp ───► elephant-codium (planned) ─► Elephant, Neo (hosted: Elephant Server, OpenAPI, NEAO)
                     ─ nest-mcp ► NEST Desktop project/state API ─► NEST Desktop (browser)
NEST Desktop assistant panel ──► LLM backend (OpenAI-compatible: Blablador / KISSKI / local / commercial)
```

Every tool call returns the result and the ingredients for that step (templates, references, an MCP prompt, where useful a `ui://` component); the LLM agent writes `session.py` (and `.nestml` files) in the AI host from them, and the engines validate, run and replay it.

Within one **session**, `nestml-codium` compiles NESTML to C++ and builds a module in the session workspace (compile step to build, D12). The session's NEST (the `nest-codium` instance, or a NEST Server for a remote run) loads it and keeps it until the session ends. `nest-mcp`, `nestml-mcp` and NEST Desktop use the same session id.

`nest-mcp` (on `nest-codium`) and NEST Desktop (on NEST Server) are **two simulation paths**, joined per run (plan D11, option C; how they connect is open until the remote-host test). A model built by `nestml-mcp` is installed into the NEST of the same session, so both paths see it (D12).

Critical external dependencies: MCP spec and SDKs (AAIF), FastMCP, the LLM services (an operational dependency, not a code dependency), EBRAINS hosting and IAM. All software dependencies are open source.

---

## 7 Horizontal and vertical embedding

**Horizontal** (neighbouring infrastructures):
- **EBRAINS** services (NEST Desktop, Lab/Jupyter, Knowledge Graph, model catalogue): host and data source.
- **NFDI**: NFDI-Neuro (*verify name/status*) for neuroscience data; NFDI4Ing and NFDI4DS for research software and AI practices **[verify]**; base4NFDI services (e.g. IAM) **[verify]**.
- **Helmholtz AI** / JSC (Blablador) and **KISSKI** (GWDG): LLM inference as a service.
- **Other scientific MCP ecosystems** (ToolUniverse, Jupyter MCP): NEST AI servers can be registered there.
- **Other EBRAINS simulators** (Arbor, TVB, also NEURON): the NEST AI interface spec can be implemented as `arbor-mcp` / `tvb-mcp` adapters, building on existing multi-scale co-simulation (TVB–NEST, Arbor–NEST) **[verify]**; see the multi-simulator example in the plan.
- **Model repositories** (EBRAINS KG, ModelDB, Open Source Brain): sources for validated models.

**Vertical** (local → international):
- *Local*: courses at Freiburg; local installation with the MCP servers via pip or containers.
- *Regional/national*: JSC and university computing centres as operators; German academic LLM services; DFG LIS infrastructure.
- *European*: EBRAINS research infrastructure and its 2026–2036 roadmap; possible link to the Horizon Europe call above.
- *International*: MCP as a Linux Foundation standard; NEST Initiative (international community); FAIR/FAIR4RS.

---

## 8 Conclusions for the proposal

1. **Gap confirmed (preliminary):** no standardised AI/MCP interface exists for NEST, NESTML, Elephant or NEST Desktop, and there is no neuroscience modelling benchmark for AI assistants.
2. **Strong reuse story:** the new code is a thin, domain-specific layer on existing open standards and services, plus the ingredient model (templates, references, prompts) that lets the agent write a replayable script instead of guessing code. This addresses the DFG's priority on reuse.
3. **Timing:** MCP governance is now stable (Linux Foundation), and EBRAINS is planning AI integration, so a national infrastructure project now can shape the European service.
4. **Risk to address:** overlap with possible EBRAINS-funded AI work. Clarify with EBRAINS early and state the boundary.
5. **Next research steps:**
   - Targeted literature search: "LLM" + NEST / NESTML / Brian2 / NEURON / PyNN; NEST Conference 2025/26 abstracts.
   - Search MCP registries (official MCP registry, Glama, mcp.so) for "neuro", "spiking", "NEST", "NEURON", "Brian".
   - Confirm Blablador and KISSKI access conditions for partners outside NRW and Lower Saxony.
   - ~~Check whether the NEST Server API has an OpenAPI description~~ → it does not (nest-server source, 2026-11-08). Writing one is new work in WP1 (it matters for the remote-run path of D11; the NESTML Server needs none after D12).
   - Contact EBRAINS about AI plans and the HORIZON-INFRA-2026-SERV-01-01 consortium.

---

## 9 Sources (web search, 2026-11-08)

MCP and governance
- Anthropic: Donating MCP and establishing the Agentic AI Foundation — <https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation>
- Linuxiac: MCP joins Linux Foundation — <https://linuxiac.com/model-context-protocol-joins-linux-foundation-in-major-ai-shift/>
- IT Brief: Anthropic donates MCP to new Agentic AI Foundation — <https://itbrief.co.uk/story/anthropic-donates-mcp-to-new-agentic-ai-foundation>
- MCP Foundation 2026 explainer — <https://mcp.directory/blog/mcp-foundation-linux-foundation-aaif-2026-explained>

Scientific MCP servers and agents
- ToolUniverse MCP support — <https://zitniklab.hms.harvard.edu/ToolUniverse/guide/mcp_support.html>
- BioMCP — <https://glama.ai/mcp/servers/@genomoncology/biomcp/blob/c59dc3c78c8617e9d31724080ec717d9fc75de86/README.md>
- BioMCP guide 2026 — <https://mcp.directory/blog/biomcp-complete-guide-2026>
- LLM agent for chemical process simulations (MCP) — <https://arxiv.org/pdf/2601.11650>
- ScienceAgentBench — <https://www.emergentmind.com/topics/scienceagentbench>
- PHITSBench (cites CFDLLMBench, MooseAgent etc.) — <https://arxiv.org/pdf/2607.09789>

MCP Apps
- SEP-1865: MCP Apps – interactive user interfaces for MCP — <https://modelcontextprotocol.io/seps/1865-mcp-apps-interactive-user-interfaces-for-mcp>
- MCP blog: MCP Apps (2025-11-21) — <https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/>
- MCP Apps SDK docs — <https://apps.extensions.modelcontextprotocol.io/api/documents/overview.html>
- Thoughtworks Technology Radar: MCP Apps — <https://www.thoughtworks.com/de-de/radar/platforms/mcp-apps>

Jupyter
- Jupyter AI (PyPI) — <https://pypi.org/project/jupyter_ai/>
- Jupyter AI v3.0.0rc0 release — <https://newreleases.io/project/github/jupyterlab/jupyter-ai/release/v3.0.0rc0>
- jupyter-mcp-tools — <https://pypi.org/project/jupyter-mcp-tools/>

OpenAPI → MCP
- FastMCP OpenAPI integration — <https://gofastmcp.com/integrations/openapi>
- Speakeasy: Generate MCP from OpenAPI — <https://speakeasy.com/blog/generate-mcp-from-openapi>

LLM services
- KISSKI/GWDG endpoint (course notebook) — <https://scads.github.io/generative-ai-notebooks/15_endpoint_apis/06_kisski_endpoint.html>
- GWDG: Upgrading Chat AI — <https://info.gwdg.de/news/?p=23765>
- LLM access overview (Blablador, KISSKI) — <https://wiki.erumdatahub.de/bin/view/DIG-UM/Boards/Resource%20Provider%20Board/LLM%20access/>

EBRAINS
- Horizon Europe HORIZON-INFRA-2026-SERV-01-01 — <https://cordis.europa.eu/programme/id/HORIZON_HORIZON-INFRA-2026-SERV-01-01>
- EBRAINS Summit 2025, day 3 recap — <https://ebrains.eu/news-and-events/2025/ebrains-summit-day-3-recap-from-user-science-to-future-technologies>
- EBRAINS IAM tutorial — <https://handbook.ebrains.eu/tools-and-resources/iam/tutorial/>

NEST ecosystem
- NEST Server repository (source, README, pyproject) — <https://github.com/nest/nest-server>
- NESTML Server prototype (source, README) — <https://github.com/babsey/nestml-server>
- `nestml-codium` prototype (applicants' own, local: `prototypes/nestml-codium-workspace`; README and `packages/nestml-codium/PLAN.md`, read 2026-12-09)
- NEST docs, NEST Server page (main) — <https://github.com/nest/nest-simulator/blob/main/doc/htmldoc/interface_nest/nest_server.rst>
- NEST Server docs v3.6 — <https://nest-simulator.readthedocs.io/en/v3.6/_sources/connect_nest/nest_server.rst.txt>
- Linssen et al. 2025, NESTML (Front. Neuroinform.) — <https://www.frontiersin.org/articles/10.3389/fninf.2025.1544143/full>
- NEST multi-compartment framework (Commun. Biol. 2026) — <https://www.nature.com/articles/s42003-026-11157-0>
