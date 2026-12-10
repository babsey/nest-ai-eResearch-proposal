# Questionnaires for the NEST AI needs analysis

*Draft v1.1, 2026-12-10 (v1.1: D2, Q2, Q3 and Q4 follow the new workflow of plan v3.11: the MCP servers deliver templates, references and prompts, the AI writes the script; v1: 2026-11-08). Feeds [NEST_AI_needs_analysis.md](NEST_AI_needs_analysis.md) §5 (remaining data collection). Language: English (a German version can be added for national channels).*

| Instrument | Target group | Format | Length | Feeds |
|---|---|---|---|---|
| **Q1** Main survey "AI-assisted modelling with NEST" | researchers, teachers, students using simulators | online (LimeSurvey), anonymous | ~10 min, 36 items (incl. consent; section H only for teachers) | A1–A8, legal section, relevance |
| **Q2** Pilot test feedback | participants of the pilot test (generic AI vs. AI + NEST AI) | form after each task + SUS at the end | ~5 min per task + 3 min | E6, success criteria X/Y, A2–A5 |
| **Q3** Interview guide "AI concerns" | 4–6 users from different groups | semi-structured, video call | 30 min | A3, A6, legal section, teaching |
| **Q4** Infrastructure partner questionnaire | EBRAINS, JSC, university computing centres, LLM service providers | written, named | ~15 min | WP5, sustainability (§4.3), own contribution (§5.9), letters |

Codes: `SC` single choice · `MC` multiple choice · `L5`/`L7` Likert scale (5 or 7 points) · `MX` matrix · `N` number · `T` short text · `LT` long text · `*` mandatory.

---

## Q1 · Main survey: "AI-assisted modelling with NEST"

### Welcome and consent (page 0)

> **AI-assisted modelling in computational neuroscience**
>
> We are preparing a project that connects the simulation tools NEST, NESTML, Elephant and NEST Desktop to AI assistants (such as ChatGPT, Claude or Jupyter AI) through standard, validated interfaces. This survey helps us understand how you already use AI, what you would need, and what concerns you have. It takes about 10 minutes.
>
> **Data protection.** Participation is voluntary and anonymous. We do not collect names, e-mail or IP addresses with your answers. Answers are stored on [server, e.g. LimeSurvey of University of Trier] and only reported in aggregated form (e.g. percentages); raw data are not published. You can stop at any time; incomplete answers are only used for the questions you answered. Responsible: [name, institution, e-mail]. Data protection officer: [contact]. Legal basis: consent, Art. 6(1)(a) GDPR. Data are deleted at the latest [date, e.g. 12 months after project decision].

| Code | Question | Type | Options / notes |
|---|---|---|---|
| X0* | I have read the information above and agree to take part. | SC | Yes, I agree · No (→ end) |

### A · Background

| Code | Question | Type | Options / notes |
|---|---|---|---|
| A1* | What is your main role? | SC | Bachelor/Master student · PhD student · Postdoc · Group leader/professor · Research software engineer · Lecturer/teacher (main role) · Industry/clinical · Other (T) |
| A2* | How long have you been working in neuroscience or a related field? | SC | < 1 year · 1–3 years · 3–5 years · > 5 years |
| A3 | Which field describes your work best? | MC | Computational/theoretical neuroscience · Experimental neuroscience · Neuro-engineering/neurotechnology · Neuromorphic computing/robotics · Clinical research · Teaching · Other (T) |
| A4* | How often do you use the following tools? | MX × SC | Rows: NEST · NESTML · Elephant · NEST Desktop · NEURON · Brian · Other simulator (T). Columns: Never · Tried once · Occasionally · Regularly |
| A5 | Do you teach courses that use simulation tools? | SC | Yes → section H · No |

### B · Current use of AI

| Code | Question | Type | Options / notes |
|---|---|---|---|
| B1* | How often do you use AI assistants (large language models) in your scientific work? | SC | Never (→ B5) · Rarely · Occasionally (monthly) · Regularly (weekly or more) |
| B2 | Which AI tools do you use? | MC | ChatGPT · Claude (web/desktop) · Claude Code · OpenAI Codex · GitHub Copilot / VS Code · Jupyter AI · Gemini · Local/open models (e.g. Llama, Qwen) · Academic services (e.g. Blablador, KISSKI/GWDG Chat AI) · Other (T) |
| B3 | What do you use them for? | MC | Writing simulation code (PyNEST, Brian, …) · Writing NESTML/neuron models · Analysis code · Debugging · Explaining papers/concepts · Writing text · Teaching material · Other (T) |
| B4 | Have you experienced these problems with AI-generated simulation or analysis code? | MX × SC | Rows: wrong or invented functions/parameters · outdated API versions · code runs but the model is wrong · units or numerics wrong · hard to check what the code does · results not reproducible. Columns: Never · Sometimes · Often |
| B5 | If you do not use AI: why not? | MC | No need · Results not reliable · Data protection / institutional rules · Cost · Don't know how · Other (T) |

