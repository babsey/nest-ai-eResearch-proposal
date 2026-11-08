"""Mockup: the NEST AI interface spec applied to other simulators (Arbor, TVB) for a
multi-scale study coordinated by an AI host. ALL PLOTTED DATA ARE ILLUSTRATIVE.
Usage: python make_multisim_example.py out.svg
"""
import sys, html, math
import numpy as np
out = sys.argv[1]
rng = np.random.default_rng(11)
o = []; E = html.escape
MONO = "DejaVu Sans Mono, Menlo, monospace"
def tx(x, y, s, size=12, fill="#111", w="normal", anchor="start", fam=None, rot=None):
    if fam: s = s.replace(" ", " ")
    f = f' font-family="{fam}"' if fam else ''
    tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ''
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}"{f}{tr}>{E(s)}</text>')
def rc(x, y, w, h, fill, stroke="none", rx=0, sw=1, extra=""):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def ln(x1, y1, x2, y2, col="#6b7280", sw=1, extra=""):
    o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}" {extra}/>')
def poly(pts, col, sw=1.3, extra=""):
    o.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="{sw}" {extra}/>')
TVB, NST, ARB = "#0f766e", "#1d4ed8", "#a21caf"
W, H = 1400, 1010
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
o.append('<defs><marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#374151"/></marker></defs>')
rc(0, 0, W, H, "#ffffff")
rc(20, 20, 1360, 970, "#ffffff", "#9ca3af", 10, 1.5)
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "MCP client (e.g. Claude Code, Jupyter AI) · multi-scale study", 14, "#111", "bold")
tx(1360, 44, "connected: tvb-mcp · nest-mcp · arbor-mcp · elephant-mcp", 12, "#6b7280", anchor="end")
rc(40, 68, 580, 52, "#fef3c7", "#d97706", 6, 1.2)
tx(52, 88, "ILLUSTRATIVE DATA — sketch of the interface, not simulation results", 12, "#92400e", "bold")
tx(52, 106, "tvb-mcp and arbor-mcp are proposed adapters following the NEST AI spec", 11.5, "#92400e")
rc(640, 66, 720, 54, "#374151", rx=12)
tx(658, 88, "Simulate the whole brain with TVB, replace the primary visual cortex by a NEST", 12.5, "#fff")
tx(658, 106, "spiking network, and model one pyramidal cell in detail with Arbor.", 12.5, "#fff")
chips = [("tvb-mcp.simulate_network", "68 regions · neural mass · 2 s", TVB, "#f0fdfa"),
         ("nest-mcp.simulate_network", "region V1 · 10 000 spiking neurons", NST, "#eff6ff"),
         ("arbor-mcp.simulate_cell", "1 pyramidal cell · 312 compartments", ARB, "#fdf4ff"),
         ("…couple(tvb ↔ nest ↔ arbor)", "rates ↔ spikes ↔ synaptic input", "#374151", "#f9fafb")]
x = 40
for name, det, col, bg in chips:
    rc(x, 132, 322, 40, bg, col, 6, 1)
    tx(x+12, 149, "✓ " + name, 11, col, "bold", fam=MONO); tx(x+12, 165, det, 11, "#374151")
    x += 330
def card(x, y, w, h, uri, title, col):
    rc(x, y, w, h, "#ffffff", "#d1d5db", 10, 1.3)
    rc(x, y, w, 34, "#f9fafb", "#d1d5db", 10, 1.3); rc(x+1, y+20, w-2, 14, "#f9fafb")
    tx(x+14, y+22, title, 13, "#111", "bold"); tx(x+w-12, y+22, uri, 9, col, anchor="end", fam=MONO)
cy, ch = 186, 560

