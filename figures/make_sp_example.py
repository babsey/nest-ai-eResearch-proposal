"""Mockup: NEST AI with homeostatic structural plasticity (Rotter lab, Freiburg):
engram formation after stimulation. Data: sp_engram.npz from sp_engram.py (NEST).
Usage: python make_sp_example.py out.svg sp_engram.npz
"""
import sys, html
import numpy as np
out, D = sys.argv[1], np.load(sys.argv[2])
t, rS, rN = D["t"], D["rate_S"], D["rate_N"]
kSS, kNN, kSN, kin = D["k_SS"], D["k_NN"], D["k_SN"], D["kin"]
NE, NS, target, A = int(D["NE"]), int(D["NS"]), float(D["target"]), D["A"]
ph = [(p.split("|")[0], float(p.split("|")[1])) for p in D["phases"]]
t1, t2, t3 = ph[0][1], ph[0][1] + ph[1][1], ph[0][1] + ph[1][1] + ph[2][1]
pSS, pNN, pSN = kSS / NS, kNN / (NE - NS), kSN / NS
def at(arr, tt): return float(arr[np.argmin(np.abs(t - tt))])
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
o.append('<defs><marker id="ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d4ed8"/></marker>'
         '<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#dc2626"/></marker>'
         '<marker id="ay" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#b45309"/></marker></defs>')
rc(0, 0, W, H, "#ffffff")
rc(20, 20, 1360, 970, "#ffffff", "#9ca3af", 10, 1.5)
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "MCP client (e.g. Claude Desktop, VS Code) · structural plasticity", 14, "#111", "bold")
tx(1360, 44, "connected: nest-desktop-mcp · nest-mcp · elephant-mcp", 12, "#6b7280", anchor="end")
rc(40, 68, 580, 52, "#ecfdf5", "#10b981", 6, 1.2)
tx(52, 88, f"Data: {D['versions']} structural plasticity (MSP), real simulation", 12, "#065f46", "bold")
tx(52, 106, "Simplified re-implementation of the Gallinaro & Rotter protocol", 11.5, "#065f46")
rc(640, 66, 720, 54, "#374151", rx=12)
tx(658, 88, "Grow a network by homeostatic structural plasticity, stimulate 10 % of the", 12.5, "#fff")
tx(658, 106, "excitatory neurons, and show whether a cell assembly (engram) forms.", 12.5, "#fff")
chips = [("nest-desktop-mcp.build_network", "E 400 · I 100 · E–E synapses start at zero", "#c2410c", "#fff7ed"),
         ("nest-mcp.simulate_network", f"grow {t1:.0f} s → stimulate {ph[1][1]:.0f} s → relax {ph[2][1]:.0f} s", "#1d4ed8", "#eff6ff"),
         ("nest-mcp.get_connectivity", "E–E connections every 1 s (rewiring)", "#1d4ed8", "#eff6ff"),
         ("elephant-mcp.mean_firing_rate", "stimulated vs. other neurons", "#15803d", "#f0fdf4")]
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

# ---- card 1 ----
x1, w1 = 40, 430
card(x1, cy, w1, ch, "ui://nest-desktop/network-graph", "Network with rewiring", "#c2410c")
nodes = {"S": (x1+120, cy+150, 40, "#c7d2fe", "#4338ca", "E stim"), "N": (x1+300, cy+150, 48, "#bfdbfe", "#1d4ed8", "E other"),
         "I": (x1+210, cy+310, 36, "#fecaca", "#dc2626", "I"), "st": (x1+120, cy+62, 20, "#fde68a", "#b45309", "")}
for k, (xx, yy, rr, fc, sc, lab) in nodes.items():
    pass
def arc(a, b, col, mk, bend=0, dash=""):
    xa, ya, ra = nodes[a][:3]; xb, yb, rb = nodes[b][:3]
    d = np.hypot(xb-xa, yb-ya); ux, uy = (xb-xa)/d, (yb-ya)/d
    sx, sy, ex, ey = xa+ux*ra, ya+uy*ra, xb-ux*(rb+3), yb-uy*(rb+3)
    mx, my = (sx+ex)/2 - uy*bend, (sy+ey)/2 + ux*bend
    o.append(f'<path d="M{sx:.1f},{sy:.1f} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="{col}" stroke-width="2" {dash} marker-end="url(#{mk})"/>')
