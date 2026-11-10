# What is missing: open tasks for the NEST AI proposal

*State 2026-11-09 (commit `2e99654`). Collects the gaps from the [plan](NEST_AI_proposal_plan.md) §7, the [guideline evaluation](NEST_AI_guideline_evaluation.md) and the [needs analysis](NEST_AI_needs_analysis.md) §5–6.*

Priority: **P1** blocks writing or funding · **P2** needed before submission · **P3** improves the proposal.

## Already done

- Plan with architecture, interface concept (WP0), WP0–WP8, milestones, risks, writing schedule
- [Environment analysis](NEST_AI_environment_analysis.md) v1
- [Needs analysis](NEST_AI_needs_analysis.md) v1 with the AI follow-up survey (n = 16) and requirements A1–A8
- [Questionnaires](NEST_AI_questionnaires.md) Q1–Q4
- [Guideline evaluation](NEST_AI_guideline_evaluation.md)
- 2 figures in `figures/` (architecture figure with AI host, MCP clients and MCP servers; model builder) and 12 examples in `examples/<name>/` (each with README, data script, drawing script, figure): MCP client, Jupyter AI, HuMAM, DBS twin, robotics, structural plasticity, microcircuit, Arbor/TVB, cross-simulator benchmark, Brunel 2000 reproduction, spatial activity (+ GIF), Senk notation; most with real NEST 3.10 / Elephant 1.2.1 data, the others labelled illustrative
- Network diagrams in the Senk et al. 2022 notation defined as MCP tools (`render_network_diagram`, `describe_network`)

## 1 Decisions and agreements (co-applicants)

| ✓ | Task | Prio | Who | Where |
|---|---|---|---|---|
| ☐ | Decide **D1**: boundary to the NEST Desktop proposal, same wording in both proposals | P1 | all applicants | plan §1 |
| ☐ | Decide **D5**: consortium, applicants per site, infrastructure partner | P1 | all applicants | plan §1 |
| ☐ | Decide **D2–D4, D6–D9** (phase, dependencies, LLM backend, size, language, session model, home of the spec) | P1 | all applicants | plan §1 |
| ☐ | Letters of support / commitments: EBRAINS, JSC, NEST Initiative (hosting, operation, governance of the spec) | P1 | lead | attachments, §4.3 |
| ☐ | Management declaration (DFG form 12.141) if JSC applies as infrastructure facility | P2 | JSC | attachments |
| ☐ | Quantify own contribution (person months, hosting, compute hours) | P2 | each site | proposal §5.9 |
| ☐ | Legal questions: data protection of chats sent to LLM providers, provider terms, licence of AI-generated code, MDR status of the clinical example | P1 | lead + legal offices | proposal §4.1 |
| ☐ | Ethics vote needed for user studies? (ask each site) | P2 | each site | proposal §4.1, questionnaires |

## 2 Evidence still to collect

| ✓ | Task | Prio | Who | Where |
|---|---|---|---|---|
| ☐ | Recount the AI follow-up survey (N = 15 or 16?) from the raw data in `materials/` | P1 | SSp | needs analysis §6 |
| ☐ | Fill placeholders in Q1 (server, responsible person, data protection officer, deletion date) and run Q1 (target ≥ 60 responses) | P1 | SSp | questionnaires Q1 |
| ☐ | **Build a proof of concept**: minimal `nest-mcp`, `nestml-mcp`, `nest-desktop-mcp` on NEST Server / NESTML Server, connected to one AI host | P1 | developer | plan step 3 |
| ☐ | **Pilot test** (Q2): generic AI vs. AI + proof of concept on 5 tasks; derive X and Y for the success criteria | P1 | SSp + developer | questionnaires Q2, plan WP6 |
| ☐ | Interviews on AI concerns (Q3, 4–6) | P2 | SSp | questionnaires Q3 |
| ☐ | Infrastructure partner questionnaire (Q4) | P2 | lead | questionnaires Q4 |
| ☐ | Usage statistics: EBRAINS NEST Desktop sessions, downloads (NEST, NESTML, Elephant, nest-server), citations | P2 | SSp | needs analysis, relevance |
| ☐ | Resolve 25 **[verify]** items (10 in the plan, 15 in the environment analysis), incl. citations Gallinaro & Rotter, BrainGPT, MCP Apps clients, microcircuit reference rates | P2 | SSp | plan, environment analysis |
| ☐ | Search MCP registries and NEST Conference / CNS abstracts for existing neuroscience MCP tools | P2 | SSp | environment analysis |

## 3 Proposal content

| ✓ | Task | Prio | Who | Where |
|---|---|---|---|---|
| ☐ | Paragraph **"why e-Research Technologies and not Research Software Infrastructures"**; consult the DFG programme officer with a **2-page sketch** | P1 | lead | proposal §1, evaluation |
| ☐ | **Prioritise scope** for Phase 1 and 3 years: core WP0–WP3, gateway as test service, WP6; HPC jobs and closed loop as proofs of concept; clinical twin as outlook | P1 | all applicants | plan §3 |
| ☐ | Budget: person months per WP and site, travel, workshops (module 52.06), compute; re-estimate after prioritising | P1 | each site | plan §6, proposal §6 |
| ☐ | Gantt chart and final milestones | P2 | lead | proposal §2.3 |
| ☐ | **Tool catalogue**: one table of all MCP tools (≈ 20 names used in examples, many not in any WP) — part of the interface concept outline | P2 | SSp | plan step 4b, WP0 |
| ☐ | Page budget (15 + 10 pages); choose 2 figures for the main text, rest to attachments | P2 | lead | evaluation |
| ☐ | Frame use cases (engram, DBS, HuMAM) as demonstrations, not research questions | P2 | lead | proposal §2 |
| ☐ | Replace the microcircuit re-implementation by the original NEST example code; rerun | P3 | SSp | figures |

## 4 Writing (form 53.35 in `template/`)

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
| ☐ | Sample size of the AI survey: N = 15 vs. "13 of 16" | P1 |
| ☐ | State the base (n) of each percentage list | P2 |
| ☐ | Delete duplicated paragraphs (experimental biologists/teachers; first online survey) | P2 |
| ☐ | Typo "enngage"; soften "decisively confirm" | P3 |

## Suggested order

1. Decide D1 and D5 → 2. 2-page sketch to the DFG programme officer → 3. Proof of concept → 4. Run Q1 and the pilot test → 5. Prioritise scope and budget → 6. Write sections 1–2 → 7. Collect letters and write sections 4–6.
