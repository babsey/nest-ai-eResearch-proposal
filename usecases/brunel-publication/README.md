# Use case: load a model from a publication and test it (Brunel 2000)

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#use-cases).

**Files:** mockup: [SVG](publication_usecase.svg) · [PDF for LaTeX](publication_usecase.pdf) · [PNG](publication_usecase.png); data from [brunel_states.py](brunel_states.py), drawn by [make_publication_usecase.py](make_publication_usecase.py)

![NEST AI reproduces the four states of Brunel (2000)](publication_usecase.svg)

Reproducibility as a use case: the user gives a paper; the AI finds an existing implementation, extracts the parameters with their source in the paper, lets the user confirm them, runs the published parameter sets and compares the activity with the paper's description.
- **From publication to model:** paper card, a new tool **`nest-mcp.find_model`** (DOI → NEST example `brunel_delta_nest.py`; later EBRAINS KG, ModelDB, Open Source Brain), a parameter table with source and confirmation, and a flagged deviation (down-scaling). In the workflow `find_model` returns **references** (the NEST example as a template, the paper's parameters with source) and an MCP prompt; the agent writes `session.py` from them, so the reproduction is a script the user can replay without the AI.
- **Four states, simulated:** the paper's state diagram (g vs. ν_ext/ν_thr) with the four example points and rasters of each state.
- **Paper vs. simulation:** expected behaviour from the paper vs. measured rate, CV, synchrony (Fano factor of the population count) and population spectrum peak; ✓/~ per state; reproduction report with provenance.

*Data:* **real NEST 3.10.0 simulations** of the four example states (A: g = 3, η = 2; B: g = 5, η = 2; C: g = 6, η = 4; D: g = 4.5, η = 0.9), down-scaled to 8 000 E + 2 000 I neurons with C_E = 800 (paper: 10 000 + 2 500, C_E = 1 000), J = 0.1 mV, D = 1.5 ms, 1 s each. Results: A regular and synchronous (CV 0.05, 321/s), C irregular with a fast population oscillation (189 Hz), D low rate with a slow oscillation (23 Hz), B asynchronous but less irregular than in the paper (CV 0.36) — 3 of 4 qualitative matches. **Illustrative:** the publication lookup, the parameter extraction, the state-diagram boundaries and the DOI **[verify]**. The state parameters are from memory of the paper's Fig. 8 **[verify against the paper and the NEST example]**.

New idea from this use case: **reproduction reports** (parameters with source, versions, measured vs. expected) as a standard export of the interface spec, and `find_model` connecting NEST AI to model repositories — candidates for WP0 and WP4.
