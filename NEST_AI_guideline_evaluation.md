# Evaluation: NEST AI plan against the DFG e-Research Technologies guidelines

*2026-11-10 (first version 2026-11-08, commit `4741ee4`) · evaluates [NEST_AI_proposal_plan.md](NEST_AI_proposal_plan.md) v3.4 (commit `b55a0b0`) against [DFG form 12.19](calls/DFG_12-19_eResearch_guidelines.md) and the [call FAQ](calls/DFG_e-Research-Technologien_Call.md); **update 2026-12-10** against plan v3.11 (commit `b015fad`) for the new workflow, see below. The needs analysis, environment analysis, questionnaires and example READMEs were not re-read for this update; their ratings follow the plan and the open-tasks list.*

Rating: ✅ covered · ◐ partly covered / planned but not done · ✗ missing or at risk

## Summary

The technical concept is strong: reuse of existing, applicant-owned software (`nest-codium` and `nestml-codium` prototypes, NEST Server, NEST Desktop; the NESTML Server as source of the compile code), open standards (MCP under the Linux Foundation, OpenAPI for the hosted backends, NEAO, NESTML), a clear architecture and a detailed risk analysis. Real NEST/Elephant data back most figures.

The proposal is **not yet fundable as planned**. Four points carry most of the risk:

1. **Needs analysis is thin** (✗/◐). The DFG calls it *the key element of the rationale*. The only AI-specific evidence is one survey statement.
2. **Programme fit and demarcation are not argued** (✗). Reviewers may assign the project to the DFG programme "Research Software Infrastructures" or see double funding with the NEST Desktop proposal (D1 is still open).
3. **Scope vs. Phase 1, budget and page limit** (◐). The plan has grown to 9 work packages, 10+ new tools, a hosted gateway, HPC jobs, closed loop, a clinical twin and 12 examples, for about 3.5–4 FTE over 3 years and 15 + 10 pages.
4. **No commitments yet** (◐). No letters from EBRAINS, JSC or the NEST Initiative; decisions D1–D9 are open; own contribution is not quantified.

## Changes since 2026-11-10 (update 2026-12-10: new workflow)

Plan v3.11 (commit `b015fad`) with D11 and D12 decided and the new workflow (§0 *Workflow*, [interface concept](NEST_AI_interface_concept.md), [servers doc](NEST_AI_servers.md)): each MCP server sits on a local `<name>-codium` engine (`nest-codium` and `nestml-codium` exist as prototypes, `elephant-codium` is planned); the servers deliver **ingredients, not code** (result, templates, model and use-case references, an MCP prompt, `ui://` component; docs are MCP resources); the LLM agent writes `session.py` and changes it only when the user asks; OpenAPI is kept only for the hosted backends (NEST Server for remote runs, Elephant Server). Only the ratings this touches were re-checked; **the four blockers above are unchanged**.

1. **Reuse (✅, basis changed).** Reuse now rests on the applicants' `nest-codium` and `nestml-codium` prototypes plus NEST Server for remote runs; the NESTML Server is the source of the compile code, not a service (D12). Both prototypes are incomplete (no remote-host test of `nest-codium`, no NEST build in `nestml-codium`): say so as preliminary work, not as finished software.
2. **Scope creep (✗, slightly eased).** The script is written by the agent from templates, so no server needs its own script writer, and JWT validation in a NESTML Server service falls away. New work instead: template and MCP-prompt catalogues per tool (WP0, WP4) and the replay check. Keep the replay check a proof of concept, as before.
3. **Not a purely technical innovation (◐, better).** OpenAPI work is limited to the hosted backends, so less of WP1 reads as maintenance; the new part is the interface model (what servers deliver, agent writes, user confirms), which belongs to the WP0 specification.
4. **Standards and open interfaces (✅).** The spec now also covers resources (templates, use cases), MCP prompts and the ingredients contract; OpenAPI 3.x stays for the hosted backends.
5. **Process chain (✅).** The [workflow figure](figures/nest_ai_mcp_workflow.pdf) shows AI host, LLM agent, MCP clients, three MCP servers and their codium engines; the concept slides follow it (slides 1–8 and 18).
6. **Human control and reproducibility (✅, sharper).** The agent writes from checked templates instead of from memory; the user decides every change to `session.py`; replay without the AI. Open: how the agent is bound to "change only on request" and where the file lives in hosts without file access ([open tasks](NEST_AI_open_tasks.md)).
7. **Success criterion fixed (✓).** "All four MCP servers" now reads "all three MCP servers" (NEST Desktop tools are in `nest-mcp`).
8. **File lengths (✓).** Plan 285 lines, servers doc 213, interface concept 132.

