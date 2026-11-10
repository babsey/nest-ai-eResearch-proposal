"""Mockup: MCP client showing NEST Desktop components (network graph, activity
explorer) and an Elephant spike-correlation plot.

Data come from nest_ei_network.py (NEST simulation of a balanced E/I network,
analysis with Elephant). Usage:
    python nest_ei_network.py nest_ei_network.npz      # in the .venv-nest environment
    python make_nest_ai_chat.py nest_ai_chat.svg nest_ei_network.npz
"""
import sys, html, math
import numpy as np
out, data = sys.argv[1], np.load(sys.argv[2])
t, n = data["t"], data["n"].astype(int)
NE, NI, T = int(data["NE"]), int(data["NI"]), float(data["T"])
rE, rI, cv = float(data["rE"]), float(data["rI"]), float(data["cv"])
ccEE, Cs = data["ccEE"], data["Cs"]
J, g, eta = float(data["J"]), float(data["g"]), float(data["eta"])
sp = t  # only its length is used (spike count)
versions = str(data["versions"])
Tshow = 1000.0
show = list(range(0, 24)) + list(range(NE, NE + 8))
meancc, sdcc = float(ccEE.mean()), float(ccEE.std())
# population rate (first second)
rbins = np.arange(0, Tshow + 5.0, 5.0)
popE = np.histogram(t[n < NE], rbins)[0] / NE / (5.0 / 1000)

o = []; E = html.escape
def tx(x, y, s, size=12, fill="#111", w="normal", anchor="start", fam=None, rot=None):
    f = f' font-family="{fam}"' if fam else ''
    tr = f' transform="rotate({rot} {x} {y})"' if rot else ''
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}"{f}{tr}>{E(s)}</text>')
def rc(x, y, w, h, fill, stroke="none", rx=0, sw=1, extra=""):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def ln(x1, y1, x2, y2, col="#6b7280", sw=1, extra=""):
    o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}" {extra}/>')

Wd, Ht = 1400, 1240
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{Ht}" viewBox="0 0 {Wd} {Ht}" font-family="Helvetica, Arial, sans-serif">')
o.append('<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#6b7280"/></marker>'
         '<marker id="ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d4ed8"/></marker>'
         '<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#dc2626"/></marker></defs>')
rc(0, 0, Wd, Ht, "#ffffff")
rc(20, 20, 1360, 1200, "#ffffff", "#9ca3af", 10, 1.5)
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "MCP client (e.g. Claude Desktop, VS Code)", 14, "#111", "bold")
tx(1360, 44, "connected: nest-mcp · nest-mcp · elephant-mcp", 12, "#6b7280", anchor="end")
tx(1360, 1232, f"Data: {versions} · seed 1", 10, "#9ca3af", anchor="end")

# user bubble
rc(700, 74, 660, 52, "#374151", rx=12)
tx(718, 96, "Build a balanced E/I network (400 excitatory, 100 inhibitory neurons),", 12.5, "#fff")
tx(718, 114, "simulate 5 s and show the activity and the spike correlations.", 12.5, "#fff")

# tool chips
chips = [("nest-mcp.build_network", "4 nodes · 6 connections", "#c2410c", "#fff7ed"),
         ("nest-mcp.simulate_network", "5000 ms · session NEST Server", "#c2410c", "#fff7ed"),
         ("nest-mcp.get_activity", f"{len(sp)} spikes", "#c2410c", "#fff7ed"),
         ("elephant-mcp.correlation_coefficient", "binned 10 ms · 200 neurons", "#15803d", "#f0fdf4")]
x = 40
for name, det, col, bg in chips:
    w = 322
    rc(x, 140, w, 40, bg, col, 6, 1)
    tx(x+12, 157, "✓ " + name, 11, col, "bold", fam="DejaVu Sans Mono, Menlo, monospace")
    tx(x+12, 173, det, 11, "#374151")
    x += w + 8

