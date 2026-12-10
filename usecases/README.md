# Use cases

One folder per use case: `README.md` (what it shows, data and provenance, how to reproduce), data script, drawing script (`make_*.py`), figure (SVG, PDF, PNG). Summary and consequences for the plan: [Use cases](../NEST_AI_proposal_plan.md#use-cases). Run scripts inside the folder with the `.venv-nest` environment (see `CLAUDE.md`).

**Workflow** ([figure](../figures/nest_ai_mcp_workflow.pdf), plan §0 *Workflow*): in every use case the MCP servers return the result and the ingredients for the step (templates, references to models and use cases, an MCP prompt, `ui://` components); the LLM agent in the AI host writes the session script `session.py` from them and changes it only when the user asks. Each use case is also a **reference** the servers can offer as a starting point. The figures are mockups of what the user sees; tool names in them are the proposal's, not the prototype's.

| Folder | Use case |
|---|---|
| [mcp-client-chat](mcp-client-chat/README.md) | MCP client chat: balanced E/I network with NEST Desktop components |
| [jupyter-ai](jupyter-ai/README.md) | Jupyter AI: from session to notebook |
| [humam](humam/README.md) | Human Multi-Area Model, HPC job |
| [dbs-twin](dbs-twin/README.md) | Clinical digital twin for DBS |
| [robotics](robotics/README.md) | Neurorobotics closed loop |
| [structural-plasticity](structural-plasticity/README.md) | Homeostatic structural plasticity engram |
| [microcircuit](microcircuit/README.md) | Potjans & Diesmann microcircuit |
| [multisim](multisim/README.md) | Arbor and TVB (illustrative) |
| [benchmark](benchmark/README.md) | Cross-simulator benchmark (illustrative) |
| [brunel-publication](brunel-publication/README.md) | Brunel 2000 from a publication |
| [spatial-activity](spatial-activity/README.md) | Spatial network with animated activity |
| [network-notation](network-notation/README.md) | Senk et al. 2022 notation |
