"""Mockup: NEST AI with the cortical microcircuit (Potjans & Diesmann 2014).
Data: microcircuit.npz from microcircuit_nest.py (down-scaled NEST simulation).
Usage: python make_microcircuit_example.py out.svg microcircuit.npz
"""
import sys, html, math
import numpy as np
out, D = sys.argv[1], np.load(sys.argv[2])
pops = [str(p) for p in D["pops"]]; N, Nf, P = D["N"], D["N_full"], D["P"]
rates, ref, cv = D["rates"], D["full_rates"], D["cv"]
t, pop, gid = D["t"], D["pop"], D["gid"]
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
W, H = 1400, 1010
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
o.append('<defs><marker id="ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d4ed8"/></marker>'
         '<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#dc2626"/></marker></defs>')
rc(0, 0, W, H, "#ffffff")
rc(20, 20, 1360, 970, "#ffffff", "#9ca3af", 10, 1.5)
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "MCP client (e.g. Claude Desktop, VS Code) · cortical microcircuit", 14, "#111", "bold")
tx(1360, 44, "connected: nest-desktop-mcp · nest-mcp · elephant-mcp", 12, "#6b7280", anchor="end")
rc(40, 68, 580, 52, "#ecfdf5", "#10b981", 6, 1.2)
tx(52, 88, f"Data: {D['versions']}, down-scaled microcircuit (real simulation)", 12, "#065f46", "bold")
tx(52, 106, "Re-implemented from the published parameters of Potjans & Diesmann (2014)", 11.5, "#065f46")
rc(640, 66, 720, 54, "#374151", rx=12)
tx(658, 88, "Load the Potjans & Diesmann cortical microcircuit, run it down-scaled and", 12.5, "#fff")
tx(658, 106, "show the activity of all layers. Compare the rates with the full-scale model.", 12.5, "#fff")
chips = [("nest-desktop-mcp.load_project", "microcircuit · 8 populations · model library", "#c2410c", "#fff7ed"),
         ("nest-mcp.simulate_network", f"{int(D['N_sc']*100)} % neurons + indegree, DC comp. · {D['T']/1000:.1f} s · {D['t_sim']:.0f} s wall", "#1d4ed8", "#eff6ff"),
         ("elephant-mcp.mean_firing_rate", "rates and CV(ISI) per population", "#15803d", "#f0fdf4"),
         ("nest-mcp.submit_hpc_job", "full scale · 77 k neurons · ~0.3 G synapses", "#7c3aed", "#f5f3ff")]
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

# ---- card 1: microcircuit graph ----
x1, w1 = 40, 430
card(x1, cy, w1, ch, "ui://nest-desktop/network-graph", "Microcircuit: 4 layers, 8 populations", "#c2410c")
pos = {}
for i, p in enumerate(pops):
    layer, isI = i // 2, i % 2
    pos[i] = (x1 + (150 if not isI else 300), cy + 92 + layer * 100)
for k in range(4):
    yy = cy + 92 + k * 100
    rc(x1+14, yy-44, w1-28, 88, "#f8fafc" if k % 2 == 0 else "#ffffff")
    tx(x1+28, yy+4, ["L2/3", "L4", "L5", "L6"][k], 12, "#6b7280", "bold")
rad = {i: 10 + 18 * math.sqrt(Nf[i] / Nf.max()) for i in range(8)}
edges = [(i, j) for i in range(8) for j in range(8) if P[i, j] >= 0.05 and i != j]
for (i, j) in edges:                                     # j -> i
    xa, ya = pos[j]; xb, yb = pos[i]
    d = math.hypot(xb-xa, yb-ya); ux, uy = (xb-xa)/d, (yb-ya)/d
    bend = 22 if (j < i) else -22
    sx, sy, ex, ey = xa+ux*rad[j], ya+uy*rad[j], xb-ux*(rad[i]+3), yb-uy*(rad[i]+3)
    mx, my = (sx+ex)/2 - uy*bend, (sy+ey)/2 + ux*bend
    col = "#1d4ed8" if j % 2 == 0 else "#dc2626"
    o.append(f'<path d="M{sx:.1f},{sy:.1f} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="{col}" stroke-opacity="0.65" stroke-width="{0.6+10*P[i,j]:.2f}" marker-end="url(#{"ab" if j%2==0 else "ar"})"/>')