## Changes since 2026-11-08 (update 2026-11-10)

Since the first version the plan gained OAuth-only backend access (v3.3), the session script with replay validation (v3.4), 12 use cases with READMEs, the Senk-notation tools, a needs analysis v3 (survey n = 16, A1–A9) and questionnaires Q1–Q4. The technical concept is stronger. **The four blockers above are unchanged**, and the proof of concept, the pilot, the legal questions and all commitments are still open.

New findings:

1. **Scope creep against Phase 1 (✗).** Token exchange per session (RFC 8693), JWT validation in NEST Server and NESTML Server, a private-network gateway and a session-script writer with replay validation in every server read as an operated service (Phase 2). WP2 now holds three MCP servers, closed loop, HPC jobs and the script writer. Keep a core (WP0, WP1, `nest-mcp` and `nestml-mcp`, NEST Desktop components, WP6); make OAuth token exchange, HPC, closed loop and the script replay proofs of concept.
2. **Milestones overloaded (◐).** MS3 (month 18) combines `nest-mcp`, components, assistant panel, `elephant-mcp`, step-wise interface, `run_closed_loop` and benchmark v1. The gateway "open for courses" (MS4) and the full-scale HuMAM run (MS5) look like Phase 2.
3. **Budget does not match staff (◐).** §6 lists 2 postdocs, 3 doctoral researchers at 65 % and 0.5 RSE (about 4.4 FTE); D6 says 3–4. WP5 is led by JSC, but JSC's share is "0.5 RSE, or own contribution". The staff is smaller than the work list.
4. **Two success criteria are too strong (◐).** "100 % of sessions replay within tolerance" conflicts with NEST's thread and version dependence: state the measured share and a target below 100 %. "0 unsandboxed code executions" cannot be demonstrated: rephrase as "no free code execution path, verified by conformance tests".
5. **Beta base (◐).** `nest-server` is 3.0.0rc1; say whether 3.0 final is expected before submission.
6. **Overlap with the NEST Desktop proposal (✗).** The NESTML editor components and the model builder client (WP3d) are most exposed; D1 must be decided and worded identically in both proposals.
7. **Use cases can read as research aims (◐).** Engram, DBS twin and HuMAM FC stay demonstrations, not objectives; the DBS twin stays an outlook unless the MDR and legal questions are settled.
8. **Plan file length (✓).** The plan was split in v3.6: `NEST_AI_proposal_plan.md` has 383 lines, the NEST Server, NESTML Server and model builder subsections are in `NEST_AI_servers.md` (179 lines).

Counts corrected: 12 use cases (not 8 figures), 19 risks (not 17).

## Requirement by requirement

### Programme and eligibility (12.19 §1–2.1)

| Requirement | Rating | Evidence in the plan | Gap / action |
|---|---|---|---|
| Funding field (§1.2): technologies and tools for processing and analysing scientific information; further development of mature research software; training | ✅ | §0 "How this fits the call"; WP7 training | — |
| Nationwide / supra-regional infrastructure, not for one institution (§1.3) | ✅ | hosted gateway on EBRAINS/JSC, servers usable from any MCP client | Name the user groups outside the applicants (courses, labs) with numbers |
| Phase assignment and phase requirements (§1.3) | ◐ | D2: Phase 1, usage concept, risks, success criteria | Scope contains Phase-2 elements (operated service, HPC route, gateway "open for courses"). Either frame the gateway as a **test service** with a clear prototype evaluation, or argue why parts are already implementation. Fill in X and Y of the success criteria. |
| Not a basic task of the host institution, not a purely technical innovation (§1.3, FAQ) | ◐ | functional extension (AI interface, sessions, components) | OpenAPI descriptions and session handling for NEST Server can look like maintenance. Present them as part of the new functionality (standard interface, WP0), not as stand-alone tasks. |
| Not clearly assignable to another LIS programme, e.g. "Research Software Infrastructures" (§1.3) | ✗ | not addressed | **Add a paragraph:** NEST AI is a cross-tool infrastructure (common interface standard, hosted service, sessions across four tools, integration into EBRAINS), not the maintenance or quality assurance of one research software. Ask the DFG programme officer (FAQ allows consultation with a sketch). |
| Eligibility (§2.1) | ✅ | Trier, FZJ (Helmholtz, eligible), Freiburg, JSC | Check each applicant's employment status and doctorate (form 4.2/5.1) |
| Supported by an institution that safeguards results (§2.2) | ◐ | NEST Initiative, EBRAINS, JSC named | Get written commitments; management declaration (form 12.141) if JSC applies as infrastructure facility |