arc("S", "N", "#1d4ed8", "ab", -18, 'stroke-dasharray="5 3"'); arc("N", "S", "#1d4ed8", "ab", -18, 'stroke-dasharray="5 3"')
arc("S", "I", "#1d4ed8", "ab"); arc("N", "I", "#1d4ed8", "ab"); arc("I", "S", "#dc2626", "ar", 20); arc("I", "N", "#dc2626", "ar", -20)
arc("st", "S", "#b45309", "ay")
for k in ("S", "N"):
    xx, yy, rr = nodes[k][:3]
    o.append(f'<path d="M{xx-rr*0.5:.1f},{yy-rr*0.87:.1f} C{xx-rr*1.3:.1f},{yy-rr*2.2:.1f} {xx+rr*1.3:.1f},{yy-rr*2.2:.1f} {xx+rr*0.55:.1f},{yy-rr*0.9:.1f}" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#ab)"/>' if k == "N" else "")
xx, yy, rr = nodes["S"][:3]
o.append(f'<path d="M{xx-rr*0.87:.1f},{yy+rr*0.5:.1f} C{xx-rr*2.4:.1f},{yy+rr*1.0:.1f} {xx-rr*1.0:.1f},{yy+rr*2.2:.1f} {xx-rr*0.45:.1f},{yy+rr*0.95:.1f}" fill="none" stroke="#4338ca" stroke-width="2.6" stroke-dasharray="5 3" marker-end="url(#ab)"/>')
for k, (xx, yy, rr, fc, sc, lab) in nodes.items():
    o.append(f'<circle cx="{xx}" cy="{yy}" r="{rr}" fill="{fc}" stroke="{sc}" stroke-width="2"/>')
    if lab: tx(xx, yy+4, lab, 12, "#111", "bold", "middle")
tx(nodes["st"][0]-28, nodes["st"][1]+4, "stimulus", 10.5, "#92400e", "bold", "end")
tx(nodes["S"][0], nodes["S"][1]+56, f"n = {NS}", 10.5, "#312e81", anchor="middle"); tx(nodes["N"][0], nodes["N"][1]+64, f"n = {NE-NS}", 10.5, "#1e3a8a", anchor="middle")
tx(nodes["I"][0], nodes["I"][1]+52, "n = 100 (static synapses)", 10.5, "#7f1d1d", anchor="middle")
py = cy + 392
rc(x1+14, py, w1-28, 112, "#fafafa", "#e5e7eb", 6, 1)
tx(x1+26, py+20, "Homeostatic rule (dashed = E–E synapses that rewire)", 11.5, "#111", "bold")
for i, s in enumerate(["each E neuron grows axonal and dendritic elements",
                       f"while its rate is below the target ({target:g} spikes/s),",
                       "and retracts them while it is above (calcium as rate sensor).",
                       "Free elements pair up at random → new E–E synapses."]):
    tx(x1+26, py+40+i*16, s, 10.5, "#374151")
rc(x1+14, cy+ch-40, w1-28, 28, "#ffffff", "#c2410c", 6, 1.2); tx(x1+w1/2, cy+ch-21, "Open in NEST Desktop", 12, "#c2410c", "bold", "middle")

# ---- card 2: time course ----
x2, w2 = 485, 430
card(x2, cy, w2, ch, "ui://nest-desktop/activity-explorer", "Rates and rewiring over time", "#c2410c")
gx0, gx1 = x2+56, x2+w2-18
def X(tt): return gx0 + (gx1-gx0)*tt/t3
for (a, b, lab, col) in ((0, t1, "grow", "#f8fafc"), (t1, t2, "stim", "#fef3c7"), (t2, t3, "relax", "#f0fdf4")):
    rc(X(a), cy+52, X(b)-X(a), 440, col)
    tx((X(a)+X(b))/2, cy+66, lab, 10.5, "#6b7280", "bold", "middle")