# ---- card 1: multi-scale graph ----
x1, w1 = 40, 430
card(x1, cy, w1, ch, "ui://nest-desktop/network-graph", "Multi-scale model", "#c2410c")
# brain (TVB) as ellipse of regions
bcx, bcy = x1+215, cy+144
o.append(f'<ellipse cx="{bcx}" cy="{bcy}" rx="150" ry="78" fill="#f0fdfa" stroke="{TVB}" stroke-width="1.6"/>')
pts = []
for k in range(26):
    a = 2*math.pi*k/26
    rx_, ry_ = 120*(0.6+0.35*rng.random()), 58*(0.6+0.35*rng.random())
    pts.append((bcx + rx_*math.cos(a), bcy + ry_*math.sin(a)))
for i in range(len(pts)):
    for j in range(i+1, len(pts)):
        if rng.random() < 0.08:
            ln(*pts[i], *pts[j], TVB, 0.6, 'stroke-opacity="0.45"')
v1 = pts[13]
for p in pts:
    o.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4.5" fill="{TVB}" fill-opacity="0.75"/>')
o.append(f'<circle cx="{v1[0]:.1f}" cy="{v1[1]:.1f}" r="8" fill="#fff" stroke="{NST}" stroke-width="2.4"/>')
tx(bcx, cy+52, "TVB: whole brain, 68 regions (neural mass)", 11, TVB, "bold", "middle")
tx(v1[0]-12, v1[1]+4, "V1", 10.5, NST, "bold", "end")
# NEST network
nx, ny = x1+215, cy+300
rc(nx-130, ny-52, 260, 104, "#eff6ff", NST, 10, 1.6)
for k in range(40):
    xx, yy = nx-115+230*rng.random(), ny-38+76*rng.random()
    o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="3" fill="{NST if k < 32 else "#dc2626"}"/>')
tx(nx, ny+68, "NEST: V1 as spiking E/I network (10 000 neurons)", 11, NST, "bold", "middle")
o.append(f'<path d="M{v1[0]:.1f},{v1[1]+8:.1f} L{nx-60:.1f},{ny-54:.1f}" stroke="#374151" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#ag)" marker-start="url(#ag)"/>')
tx(v1[0]+24, cy+236, "rates ↔ spikes", 10, "#374151")
# Arbor cell
ax_, ay_ = x1+215, cy+468
o.append(f'<path d="M{ax_},{ay_} L{ax_},{ay_-34} M{ax_},{ay_-34} L{ax_-26},{ay_-58} M{ax_},{ay_-34} L{ax_+22},{ay_-62} M{ax_-26},{ay_-58} L{ax_-40},{ay_-72} M{ax_-26},{ay_-58} L{ax_-16},{ay_-76} M{ax_},{ay_+10} L{ax_-30},{ay_+30} M{ax_},{ay_+10} L{ax_+30},{ay_+28}" stroke="{ARB}" stroke-width="2.2" fill="none"/>')
o.append(f'<polygon points="{ax_-9},{ay_+10} {ax_+9},{ay_+10} {ax_},{ay_-6}" fill="{ARB}"/>')
o.append(f'<path d="M{nx+80:.1f},{ny+52:.1f} Q{nx+100:.1f},{ay_-40:.1f} {ax_+30:.1f},{ay_-40:.1f}" stroke="#374151" stroke-width="1.6" stroke-dasharray="5 3" fill="none" marker-end="url(#ag)" marker-start="url(#ag)"/>')
tx(nx+100, ay_-60, "spikes ↔", 10, "#374151"); tx(nx+100, ay_-48, "synaptic input", 10, "#374151")
tx(ax_-60, ay_+44, "Arbor: one pyramidal cell, 312 compartments", 11, ARB, "bold", "middle")
rc(x1+14, cy+ch-40, w1-28, 28, "#ffffff", "#c2410c", 6, 1.2); tx(x1+w1/2, cy+ch-21, "Open in NEST Desktop", 12, "#c2410c", "bold", "middle")

