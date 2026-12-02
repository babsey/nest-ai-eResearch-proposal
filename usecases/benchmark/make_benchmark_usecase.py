"""Mockup: cross-simulator benchmark for AI-assisted modelling (WP6) with NEST, Brian 2,
NEURON and Nengo. ALL VALUES ARE ILLUSTRATIVE (invented to show the layout).
Usage: python make_benchmark_usecase.py out.svg
"""
import html
import sys

import numpy as np

out = sys.argv[1]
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
sims = [("NEST", "#1d4ed8"), ("Brian 2", "#0891b2"), ("NEURON", "#7c3aed"), ("Nengo", "#ea580c")]
tasks = ["T1 build E/I network", "T2 custom neuron model", "T3 STDP synapse", "T4 correlation analysis",
         "T5 fix parameter error", "T6 export runnable script"]
# illustrative success rates (%) [task][sim] for generic AI (G) and AI + spec adapter (A); None = not applicable
G = [[55, 60, 40, 45], [35, 50, 30, None], [25, 35, 20, None], [50, 50, 45, 40], [20, 25, 15, 20], [60, 65, 50, 55]]
A = [[95, 90, 85, 85], [85, 85, 75, None], [80, 75, 65, None], [95, 90, 90, 80], [75, 70, 65, 60], [100, 95, 95, 90]]
W, H = 1400, 1010
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
o.append('<defs><marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#374151"/></marker></defs>')
rc(0, 0, W, H, "#ffffff")
rc(20, 20, 1360, 970, "#ffffff", "#9ca3af", 10, 1.5)
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "NEST AI benchmark dashboard (WP6) · AI-assisted modelling across simulators", 14, "#111", "bold")
tx(1360, 44, "run: benchmark v1 · 6 tasks × 4 simulators × 2 conditions × 20 repetitions", 12, "#6b7280", anchor="end")
rc(40, 68, 580, 52, "#fef3c7", "#d97706", 6, 1.2)
tx(52, 88, "ILLUSTRATIVE VALUES — layout of the planned benchmark, not results", 12, "#92400e", "bold")
tx(52, 106, "brian-mcp, neuron-mcp, nengo-mcp would be adapters following the NEST AI spec", 11.5, "#92400e")
rc(640, 66, 720, 54, "#374151", rx=12)
tx(658, 88, "Run the modelling benchmark on NEST, Brian 2, NEURON and Nengo, with a generic", 12.5, "#fff")
tx(658, 106, "AI assistant and with the spec adapters, and compare validity and runtime.", 12.5, "#fff")
def card(x, y, w, h, title, col, sub=""):
    rc(x, y, w, h, "#ffffff", "#d1d5db", 10, 1.3)
    rc(x, y, w, 34, "#f9fafb", "#d1d5db", 10, 1.3); rc(x+1, y+20, w-2, 14, "#f9fafb")
    tx(x+14, y+22, title, 13, "#111", "bold")
    if sub: tx(x+w-12, y+22, sub, 9, col, anchor="end", fam=MONO)
cy, ch = 136, 610

# ---- card 1: benchmark harness ----
x1, w1 = 40, 400
card(x1, cy, w1, ch, "Benchmark harness", "#c2410c", "benchmark/tasks/*.json")
def box(x, y, w, h, title, sub, col, bg):
    rc(x, y, w, h, bg, col, 8, 1.6); tx(x+w/2, y+20, title, 12, col, "bold", "middle")
    if sub: tx(x+w/2, y+36, sub, 10, "#374151", anchor="middle")
bx = x1+60; bw = 280
box(bx, cy+52, bw, 44, "Task specification", "same JSON task for every simulator", "#374151", "#f9fafb")
box(bx, cy+120, bw, 44, "AI host", "generic AI  vs.  AI + spec adapter", "#111827", "#f3f4f6")
for k, (nm, col) in enumerate(sims):
    xx = x1+24 + k*90
    rc(xx, cy+196, 82, 40, "#ffffff", col, 8, 1.6); tx(xx+41, cy+214, nm, 11, col, "bold", "middle")
    tx(xx+41, cy+228, ["nest-mcp", "brian-mcp", "neuron-mcp", "nengo-mcp"][k], 8.5, "#6b7280", anchor="middle", fam=MONO)
    ln(xx+41, cy+164, xx+41, cy+193, "#374151", 1.3, 'marker-end="url(#ag)"')
    ln(xx+41, cy+236, xx+41, cy+266, "#374151", 1.3, 'marker-end="url(#ag)"')