# cards
def card(x, y, w, h, uri, title, col):
    rc(x, y, w, h, "#ffffff", "#d1d5db", 10, 1.3)
    rc(x, y, w, 34, "#f9fafb", "#d1d5db", 10, 1.3); rc(x+1, y+20, w-2, 14, "#f9fafb")
    tx(x+14, y+22, title, 13, "#111", "bold")
    tx(x+w-12, y+22, uri, 9, col, anchor="end", fam="DejaVu Sans Mono, Menlo, monospace")
cy, ch = 196, 560
# ---- card 1: network graph ----
x1 = 40; w1 = 430
card(x1, cy, w1, ch, "ui://nest/network-graph", "Network graph", "#c2410c")
gy = cy + 60
# nodes
nodes = {"noise": (x1+70, gy+150, 26, "#fde68a", "#b45309"), "E": (x1+200, gy+80, 44, "#bfdbfe", "#1d4ed8"),
         "I": (x1+200, gy+240, 34, "#fecaca", "#dc2626"), "rec": (x1+345, gy+160, 26, "#e5e7eb", "#4b5563")}
def edge(a, b, col, mk, bend=0, label=None, lx=0, ly=0):
    xa, ya, ra = nodes[a][:3]; xb, yb, rb = nodes[b][:3]
    d = math.hypot(xb-xa, yb-ya); ux, uy = (xb-xa)/d, (yb-ya)/d
    sx, sy = xa+ux*ra, ya+uy*ra; ex, ey = xb-ux*(rb+3), yb-uy*(rb+3)
    mx, my = (sx+ex)/2 - uy*bend, (sy+ey)/2 + ux*bend
    o.append(f'<path d="M{sx:.1f},{sy:.1f} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="{col}" stroke-width="1.8" marker-end="url(#{mk})"/>')
    if label: tx(mx+lx, my+ly, label, 10.5, col, anchor="middle")
edge("noise", "E", "#b45309", "a", 0)
edge("noise", "I", "#b45309", "a", 0)
edge("E", "I", "#1d4ed8", "ab", -28)
edge("I", "E", "#dc2626", "ar", -28)
edge("E", "rec", "#6b7280", "a", 0); edge("I", "rec", "#6b7280", "a", 0)
# self loops
for k, col, mk in [("E", "#1d4ed8", "ab"), ("I", "#dc2626", "ar")]:
    xx, yy, rr = nodes[k][:3]
    o.append(f'<path d="M{xx-rr*0.5:.1f},{yy-rr*0.87:.1f} C{xx-rr*1.4:.1f},{yy-rr*2.4:.1f} {xx+rr*1.4:.1f},{yy-rr*2.4:.1f} {xx+rr*0.55:.1f},{yy-rr*0.9:.1f}" fill="none" stroke="{col}" stroke-width="1.8" marker-end="url(#{mk})"/>' if k == "E" else
             f'<path d="M{xx-rr*0.87:.1f},{yy+rr*0.5:.1f} C{xx-rr*2.4:.1f},{yy+rr*1.0:.1f} {xx-rr*1.0:.1f},{yy+rr*2.2:.1f} {xx-rr*0.45:.1f},{yy+rr*0.95:.1f}" fill="none" stroke="{col}" stroke-width="1.8" marker-end="url(#{mk})"/>')
for k, (xx, yy, rr, fc, sc) in nodes.items():
    o.append(f'<circle cx="{xx}" cy="{yy}" r="{rr}" fill="{fc}" stroke="{sc}" stroke-width="2"/>')