# ---- card 2: activity at three scales (illustrative) ----
x2, w2 = 485, 430
card(x2, cy, w2, ch, "ui://nest-desktop/activity-explorer", "Activity at three scales", "#c2410c")
gx0, gx1 = x2+70, x2+w2-18
t = np.linspace(0, 1000, 600)
# TVB: 4 regions
def panel_label(y, s, col): tx(x2+16, y, s, 11, col, "bold")
y0 = cy+52; panel_label(y0+10, "TVB regions", TVB)
for k in range(4):
    sig = np.sin(2*np.pi*(10+2*k)*t/1000 + k) * (0.6+0.4*np.sin(2*np.pi*t/1000*0.8+k)) + 0.25*rng.standard_normal(len(t))
    yb = y0 + 30 + k*30
    poly([(gx0+(gx1-gx0)*a/1000, yb - 11*b) for a, b in zip(t, sig)], TVB if k != 2 else NST, 1.0 if k != 2 else 1.6)
    tx(gx0-6, yb+4, ["V1" if k == 2 else f"R{k+1}" for _ in [0]][0], 10, NST if k == 2 else "#4b5563", "bold" if k == 2 else "normal", "end")
# NEST raster
y1 = cy+190; panel_label(y1+10, "NEST spikes (V1)", NST)
rs0, rs1 = y1+18, y1+148
env = 6 + 14*(0.5+0.5*np.sin(2*np.pi*14*t/1000+2))
for r in range(60):
    tt = []
    for a in np.arange(0, 1000, 2):
        if rng.random() < env[int(a/1000*599)]*0.002 * (1.3 if r >= 48 else 1.0): tt.append(a)
    for a in tt:
        o.append(f'<rect x="{gx0+(gx1-gx0)*a/1000:.1f}" y="{rs0+r*(rs1-rs0)/60:.1f}" width="2.4" height="1.8" fill="{NST if r < 48 else "#dc2626"}"/>')
ln(gx0, rs1+2, gx1, rs1+2, "#d1d5db")
# Arbor voltage
y2 = cy+348; panel_label(y2+10, "Arbor membrane potential", ARB)
v = np.full(len(t), -70.0); spikes = np.array([70, 150, 230, 300, 380, 455, 530])
for s in sorted(spikes):
    v[s:s+3] = [-20, 20, -40]; v[s+3:s+25] += np.linspace(-6, 0, len(v[s+3:s+25]))
v += 2*np.sin(2*np.pi*14*t/1000) + 0.8*rng.standard_normal(len(t))
vd = -65 + 4*np.sin(2*np.pi*14*t/1000+0.4) + 0.5*rng.standard_normal(len(t))
for arr, col, lab, wd in ((vd, "#e879f9", "dendrite", 1.0), (v, ARB, "soma", 1.2)):
    poly([(gx0+(gx1-gx0)*a/1000, y2+118 - (b+75)*0.95) for a, b in zip(t, arr)], col, wd)
tx(gx1-4, y2+24, "soma", 10, ARB, anchor="end"); tx(gx1-4, y2+38, "dendrite", 10, "#c026d3", anchor="end")
ln(gx0, y2+125, gx1, y2+125, "#d1d5db")
for a in (0, 250, 500, 750, 1000): tx(gx0+(gx1-gx0)*a/1000, y2+139, str(a), 10, "#6b7280", anchor="middle")
tx((gx0+gx1)/2, y2+153, "time (ms) · same time axis for all scales", 10, "#374151", anchor="middle")
rc(x2+14, cy+ch-48, w2-28, 34, "#f8fafc", "#e5e7eb", 6, 1)
tx(x2+26, cy+ch-27, "One session: three simulators, synchronised time steps", 11, "#1f2937")

# ---- card 3: one interface, many simulators ----
x3, w3 = 930, 430
card(x3, cy, w3, ch, "ui://nest-desktop/analysis-view", "One interface, many simulators", "#15803d")
tx(x3+22, cy+58, "Tools from the NEST AI interface spec (WP0) — planned", 12, "#111", "bold")
cols = [("NEST", NST, "nest-mcp"), ("Arbor", ARB, "arbor-mcp"), ("TVB", TVB, "tvb-mcp")]
rows = [("server_info", "●●●"), ("list_models", "●●●"), ("get_defaults", "●●●"), ("simulate_network", "●●●"),
        ("simulate_cell", "–●–"), ("get_activity", "●●●"), ("export_script", "●●●"), ("couple / run_closed_loop", "●●●"),
        ("submit_hpc_job", "●●○"), ("compile_model (NESTML)", "●○–")]