for i in range(8):
    xx, yy = pos[i]
    o.append(f'<circle cx="{xx}" cy="{yy}" r="{rad[i]:.1f}" fill="{"#bfdbfe" if i%2==0 else "#fecaca"}" stroke="{"#1d4ed8" if i%2==0 else "#dc2626"}" stroke-width="2"/>')
    tx(xx, yy+4, "E" if i % 2 == 0 else "I", 11, "#111", "bold", "middle")
    if i % 2 == 0: tx(xx - rad[i] - 6, yy + 4, f"{Nf[i]:,}".replace(",", " "), 9.5, "#4b5563", anchor="end")
    else: tx(xx + rad[i] + 6, yy + 4, f"{Nf[i]:,}".replace(",", " "), 9.5, "#4b5563")
# thalamus
py = cy + 474
rc(x1+14, py, w1-28, 42, "#fafafa", "#e5e7eb", 6, 1)
tx(x1+26, py+17, "circle area ∝ neurons (full scale) · arrows: connection prob. ≥ 0.05", 10.5, "#374151")
tx(x1+26, py+33, "blue excitatory, red inhibitory · line width ∝ probability", 10.5, "#374151")
rc(x1+14, cy+ch-40, w1-28, 28, "#ffffff", "#c2410c", 6, 1.2); tx(x1+w1/2, cy+ch-21, "Open in NEST Desktop", 12, "#c2410c", "bold", "middle")