tx(nodes["E"][0], nodes["E"][1]-2, "E", 18, "#1e3a8a", "bold", "middle"); tx(nodes["E"][0], nodes["E"][1]+14, "n = 400", 10.5, "#1e3a8a", anchor="middle")
tx(nodes["I"][0], nodes["I"][1]-2, "I", 16, "#7f1d1d", "bold", "middle"); tx(nodes["I"][0], nodes["I"][1]+13, "n = 100", 10.5, "#7f1d1d", anchor="middle")
tx(nodes["noise"][0], nodes["noise"][1]+4, "PG", 11, "#78350f", "bold", "middle"); tx(nodes["noise"][0], nodes["noise"][1]+42, "Poisson input", 10.5, "#78350f", anchor="middle")
tx(nodes["rec"][0], nodes["rec"][1]+4, "SR", 11, "#1f2937", "bold", "middle"); tx(nodes["rec"][0], nodes["rec"][1]+42, "spike recorder", 10.5, "#1f2937", anchor="middle")
tx(x1+200, gy+312, "iaf_psc_delta · 10 % connectivity · delay 1.5 ms", 10.5, "#4b5563", anchor="middle")
ln(x1+90, gy+332, x1+114, gy+332, "#1d4ed8", 2); tx(x1+120, gy+336, "exc. J = 0.8 mV", 10.5, "#1e3a8a")
ln(x1+226, gy+332, x1+250, gy+332, "#dc2626", 2); tx(x1+256, gy+336, "inh. −gJ = −6.4 mV", 10.5, "#7f1d1d")
# parameter strip
py = cy + 410
rc(x1+14, py, w1-28, 96, "#fafafa", "#e5e7eb", 6, 1)
tx(x1+26, py+20, "Parameters", 12, "#111", "bold")
params = [("relative inhibition g", 8.0, 2, 10), ("external drive η", 1.1, 0.5, 2.5), ("weight J (mV)", 0.8, 0.1, 1.5)]
for i, (nm, v, lo, hi) in enumerate(params):
    yy = py + 40 + i*20
    tx(x1+26, yy+4, nm, 11, "#374151")
    sx0, sx1 = x1+180, x1+360
    ln(sx0, yy, sx1, yy, "#fdba74", 3)
    o.append(f'<circle cx="{sx0+(sx1-sx0)*(v-lo)/(hi-lo):.1f}" cy="{yy}" r="5.5" fill="#c2410c"/>')
    tx(sx1+30, yy+4, f"{v:g}", 11, "#111", "bold", "end")
rc(x1+14, cy+ch-40, w1-28, 28, "#ffffff", "#c2410c", 6, 1.2)
tx(x1+w1/2, cy+ch-21, "Open in NEST Desktop", 12, "#c2410c", "bold", "middle")

# ---- card 2: activity explorer ----
x2 = 485; w2 = 430
card(x2, cy, w2, ch, "ui://nest/activity-explorer", "Activity explorer", "#c2410c")
ax0, ax1 = x2+52, x2+w2-16
ry0, ry1 = cy+56, cy+340
shownE = list(range(0, 80)); shownI = list(range(NE, NE+20))
rows = shownE + shownI
def X(tt): return ax0 + (ax1-ax0)*tt/Tshow
rowh = (ry1-ry0)/len(rows)
for r_i, nid in enumerate(rows):
    ts = t[(n == nid) & (t < Tshow)]; col = "#1d4ed8" if nid < NE else "#dc2626"
    yy = ry0 + r_i*rowh
    for s in ts:
        o.append(f'<rect x="{X(s):.1f}" y="{yy:.1f}" width="1.6" height="{max(rowh-0.6,1):.1f}" fill="{col}"/>')
ln(ax0, ry1, ax1, ry1); ln(ax0, ry0, ax0, ry1)
tx(ax0-6, ry0+40, "E", 11, "#1d4ed8", "bold", "end"); tx(ax0-6, ry1-12, "I", 11, "#dc2626", "bold", "end")
tx(ax0-30, (ry0+ry1)/2, "neuron", 10.5, "#374151", anchor="middle", rot=-90)
# rate
hy0, hy1 = cy+370, cy+470
mx = popE.max()*1.1
pts = " ".join(f"{X(rbins[i]+2.5):.1f},{hy1-(hy1-hy0)*popE[i]/mx:.1f}" for i in range(len(popE)))
o.append(f'<polyline points="{pts}" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>')
ln(ax0, hy1, ax1, hy1); ln(ax0, hy0, ax0, hy1)
for tt in (0, 250, 500, 750, 1000):
    tx(X(tt), hy1+15, str(tt), 10, "#6b7280", anchor="middle")
