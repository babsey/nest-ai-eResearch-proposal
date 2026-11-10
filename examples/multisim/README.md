# Example with other simulators: Arbor and TVB

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#examples).

**Files:** mockup: [SVG](multisim_example.svg) · [PDF for LaTeX](multisim_example.pdf) · [PNG](multisim_example.png); drawn by [make_multisim_example.py](make_multisim_example.py)

![NEST AI interface applied to Arbor and TVB – multi-scale study (illustrative)](multisim_example.svg)

The interface specification (WP0) is not tied to NEST. Other EBRAINS simulators can join by implementing the same tools, schemas, sessions, error format and provenance:
- **TVB** (The Virtual Brain): whole-brain neural mass models (here 68 regions) via a proposed `tvb-mcp`.
- **NEST**: one region (V1) as a spiking E/I network via `nest-mcp`.
- **Arbor**: a morphologically detailed pyramidal cell receiving NEST spikes via a proposed `arbor-mcp`.
- A **coupling tool** (generalising `run_closed_loop`) synchronises the time steps; the AI host uses the same tool names for all three.

Components: the multi-scale model graph, activity at three scales on one time axis, and a table of which spec tools each adapter would provide.

*Data:* **all plots are illustrative** (synthetic, seeded); `tvb-mcp` and `arbor-mcp` do not exist yet. The scenario builds on existing EBRAINS multi-scale co-simulation work (TVB–NEST, Arbor–NEST) **[verify references and current status]**. In the proposal this belongs to **WP0 governance (D9) and dissemination**: the spec is offered to other simulator communities; implementing `tvb-mcp` or `arbor-mcp` is out of scope for Phase 1 unless a partner joins.