### C · Which tasks should an AI assistant support?

| Code | Question | Type | Options / notes |
|---|---|---|---|
| C1* | How useful would an AI assistant be for these tasks, if it worked directly with NEST, NESTML and Elephant? | MX × L5 | Rows (→ requirement): build a network from a description (A1) · suggest parameters and stimulation protocols (A1) · write or modify a NESTML neuron/synapse model (A4) · check NESTML and explain errors (A2, A4) · run simulations and parameter scans (A2, A7) · choose and run Elephant analyses (A5) · explain results and plots (A3) · document the experiment automatically (A6) · submit large simulations to HPC (A7) · couple simulation to a robot/other simulator (A7) · find a suitable published model (A8). Scale: Not useful (1) … Very useful (5) · Don't know |
| C2 | Which ONE task would save you the most time? | SC | same list as C1 |
| C3 | Is there a task we have not listed? | T | |

### D · Verification and trust

| Code | Question | Type | Options / notes |
|---|---|---|---|
| D1* | How do you currently check that simulation code (yours or AI-generated) does what you intend? | MC | Read the code · Plot the network/connectivity · Plot activity and compare with expectations · Unit tests · Compare with a reference model · Ask a colleague · I rarely check · Other (T) |
| D2* | How important would these features be for you to trust AI-assisted results? | MX × L5 | Rows: AI changes shown in a graphical network view (A3) · every AI change can be undone (A3) · AI only uses validated tools, no free code (A2) · structured error messages (A2) · automatic provenance record (A6) · export of the full script/model (A6) · the AI writes code from checked templates and instructions supplied by the tools, not from memory (A2, A8) · the AI changes the script only when you ask (A3) · the AI cites documentation/sources (A8). Scale: Not important (1) … Essential (5) |
| D3* | How much should the AI do on its own? | SC | Only suggest; I do everything · Prepare changes; I confirm each one · Act on its own for small steps, ask for large ones · Act on its own; I check the result |
| D4 | Would AI-assisted modelling change how you or your students learn modelling? | L5 + T | Mostly harmful (1) … Mostly helpful (5), comment |

### E · Where and how would you use it?

| Code | Question | Type | Options / notes |
|---|---|---|---|
| E1* | In which environment would you most like to use such an assistant? | MC (max 2) | NEST Desktop (graphical) · Jupyter / EBRAINS Lab · IDE (VS Code etc.) · Chat app (ChatGPT, Claude Desktop) · Command-line agent (Claude Code, Codex) · Other (T) |
| E2* | How would you prefer to run the tools? | SC | Hosted online, no installation · Locally on my computer · On my institute's server/cluster · No preference |
| E3 | Would you log in with an EBRAINS or institutional account to use a hosted service? | SC | Yes · Only institutional · No · Don't know |
| E4 | Interactive results inside the chat (network graph, raster plot) instead of text only would be … | L5 | Not useful (1) … Very useful (5) |

### F · Data and privacy

| Code | Question | Type | Options / notes |
|---|---|---|---|
| F1* | Which content would you allow to be sent to an AI service? | MX × SC | Rows: model and simulation code · simulation results · unpublished models/ideas · experimental data · patient/clinical data. Columns: Commercial provider OK · Only academic/EU-hosted · Only local · Never |
| F2 | Does your institution restrict the use of AI services? | SC | No · Some restrictions · Strict restrictions/ban · Don't know |
| F3 | Would you prefer an open model hosted by a German/EU academic service (e.g. Helmholtz Blablador, GWDG/KISSKI) even if it is somewhat less capable? | L5 | Strongly prefer commercial (1) … Strongly prefer academic/open (5) |

### G · Scale and infrastructure

| Code | Question | Type | Options / notes |
|---|---|---|---|
| G1 | Typical size of the networks you simulate | SC | < 1 000 · 1 000–10 000 · 10 000–100 000 · 100 000–1 M · > 1 M neurons · I don't simulate networks |
| G2 | Do you have access to HPC resources? | SC | Yes, regularly · Yes, occasionally · No, but I need it · No need |
| G3 | How many hours per week do you spend on setting up, installing or debugging simulation tools (not on science)? | N | 0–40 |

### H · Teaching (only if A5 = Yes)