tx((ax0+ax1)/2, hy1+30, "time (ms), first second of 5 s", 10.5, "#374151", anchor="middle")
tx(ax0-8, hy0+8, f"{int(mx)}", 10, "#6b7280", anchor="end"); tx(ax0-8, hy1, "0", 10, "#6b7280", anchor="end")
tx(ax0-30, (hy0+hy1)/2, "rate E (1/s)", 10.5, "#374151", anchor="middle", rot=-90)
sy = cy + 512
rc(x2+14, sy, w2-28, 34, "#f8fafc", "#e5e7eb", 6, 1)
tx(x2+26, sy+21, f"rate E {rE:.1f} 1/s · rate I {rI:.1f} 1/s · CV(ISI) {cv:.2f}", 11.5, "#1f2937")

# ---- card 3: elephant correlation ----
x3 = 930; w3 = 430
card(x3, cy, w3, ch, "ui://elephant/analysis-view", "Spike correlation", "#15803d")
hx0, hy0b = x3+40, cy+60; size = 230; k = len(show); cs = size/k
vmax = 0.1
def cmap(v):
    if np.isnan(v): return "#e5e7eb"
    v = max(-vmax, min(vmax, v))/vmax
    if v >= 0: r_, g_, b_ = 255, int(255*(1-v*0.85)), int(255*(1-v*0.9))
    else: r_, g_, b_ = int(255*(1+v*0.85)), int(255*(1+v*0.55)), 255
    return f"rgb({r_},{g_},{b_})"
for i in range(k):
    for j in range(k):
        col = "#9ca3af" if i == j else cmap(Cs[i, j])
        rc(hx0+j*cs, hy0b+i*cs, cs+0.3, cs+0.3, col)
o.append(f'<rect x="{hx0}" y="{hy0b}" width="{size}" height="{size}" fill="none" stroke="#6b7280"/>')
sep = 24*cs
ln(hx0+sep, hy0b, hx0+sep, hy0b+size, "#111", 1.2); ln(hx0, hy0b+sep, hx0+size, hy0b+sep, "#111", 1.2)
tx(hx0+sep/2, hy0b-6, "E (24)", 10.5, "#1d4ed8", anchor="middle"); tx(hx0+sep+(size-sep)/2, hy0b-6, "I (8)", 10.5, "#dc2626", anchor="middle")
# colorbar
cbx = hx0+size+18
for i in range(60):
    v = vmax - 2*vmax*i/59
    rc(cbx, hy0b+i*size/60, 12, size/60+0.5, cmap(v))
o.append(f'<rect x="{cbx}" y="{hy0b}" width="12" height="{size}" fill="none" stroke="#6b7280"/>')
for v in (vmax, 0, -vmax):
    tx(cbx+18, hy0b+(vmax-v)/(2*vmax)*size+4, f"{v:+.2f}" if v else "0", 10, "#374151")
tx(cbx+60, hy0b+size/2, "correlation coefficient", 10.5, "#374151", anchor="middle", rot=90)
# histogram
gx0, gx1 = x3+52, x3+w3-24; gy0, gy1 = cy+330, cy+470
bins = np.linspace(-0.15, 0.2, 36); hcount, _ = np.histogram(ccEE, bins)
hm = hcount.max()*1.1
bwid = (gx1-gx0)/len(hcount)
for i, c in enumerate(hcount):
    hh = (gy1-gy0)*c/hm
    rc(gx0+i*bwid+0.5, gy1-hh, bwid-1, hh, "#86efac", "#15803d", 0, 0.6)
ln(gx0, gy1, gx1, gy1); ln(gx0, gy0, gx0, gy1)
def GX(v): return gx0 + (gx1-gx0)*(v-bins[0])/(bins[-1]-bins[0])
ln(GX(meancc), gy0, GX(meancc), gy1, "#14532d", 1.5, 'stroke-dasharray="4 3"')
tx(GX(meancc)+6, gy0+12, f"mean {meancc:.3f}", 10.5, "#14532d")
for v in (-0.1, 0, 0.1, 0.2):
    tx(GX(v), gy1+15, f"{v:g}", 10, "#6b7280", anchor="middle")
