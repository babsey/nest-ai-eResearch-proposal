# AI app: NESTML model builder (mockup)

NEST Desktop UI with an MCP client for building NESTML neuron and synapse models. It is an AI app (an MCP client a user talks to), not a use case; description and workflow: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#ai-apps).

In the NEST AI workflow ([figure](../../figures/nest_ai_mcp_workflow.pdf)) `nestml-mcp` returns, with each result, the ingredients for the step: library models as **templates**, **references** to models and docs, an **MCP prompt** and the NESTML editor as a `ui://` component. The agent writes or changes the `.nestml` file from them (shown as a diff), and `nestml-codium` validates it and, after the user confirms, compiles it into the session's NEST (plan D12; step table in [NEST_AI_servers.md](../../NEST_AI_servers.md#mcp-client-for-the-nestml-model-builder)).

Illustrative mockup (no real simulation data). Files: `make_nestml_model_builder.py` (takes the output SVG path as argument), `nestml_model_builder.svg`, `.pdf`, `.png`.

Regenerate: `python make_nestml_model_builder.py nestml_model_builder.svg` inside this folder.