ln(bx+bw/2, cy+96, bx+bw/2, cy+117, "#374151", 1.5, 'marker-end="url(#ag)"')
box(bx, cy+270, bw, 44, "Validator", "Elephant statistics vs. reference solution", "#15803d", "#f0fdf4")
ln(bx+bw/2, cy+314, bx+bw/2, cy+336, "#374151", 1.5, 'marker-end="url(#ag)"')
box(bx, cy+340, bw, 44, "Score", "valid · time · prompts · errors", "#7c3aed", "#f5f3ff")
ty = cy + 404
tx(x1+20, ty, "Tasks", 12, "#111", "bold")
for i, t in enumerate(tasks):
    tx(x1+20, ty+20+i*18, t, 10.5, "#374151")
tx(x1+20, ty+20+len(tasks)*18+6, "valid = runs + matches the reference within tolerance", 10, "#6b7280")
rc(x1+14, cy+ch-40, w1-28, 28, "#ffffff", "#c2410c", 6, 1.2); tx(x1+w1/2, cy+ch-21, "Open benchmark repository", 12, "#c2410c", "bold", "middle")

# ---- card 2: validity heatmap ----
x2, w2 = 455, 480
card(x2, cy, w2, ch, "Valid outputs per task (%)", "#15803d", "ui://elephant/analysis-view")
hx0, hy0 = x2+150, cy+84; cw, chh = 39, 40
def cmap(v):
    if v is None: return "#f3f4f6"
    a = v / 100
    return f"rgb({int(254-200*a)},{int(226-40*a+20*a)},{int(226-150*a)})"
for k, (nm, col) in enumerate(sims):
    tx(hx0 + k*2*cw + cw, hy0-24, nm, 10.5, col, "bold", "middle")
    tx(hx0 + k*2*cw + cw/2, hy0-8, "G", 9.5, "#6b7280", anchor="middle"); tx(hx0 + k*2*cw + 1.5*cw, hy0-8, "A", 9.5, "#111", "bold", "middle")
for i, t in enumerate(tasks):
    yy = hy0 + i*chh
    tx(hx0-8, yy+chh/2+4, t, 10, "#374151", anchor="end")
    for k in range(4):
        for c, M in enumerate((G, A)):
            v = M[i][k]; xx = hx0 + k*2*cw + c*cw
            rc(xx, yy, cw-2, chh-2, cmap(v), "#ffffff", 3)
            tx(xx+cw/2-1, yy+chh/2+4, "n/a" if v is None else f"{v}", 10, "#9ca3af" if v is None else "#111", anchor="middle")
mean = lambda M, k: np.mean([M[i][k] for i in range(len(tasks)) if M[i][k] is not None])
yy = hy0 + len(tasks)*chh + 6
tx(hx0-8, yy+chh/2+4, "mean", 10.5, "#111", "bold", "end")
for k in range(4):
    for c, M in enumerate((G, A)):
        xx = hx0 + k*2*cw + c*cw
        rc(xx, yy, cw-2, chh-2, "#ffffff", "#9ca3af", 3); tx(xx+cw/2-1, yy+chh/2+4, f"{mean(M, k):.0f}", 10.5, "#111", "bold", "middle")
ly = yy + chh + 26
tx(x2+20, ly, "G = generic AI assistant · A = AI + spec adapter (tools, validation, docs)", 10.5, "#374151")
tx(x2+20, ly+16, "n/a: task not meaningful for Nengo (NEF, no custom spiking dynamics)", 10.5, "#374151")
tx(x2+20, ly+32, "20 repetitions per cell; colour = share of valid outputs", 10.5, "#374151")
rc(x2+14, cy+ch-48, w2-28, 34, "#f0fdf4", "#bbf7d0", 6, 1)
tx(x2+26, cy+ch-27, "Largest gains on tasks that need validation (T2, T3, T5)", 11, "#14532d", "bold")