tx((gx0+gx1)/2, gy1+30, f"correlation coefficient, E–E pairs (n = {len(ccEE)})", 10.5, "#374151", anchor="middle")
tx(gx0-30, (gy0+gy1)/2, "pairs", 10.5, "#374151", anchor="middle", rot=-90)
sy = cy + 512
rc(x3+14, sy, w3-28, 34, "#f0fdf4", "#bbf7d0", 6, 1)
tx(x3+26, sy+15, "elephant.spike_train_correlation.correlation_coefficient", 10.5, "#14532d", fam="DejaVu Sans Mono, Menlo, monospace")
tx(x3+26, sy+29, "BinnedSpikeTrain, bin 10 ms, 0.2–5 s · NEAO: correlation coefficient", 10.5, "#14532d")

# AI answer
ay = cy + ch + 16
rc(40, ay, 1000, 112, "#f9fafb", "#e5e7eb", 12, 1)
lines = [f"The network is in an asynchronous irregular state: excitatory neurons fire at {rE:.1f} spikes/s, inhibitory at {rI:.1f} spikes/s,",
         f"with irregular spike trains (CV of the inter-spike intervals {cv:.2f}). Pairwise correlations are weak: mean {meancc:.3f} ± {sdcc:.3f}",
         "(E–E pairs, 10 ms bins), as expected when strong inhibition balances excitation.",
         "Want me to lower g to 4 and show how the network moves towards synchrony?"]
for i, s in enumerate(lines):
    tx(58, ay+26+i*20, s, 12.5, "#1f2937")
rc(1056, ay, 304, 52, "#ffffff", "#c2410c", 8, 1.2); tx(1208, ay+31, "Show simulation script", 12, "#c2410c", "bold", "middle")
rc(1056, ay+60, 304, 52, "#ffffff", "#15803d", 8, 1.2); tx(1208, ay+91, "Export data + provenance (FAIR)", 12, "#15803d", "bold", "middle")
# code view: excerpt of nest_ei_network.py (ui://nest/simulation-script)
code = ["import nest",
        'nest.set(resolution=0.1, rng_seed=1)',
        'E = nest.Create("iaf_psc_delta", 400, params=params)',
        'I = nest.Create("iaf_psc_delta", 100, params=params)',
        'noise = nest.Create("poisson_generator", params={"rate": eta * nu_thr * CE * 1000.0})',
        'rec = nest.Create("spike_recorder")',
        'nest.Connect(noise, E + I, syn_spec={"weight": J, "delay": 1.5})',
        'nest.Connect(E, E + I, {"rule": "fixed_indegree", "indegree": 40}, {"weight": J, "delay": 1.5})',
        'nest.Connect(I, E + I, {"rule": "fixed_indegree", "indegree": 10}, {"weight": -g * J, "delay": 1.5})',
        'nest.Connect(E + I, rec)',
        'nest.Simulate(5000.0)']
cvy = 900
card(40, cvy, 1320, 250, "ui://nest/simulation-script", "Code view · PyNEST script (excerpt)", "#c2410c")
rc(54, cvy+46, 1292, 194, "#f8fafc", "#e5e7eb", 6, 1)
for i, line in enumerate(code):
    tx(68, cvy+68+i*16, line, 11, "#1f2937", fam="DejaVu Sans Mono, Menlo, monospace")
# input
rc(40, 1166, 1320, 44, "#ffffff", "#d1d5db", 10, 1.2)
tx(58, 1193, "Reply…", 12.5, "#9ca3af")
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o))
print(f"rE={rE:.2f} rI={rI:.2f} cv={cv:.2f} cc={meancc:.4f}±{sdcc:.4f} spikes={len(sp)} popmax={popE.max():.0f}")
