# Use case: benchmark across simulators (Brian 2, NEURON, Nengo)

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#use-cases).

**Files:** mockup: [SVG](benchmark_usecase.svg) · [PDF for LaTeX](benchmark_usecase.pdf) · [PNG](benchmark_usecase.png); drawn by [make_benchmark_usecase.py](make_benchmark_usecase.py)

![Cross-simulator benchmark for AI-assisted modelling (illustrative)](benchmark_usecase.svg)

Extends the WP6 benchmark: the **same JSON task specifications** run on several simulators through an AI host, once as a generic assistant (G) and once with an adapter following the NEST AI spec (A: the adapter returns results plus templates, references and prompts, and the agent writes the script from them); a validator compares the output with a reference solution using Elephant.
- **Benchmark harness:** task spec → AI host → `nest-mcp` / `brian-mcp` / `neuron-mcp` / `nengo-mcp` → validator → score (valid, time, prompts, errors); six tasks from building an E/I network to handing over a runnable script (in A the agent's `session.py`).
- **Valid outputs per task:** heatmap of the share of valid outputs per task, simulator and condition (20 repetitions per cell); tasks that need custom spiking dynamics are marked n/a for Nengo.
- **Reference network:** build and simulation time of the same Brunel network, and cross-simulator agreement of rate, CV and correlation.

*Data:* **all values are illustrative**, except the NEST row of the agreement table (rate 17.3, CV 1.03, correlation 0.035 from [nest_ei_network.py](../mcp-client-chat/nest_ei_network.py)). The runtime bars carry no numbers on purpose: an invented performance ranking of real simulators must not appear as a result. `brian-mcp`, `neuron-mcp` and `nengo-mcp` are hypothetical. For the proposal: the benchmark design (task specs, validator, conditions) is a WP6 deliverable; other simulators are an **offer to their communities** (D9) and a strong argument for the interface standard, not Phase 1 work.
