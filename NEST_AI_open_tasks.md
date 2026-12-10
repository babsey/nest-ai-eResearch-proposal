# What is missing: open tasks for the NEST AI proposal

*State 2026-12-10 (plan v3.11, new workflow). Collects the gaps from the [plan](NEST_AI_proposal_plan.md) §7, the [guideline evaluation](NEST_AI_guideline_evaluation.md) and the [needs analysis](NEST_AI_needs_analysis.md) §5–6.*

Priority: **P1** blocks writing or funding · **P2** needed before submission · **P3** improves the proposal.

## Already done

- Plan with architecture, interface concept (WP0), WP0–WP8, milestones, risks, writing schedule
- [Environment analysis](NEST_AI_environment_analysis.md) v1
- [Needs analysis](NEST_AI_needs_analysis.md) v3 with Survey 932288 (n = 16, recomputed from `survey/materials/results-survey932288_counts.csv`) and requirements A1–A9
- [Questionnaires](NEST_AI_questionnaires.md) Q1–Q4
- [Guideline evaluation](NEST_AI_guideline_evaluation.md)
- 1 architecture figure in `figures/` (AI host with LLM agent and MCP clients, three MCP servers with `<name>-codium` engine boxes, Prompts line on `nest-mcp`; D11 decided as option C, the `nest-codium` / NEST Server connection still open), one AI app in `ai-apps/` (NESTML model builder) and 12 use cases in `usecases/<name>/` (each with README, data script, drawing script, figure): MCP client, Jupyter AI, HuMAM, DBS twin, robotics, structural plasticity, microcircuit, Arbor/TVB, cross-simulator benchmark, Brunel 2000 reproduction, spatial activity (+ GIF), Senk notation; most with real NEST 3.10 / Elephant 1.2.1 data, the others labelled illustrative
- Plan split under the 400-line limit: [NEST_AI_servers.md](NEST_AI_servers.md) holds the NEST Server, NESTML Server and model builder client subsections
- Prototypes in `../../prototypes/`: `nest-mcp-server_v1`, `nest-mcp-app-wrapper_v1`, `nest-codium-workspace`, `nestml-codium-workspace`; role of `nest-codium` set in plan **D11** (backend of `nest-mcp`, decided 2026-12-02); role of `nestml-codium` set in **D12** (engine of `nestml-mcp`, decided 2026-12-09, plan v3.10; the compile step goes into `nestml-codium`); needs and environment analysis and plan re-evaluated against it (2026-12-02)
- Concept slides: plan and exported PDF in `slides/` (tracked); slides 1–8 and 18 follow the new workflow in deck and PDF, page 6 carries the current workflow figure (2026-12-10)
- **New workflow** written into plan v3.11 (§0 *Workflow*), the [interface concept](NEST_AI_interface_concept.md) and the [servers doc](NEST_AI_servers.md) (2026-12-10): each MCP server sits on a local `<name>-codium` engine and delivers ingredients, not code (result, templates, model and use-case references, an MCP prompt, `ui://` component; docs are MCP resources); the LLM agent writes `session.py` and changes it only when the user asks; OpenAPI only for hosted backends
- NEST Desktop app figures: single Simulate button, status bar with login, backends and session; E → I indegree 200 vs 800 documented in the README
- Network diagrams in the Senk et al. 2022 notation defined as MCP tools (`render_network_diagram`, `describe_network`)

## 1 Decisions and agreements (co-applicants)

| ✓ | Task | Prio | Who | Where |
|---|---|---|---|---|
| ☐ | Decide **D1**: boundary to the NEST Desktop proposal, same wording in both proposals | P1 | all applicants | plan §1 |
| ☐ | Decide **D5**: consortium, applicants per site, infrastructure partner | P1 | all applicants | plan §1 |
| ☐ | Decide **D2–D4, D6–D9** (phase, dependencies, LLM backend, size, language, session model, home of the spec); decide **D11** (role of `nest-codium`) together with D8, before spec v0.1 | P1 | all applicants | plan §1 |
| ☐ | Letters of support / commitments: EBRAINS, JSC, NEST Initiative (hosting, operation, governance of the spec) | P1 | lead | attachments, §4.3 |
| ☐ | Management declaration (DFG form 12.141) if JSC applies as infrastructure facility | P2 | JSC | attachments |
| ☐ | Quantify own contribution (person months, hosting, compute hours) | P2 | each site | proposal §5.9 |
| ☐ | Legal questions: data protection of chats sent to LLM providers, provider terms, licence of AI-generated code, MDR status of the clinical example | P1 | lead + legal offices | proposal §4.1 |
| ☐ | Ethics vote needed for user studies? (ask each site) | P2 | each site | proposal §4.1, questionnaires |

