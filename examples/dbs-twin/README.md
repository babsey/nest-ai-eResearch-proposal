# Example with a clinical approach: digital twin for deep brain stimulation (DBS)

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#examples).

**Files:** mockup: [SVG](dbs_twin_example.svg) · [PDF for LaTeX](dbs_twin_example.pdf) · [PNG](dbs_twin_example.png); data from [dbs_twin.py](dbs_twin.py) with [stn_gpe_model.py](stn_gpe_model.py), drawn by [make_dbs_twin_example.py](make_dbs_twin_example.py)

![NEST AI clinical digital twin – Parkinson's disease and DBS (research illustration)](dbs_twin_example.svg)

This takes up the clinical and industrial perspective from the needs analysis (validated models for devices such as cochlear implants or TMS) and shows how NEST AI could support **patient-specific models** in clinical research:
- **Twin model:** a basal ganglia loop (cortex → STN ⇄ GPe ← striatum) in which increased striatal inhibition of GPe produces Parkinsonian beta oscillations, the mechanism studied with NEST by Kumar et al. (2011); a DBS pulse train acts on STN.
- **Calibration:** the disease parameter (striatal input) is fitted so that the model's beta peak matches the patient's STN-LFP spectrum (`elephant-mcp.welch_psd`).
- **DBS settings in silico:** a sweep of frequency × amplitude shows where beta is suppressed and where the network is over-activated (side-effect proxy). The AI marks a candidate setting and prepares a report with provenance **for review by the treating clinician**.

*Data:* real **NEST 3.10.0** simulations (toy model: 200 STN and 400 GPe `iaf_psc_delta` neurons, fixed in-degree 30, delays 6/3 ms, Poisson inputs; 4 calibration runs and 30 DBS runs) with **Elephant 1.2.1** `welch_psd` on the population rate. Results: calibration selects striatal input 3000/s (beta peak 18 Hz, beta fraction 0.41 without DBS); 130 Hz suppresses beta from 20 mV pulse amplitude on (beta 0.04, GPe 65/s); 180 Hz or 90 Hz suppress beta at lower amplitude but drive GPe to 90–180/s. **The patient spectrum is synthetic** (1/f background plus an 18 Hz peak), the model is a deliberately simple toy (beta suppression here works by entrainment and is not a validated DBS mechanism), and the patient ID is invented.

*Regulatory and ethical points for the proposal* (sections 4.1 and 2.4): the twin is **research software, not a medical device**; software that supports diagnosis or therapy decisions can fall under the EU Medical Device Regulation (MDR), so NEST AI states its intended use as research and teaching only. Patient data stay pseudonymised and under GDPR, ideally processed in a secure environment (e.g. EBRAINS Health Data Cloud) **[verify name/status]**; clinical use would need an ethics vote and a separate validation study. The AI is instructed never to give treatment recommendations, only model predictions for clinicians.
