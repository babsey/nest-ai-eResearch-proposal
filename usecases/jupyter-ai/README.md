# Use case: Jupyter AI (e.g. EBRAINS Lab)

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#use-cases).

**Files:** mockup: [SVG](jupyter_ai_usecase.svg) · [PDF for LaTeX](jupyter_ai_usecase.pdf) · [PNG](jupyter_ai_usecase.png); data from [nest_ei_network.py](../mcp-client-chat/nest_ei_network.py) for g = 8 and g = 4, drawn by [make_jupyter_ai_usecase.py](make_jupyter_ai_usecase.py)

![NEST AI in JupyterLab with Jupyter AI – comparing g = 8 and g = 4](jupyter_ai_usecase.svg)

This shows the step **from exploration to scripting**: the user moves from the NEST Desktop session into a notebook.
- **Left:** file browser and the Jupyter AI MCP configuration (`.jupyter/mcp_settings.json`, one entry for the hosted NEST AI gateway with OAuth) and the four connected NEST AI servers.
- **Right (Jupyter AI chat):** the user asks to take the network from the NEST Desktop session, lower g from 8 to 4 and compare activity and spike correlations, with the code in the notebook. Jupyter AI calls `nest-mcp.get_project`, `nest-mcp.simulate` (both g values), `elephant-mcp.correlation_coefficient` and `nest-mcp.export_script`, then explains the result. In the workflow `export_script` hands over the session's `session.py`, which the agent wrote from the servers' templates and prompts; the server does not generate new code.
- **Centre (notebook):** cells inserted by Jupyter AI: the session script (`session.py`), the Elephant analysis, a summary table and the plots (rasters for g = 8 and g = 4, overlaid correlation histograms).

Here the results appear as **normal notebook code and outputs**, not as MCP Apps components. This works even if Jupyter AI doesn't render `ui://` components, and the notebook stays reproducible without the AI.

*Data* (NEST 3.10.0, Elephant 1.2.1, same network and analysis as above, seed 1):

| g | rate E (1/s) | rate I (1/s) | CV(ISI) | mean E–E correlation |
|---|---|---|---|---|
| 8 | 17.3 | 17.2 | 1.03 | 0.035 ± 0.060 |
| 4 | 45.1 | 46.0 | 0.66 | 0.093 ± 0.056 |

*Illustrative parts:* the config format follows the Jupyter AI v3 release candidate **[verify]**; the endpoint `nest-ai.ebrains.eu` and the helper names `simulate_ei_network`, `summary`, `plot_comparison` are placeholders for the proposal.