## 2 Evidence still to collect

| ✓ | Task | Prio | Who | Where |
|---|---|---|---|---|
| ✓ | Recount the survey: n = 16 per `results-survey932288_counts.csv` (v2 used the 15-record export); numbers recomputed in needs analysis v3 | P1 | SSp | needs analysis §6 |
| ☐ | Confirm whether E2 (12 responses) is a separate earlier wave or part of Survey 932288; correct the same numbers in the NEST Desktop proposal | P1 | SSp | needs analysis §1, §6 |
| ☐ | Decide on a `profile_simulation` tool (performance profiling wanted by 9 of 16) and re-weigh priorities: network building and parameter exploration before the NESTML builder; hosted gateway and provenance viewer have little stated demand | P2 | all applicants | needs analysis §2.5, §4 |
| ☐ | Slides plan (`slides/…slides_plan.md`, tracked): numbers already n = 16, but check them against v3 (75 %, 56 %, 44 %; the plan says 69 % code generation, 54 % debugging, v3 says 9 and 7 of 16) and remove the note "still to be confirmed" | P3 | SSp | slides |
| ☐ | Fill placeholders in Q1 (server, responsible person, data protection officer, deletion date) and run Q1 (target ≥ 60 responses) | P1 | SSp | questionnaires Q1 |
| ☐ | **Proof of concept**: prototypes exist (`nest-mcp-server_v1`, `nest-codium-workspace`); still to do: pick the one for the pilot (D11), align tools with `create_network`, `simulate`, `get_activity`, let each tool result deliver the ingredients (templates, references, MCP prompt, `ui://` component) instead of code so the agent writes `session.py`, connect to one AI host | P1 | developer | plan step 3, D11 |
| ☐ | **Pilot test** (Q2): generic AI vs. AI + proof of concept on 5 tasks; derive X and Y for the success criteria | P1 | SSp + developer | questionnaires Q2, plan WP6 |
| ☐ | Interviews on AI concerns (Q3, 4–6) | P2 | SSp | questionnaires Q3 |
| ☐ | Infrastructure partner questionnaire (Q4) | P2 | lead | questionnaires Q4 |
| ☐ | Usage statistics: EBRAINS NEST Desktop sessions, downloads (NEST, NESTML, Elephant, nest-server), citations | P2 | SSp | needs analysis, relevance |
| ☐ | Resolve 15 **[verify]** markers (3 in the plan, 12 in the environment analysis; recounted 2026-12-02), incl. citations Gallinaro & Rotter, BrainGPT, MCP Apps clients, microcircuit reference rates | P2 | SSp | plan, environment analysis |
| ☐ | Search MCP registries and NEST Conference / CNS abstracts for existing neuroscience MCP tools | P2 | SSp | environment analysis |

## 3 Proposal content

