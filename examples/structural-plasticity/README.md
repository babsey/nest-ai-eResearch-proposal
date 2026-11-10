# Example with structural plasticity (Rotter lab, Freiburg)

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#examples).

**Files:** mockup: [SVG](sp_example.svg) · [PDF for LaTeX](sp_example.pdf) · [PNG](sp_example.png); data from [sp_engram.py](sp_engram.py), drawn by [make_sp_example.py](make_sp_example.py)

![NEST AI with homeostatic structural plasticity – engram formation](sp_example.svg)

This brings in the research line of the Rotter lab: **homeostatic structural plasticity** forms memory engrams (Gallinaro & Rotter 2018, *Sci Rep*; Gallinaro, Gašparović & Rotter 2022, *PLoS Comput Biol* **[verify citations]**). Each excitatory neuron grows or retracts synaptic elements to keep its firing rate at a target; new E–E synapses form where free elements meet. Stimulating a group pushes its rate above target, so it loses its synapses; when the stimulus ends, the group is below target at the same time and its neurons reconnect mainly with each other.
- **Network graph:** stimulated E group (40), other E (360), I (100, static synapses); dashed E–E connections rewire.
- **Rates and rewiring over time:** grow → stimulate → relax, with the target rate and the E–E connection probability within and between groups.
- **E–E connectivity at the end:** connection matrix (stimulated block vs. a sample of other neurons) and connection probabilities after growth, after stimulation and at the end.
- **New tool:** `nest-mcp.get_connectivity` (connections at regular intervals while the network rewires).

*Data:* real **NEST 3.10.0** simulation with NEST's structural plasticity (MSP, Butz & van Ooyen 2013): 400 E + 100 I `iaf_psc_delta`, linear growth curves on calcium (target 8 spikes/s), E–E weight 1.5 mV, update every 1 s; grow 400 s → stimulate 50 s → relax 400 s (about 6 min wall time). Within-group connection probability: **0.039 → 0.000 → 0.064**, other neurons **0.028 → 0.029 → 0.029**, so the stimulated neurons end **2.2×** more connected among themselves. This is a simplified re-implementation of the protocol, not the lab's original code; the first attempt (faster growth, network not at equilibrium before stimulation) showed no engram, so parameters matter and should be checked with the Rotter lab.
