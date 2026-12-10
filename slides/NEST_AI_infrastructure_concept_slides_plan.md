# Plan: Concept slides for NEST and AI, with mockup graphs

## Context
You want a slide deck that presents the **concept** of the NEST AI proposal: the architecture, the role of each tool and how AI hosts use them. The slides show the existing mockup figures. The plan and budget parts (work packages, milestones, budget) are left out. An empty Slides deck already exists at https://claude.ai/artifact/PP91aRUc5frca29b9XThW7, and 11 figure PNGs are already uploaded to it. I'll fill that deck and won't create a new one.

Sources: `NEST_AI_proposal_plan.md` (§0 core idea, NEST Desktop components, interface spec, NEST Server/OAuth, NESTML sessions, model builder) and `NEST_AI_needs_analysis.md` (survey numbers, n = 16).

## Mockup graphs (already uploaded as deck assets)
| Figure (`*.png`) | Folder | Used on slide |
|---|---|---|
| nest_ai_mcp_workflow | `figures/nest_ai_mcp_workflow` | Architecture (PDF page 6 and deck slide 6, both updated 2026-12-10 with the prompts version) |
| nest_ai_chat | `usecases/mcp-client-chat` | MCP Apps in a chat |
| jupyter_ai_usecase | `usecases/jupyter-ai` | From chat to notebook |
| nestml_model_builder | `ai-apps/nestml-model-builder` | NESTML model builder |
| notation_usecase | `usecases/network-notation` | Network diagrams (Senk notation) |
| humam, dbs_twin, robotics, sp, publication, spatial | `usecases/` | Use-case gallery |

**Exported PDF (20 pages, current):** the outline below is the page order; page numbers in older notes are obsolete. Vector pages (Lato, 960 x 540 pt): 1 (cover; rebuilt 2026-12-10), 2 (need: survey numbers unchanged, closing line "The missing piece: ingredients and checks from the tools themselves"; rebuilt 2026-12-10), 3 (core idea, orange accent page; rebuilt 2026-12-10), 4 (MCP server: Tools, Resources incl. docs, Prompts, UI; added 2026-12-10), 5 (three tools: MCP server on its local codium engine, banner on ingredients; rebuilt 2026-12-10), 6 (architecture: workflow figure merged in as vector, six steps of the current workflow; rebuilt 2026-12-10), 9 (comparison, six rows, closes with option C of D11), 10 (NEST Codium: graph, parameters, activity of a real NEST 3.10.0 run, screenshots of 2026-12-02), 16 (sessions), 17 (secure access), 8 (three roles; icons cropped from the old raster) and 18 (interface specification), both rebuilt 2026-12-10; all other pages are rasters. The architecture figure is on page 6 (rebuilt on 2026-12-10 with the current figure: codium engines, Prompts line; the deck slide got the same figure as a 2x PNG asset). The removed screenshot pages are in git history (`dcdf698`). The cover (page 1) was patched on 2026-12-09: title "NEST and AI", footer "plan v3.10" (IBM Plex Sans re-typeset, text layer updated).

Every figure gets a caption that says what is real and what is not. Example: "Mockup; data from a real NEST 3.10.0 / Elephant 1.2.1 simulation" or "illustrative", following the labels in the plan, as CLAUDE.md requires.

## Deck outline (20 pages of the exported PDF, 16:9; restructured 2026-12-02)
The PDF has bookmarks for the six sections. The old 15-slide outline is replaced by this one.

**1 Opening**
1. **Cover:** NEST and AI, DFG e-Research-Technologien Phase 1; subtitle: opening NEST, NESTML and Elephant to any AI host through MCP servers that hand the LLM agent the ingredients.
2. **Need:** survey numbers (n = 16): 81 % (13 of 16) use LLMs, 75 % strong interest, 69 % code generation, 54 % debugging.
3. **Core idea** (accent slide): every tool gets an MCP server that hands the LLM agent the ingredients, so any AI host can build, simulate and analyse spiking networks, while the researcher stays in control.
4. **MCP server:** what the server gives the LLM agent: tools, resources (templates, use cases, models, docs, session scripts and runs), prompts (instructions per step), UI components the user opens on the agent's request (network graph, activity explorer, parameter editor); banner: the agent writes `session.py`, the server supplies the ingredients; footer: each server on a local codium engine. In the deck's first section, as in the PDF bookmarks.

