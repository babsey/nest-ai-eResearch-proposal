# Use case: network graphs in the standard graphical notation (Senk et al. 2022)

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#use-cases).

**Files:** figure: [SVG](notation_usecase.svg) · [PDF for LaTeX](notation_usecase.pdf) · [PNG](notation_usecase.png); drawn by [make_notation_usecase.py](make_notation_usecase.py)

![Network diagrams in the graphical notation of Senk et al. (2022)](notation_usecase.svg)

The `network-graph` component (NEST Desktop and MCP Apps) and the AI-generated network descriptions follow the notation of Senk J, Kriener B, Djurfeldt M, et al. (2022), *Connectivity concepts in neuronal network modeling*, PLoS Comput Biol 18(9): e1010086, https://doi.org/10.1371/journal.pcbi.1010086:
- **Nodes:** shape = type (triangle excitatory, circle inhibitory, hexagon stimulating device, parallelogram recording device, square generic); **double frame = population**, single frame = unit.
- **Edges:** **solid = deterministic, dashed = probabilistic**; ending = type (triangle excitatory, filled circle inhibitory, arrow generic).
- **Labels:** connectivity rule (Ω all-to-all, δ one-to-one, p pairwise Bernoulli, K_in / K_out fixed in-/out-degree, N_syn fixed total), **A / M** for allowed autapses / multapses (struck through = prohibited), **overline = constant parameter**, tilde = distributed, p(r), d(r) = distance-dependent, w(t) = plastic.
- **Colours:** optional; "bank account" scheme (excitatory blue, inhibitory red), as in all figures of this plan.

The figure shows three networks of this plan with the exact parameters of their NEST scripts: **A** the balanced E/I network (fixed in-degree, A and M allowed as in NEST's default), **B** the spatial network (pairwise Bernoulli with Gaussian p(r), autapses prohibited, d(r) = 1 ms + 40 ms · r) and **C** the STN–GPe loop of the DBS twin. For the proposal: WP3 renders the network graph in this notation, and WP0 uses the same concepts (rule, constraints, parameter types) in the JSON schema for network descriptions, so the AI, the graph and the exported script describe connectivity identically.
