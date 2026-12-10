# AI apps

Apps of NEST AI built on the MCP servers: the NESTML model builder of NEST Desktop and a fail-safe NEST Desktop student environment that uses only `nest-mcp` and has no chat interface. They are mockups of the proposal, not use cases; see the plan section [AI apps](../NEST_AI_proposal_plan.md#ai-apps).

**Workflow** ([figure](../figures/nest_ai_mcp_workflow.pdf), plan §0 *Workflow*): the model builder follows it fully (`nestml-mcp` returns library models as templates, references and an MCP prompt per step; the agent writes the `.nestml` file; `nestml-codium` validates and compiles it). The student app has **no LLM agent**: its UI controls call `nest-mcp`, the edits patch the session's `session.py`, and the engine validates and runs it; no prompts are shown or needed.

- `nestml-model-builder/`: NEST Desktop NESTML model builder with an MCP client (neuron and synapse models, compile and test after user confirmation).

- `nest-desktop-app/`: NEST Desktop as a fail-safe student environment: no chat or free prompts, backend `nest-mcp` only, tabs (network graph, activity explorer of the Brunel state B spikes), a right panel with parameter editor, activity stats and a CodeMirror-style code editor, a separate session overview screen as a dashboard, session management and login with EBRAINS (spike data real from a NEST run of the Brunel network, interface and flow illustrative).

Each folder has a README, the generating script (`make_*.py`, takes paths as arguments) and the figure (SVG, PDF, PNG). Run scripts inside the folder with `.venv-nest`.