**2 Concept**
5. **Three tools, one interface:** NEST, NESTML, Elephant, each with an MCP server (`nest-mcp`, `nestml-mcp`, `elephant-mcp`) on its local codium engine (NEST Codium and NESTML Codium prototypes, Elephant Codium planned); banner: the server delivers the ingredients, the LLM agent writes the script.
6. **Architecture:** the MCP workflow figure (codium engine under each MCP server, nest-codium as backend of `nest-mcp`, D11) and the 6 steps of one session: the server returns result, templates, references, a prompt and a ui:// component; the agent writes `session.py`.
7. **Top-level rule for the AI:** the hard-coded script is the source of truth; how the user reads and validates it.
8. **NEST Desktop, three roles:** MCP server (the agent writes the script from the server's templates; the server validates, draws and runs it; tools `create_network`, `simulate`, `get_activity`, get / set graph · parameters), provider of UI components (MCP Apps), non-AI tools (NEST, NESTML, Elephant Codium).

**3 Prototype: NEST Codium**
9. **Comparison:** NEST Desktop + NEST Server vs. NEST Codium (six rows), closing with option C of D11.
10. **NEST Codium:** network graph, parameter editor and the activity of a real run (screenshots of 2026-12-02).

**4 Apps and mockups**
11. **MCP client in a chat:** network, activity and analysis inline; the note says the script view shows the agent's `session.py`.
12. **Jupyter AI:** from exploration to a reproducible notebook; Jupyter AI takes `session.py` (the agent's script), the server generates no new code.
13. **Network diagrams as an MCP function:** Senk notation, `render_network_diagram`, `describe_network`.
14. **NESTML model builder:** the mockup and its build loop; Draft: the AI writes NESTML from a template (library model) and the server's prompt.
15. **NESTML Codium (prototype):** screenshot of 2026-12-09 (prototype of 2026-12-04): editor with `iaf_psc_alpha_neuron` and the Characterisation tab (synaptic response from NESTML's Python target, no NEST; real run, NESTML 9.x). `nestml-codium` is the engine of `nestml-mcp` (plan D12, decided 2026-12-09).

**5 Sessions, security, specification**
16. **Sessions:** a compiled model stays with its session.
17. **Secure access:** backend servers only through MCP, with OAuth; same pattern for `nestml-codium` and the Elephant Server (no NESTML Server after D12).
18. **Interface specification (WP0):** one standard before three servers; layering: MCP servers on local codium engines, NEST Server for remote runs; resources: templates, use cases, models, docs; prompts: instructions for each tool step.

**6 Use cases and summary**
19. **Mockups of use cases:** gallery, each caption real or illustrative; the note says each use case is also a reference the servers offer as a starting point.
20. **Summary.**

Pages 12, 14 and 17 were patched on 2026-12-10 for the new workflow: on the raster pages 12 and 14 only the changed text block was re-rendered (IBM Plex, headless Chrome) and pasted, and the invisible text layer was edited; on the vector page 17 the footer line was edited in place. Page 16 was redrawn again on 2026-12-09 for D12 (validate exists in `nestml-codium`, compile still to build there). Pages 16 and 17 were redrawn on 2026-12-02 for option C of D11 (NEST workspace plus NEST Server for remote runs; one allow-list, two sandboxes). They are vector pages (Lato); the D8 and D11 details they mark as open are still open.

## Design
- Fonts: IBM Plex Sans for text, IBM Plex Mono for tool names.
- Palette: navy `#15233F`, warm white `#F6F4EF`, orange accent `#E8913F` (`#B4561A` for small text on light backgrounds), muted text `#4A5568`.
- Type scale: 128, 64, 40, 32 and 24 px.
- Each content slide has an eyebrow line plus a heading at the top, and one pinned 24 px footer.
- Figures use `object-fit:contain` on a white panel. Speaker notes go on every slide.

## Files
I'll write them in the scratchpad `…/scratchpad/deck/project/`:
- `deck.json`: title, order, sections and font faces.
- `slides/<id>.html`: one file per slide.

I'll publish them to the existing deck url with `root` set to that folder: first the index and the cover, then the rest in batches. Nothing goes into the git repo.

## Verification
- Open the deck link and page through it in the viewer. Check that every image loads, no text overflows and every caption says real or illustrative.
- I'll only take screenshots if you ask for them.

## Deck artifact status
Rebuilt on 2026-12-09 to the outline above (title "NEST and AI – Concept", cover plan v3.10); slide 4 (MCP server) was added later and exported to the PDF on 2026-12-10, so deck and PDF both have 20 pages. Pages 10 (NEST Codium) and 15 (NESTML Codium) are page images from the PDF; pages 9, 16 and 17 are native slides retyped from the PDF text (IBM Plex Sans, not Lato). The nine Claude Desktop pilot slides were removed.
