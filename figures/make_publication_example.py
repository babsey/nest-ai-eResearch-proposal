"""Mockup: load a model from a publication (Brunel 2000) into NEST AI and test it.
Simulations: brunel_states.npz from brunel_states.py (real NEST runs). Publication lookup,
parameter extraction and the state-diagram boundaries are ILLUSTRATIVE.
Usage: python make_publication_example.py out.svg brunel_states.npz
"""
import sys, html
import numpy as np
out, D = sys.argv[1], np.load(sys.argv[2])
keys = [str(k) for k in D["keys"]]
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
rc(0, 0, W, H, "#ffffff")
rc(20, 20, 1360, 970, "#ffffff", "#9ca3af", 10, 1.5)
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "MCP client (e.g. Claude Desktop, Jupyter AI) · reproduce a publication", 14, "#111", "bold")
tx(1360, 44, "connected: nest-desktop-mcp · nest-mcp · elephant-mcp", 12, "#6b7280", anchor="end")
rc(40, 68, 580, 52, "#ecfdf5", "#10b981", 6, 1.2)
tx(52, 88, f"Simulations: {D['versions']}, real runs (down-scaled network)", 12, "#065f46", "bold")
tx(52, 106, "Publication lookup, extraction and state-diagram boundaries are illustrative", 11.5, "#065f46")
rc(640, 66, 720, 54, "#374151", rx=12)
tx(658, 88, "Load the network model from Brunel (2000), J Comput Neurosci, run the four", 12.5, "#fff")
tx(658, 106, "example states in NEST and check whether they match the paper.", 12.5, "#fff")
chips = [("nest-mcp.find_model", "DOI → NEST example brunel_delta_nest.py", "#1d4ed8", "#eff6ff"),
         ("nest-desktop-mcp.load_project", "parameters from paper, user-confirmed", "#c2410c", "#fff7ed"),
         ("nest-mcp.simulate_network", "4 states · 10 000 neurons · 1 s each", "#1d4ed8", "#eff6ff"),
         ("elephant-mcp.cv · fanofactor · psd", "regularity, synchrony, oscillation", "#15803d", "#f0fdf4")]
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

# ---- card 1: publication and extracted parameters ----
x1, w1 = 40, 430
card(x1, cy, w1, ch, "ui://nest-desktop/network-graph", "From publication to model", "#c2410c")
rc(x1+14, cy+46, w1-28, 96, "#f8fafc", "#cbd5e1", 6, 1)
tx(x1+26, cy+66, "Dynamics of sparsely connected networks of", 12, "#111", "bold")
tx(x1+26, cy+82, "excitatory and inhibitory spiking neurons", 12, "#111", "bold")
tx(x1+26, cy+100, "N. Brunel · J Comput Neurosci 8:183–208 (2000)", 11, "#374151")
tx(x1+26, cy+116, "DOI 10.1023/A:1008925309027 [verify]", 10.5, "#1d4ed8", fam=MONO)
tx(x1+26, cy+132, "Found: NEST example brunel_delta_nest.py", 10.5, "#15803d")
tx(x1+26, cy+168, "Extracted parameters (confirm before use)", 12, "#111", "bold")
params = [("neuron model", "LIF, delta synapses", "Methods"), ("N_E / N_I", "10 000 / 2 500 (paper)", "Methods"),
          ("C_E = 0.1 N_E", "1 000 (here 800)", "Methods"), ("J", "0.1 mV", "Methods"),
          ("delay D", "1.5 ms", "Methods"), ("θ / V_r / τ_rp", "20 / 10 mV / 2 ms", "Methods"),
          ("g, ν_ext/ν_thr", "4 sets (A–D)", "Fig. 8")]
for i, (k, v, src) in enumerate(params):
    yy = cy + 190 + i*24
    if i % 2 == 0: rc(x1+14, yy-15, w1-28, 24, "#f8fafc")
    o.append(f'<rect x="{x1+22}" y="{yy-10}" width="11" height="11" rx="2" fill="#15803d"/>'); tx(x1+27.5, yy-1, "✓", 9, "#fff", "bold", "middle")
    tx(x1+42, yy, k, 10.5, "#374151"); tx(x1+190, yy, v, 10.5, "#111", "bold"); tx(x1+w1-24, yy, src, 9.5, "#6b7280", anchor="end")
