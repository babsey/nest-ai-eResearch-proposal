# Use case: cortical microcircuit

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#use-cases).

**Files:** mockup: [SVG](microcircuit_usecase.svg) · [PDF for LaTeX](microcircuit_usecase.pdf) · [PNG](microcircuit_usecase.png); data from [microcircuit_nest.py](microcircuit_nest.py), drawn by [make_microcircuit_usecase.py](make_microcircuit_usecase.py)

![NEST AI with the Potjans & Diesmann cortical microcircuit](microcircuit_usecase.svg)

The Potjans & Diesmann (2014) microcircuit is a standard reference model for NEST: 1 mm² of cortex with 4 layers (L2/3, L4, L5, L6) and 8 populations, about 77 000 neurons and 0.3 billion synapses at full scale. It is a natural building block for teaching, for benchmarks and for larger models such as HuMAM.
- **Network graph:** the 8 populations arranged by layer, circle area ∝ neuron number, arrows for connection probabilities ≥ 0.05.
- **Activity explorer:** rasters of all populations, neurons sampled in proportion to population size.
- **Firing rates:** rate per population (down-scaled run) against the full-scale reference rates, plus CV(ISI).
- **Tools:** `load_project` from a model library (in the workflow a reference and template the agent starts `session.py` from), `simulate` (down-scaled in the session), `submit_hpc_job` for the full-scale run.

*Data:* real **NEST 3.10.0** simulation of my own re-implementation from the published parameters (connection probabilities, K_ext, 8 Hz background, PSP 0.15 mV, g = −4, doubled L4E→L2/3E weight, `iaf_psc_exp`), down-scaled to 10 % of neurons and in-degrees with DC compensation as in the NEST example: 7 717 neurons, 3.0 M synapses, 1.5 s in 5.6 s wall time (4 threads). Rates (spikes/s): L2/3E 0.4, L2/3I 1.9, L4E 3.9, L4I 4.9, L5E 6.2, L5I 7.7, L6E 0.8, L6I 6.9; CV 0.56–0.66. The layer pattern matches the full-scale model, but rates are 10–57 % below the reference rates, which are approximate values from the NEST example **[verify]**; the original NEST example code should replace this re-implementation in the final figure. The HPC job status is illustrative.
