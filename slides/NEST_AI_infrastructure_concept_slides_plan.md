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

## Deck outline (15 slides, 16:9)
1. **Cover:** NEST AI infrastructure. The one-line idea, DFG e-Research-Technologien Phase 1, placeholders for presenter, venue and date.
2. **Need:** big numbers from the survey: 81 % (13 of 16) use LLMs, 75 % strong interest, 69 % want code generation, 54 % debugging. The source line marks n = 16 as still to be confirmed.
3. **Core idea** (accent slide): every tool gets an OpenAPI service plus an MCP server, so any AI host can use it, with the human in control.
4. **Four components:** NEST, NESTML, Elephant, NEST Desktop. For each: its backend service, its MCP server and what it exposes. Add the local engine under each MCP server: `nest-codium` and `nestml-codium` (prototypes exist), `elephant-codium` (planned, no prototype yet).
5. **Architecture:** the MCP workflow figure plus the 6 steps of one session. The figure (re-exported 2026-12-02, 1400 × 856) shows a `<name>-codium` engine box under each MCP server; the `nest-mcp` link is labelled "backend": the `nest-codium` engine (plan D11, decided); NEST Server runs simulations on a remote machine. `elephant-codium` is planned.
6. **NEST Desktop, three roles:** MCP server, provider of UI components (MCP Apps, `ui://`), MCP client.
7. **MCP Apps in a chat:** the chat example mockup, with the prompt, the 4 tool calls and the key results.
8. **From chat to notebook:** the Jupyter AI mockup, comparing g = 8 and g = 4 in a small table.
9. **Network diagrams as an MCP function:** the notation figure, `render_network_diagram` and `describe_network`.
10. **NESTML model builder:** the mockup plus the 8-step build loop (nothing compiles without confirmation).
11. **Sessions:** a per-session NEST Server and NESTML workspace, and the steps compile → install → simulate → cleanup.
12. **One way in, with OAuth:** a flow of shapes (AI host → gateway/nest-mcp → session manager → private NEST Server), plus scopes and limits.
13. **Interface specification (WP0):** a grid of 12 topics; v0.1 in M6, v1.0 in M12; hosted in the `nest/` GitHub organisation.
14. **Use cases:** a 3×2 gallery (HuMAM, DBS twin, robotics, structural plasticity, Brunel 2000, spatial). Each caption labels the figure as real or illustrative.
15. **Summary and next steps:** proof of concept, pilot test (generic LLM vs. LLM + MCP), interface concept outline.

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