tx(x1+26, cy+372, "Source of each value is shown; the user confirms", 10.5, "#6b7280")
tx(x1+26, cy+386, "before the AI builds the network (provenance kept).", 10.5, "#6b7280")
rc(x1+14, cy+402, w1-28, 82, "#fff7ed", "#fdba74", 6, 1)
tx(x1+26, cy+422, "Deviation from the paper (flagged by the AI)", 11, "#9a3412", "bold")
tx(x1+26, cy+440, "Network down-scaled to N = 10 000, C_E = 800 to run", 10.5, "#7c2d12")
tx(x1+26, cy+455, "in the session; full scale (12 500 neurons, C_E = 1 000)", 10.5, "#7c2d12")
tx(x1+26, cy+470, "as an HPC job for a quantitative comparison.", 10.5, "#7c2d12")
rc(x1+14, cy+ch-40, w1-28, 28, "#ffffff", "#c2410c", 6, 1.2); tx(x1+w1/2, cy+ch-21, "Open in NEST Desktop", 12, "#c2410c", "bold", "middle")

# ---- card 2: state diagram + rasters ----
x2, w2 = 485, 430
card(x2, cy, w2, ch, "ui://nest-desktop/activity-explorer", "Four states, simulated", "#c2410c")
px0, py0, pw, ph = x2+60, cy+52, 170, 150
rc(px0, py0, pw, ph, "#f8fafc", "#9ca3af")
def P(g, eta): return px0 + pw*(g-2)/(6.5-2), py0 + ph - ph*(eta-0.5)/(4.5-0.5)
# illustrative regions
gx4 = P(4, 0)[0]
rc(px0, py0, gx4-px0, ph, "#fee2e2", extra='fill-opacity="0.6"'); tx(px0+6, py0+14, "SR", 10, "#991b1b", "bold")
rc(gx4, P(0, 1.4)[1], px0+pw-gx4, py0+ph-P(0, 1.4)[1], "#e0e7ff", extra='fill-opacity="0.8"'); tx(px0+pw-6, py0+ph-6, "SI slow", 9.5, "#3730a3", "bold", "end")
rc(gx4, py0, px0+pw-gx4, P(0, 3.2)[1]-py0, "#fef3c7", extra='fill-opacity="0.9"'); tx(px0+pw-6, py0+14, "SI fast", 9.5, "#92400e", "bold", "end")
tx(gx4+8, P(0, 2.4)[1], "AI", 10, "#065f46", "bold")
for k in keys:
    x_, y_ = P(float(D[f"{k}_g"]), float(D[f"{k}_eta"]))
    o.append(f'<circle cx="{x_:.1f}" cy="{y_:.1f}" r="7" fill="#111"/>'); tx(x_, y_+4, k, 9, "#fff", "bold", "middle")