tx0 = x3+210
for k, (nm, col, srv) in enumerate(cols):
    tx(tx0+k*66+20, cy+82, nm, 11, col, "bold", "middle")
for i, (tool, marks) in enumerate(rows):
    yy = cy + 104 + i*24
    if i % 2 == 0: rc(x3+14, yy-15, w3-28, 24, "#f8fafc")
    tx(x3+24, yy+2, tool, 10.5, "#111", fam=MONO)
    for k, m in enumerate(marks):
        col = cols[k][1]
        if m == "●": o.append(f'<circle cx="{tx0+k*66+20}" cy="{yy-2}" r="5" fill="{col}"/>')
        elif m == "○": o.append(f'<circle cx="{tx0+k*66+20}" cy="{yy-2}" r="5" fill="none" stroke="{col}" stroke-width="1.5"/>')
        else: tx(tx0+k*66+20, yy+2, "–", 11, "#9ca3af", anchor="middle")
ly = cy + 104 + len(rows)*24 + 6
tx(x3+24, ly, "● part of the adapter · ○ optional / later · – not applicable", 10, "#6b7280")
ky = ly + 18
rc(x3+14, ky, w3-28, 84, "#f0fdf4", "#bbf7d0", 6, 1)
for i, s in enumerate(["Same tool names, schemas, sessions, errors and provenance",
                       "for every simulator → the AI host needs no simulator-",
                       "specific code; new simulators join by implementing the spec.",
                       "Basis: EBRAINS multi-scale co-simulation (TVB–NEST, Arbor–NEST)."]):
    tx(x3+26, ky+20+i*17, s, 10.5, "#14532d")
rc(x3+14, cy+ch-48, w3-28, 34, "#f0fdf4", "#bbf7d0", 6, 1)
tx(x3+26, cy+ch-27, "Interface spec as a community standard (governance: D9)", 11, "#14532d", "bold")

ay = cy + ch + 16
rc(40, ay, 1000, 132, "#f9fafb", "#e5e7eb", 12, 1)
lines = ["I set up a multi-scale model in one session: TVB simulates 68 brain regions, the primary visual cortex runs as a",
         "spiking network in NEST, and one pyramidal cell receives NEST spikes and is simulated in detail with Arbor.",
         "All three servers follow the same NEST AI interface, so I used the same tools (simulate, get_activity, export) for each,",
         "and the time steps are synchronised by the coupling tool. Results above are a sketch until the adapters exist.",
         "Shall I export the coupled set-up as a script for the EBRAINS co-simulation framework?"]
for i, s in enumerate(lines): tx(58, ay+26+i*20, s, 12.5, "#1f2937")
rc(1056, ay, 304, 40, "#ffffff", "#c2410c", 8, 1.2); tx(1208, ay+25, "Show coupled set-up", 12, "#c2410c", "bold", "middle")
rc(1056, ay+46, 304, 40, "#ffffff", "#1d4ed8", 8, 1.2); tx(1208, ay+71, "Open notebook (EBRAINS Lab)", 12, "#1d4ed8", "bold", "middle")
rc(1056, ay+92, 304, 40, "#ffffff", "#15803d", 8, 1.2); tx(1208, ay+117, "Export data + provenance", 12, "#15803d", "bold", "middle")
rc(40, 932, 1320, 44, "#ffffff", "#d1d5db", 10, 1.2); tx(58, 959, "Reply…", 12.5, "#9ca3af")
tx(1360, 1003, "Illustrative data · tvb-mcp and arbor-mcp are proposed · Arbor, TVB and NEST are EBRAINS simulators", 10, "#9ca3af", anchor="end")
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o)); print("ok")
