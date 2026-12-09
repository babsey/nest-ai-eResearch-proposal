# Plan: Concept slides for NEST AI infrastructure, with mockup graphs

## Context
You want a slide deck that presents the **concept** of the NEST AI proposal: the architecture, the role of each tool and how AI hosts use them. The slides show the existing mockup figures. The plan and budget parts (work packages, milestones, budget) are left out. An empty Slides deck already exists at https://claude.ai/artifact/PP91aRUc5frca29b9XThW7, and 11 figure PNGs are already uploaded to it. I'll fill that deck and won't create a new one.

Sources: `NEST_AI_proposal_plan.md` (§0 core idea, NEST Desktop components, interface spec, NEST Server/OAuth, NESTML sessions, model builder) and `NEST_AI_needs_analysis.md` (survey numbers, n = 16).

## Mockup graphs (already uploaded as deck assets)
| Figure (`*.png`) | Folder | Used on slide |
|---|---|---|
| nest_ai_mcp_workflow | `figures/nest_ai_mcp_workflow` | Architecture (PDF export: page 6 patched with the new figure on 2026-12-02; **a deck, if rebuilt, needs the new PNG**) |
| nest_ai_chat | `usecases/mcp-client-chat` | MCP Apps in a chat |
| jupyter_ai_usecase | `usecases/jupyter_ai` | From chat to notebook |
| nestml_model_builder | `ai-apps/nestml-model-builder` | NESTML model builder |
| notation_usecase | `usecases/network-notation` | Network diagrams (Senk notation) |
| humam, dbs_twin, robotics, sp, publication, spatial | `usecases/` | Use-case gallery |

**Exported PDF after 2026-12-02 (19 pages, not the 15-slide outline above):** pages 1-16 as before; the eight NEST Codium screenshot pages (Claude Desktop pilot, widget, editor, diff, graph, parameters, two Jupyter AI pilots) are replaced by **one NEST Codium slide** (page 17: network graph, parameter editor and activity of a real NEST 3.10.0 run, screenshots of the stand-alone workbench of 2026-12-02); page 18 compares NEST Desktop + NEST Server with NEST Codium (six rows: what it is, source of truth, before a run, runs on, state, AI access; NEST Server is stateless and writes no files, NEST Codium writes files) and closes with option C of D11; page 19 is the NESTML Codium slide (screenshot not refreshed). Pages 17-18 are vector pages (Lato, 960 x 540 pt); the Desktop column is from the plan, not re-checked. The removed pages are in git history (`dcdf698`). A rebuilt deck needs these slides again.

Every figure gets a caption that says what is real and what is not. Example: "Mockup; data from a real NEST 3.10.0 / Elephant 1.2.1 simulation" or "illustrative", following the labels in the plan, as CLAUDE.md requires.

## Deck outline (19 pages of the exported PDF, 16:9; restructured 2026-12-02)
The PDF has bookmarks for the six sections. The old 15-slide outline is replaced by this one.

**1 Opening**
1. **Cover:** NEST AI infrastructure, DFG e-Research-Technologien Phase 1.
2. **Need:** survey numbers (n = 16): 81 % (13 of 16) use LLMs, 75 % strong interest, 69 % code generation, 54 % debugging.
3. **Core idea** (accent slide): every tool gets an OpenAPI service and an MCP server, so any AI host can use it.

**2 Concept**
4. **Three tools, one interface:** NEST, NESTML, Elephant, each with a service and an MCP server.
5. **Architecture:** the MCP workflow figure (nest-codium as backend of `nest-mcp`, D11) and the 6 steps of one session.
6. **Top-level rule for the AI:** the hard-coded script is the source of truth; how the user reads and validates it.
7. **NEST Desktop, three roles:** MCP server, provider of UI components (MCP Apps), MCP client.

**3 Prototype: NEST Codium**
8. **Comparison:** NEST Desktop + NEST Server vs. NEST Codium (six rows), closing with option C of D11.
9. **NEST Codium:** network graph, parameter editor and the activity of a real run (screenshots of 2026-12-02).

**4 Apps and mockups**
10. **MCP client in a chat:** network, activity and analysis inline.
11. **Jupyter AI:** from exploration to a reproducible notebook.
12. **Network diagrams as an MCP function:** Senk notation, `render_network_diagram`, `describe_network`.
13. **NESTML model builder:** the mockup and its build loop.
14. **NESTML Codium (prototype):** screenshot of 2026-12-09 (prototype of 2026-12-04): editor with `iaf_psc_alpha_neuron` and the Characterisation tab (synaptic response from NESTML's Python target, no NEST; real run, NESTML 9.x). `nestml-codium` is the engine of `nestml-mcp` (plan D12, decided 2026-12-09).

**5 Sessions, security, specification**
15. **Sessions:** a compiled model stays with its session.
16. **Secure access:** backend servers only through MCP, with OAuth.
17. **Interface specification (WP0):** one standard before three servers.

**6 Use cases and summary**
18. **Mockups of use cases:** gallery, each caption real or illustrative.
19. **Summary.**

Page 15 was redrawn again on 2026-12-09 for D12 (validate exists in `nestml-codium`, compile still to build there). Pages 15 and 16 were redrawn on 2026-12-02 for option C of D11 (NEST workspace plus NEST Server for remote runs; one allow-list, two sandboxes). They are vector pages (Lato); the D8 and D11 details they mark as open are still open.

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