| Code | Question | Type | Options / notes |
|---|---|---|---|
| H1 | Course formats | MC | Lecture · Lab course/practical · Seminar · Summer school/workshop · Theses supervision |
| H2 | Number of students per year using simulation tools in your courses | N | |
| H3 | Are students allowed to use AI assistants in your courses? | SC | Yes, freely · Yes, with rules · No · Not decided |
| H4 | What would help you most in teaching? | MC | Installation-free tools · AI tutor that explains, not solves · Ready-made exercises · Automatic checking of student models · Overview of what the AI did (provenance) · Other (T) |

### I · Final questions

| Code | Question | Type | Options / notes |
|---|---|---|---|
| I1 | Overall, how interested are you in an AI-assisted platform for prototyping, running, analysing and validating simulations? | L7 | Not at all (1) … Extremely (7) — same wording as the 2026 follow-up survey, for comparison |
| I2 | What is your biggest concern about AI-assisted modelling? | LT | |
| I3 | Any other comments? | LT | |
| I4 | Would you like to (a) test a prototype, (b) take part in a 30-minute interview, (c) support the proposal with a letter? | MC | (a) · (b) · (c) · none. *If any: link to a **separate** contact form, so contact data are not linked to the answers.* |

---

## Q2 · Pilot test feedback form

**Setting.** Each participant solves the same tasks twice: with a generic AI assistant (condition G) and with the AI assistant connected to the NEST AI proof-of-concept MCP servers (condition N: the servers return templates, references, a prompt and UI components with each result, and the assistant writes `session.py`). Order is balanced (half start with G). The observer records time and outcome; the participant fills in the form after each task.

**Tasks** (same as the benchmark in the plan):
1. Build a balanced E/I network (400 E, 100 I), simulate 1 s, show a raster plot.
2. Write an STDP synapse (or adaptive neuron) in NESTML and test it.
3. Compute pairwise spike correlations with Elephant and report the mean.
4. Find and fix a planted parameter error in a given network (e.g. wrong sign of an inhibitory weight).
5. Hand over the full simulation as a script that runs without the AI (condition N: the `session.py` the assistant wrote; condition G: an export).

### After each task (participant)

| Code | Question | Type |
|---|---|---|
| P1 | Did you complete the task? | SC: yes · partly · no |
| P2 | How confident are you that the result is correct? | L5 (not at all … completely) |
| P3 | How easy was it to check what the AI did? | L5 (very hard … very easy) |
| P4 | How much did you have to correct or re-prompt the AI? | SC: not at all · once · 2–3 times · more |
| P5 | What was the most difficult moment? | T |

### Observer record (per task and condition)

| Code | Measure | Type |
|---|---|---|
| O1 | Time to a valid result (min) | N |
| O2 | Output valid? (runs; model matches the task; checked by the observer) | SC: valid · runs but wrong · does not run |
| O3 | Number of AI tool calls / prompts | N |
| O4 | Errors introduced by the AI (wrong function, parameter, unit) | N + T |
| O5 | Script changes the AI made without being asked (condition N: changes to `session.py`) | N + T |

### At the end (participant)

**System Usability Scale (SUS)** for condition N, standard 10 items, 5-point agreement scale (strongly disagree … strongly agree):
1. I think that I would like to use this system frequently.
2. I found the system unnecessarily complex.
3. I thought the system was easy to use.
4. I think that I would need the support of a technical person to be able to use this system.
5. I found the various functions in this system were well integrated.
6. I thought there was too much inconsistency in this system.
7. I would imagine that most people would learn to use this system very quickly.
8. I found the system very cumbersome to use.
9. I felt very confident using the system.
10. I needed to learn a lot of things before I could get going with this system.

| Code | Question | Type |
|---|---|---|
| P6 | Which condition would you use for your own work? | SC: generic AI · AI + NEST AI · neither |
| P7 | What should be improved first? | LT |

**Analysis:** completion rate and valid outputs per condition (→ success criterion X), time to valid result (→ Y), confidence and checkability (P2, P3), unrequested script changes (O5; plan risk "agent changes `session.py` without being asked"), SUS score (target ≥ 70). With 6–10 participants, report descriptive statistics and paired differences; no significance claims.

---

## Q3 · Interview guide "AI concerns" (30 min)

*Before:* send the consent text (as in Q1, plus audio recording only with explicit consent; transcripts pseudonymised). Choose 4–6 interviewees covering: student/teacher, model developer, analyst/experimentalist, large-scale/HPC user, clinical or industrial user.