# rates
ry0, ry1 = cy+76, cy+250
rmax = 60.0   # clip short transients at phase switches
def RY(v): return ry1 - (ry1-ry0)*min(v, rmax)/rmax
ln(gx0, RY(target), gx1, RY(target), "#111", 1, 'stroke-dasharray="3 3"'); tx(gx1-2, RY(target)-4, f"target {target:g}/s", 9.5, "#111", anchor="end")
for arr, col in ((rN, "#1d4ed8"), (rS, "#4338ca")):
    o.append('<polyline points="' + " ".join(f"{X(a):.1f},{RY(b):.1f}" for a, b in zip(t, arr)) + f'" fill="none" stroke="{col}" stroke-width="{1.8 if col=="#4338ca" else 1.3}" {"" if col=="#4338ca" else "stroke-opacity=\"0.7\""}/>')
ln(gx0, ry1, gx1, ry1); ln(gx0, ry0, gx0, ry1)
tx(gx0-6, ry0+8, f"{rmax:.0f}", 10, "#6b7280", anchor="end"); tx(gx0-6, ry1, "0", 10, "#6b7280", anchor="end")
tx(gx0-32, (ry0+ry1)/2, "rate (1/s)", 10.5, "#374151", anchor="middle", rot=-90)
# connection probability
py0, py1 = cy+282, cy+470
pmax = max(pSS.max(), pNN.max(), pSN.max())*1.1
def PY(v): return py1 - (py1-py0)*v/pmax
for arr, col, wd in ((pNN, "#1d4ed8", 1.4), (pSN, "#9ca3af", 1.4), (pSS, "#4338ca", 2.4)):
    o.append('<polyline points="' + " ".join(f"{X(a):.1f},{PY(b):.1f}" for a, b in zip(t, arr)) + f'" fill="none" stroke="{col}" stroke-width="{wd}"/>')
ln(gx0, py1, gx1, py1); ln(gx0, py0, gx0, py1)
tx(gx0-6, py0+8, f"{pmax:.2f}", 10, "#6b7280", anchor="end"); tx(gx0-6, py1, "0", 10, "#6b7280", anchor="end")
tx(gx0-32, (py0+py1)/2, "connection prob.", 10.5, "#374151", anchor="middle", rot=-90)
for tt in range(0, int(t3)+1, 100): tx(X(tt), py1+14, str(tt), 10, "#6b7280", anchor="middle")
tx((gx0+gx1)/2, py1+28, "time (s)", 10.5, "#374151", anchor="middle")
ly = cy + ch - 46
for i, (lab, col) in enumerate((("stimulated E", "#4338ca"), ("other E", "#1d4ed8"), ("stim → other", "#9ca3af"))):
    ln(x2+24+i*132, ly, x2+46+i*132, ly, col, 2.4); tx(x2+52+i*132, ly+4, lab, 10.5, "#374151")
tx(x2+24, ly+22, "top: rates · bottom: E–E connection probability within / between groups", 10, "#6b7280")

# ---- card 3: connectivity matrix ----
x3, w3 = 930, 430
card(x3, cy, w3, ch, "ui://nest-desktop/analysis-view", "E–E connectivity at the end", "#15803d")
idx = list(range(NS)) + list(range(NS, NE, 4))[:NS*2]          # 40 stimulated + 80 others
Msub = (A[np.ix_(idx, idx)] > 0)
mx0, my0, size = x3+40, cy+66, 220
cs = size/len(idx)
rc(mx0, my0, size, size, "#ffffff", "#6b7280")
for i in range(len(idx)):
    for j in range(len(idx)):
        if Msub[i, j]:
            rc(mx0+j*cs, my0+i*cs, cs+0.2, cs+0.2, "#4338ca" if (i < NS and j < NS) else "#60a5fa")
