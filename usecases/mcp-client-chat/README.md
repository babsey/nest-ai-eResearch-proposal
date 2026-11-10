# Use case: NEST AI in an MCP client (chat)

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#use-cases).

**Files:** mockup for the proposal: [SVG](nest_ai_chat.svg) · [PDF for LaTeX](nest_ai_chat.pdf) · [PNG](nest_ai_chat.png); data from [nest_ei_network.py](nest_ei_network.py) (NEST + Elephant), drawn by [make_nest_ai_chat.py](make_nest_ai_chat.py)

![NEST AI in an MCP client – network graph, activity explorer and Elephant spike correlation](nest_ai_chat.svg)

The user asks for a balanced E/I network (400 excitatory, 100 inhibitory neurons), a 5 s simulation, the activity and the spike correlations. The client calls four tools (`nest-mcp.build_network`, `nest-mcp.simulate_network`, `nest-mcp.get_activity`, `elephant-mcp.correlation_coefficient`) and shows three components inline:
- **Network graph:** Poisson input, E and I populations with recurrent excitatory and inhibitory connections, spike recorder; parameter sliders (g, η, J); link to open the same session in NEST Desktop.
- **Activity explorer:** raster plot of 80 E and 20 I neurons (first second) and the excitatory population rate; summary line with rates and CV.
- **Spike correlation (Elephant):** correlation-coefficient matrix of 24 E and 8 I neurons and the distribution over all 19 900 E–E pairs (binned spike trains, 10 ms), with the Elephant function and the NEAO term named.
- **Code view (`ui://nest/simulation-script`):** excerpt of the PyNEST script for this network (population, input, connectivity, simulation), the code behind the "Show simulation script" button.

The AI answer interprets the result (asynchronous irregular state, weak correlations) and offers the next step. Buttons open the simulation script and export data with provenance.

*Data:* simulated with **NEST 3.10.0** and analysed with **Elephant 1.2.1** (Neo 0.14.6). Network: `iaf_psc_delta`, 400 E and 100 I neurons, `fixed_indegree` connectivity (10 %), J = 0.8 mV, g = 8, η = 1.1, delay 1.5 ms, resolution 0.1 ms, 5 s, seed 1. Analysis over 0.2–5 s: `elephant.statistics.cv(isi(…))`, `elephant.spike_train_correlation.correlation_coefficient` on `BinnedSpikeTrain` (10 ms). Results: rates 17.3 (E) and 17.2 (I) spikes/s, CV 1.03, mean pairwise E–E correlation 0.035 ± 0.060 (19 900 pairs). To reproduce: in the `.venv-nest` environment run `python nest_ei_network.py nest_ei_network.npz`, then `python make_nest_ai_chat.py nest_ai_chat.svg nest_ei_network.npz`.
