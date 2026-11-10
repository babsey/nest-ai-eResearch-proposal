# Example: spatial network with animated spike activity

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#examples).

**Files:** mockup: [SVG](spatial_example.svg) · [PDF for LaTeX](spatial_example.pdf) · [PNG](spatial_example.png) · **animation: [GIF](spatial_activity.gif)**; data from [spatial_waves.py](spatial_waves.py), animation by [make_spatial_gif.py](make_spatial_gif.py), key frames by [make_spatial_frames.py](make_spatial_frames.py), mockup by [make_spatial_example.py](make_spatial_example.py)

![NEST AI spatial network with animated spike activity](spatial_example.svg)

A new NEST Desktop component **`ui://nest-desktop/spatial-activity`** plays spike activity on the neuron positions (play, scrub, export as GIF/MP4), in NEST Desktop and inside MCP clients.
- **Spatial network:** 2D sheet on a torus, E and I layers, Gaussian distance-dependent connectivity (local excitation, wider inhibition), distance-dependent delays, central stimulus.
- **Spatial spike activity:** animation in the client; six key frames in the static figure.
- **Activity in space and time:** spikes per 5 ms and a distance-from-stimulus vs. time density, computed from spikes with positions.

*Data:* real **NEST 3.10.0** simulation with the spatial module: 3 600 E (60×60) + 900 I (30×30) `iaf_psc_delta` on a torus, connection probability 0.5 × Gaussian (E σ = 0.05, I σ = 0.12), E–E weight 2.5 mV, delay 1 ms + 40 ms × distance, Poisson stimulus to 44 central neurons 100–130 ms, 400 ms simulated. Result: the stimulus starts a **self-sustained activity bump** at the centre; later a **second bump** forms and moves through the sheet (mean distance of active neurons 0.10 → 0.29). Not a ring wave, as first expected: weaker excitation (2.0 mV) does not propagate, stronger (≥ 2.8 mV) makes the whole sheet active. The AI's follow-up suggestion (asymmetric connectivity → directed moving bumps, i.e. spatiotemporal sequences) links to the applicants' own work on spatiotemporal sequences in spatial networks **[cite]**.
