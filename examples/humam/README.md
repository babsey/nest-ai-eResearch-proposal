# Example with a large-scale model: Human Multi-Area Model (HuMAM)

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#examples).

**Files:** mockup: [SVG](humam_example.svg) · [PDF for LaTeX](humam_example.pdf) · [PNG](humam_example.png); drawn by [make_humam_example.py](make_humam_example.py)

![NEST AI with the Human Multi-Area Model – down-scaled HuMAM simulated with NEST](humam_example.svg)

HuMAM ([Pronold et al. 2024, *Cerebral Cortex*](https://doi.org/10.1093/cercor/bhae409); code: [INM-6/human-multi-area-model](https://github.com/INM-6/human-multi-area-model), v2.x uses NEST 3.8) models one hemisphere of human cortex: 34 areas of the Desikan-Killiany parcellation, each a 1 mm² column with layers 2/3, 4, 5, 6 and E/I populations; 3.47 million neurons and 42.8 billion synapses at full scale. A down-scaled version runs in EBRAINS Lab (tutorial notebook, scaling 0.004).

The example shows that NEST AI also works for **published large-scale models**, not only small teaching networks:
- **Tools:** `nest-desktop-mcp.load_project` (HuMAM as a session project), `nest-mcp.simulate_network` (down-scaled, base χ = 1.0 and best fit χ = 2.5), `elephant-mcp.correlation_coefficient` (functional connectivity), and a new **`nest-mcp.submit_hpc_job`** for the full-scale run on HPC, with results returning to the session.
- **Network graph:** the 34 areas coloured by resting-state network with the strongest inter-area connections, and the layered E/I column of each area.
- **Activity explorer:** rasters of three areas (caudal anterior cingulate, pericalcarine, fusiform) with a base/best-fit switch.
- **Functional connectivity:** simulated vs. resting-state fMRI matrices and their similarity for both versions, plus the status of the HPC job.

*Data:* **real simulation of the down-scaled HuMAM** (v2.0.2, scaling 0.004 as in the official tutorial: 34 areas, 13 874 neurons, 684 405 synapses within and between areas in the down-scaled network; 2 s; seed 2903; 4 threads, about 40 s per run) with **NEST 3.10.0**, for base (χ = 1.0) and best fit (χ = 2.5), via [humam_run.py](humam_run.py). Functional connectivity was computed with HuMAM's own method (area-averaged synaptic input currents, `Analysis.synapticInputCurrent`) and compared with the resting-state fMRI data in the HuMAM repository (7 T, Desikan-Killiany, 19 subjects) via [humam_fc.py](humam_fc.py). Results: similarity to fMRI FC **r = 0.06 (base) → r = 0.33 (best fit)**, the same trend as in the paper. Mean area rates are high (67 and 103 spikes/s), because the down-scaled model behaves differently from the full-scale model (as the HuMAM README warns), so the numbers are a preview, not paper results. Area graph: strongest 8 % of inter-area synapse numbers, areas ordered and coloured by resting-state network (HuMAM's `left_ordering`). Only the HPC job status is illustrative. Setup notes: HuMAM v2 targets NEST 3.8; it runs with NEST 3.10 when pandas is pinned to 2.2.3 (pandas 3 makes `.values` read-only and breaks `connectivity.py`). To reproduce: clone the repository at tag v2.0.2, then in `.venv-nest` run `humam_run.py <out.npz> 1.0` and `… 2.5` inside the repository, then `humam_fc.py humam_fc.npz`, then `make_humam_example.py humam_example.svg humam_data_cc1.0.npz humam_data_cc2.5.npz humam_fc.npz`.