| ✓ | Task | Prio | Who | Where |
|---|---|---|---|---|
| ☐ | Paragraph **"why e-Research Technologies and not Research Software Infrastructures"**; consult the DFG programme officer with a **2-page sketch** | P1 | lead | proposal §1, evaluation |
| ☐ | **Prioritise scope** for Phase 1 and 3 years: core WP0–WP3, gateway as test service, WP6; HPC jobs and closed loop as proofs of concept; clinical twin as outlook | P1 | all applicants | plan §3 |
| ☐ | Budget: person months per WP and site, travel, workshops (module 52.06), compute; re-estimate after prioritising | P1 | each site | plan §6, proposal §6 |
| ☐ | Gantt chart and final milestones | P2 | lead | proposal §2.3 |
| ☐ | **Tool catalogue**: one table of all MCP tools (≈ 20 names used in examples, many not in any WP) with the **templates, resources and MCP prompts** each tool returns (prompt names so far: `balanced_ei_network`, `stdp_synapse`, `explain_raster`) — part of the interface concept outline | P2 | SSp | plan step 4b, WP0 |
| ☐ | Session-script open points: how the agent is bound to "change `session.py` only on request" (host instruction or MCP prompt plus replay check), where the file lives in hosts without file access (e.g. Claude Desktop), how closed-loop sessions are logged | P2 | SSp | interface concept, plan risks |
| ☐ | Page budget (15 + 10 pages); choose 2 figures for the main text, rest to attachments | P2 | lead | evaluation |
| ☐ | Frame use cases (engram, DBS, HuMAM) as demonstrations, not research questions | P2 | lead | proposal §2 |
| ☐ | Move OAuth token exchange, JWT validation in the backend servers, the script replay validation, HPC and closed loop to proofs of concept or Phase 2; rebalance MS3–MS5 (MS3 is overloaded; gateway "open for courses" and full-scale HuMAM look like Phase 2) | P1 | all applicants | plan §3, evaluation 2026-11-10 |
| ☐ | Reconcile staff and budget: §6 sums to about 4.4 FTE, D6 says 3–4; JSC leads WP5 but offers only 0.5 RSE or own contribution | P1 | all applicants | plan §6, D6 |
| ☐ | Reword success criteria: replay share with a target below 100 % and stated tolerance; "no free code execution path, verified by conformance tests" instead of "0 unsandboxed executions" | P2 | SSp | plan WP6 |
| ☐ | **Re-read for the 2026-12-02 correction** (`nest-codium` is the backend of `nest-mcp`; NEST Server runs simulations on a remote machine): risk table (two rows adjusted; WP1, WP5, D3 and D8 done for option C on 2026-12-02), servers.md OAuth and NESTML module-install sections, needs analysis A2 and milestones MS1–MS3 (all done 2026-12-02), slides plan (pages 15–16 done); **open question, keep open:** the connection between `nest-codium` and NEST Server is unclear; first evaluate `nest-codium` on a remote machine: [first evaluation](NEST_AI_nest_codium_remote_evaluation.md) done by code reading and a loopback test (HTTP works, no auth, app.html over 1 MiB); **option C chosen (both paths, per run)**; still to do: test on a real remote host, design the runner backend for NEST Server, then map the tools | P1 | SSp | plan D11, `NEST_AI_servers.md` |
| ☐ | Clarify whether `nest-server` 3.0 final comes before submission (now 3.0.0rc1) | P2 | SSp | plan §7 |
| ☐ | Replace the microcircuit re-implementation by the original NEST example code; rerun | P3 | SSp | figures |
| ✓ | Redraw `figures/nest_ai_mcp_workflow`: three MCP servers with `<name>-codium` engine boxes, NEST Desktop tools in `nest-mcp` (done 2026-12-02, e1e0256) | P2 | SSp | figures, plan §0 |
| ☐ | NEST Desktop app figure: the README documents that the E → I row shows indegree 200 while the run, code editor and model tree use 800; still decide: relabel to 800 (simplest) or keep as specified (200 gave a bursting state, E 173/s) | P2 | SSp | `ai-apps/nest-desktop-app` |
| ☐ | Confirm proposed component names `activity-stats`, `code-editor`, and which server computes the activity statistics in the NEST-only student environment; decide D10 (chat or no chat in courses) | P3 | lead | plan §0, D10 |

## 4 Writing (form 53.35 in `latex_template/`)

| ✓ | Section | Prio | Status |
|---|---|---|---|
| ☐ | Title, summary (DE/EN), keywords | P1 | not started |
| ☐ | 1 Starting point and preliminary work | P1 | not started (reuse NEST Desktop draft + proof of concept) |
| ☐ | 1.1 Needs analysis | P1 | draft text in needs analysis §7 |
| ☐ | 1.2 Environment analysis | P1 | content in environment analysis |
| ☐ | 2.1–2.3 Duration, objectives, work programme | P1 | content in plan §3 |
| ☐ | 2.4 Sex, gender and diversity | P2 | not started |
| ☐ | 3 Bibliography (max. 10 own works highlighted) | P2 | not started |
| ☐ | 4.1 Ethics (09/26 form: ethics vote yes/no) | P2 | points in plan §2 |
| ☐ | 4.2 Employment status | P2 | not started |
| ☐ | 4.3 Measures for results and sustainability | P2 | points in plan §2 |
| ☐ | 4.4 Formal assurances (two sentences verbatim) | P2 | text in guidelines |
| ☐ | 5 People, cooperations, other submissions, own contribution | P2 | not started |
| ☐ | 6 Requested funds | P1 | sketch in plan §6 |
| ☐ | CVs (form 53.200) | P2 | not started |
| ☐ | Attachments: needs analysis, environment analysis, safeguarding concept, letters | P2 | two drafts |
| ☐ | Submission via elan | P2 | — |

## 5 Fixes in the NEST Desktop draft (`materials/…/part_one.tex`)

| ✓ | Fix | Prio |
|---|---|---|
| ☐ | Replace the survey numbers by those of needs analysis v3 (n = 16; same base as the "13 of 16" figures) | P1 |
| ☐ | State the base (n) of each percentage list | P2 |
| ☐ | Delete duplicated paragraphs (experimental biologists/teachers; first online survey) | P2 |
| ☐ | Typo "enngage"; soften "decisively confirm" | P3 |

## Suggested order

1. Decide D1 and D5 → 2. 2-page sketch to the DFG programme officer → 3. Proof of concept → 4. Run Q1 and the pilot test → 5. Prioritise scope and budget → 6. Write sections 1–2 → 7. Collect letters and write sections 4–6.