sep = NS*cs
ln(mx0+sep, my0, mx0+sep, my0+size, "#111", 1.2); ln(mx0, my0+sep, mx0+size, my0+sep, "#111", 1.2)
tx(mx0+sep/2, my0-6, "stim", 10.5, "#4338ca", "bold", "middle"); tx(mx0+sep+(size-sep)/2, my0-6, "other (sample)", 10.5, "#1d4ed8", anchor="middle")
tx(mx0-8, my0+sep/2, "stim", 10.5, "#4338ca", "bold", "middle", rot=-90)
tx(mx0+size/2, my0+size+16, "presynaptic", 10.5, "#374151", anchor="middle")
tx(mx0+size+14, my0+size/2, "postsynaptic", 10.5, "#374151", anchor="middle", rot=90)
# bars
by = cy + 336
tx(x3+22, by, "Connection probability", 12, "#111", "bold")
cols = [("after growth", t1), ("after stimulation", t2), ("end", t3)]
bx0 = x3+150; bw = 210
for k, (lab, tt) in enumerate(cols):
    yy = by + 18 + k*44
    tx(x3+22, yy+14, lab, 10.5, "#374151")
    for q, (arr, col) in enumerate(((pSS, "#4338ca"), (pNN, "#1d4ed8"))):
        v = at(arr, tt)
        rc(bx0, yy + q*16, bw*v/pmax, 13, col, rx=2)
        tx(bx0 + bw*v/pmax + 4, yy + q*16 + 11, f"{v:.3f}", 10, "#111")
tx(x3+22, by+156, "dark: within stimulated group · light: within other E", 10, "#6b7280")
rc(x3+14, cy+ch-48, w3-28, 34, "#eef2ff", "#c7d2fe", 6, 1)
ratio = at(pSS, t3) / max(at(pNN, t3), 1e-9)
tx(x3+26, cy+ch-27, f"Engram: stimulated neurons are {ratio:.1f}× more connected", 11.5, "#312e81", "bold")

ay = cy + ch + 16
rc(40, ay, 1000, 132, "#f9fafb", "#e5e7eb", 12, 1)
lines = [f"The network grew its E–E synapses from zero until the neurons fired near the target rate ({at(rN, t1):.1f} vs. {target:g} spikes/s).",
         f"During stimulation the stimulated neurons fired far above target ({at(rS, t2):.0f} spikes/s) and retracted synapses (within-group",
         f"probability {at(pSS, t1):.3f} → {at(pSS, t2):.3f}). After the stimulus ended they were below target at the same time and regrew",
         f"synapses preferentially among themselves: within-group probability {at(pSS, t3):.3f} vs. {at(pNN, t3):.3f} among the other neurons.",
         "This is the engram formation by homeostatic rewiring described by Gallinaro & Rotter. Shall I test pattern completion?"]
for i, s in enumerate(lines): tx(58, ay+26+i*20, s, 12.5, "#1f2937")
rc(1056, ay, 304, 40, "#ffffff", "#c2410c", 8, 1.2); tx(1208, ay+25, "Show simulation script", 12, "#c2410c", "bold", "middle")
rc(1056, ay+46, 304, 40, "#ffffff", "#1d4ed8", 8, 1.2); tx(1208, ay+71, "Open notebook (EBRAINS Lab)", 12, "#1d4ed8", "bold", "middle")
rc(1056, ay+92, 304, 40, "#ffffff", "#15803d", 8, 1.2); tx(1208, ay+117, "Export data + provenance", 12, "#15803d", "bold", "middle")
rc(40, 932, 1320, 44, "#ffffff", "#d1d5db", 10, 1.2); tx(58, 959, "Reply…", 12.5, "#9ca3af")
tx(1360, 1003, f"Data: {D['versions']} · after Gallinaro & Rotter (2018) Sci Rep; Gallinaro, Gašparović & Rotter (2022) PLoS Comput Biol", 10, "#9ca3af", anchor="end")
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o))
print(f"pSS t1/t2/t3 = {at(pSS,t1):.3f}/{at(pSS,t2):.3f}/{at(pSS,t3):.3f}, pNN end {at(pNN,t3):.3f}, ratio {ratio:.2f}")