# ---- card 3: reference network runtime + agreement ----
x3, w3 = 950, 410
card(x3, cy, w3, ch, "Reference network", "#1d4ed8", "Brunel network, 10 000 neurons")
bx0, bx1, by0, by1 = x3+70, x3+w3-24, cy+70, cy+290
build = [1.2, 2.5, 6.8, 3.1]; simt = [4.0, 6.5, 18.0, 9.0]
mx = max(b+s for b, s in zip(build, simt)) * 1.15
bw_ = (bx1-bx0)/4
for k, (nm, col) in enumerate(sims):
    xx = bx0 + k*bw_ + bw_*0.2; w_ = bw_*0.6
    hb = (by1-by0)*build[k]/mx; hs = (by1-by0)*simt[k]/mx
    rc(xx, by1-hb, w_, hb, col, "none", 2, 1, 'fill-opacity="0.45"')
    rc(xx, by1-hb-hs, w_, hs, col, "none", 2)
    tx(xx+w_/2, by1+15, nm, 10, col, "bold", "middle")
ln(bx0, by1, bx1, by1); ln(bx0, by0, bx0, by1)
for v in (0, 10, 20): tx(bx0-6, by1-(by1-by0)*v/mx+4, str(v), 10, "#6b7280", anchor="end")
tx(bx0-34, (by0+by1)/2, "wall time (s), illustrative", 10.5, "#374151", anchor="middle", rot=-90)
rc(x3+30, by1+30, 14, 10, "#9ca3af", extra='fill-opacity="0.45"'); tx(x3+50, by1+39, "build", 10.5, "#374151")
rc(x3+110, by1+30, 14, 10, "#6b7280"); tx(x3+130, by1+39, "simulate 1 s", 10.5, "#374151")
# agreement table
ty = by1 + 72
tx(x3+20, ty, "Cross-simulator agreement (Elephant)", 12, "#111", "bold")
rows = [("rate E (1/s)", ["17.3", "17.0", "17.6", "—"]), ("CV(ISI)", ["1.03", "1.01", "1.05", "—"]), ("mean corr.", ["0.035", "0.034", "0.037", "—"]), ("within tolerance", ["ref.", "✓", "✓", "n/a"])]
for k, (nm, col) in enumerate(sims): tx(x3+170+k*58, ty+22, nm, 10, col, "bold", "middle")
for i, (lab, vals) in enumerate(rows):
    yy = ty + 42 + i*20
    tx(x3+24, yy, lab, 10.5, "#374151")
    for k, v in enumerate(vals): tx(x3+170+k*58, yy, v, 10.5, "#111", anchor="middle")
tx(x3+24, ty+132, "NEST row = real values from the chat example; others invented", 10, "#9ca3af")
rc(x3+14, cy+ch-48, w3-28, 34, "#eff6ff", "#bfdbfe", 6, 1)
tx(x3+26, cy+ch-27, "Same task spec → comparable, validated results", 11, "#1e3a8a", "bold")

ay = cy + ch + 16
rc(40, ay, 1000, 132, "#f9fafb", "#e5e7eb", 12, 1)
lines = ["Across all four simulators, the AI produced valid models much more often with the spec adapters than as a generic",
         "assistant, especially for custom neuron models, plasticity and finding parameter errors, where the adapters validate input",
         "and return structured errors. The same reference network gave matching statistics in NEST, Brian 2 and NEURON.",
         "Nengo does not support custom spiking dynamics, so two tasks do not apply. (All numbers above are illustrative.)",
         "Shall I add a task for multi-compartment neurons, where NEURON and Arbor are the natural targets?"]
for i, s in enumerate(lines): tx(58, ay+26+i*20, s, 12.5, "#1f2937")
rc(1056, ay, 304, 40, "#ffffff", "#c2410c", 8, 1.2); tx(1208, ay+25, "Show task specifications", 12, "#c2410c", "bold", "middle")
rc(1056, ay+46, 304, 40, "#ffffff", "#1d4ed8", 8, 1.2); tx(1208, ay+71, "Download results (CSV)", 12, "#1d4ed8", "bold", "middle")
rc(1056, ay+92, 304, 40, "#ffffff", "#15803d", 8, 1.2); tx(1208, ay+117, "Publish benchmark report", 12, "#15803d", "bold", "middle")
rc(40, 932, 1320, 44, "#ffffff", "#d1d5db", 10, 1.2); tx(58, 959, "Reply…", 12.5, "#9ca3af")
tx(1360, 1003, "Illustrative values · Brian 2, NEURON, Nengo adapters hypothetical · NEST reference row from nest_ei_network.npz", 10, "#9ca3af", anchor="end")
o.append("</svg>")
with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(o)); print("ok")
