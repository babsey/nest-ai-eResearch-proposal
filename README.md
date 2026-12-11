# NEST AI Infrastructure: DFG e-Research proposal

This repository holds the working material for a proposal to the DFG call *e-Research-Technologien*
(form 53.35, Phase 1). It is documentation, figures and small scripts, not a software product.

## What the proposal is about

**NEST AI infrastructure** makes the NEST ecosystem usable by AI assistants. Each tool gets a
**Model Context Protocol (MCP) server** on a local `<name>-codium` engine (hosted backends keep documented
**OpenAPI** interfaces), so that any MCP-capable AI host (Claude Code, Claude Desktop, Codex, Jupyter AI, VS Code
and others) can build, simulate and analyse spiking network models, with open models hosted in Germany or with
commercial ones.

| Component | Role | MCP part |
|---|---|---|
| **NESTML** | Modelling language for neuron and synapse models | `nestml-mcp` |
| **NEST** | Spiking network simulator | `nest-mcp` (backend: `nest-codium`; NEST Server for remote runs) |
| **NEST Desktop** | Web-based frontend | UI components for MCP clients (MCP Apps), tools served by `nest-mcp` |
| **Elephant** | Analysis toolkit | `elephant-mcp` |

Architecture figure: [figures/nest_ai_mcp_workflow.svg](figures/nest_ai_mcp_workflow.svg).

## Where to start

- [NEST_AI_proposal_plan.md](NEST_AI_proposal_plan.md): main plan (architecture, WP0–WP8, milestones, risks)
- [NEST_AI_open_tasks.md](NEST_AI_open_tasks.md): prioritised checklist of what is missing
- [calls/](calls/): the DFG call and the guidelines

## Contents

| Path | Content |
|---|---|
| `NEST_AI_interface_concept.md`, `NEST_AI_servers.md` | Details split from the plan: UI components, standard AI/MCP interface, backend servers |
| `NEST_AI_desktop_server_vs_codium.md`, `NEST_AI_nest_codium_remote_evaluation.md` | NEST Desktop + NEST Server vs. NEST Codium; remote evaluation |
| `NEST_AI_needs_analysis.md`, `NEST_AI_environment_analysis.md`, `NEST_AI_questionnaires.md`, `NEST_AI_guideline_evaluation.md` | Needs and environment analysis, questionnaires, check against the call |
| [usecases/](usecases/README.md) | One folder per use case: README, data and drawing scripts, figure |
| [ai-apps/](ai-apps/README.md) | AI apps and MCP clients (NESTML model builder, NEST Desktop app) |
| `survey/`, `interviews/` | Community survey (aggregates tracked, raw answers are not) and interviews |
| `slides/` | Concept deck (outline and exported PDF) |
| `latex_template/` | LaTeX proposal template |
| [NEST_AI_prototypes.md](NEST_AI_prototypes.md) | Where the prototypes are (separate repos), with version and role |

## Reproducing figures

```bash
uv venv .venv-nest --python 3.12
uv pip install --python .venv-nest/bin/python nest-simulator==3.10.0 elephant==1.2.1 matplotlib
.venv-nest/bin/python -m py_compile ai-apps/*/*.py usecases/*/*.py survey/scripts/*.py   # smoke check
```

Use-case scripts take their paths as arguments and run inside their folder; see each use case README.
Plots are labelled as real (NEST 3.10.0 / Elephant 1.2.1) or illustrative. There is no test suite.

## Conventions

The proposal is written in English and uses "objectives", never "research questions". More conventions,
gotchas and the commit routine are in [CLAUDE.md](CLAUDE.md).