### Project requirements (12.19 §2.2.1)

| Requirement | Rating | Evidence in the plan | Gap / action |
|---|---|---|---|
| **Needs analysis** (key element) | ◐ (updated 2026-11-11: [needs analysis v3](NEST_AI_needs_analysis.md), survey n = 16; the sample is small and NEST-friendly, and the data weaken the case for hosted access and a provenance viewer) | survey wish for an AI assistant; interviews on NESTML debugging, error messages, Elephant usability; 650+ students in courses | **Highest priority.** Run the AI-specific survey or workshop (plan step 2): which tasks, which AI hosts, acceptance, concerns about AI in research and teaching. Add use frequencies, user numbers and 3–6 letters of support. Use the proof-of-concept pilot (generic LLM vs. LLM + MCP on 5 tasks) as quantitative evidence. |
| Environment analysis, reuse first, dependencies, why existing solutions don't suffice | ◐ | [NEST_AI_environment_analysis.md](NEST_AI_environment_analysis.md); clear gap (no MCP/AI interface for NEST tools) | 25 [verify] items open; search MCP registries and NEST/CNS abstracts; add demarcation to EBRAINS AI plans (Horizon call HORIZON-INFRA-2026-SERV-01-01) and to NFDI |
| Reuse before new development | ✅ | nest-server 3.0, `nest-codium`, `nestml-codium` (with the NESTML Server compile code), FastMCP, MCP SDKs, EBRAINS IAM, academic LLM services | — |
| Acceptance by a research community; joint submission of infrastructure and community | ◐ | D5: researchers + infrastructure partner; Rotter lab use case | Decide D5; secure letters from user groups (courses, labs, NRP, HuMAM team) |
| Technical compatibility, standards, open interfaces, PIDs, licences | ✅ | interface spec (WP0), OpenAPI 3.x, MCP, NEAO, NESTML, RO-Crate, Zenodo DOIs, open licences | Add PIDs for models (EBRAINS KG) and the spec version policy |
| Integration into a plausible process chain | ✅ | workflow figure (codium engines, agent writes `session.py` from server ingredients); NEST Desktop → notebook → HPC path | — |
| Appropriateness of the legal framework | ◐ | MDR, GDPR, research use only (DBS example) | FAQ: legal questions that affect feasibility must be **resolved before submission**. Clarify: data protection of chat content sent to LLM providers, terms of commercial LLMs, licence of AI-generated code/models, MDR status of the clinical example. If not resolvable, keep the clinical twin as an outlook only. |
| Research software: justification of relevance | ◐ | NEST, NESTML, Elephant, NEST Desktop are mature | Collect numbers: citations, downloads, EBRAINS usage, courses |
| Version control, QA, development process, long-term accessibility and maintenance | ◐ | GitHub, CI, conformance tests, AI-specific QA, benchmark | State the development process (releases, code review, who maintains what after the project) |
| Long-term financing after funding (implementation only) | ◐ | Phase 1: usage concept, packages usable locally | State who pays for the hosted gateway and LLM inference after the project (JSC, EBRAINS service portfolio, or end-of-life plan) |

### Project results (12.19 §2.2.2)

| Requirement | Rating | Evidence | Gap / action |
|---|---|---|---|
| Open access, FAIR / FAIR4RS, clear open licences | ✅ | open repos, DOIs, CC BY for spec and material | Name licences per component (GPL for NEST/NESTML parts, MIT for NEST Desktop, CC BY for spec) |
| Metadata for findability | ◐ | provenance, RO-Crate | Describe metadata for exported sessions and models |
| Reusable, transferable to other contexts | ✅ | interface spec usable by other simulators | — |
| Documentation, training material, dissemination during the project | ✅ | WP7, workshops, tutorials | — |

### Form and process (12.19 §2.3–3, Part V, FAQ)