1. **Warm-up (3 min).** Your role and the simulations you work with.
2. **Current practice (5 min).** Do you or your students use AI for modelling? Show me a recent example. What went well, what went wrong?
3. **Verification (7 min).** How do you know an AI-generated model is correct? What would you need to see? *Show the [chat example](usecases/mcp-client-chat/nest_ai_chat.svg), the [NESTML model builder](ai-apps/nestml-model-builder/nestml_model_builder.svg) mockups and the [workflow](figures/nest_ai_mcp_workflow.pdf):* would this help you check the result? Would you read and trust a script the AI writes from the tools' templates, and keep it as your record? What is missing?
4. **Autonomy and responsibility (5 min).** How much should the AI do on its own? Who is responsible for an error in an AI-built model in a publication?
5. **Data and privacy (4 min).** What may leave your computer or institute? Which AI services are allowed for you? Would you accept an academic open model?
6. **Teaching (if relevant, 3 min).** Should students use AI when they learn modelling? How should a tool support learning rather than replace it?
7. **Wrap-up (3 min).** If you could change one thing about how you build models today, what would it be? Would you test a prototype or write a letter of support?

*Analysis:* thematic coding along A2, A3, A6, A8, legal concerns and teaching; report themes with anonymised quotes.

---

## Q4 · Infrastructure partner questionnaire

*Named, written; to EBRAINS (service operations), JSC, university computing centres, academic LLM services (Blablador, KISSKI). Answers feed WP5, proposal §4.3 (sustainability), §5.9 (own contribution) and letters of support.*

| Code | Question | Type |
|---|---|---|
| R1 | Can you host containerised services (MCP gateway, one NEST workspace per session with `nest-codium` and `nestml-codium`, NEST Server for remote runs) for the project? Expected capacity (concurrent sessions, CPU/RAM per session)? | LT |
| R2 | Which authentication can services use (EBRAINS IAM, Helmholtz AAI, institutional SSO)? Can an OAuth client be registered for the project? | LT |
| R3 | Can users submit NEST jobs to your HPC systems through a service on their behalf? Under which allocation/budget model? | LT |
| R4 | Can the project use your LLM inference service (models, rate limits, API access for a service account, data protection terms, costs)? | LT |
| R5 | What would you contribute in kind (staff time, hosting, compute hours)? | LT + N |
| R6 | Could the service continue after the funding period (e.g. as part of your service portfolio)? Under which conditions? | LT |
| R7 | Requirements we must meet (security review, data protection agreement, operations handbook, support model)? | LT |
| R8 | Would you provide a letter of support or a management declaration (DFG form 12.141)? | SC + T |

---

## Distribution, sample and timeline

| Item | Plan |
|---|---|
| Channels for Q1 | NEST user mailing list · NEST Desktop and EBRAINS newsletters · Bernstein Network mailing list · course participants (via teachers) · NEST Conference and CNS attendees · neuromorphic/NRP communities |
| Target sample | Q1: ≥ 60 complete responses, ≥ 10 teachers; Q2: 6–10 participants; Q3: 4–6 interviews; Q4: 3–5 partners |
| Timeline | weeks 1–2 set up and pilot Q1 with 2–3 colleagues · weeks 2–5 Q1 open (two reminders) · weeks 3–5 interviews · weeks 4–6 pilot test · weeks 4–8 Q4 · week 7 analysis into the needs analysis |
| Ethics and data protection | check with each site's ethics committee and data protection officer whether a vote is needed (proposal §4.1); Q1 anonymous; separate contact form; Q3 recordings only with consent, pseudonymised transcripts; raw data stay outside the repository (see `.gitignore`) |
| Comparability | I1 repeats the 7-point interest item of the 2026 follow-up survey; B1–B3 repeat its AI-use items in more detail |

## Analysis plan

| Requirement | Questions | Indicator for the proposal |
|---|---|---|
| A1 standard AI interface | B1, B2, C1, E1 | share using AI; spread over AI tools (argument for host-independent MCP) |
| A2 validated execution | B4, C1, D2 | share with problems from AI code; importance of validated tools and errors |
| A3 human verification | D1, D2, D3, E4, Q2 P3 | importance of graphical checking and undo; checkability in the pilot |
| A4 model development with AI | C1, Q2 task 2 | usefulness for NESTML; pilot success |
| A5 analysis guidance | C1, Q2 task 3 | usefulness for Elephant analyses |
| A6 provenance | C1, D2, H4 | importance of automatic documentation |
| A7 installation-free and scalable | E2, E3, G1–G3 | preference for hosted use; hours lost to setup; network sizes, HPC need |
| A8 grounding and help | C1, D2 | importance of documentation and model search |
| Legal framework | F1–F3, Q3 part 5 | which data may go where; preference for academic models |
| Sustainability, own contribution | Q4 R1–R8 | hosting commitments, in-kind contributions |

Report percentages with their base (n), medians for Likert items, and the full item wording in the attachment.