# ---- card 2: raster ----
x2, w2 = 485, 430
card(x2, cy, w2, ch, "ui://nest-desktop/activity-explorer", "Activity explorer · all layers", "#c2410c")
ax0, ax1, ry0, ry1 = x2+64, x2+w2-16, cy+50, cy+470
t0w, t1w = 1000.0, 1500.0
share = Nf / Nf.sum()
rows = np.maximum(np.round(share * 200).astype(int), 8)
total = rows.sum(); y = ry0
for i in range(8):
    h = (ry1 - ry0) * rows[i] / total
    rc(ax0, y, ax1-ax0, h, "#f8fafc" if (i // 2) % 2 == 0 else "#ffffff")
    m = (pop == i) & (t >= t0w) & (t < t1w) & (gid < rows[i])
    col = "#1d4ed8" if i % 2 == 0 else "#dc2626"
    for tt_, g_ in zip(t[m], gid[m]):
        o.append(f'<rect x="{ax0+(ax1-ax0)*(tt_-t0w)/(t1w-t0w):.1f}" y="{y+h*g_/rows[i]:.1f}" width="3" height="{max(h/rows[i]-0.2,2.2):.1f}" rx="0.6" fill="{col}"/>')
    tx(ax0-6, y+h/2+4, pops[i], 10, col, "bold", "end")
    y += h
ln(ax0, ry1, ax1, ry1); ln(ax0, ry0, ax0, ry1)
for tt_ in (1000, 1100, 1200, 1300, 1400, 1500): tx(ax0+(ax1-ax0)*(tt_-t0w)/(t1w-t0w), ry1+14, str(tt_), 10, "#6b7280", anchor="middle")
tx((ax0+ax1)/2, ry1+28, "time (ms) · neurons sampled in proportion to population size", 10, "#374151", anchor="middle")
rc(x2+14, cy+ch-48, w2-28, 34, "#f8fafc", "#e5e7eb", 6, 1)
tx(x2+26, cy+ch-27, f"{N.sum():,} neurons · {D['n_conn']/1e6:.1f} M synapses · build {D['t_build']:.1f} s, simulate {D['t_sim']:.1f} s".replace(",", " "), 11, "#1f2937")

# ---- card 3: rates ----
x3, w3 = 930, 430
card(x3, cy, w3, ch, "ui://nest-desktop/analysis-view", "Firing rates per population", "#15803d")
bx0, bx1, by0, by1 = x3+56, x3+w3-20, cy+66, cy+330
rmax = max(rates.max(), ref.max()) * 1.15
bw = (bx1 - bx0) / 8
for i in range(8):
    xx = bx0 + i * bw
    h = (by1 - by0) * rates[i] / rmax
    rc(xx+bw*0.18, by1-h, bw*0.64, h, "#93c5fd" if i % 2 == 0 else "#fca5a5", "#1d4ed8" if i % 2 == 0 else "#dc2626", 2, 1)
    yr = by1 - (by1 - by0) * ref[i] / rmax
    ln(xx+bw*0.08, yr, xx+bw*0.92, yr, "#111", 2)
    tx(xx+bw/2, by1+14, pops[i], 9.5, "#374151", anchor="middle")
    tx(xx+bw/2, by1-h-4, f"{rates[i]:.1f}", 9.5, "#111", anchor="middle")
ln(bx0, by1, bx1, by1); ln(bx0, by0, bx0, by1)
for v in range(0, int(rmax)+1, 2): tx(bx0-6, by1-(by1-by0)*v/rmax+4, str(v), 10, "#6b7280", anchor="end")
tx(bx0-32, (by0+by1)/2, "rate (spikes/s)", 10.5, "#374151", anchor="middle", rot=-90)
ly = by1 + 34
rc(x3+30, ly-9, 16, 10, "#93c5fd", "#1d4ed8"); tx(x3+52, ly, "down-scaled simulation (this run)", 10.5, "#374151")
ln(x3+30, ly+14, x3+46, ly+14, "#111", 2); tx(x3+52, ly+18, "full-scale reference rates (approximate) [verify]", 10.5, "#374151")
cy2 = ly + 44
tx(x3+30, cy2, "CV(ISI) per population", 11.5, "#111", "bold")
for i in range(8):
    tx(x3+30 + (i % 4) * 96, cy2 + 20 + (i // 4) * 18, f"{pops[i]} {cv[i]:.2f}", 10.5, "#374151")
rc(x3+14, cy+ch-48, w3-28, 34, "#f0fdf4", "#bbf7d0", 6, 1)
tx(x3+26, cy+ch-27, "Layer pattern as in the full model; down-scaled rates are lower", 11, "#14532d")

ay = cy + ch + 16
rc(40, ay, 1000, 132, "#f9fafb", "#e5e7eb", 12, 1)
lo_ = (rates / ref).min(); hi_ = (rates / ref).max()
lines = [f"I loaded the cortical microcircuit (4 layers, 8 populations) and ran it with {int(D['N_sc']*100)} % of the neurons and in-degrees,",
         f"compensating the missing input with DC currents. All layers fire asynchronously and irregularly (CV {np.nanmin(cv):.2f}–{np.nanmax(cv):.2f}).",
         f"The rate pattern matches the full-scale model: L2/3E is the quietest ({rates[0]:.1f}/s), L5 the most active ({rates[4]:.1f}/{rates[5]:.1f}/s).",
         f"Rates are {int(round((1-hi_)*100))}–{int(round((1-lo_)*100))} % below the full-scale reference, so I queued the full-scale run on HPC for a precise comparison.",
         "Shall I add a thalamic input pulse and show how activity spreads through the layers?"]
for i, s in enumerate(lines): tx(58, ay+26+i*20, s, 12.5, "#1f2937")
rc(1056, ay, 304, 40, "#ffffff", "#c2410c", 8, 1.2); tx(1208, ay+25, "Show simulation script", 12, "#c2410c", "bold", "middle")
rc(1056, ay+46, 304, 40, "#ffffff", "#1d4ed8", 8, 1.2); tx(1208, ay+71, "Open notebook (EBRAINS Lab)", 12, "#1d4ed8", "bold", "middle")
rc(1056, ay+92, 304, 40, "#ffffff", "#15803d", 8, 1.2); tx(1208, ay+117, "Export data + provenance", 12, "#15803d", "bold", "middle")
rc(40, 932, 1320, 44, "#ffffff", "#d1d5db", 10, 1.2); tx(58, 959, "Reply…", 12.5, "#9ca3af")
tx(1360, 1003, f"Data: {D['versions']} · after Potjans & Diesmann (2014) Cereb Cortex 24:785 · HPC job status illustrative", 10, "#9ca3af", anchor="end")
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o)); print("ok", rows.sum(), lo_, hi_)
