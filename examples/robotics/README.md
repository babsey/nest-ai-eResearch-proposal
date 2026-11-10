# Example with robotics and neuromorphic computing

Part of the NEST AI proposal; summary and consequences for the plan: [NEST_AI_proposal_plan.md](../../NEST_AI_proposal_plan.md#examples).

**Files:** mockup: [SVG](robotics_example.svg) · [PDF for LaTeX](robotics_example.pdf) · [PNG](robotics_example.png); data from [braitenberg_nest.py](braitenberg_nest.py), drawn by [make_robotics_example.py](make_robotics_example.py)

![NEST AI for neurorobotics and neuromorphic deployment](robotics_example.svg)

This takes up the interview wish for integration with the Neurorobotics Platform (NRP) and for neuromorphic and HPC targets:
- **Spiking controller:** a Braitenberg-type vehicle (type 2b): two light sensors drive Poisson inputs, each to the opposite motor population (20 `iaf_psc_alpha` neurons each), plus a bias; wheel speed ∝ motor rate.
- **Closed loop:** a new tool **`nest-mcp.run_closed_loop`** exchanges data with the robot every 20 ms (sensor values in, motor spikes out). The component shows the trajectory, the motor rates and the sensor signals.
- **From simulation to hardware:** the same NESTML model description for several targets: NEST (done), NEST on HPC, SpiNNaker code generation, EBRAINS Neurorobotics Platform, a physical robot via ROS 2.

*Data:* the closed loop is a **real NEST 3.10.0 simulation** (302 steps of 20 ms): the robot starts facing away from the light (−75°), turns and reaches it after 6.0 s; mean motor rates 225 (right) vs. 196 (left) spikes/s steer it to the left. The robot kinematics and light sensors are a simple Python model. **Illustrative:** the deployment states (HPC, SpiNNaker, NRP, ROS 2) and the `generate_target(…, target_platform="SPINNAKER")` call; NESTML has been extended to target SpiNNaker (Linssen et al. 2025), but the exact target name and workflow are **[verify]**.

*Finding for WP1/WP2 (now in the plan: tool table in §0, WP0 "Closed loop and streaming", WP1, WP2, MS3, risks):* changing a `poisson_generator` rate between `nest.Run()` calls inside one `Prepare()/Cleanup()` block had no effect in this test, so each step used `nest.Simulate()` (slower). A closed-loop tool therefore needs a proper **step-wise interface in NEST Server** (set inputs → run Δt → read outputs, without re-preparing) **[verify whether this is a usage issue or a NEST limitation]**; for large set-ups, coupling via the NRP or MUSIC is the alternative.