| Requirement | Rating | Evidence | Gap / action |
|---|---|---|---|
| Form 53.35, max. 15 + 10 pages | ◐ | structure in §3 | **No page budget applied yet.** The 12 use cases and detailed tool tables cannot all fit. Plan pages per section and pick 2–3 figures (see below). |
| §4.1 ethics (09/26 form: ethics vote yes/no) | ◐ | listed | Decide yes/no per site for user studies; add AI-specific points (data sent to LLMs, transparency) |
| §4.3 measures for reliability and sustainability | ◐ | sustainability row | Write it out (operation, maintenance, end-of-life) |
| §4.4 formal assurances (two sentences verbatim) | ✅ | in guidelines MD | Copy at writing time |
| §5.9 appropriate own contribution | ◐ | staff shares, JSC hosting, GPU time | Quantify (person months, compute hours); note that project/WP leadership does not count |
| Duration ≤ 3 years | ✅ | 36 months | — |
| Modules: basic module + project-specific workshops | ✅ | mentioned | Budget the workshops |
| Attachments (needs analysis, environment analysis, safeguarding concept, letters) | ◐ | environment analysis draft | Needs analysis report, letters, safeguarding concept still missing |
| Risk analysis (FAQ) | ✅ | 19 risks with mitigations | — |
| Prototype success criteria (FAQ) | ◐ | listed in WP6 | Replace X and Y with numbers after the pilot |
| No "research questions" in infrastructure proposals (FAQ) | ◐ | stated in §2 | **Watch the use cases:** engram formation, DBS twin and HuMAM comparisons can read as research. Present them as *demonstrations of what the infrastructure enables*, not as project aims. Otherwise reviewers may suggest a bridge project. |
| Investment over €10 000, external services: two quotes; IT allowance (FAQ) | ◐ | noted | Decide whether GPU inference is bought, used via KISSKI/Blablador or own contribution |

## Scope vs. resources

| Item | In plan | Recommendation |
|---|---|---|
| Interface spec (WP0), OpenAPI + sessions (WP1), MCP servers (WP2) | core | keep — this is the infrastructure |
| NEST Desktop MCP server, UI components (MCP Apps), assistant panel, NESTML model builder client (WP3) | core | keep, but prioritise: components + model builder first, assistant panel second |
| Hosted gateway (WP5) | core | keep as a **test service** for courses; full operation in Phase 2 |
| Evaluation and benchmark (WP6) | core | keep — it is the Phase 1 success measure |
| HPC jobs, closed loop / NRP / ROS 2 | added late | keep as **proofs of concept** (one milestone each) or move to Phase 2 |
| Clinical digital twin | example | outlook only, unless legal questions are settled |
| Budget ~3.5–4 FTE | §6 | Re-estimate after prioritising; the current list of work is larger than the staff |

## Page budget suggestion (15 pages, parts 1–3)

| Section | Pages | Figures |
|---|---|---|
| 1 Starting point, preliminary work | 2.5 | — |
| 1.1 Needs analysis | 2 | — |
| 1.2 Environment analysis | 1.5 | — |
| 2.2 Objectives + architecture | 2 | workflow figure |
| 2.3 Work programme (WP0–WP8), milestones, Gantt | 5 | one use-case figure (e.g. MCP client with components) |
| 2.4 Diversity | 0.5 | — |
| 3 Bibliography | 1.5 | — |

Other mockups (model builder, Jupyter AI, HuMAM, DBS, robotics, structural plasticity, microcircuit) can go into the attachments or a project website.

## Top actions before writing

1. **Needs analysis:** AI-specific survey or workshop, plus the pilot test. Letters of support.
2. **Demarcation:** settle D1 (NEST Desktop proposal) and write the "why e-Research Technologies, not Research Software Infrastructures" paragraph; consult the DFG programme officer with a 2-page sketch.
3. **Prioritise scope** to fit Phase 1, 3 years and the staff; mark HPC, closed loop and clinical as proofs of concept or outlook.
4. **Commitments:** EBRAINS, JSC, NEST Initiative (operation, hosting, governance of the spec); quantify own contribution.
5. **Legal questions:** LLM data protection and provider terms; MDR status if the clinical example stays.
6. **Resolve the [verify] items** and replace X/Y in the success criteria.
7. **Proof of concept on the new workflow:** one tool that returns ingredients (template, references, MCP prompt, `ui://`), an agent that writes `session.py`, replayed by `nest-codium`.