for gv in (2, 4, 6): tx(P(gv, 0.5)[0], py0+ph+13, str(gv), 9.5, "#6b7280", anchor="middle")
tx(px0+pw/2, py0+ph+26, "relative inhibition g", 10, "#374151", anchor="middle")
for ev in (1, 2, 3, 4): tx(px0-5, P(2, ev)[1]+3, str(ev), 9.5, "#6b7280", anchor="end")
tx(px0-24, py0+ph/2, "ν_ext / ν_thr", 10, "#374151", anchor="middle", rot=-90)
tx(px0+pw+14, py0+20, "state diagram after", 10, "#6b7280"); tx(px0+pw+14, py0+34, "Brunel (2000),", 10, "#6b7280"); tx(px0+pw+14, py0+48, "boundaries sketched", 10, "#6b7280")
# rasters 2x2
rw, rh = 190, 104
for i, k in enumerate(keys):
    rx_ = x2+18 + (i % 2)*(rw+16); ry_ = cy+262 + (i // 2)*(rh+30)
    rc(rx_, ry_, rw, rh, "#fafafa", "#e5e7eb", 3)
    t, n = D[f"{k}_t"], D[f"{k}_n"]
    for a, b in zip(t, n):
        o.append(f'<rect x="{rx_+rw*(a-700)/200:.1f}" y="{ry_+rh*b/60:.1f}" width="1.6" height="{rh/60:.1f}" fill="#1d4ed8"/>')
    tx(rx_, ry_-6, f"{k}  {D[f'{k}_name']}", 10.5, "#111", "bold")
rc(x2+14, cy+ch-48, w2-28, 34, "#f8fafc", "#e5e7eb", 6, 1)
tx(x2+26, cy+ch-27, "Rasters: 60 E neurons, 700–900 ms · paper parameters", 11, "#1f2937")

# ---- card 3: comparison ----
x3, w3 = 930, 430
card(x3, cy, w3, ch, "ui://nest-desktop/analysis-view", "Paper vs. simulation", "#15803d")
expect = {"A": ("regular, synchronous", "low CV, high synchrony"), "B": ("irregular, asynchronous", "CV ≈ 1, low synchrony"),
          "C": ("irregular, fast oscillation", "high CV, fast peak"), "D": ("irregular, slow oscillation", "low rate, slow peak")}
def verdict(k):
    cv, sy, fp, r = (float(D[f"{k}_{f}"]) for f in ("cv", "sync", "fpk", "rate"))
    if k == "A": return "✓" if cv < 0.2 and sy > 20 else "~"
    if k == "B": return "✓" if cv > 0.7 and sy < 3 else "~"
    if k == "C": return "✓" if cv > 0.5 and fp > 100 else "~"
    if k == "D": return "✓" if fp < 60 and r < 20 else "~"
hdr = ["", "rate", "CV", "sync.", "peak", ""]
xs = [x3+24, x3+186, x3+238, x3+290, x3+346, x3+398]
yy = cy + 60
for x_, h_ in zip(xs, hdr): tx(x_, yy, h_, 10, "#6b7280", "bold", "middle" if h_ else "start")
for i, k in enumerate(keys):
    y_ = cy + 84 + i*70
    rc(x3+14, y_-16, w3-28, 62, "#f8fafc" if i % 2 == 0 else "#ffffff", "#e5e7eb", 6, 1)
    tx(x3+24, y_, f"{k}  {D[f'{k}_name']}", 11, "#111", "bold")
    tx(x3+24, y_+16, "paper: " + expect[k][0], 10, "#374151")
    tx(x3+24, y_+30, "expect: " + expect[k][1], 10, "#6b7280")
    vals = [f"{float(D[f'{k}_rate']):.0f}", f"{float(D[f'{k}_cv']):.2f}", f"{float(D[f'{k}_sync']):.1f}", f"{float(D[f'{k}_fpk']):.0f} Hz"]
    for x_, v in zip(xs[1:5], vals): tx(x_, y_+16, v, 10.5, "#111", anchor="middle")
    vd = verdict(k)
    o.append(f'<circle cx="{xs[5]}" cy="{y_+11}" r="11" fill="{"#16a34a" if vd == "✓" else "#f59e0b"}"/>'); tx(xs[5], y_+16, vd, 12, "#fff", "bold", "middle")
ly = cy + 84 + 4*70
for i, s in enumerate(["rate: spikes/s · CV of inter-spike intervals · sync.: Fano factor",
                       "of the population count (1 ms) · peak: population spectrum",
                       "✓ qualitative match · ~ partial (B less irregular than in the",
                       "paper, likely due to down-scaling C_E 1 000 → 800)"]):
    tx(x3+24, ly+i*15, s, 10, "#6b7280")
rc(x3+14, cy+ch-48, w3-28, 34, "#f0fdf4", "#bbf7d0", 6, 1)
tx(x3+26, cy+ch-27, "Reproduction report with provenance exported", 11, "#14532d", "bold")

ay = cy + ch + 16
rc(40, ay, 1000, 132, "#f9fafb", "#e5e7eb", 12, 1)
nm = sum(verdict(k) == "✓" for k in keys)
lines = ["I found the model in the NEST examples (brunel_delta_nest.py) and checked its parameters against the paper; you confirmed them.",
         f"I ran the four example states. {nm} of 4 match the paper qualitatively: A is regular and synchronous, C shows a fast and D a slow",
         "population oscillation. State B is asynchronous but less irregular than in the paper (CV 0.36 instead of near 1), probably because",
         "I reduced the in-degree to 800 to run it in the session. I can submit the full-scale network as an HPC job for an exact comparison.",
         "The reproduction report lists every parameter with its source in the paper and the NEST and Elephant versions."]
for i, s in enumerate(lines): tx(58, ay+26+i*20, s, 12.5, "#1f2937")
rc(1056, ay, 304, 40, "#ffffff", "#7c3aed", 8, 1.2); tx(1208, ay+25, "Run full scale on HPC", 12, "#6d28d9", "bold", "middle")
rc(1056, ay+46, 304, 40, "#ffffff", "#15803d", 8, 1.2); tx(1208, ay+71, "Download reproduction report", 12, "#15803d", "bold", "middle")
rc(1056, ay+92, 304, 40, "#ffffff", "#1d4ed8", 8, 1.2); tx(1208, ay+117, "Publish to EBRAINS KG / Zenodo", 12, "#1d4ed8", "bold", "middle")
rc(40, 932, 1320, 44, "#ffffff", "#d1d5db", 10, 1.2); tx(58, 959, "Reply…", 12.5, "#9ca3af")
tx(1360, 1003, f"Simulations: {D['versions']} (real) · lookup, extraction, diagram boundaries illustrative · after Brunel (2000)", 10, "#9ca3af", anchor="end")
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o)); print("ok", [verdict(k) for k in keys])
