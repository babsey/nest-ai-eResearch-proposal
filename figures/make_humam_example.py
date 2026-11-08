"""Mockup: NEST AI with the Human Multi-Area Model (HuMAM, Pronold et al. 2024).
Data: down-scaled HuMAM (scaling 0.004) simulated with NEST (humam_run.py) and its
functional connectivity vs. resting-state fMRI (humam_fc.py, HuMAM's own methods).
Usage: python make_humam_example.py out.svg humam_data_cc1.0.npz humam_data_cc2.5.npz humam_fc.npz
"""
import sys, html, math
import numpy as np
out = sys.argv[1]
D1, D25, F = np.load(sys.argv[2]), np.load(sys.argv[3]), np.load(sys.argv[4])
areas = [str(a) for a in D25["areas"]]
ordering = [str(a) for a in F["ordering"]]
clusters = [str(c) for c in F["clusters"]]
cl_of = dict(zip(ordering, clusters))
ccol = {"DMN": "#2563eb", "DAN": "#16a34a", "SAN": "#db2777", "VIS": "#9333ea", "AUD": "#ea580c", "other": "#6b7280"}
cl_names = {"DMN": "default mode", "DAN": "dorsal attention", "SAN": "salience", "VIS": "visual", "AUD": "auditory", "other": "other"}
NA = 34
SA = D25["SA"]; ia = {a: i for i, a in enumerate(areas)}
r1, r25 = float(F["r_1.0"]), float(F["r_2.5"])
rate1, rate25 = float(D1["rate_area"].mean()), float(D25["rate_area"].mean())
versions = str(D25["versions"])

o = []; E = html.escape
MONO = "DejaVu Sans Mono, Menlo, monospace"
def tx(x, y, s, size=12, fill="#111", w="normal", anchor="start", fam=None, rot=None):
    if fam: s = s.replace(" ", " ")
    f = f' font-family="{fam}"' if fam else ''
    tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ''
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}"{f}{tr}>{E(s)}</text>')
def rc(x, y, w, h, fill, stroke="none", rx=0, sw=1):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ln(x1, y1, x2, y2, col="#6b7280", sw=1, extra=""):
    o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}" {extra}/>')

W, H = 1400, 1010
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
rc(0, 0, W, H, "#ffffff")
rc(20, 20, 1360, 970, "#ffffff", "#9ca3af", 10, 1.5)
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "MCP client (e.g. Claude Desktop, VS Code)", 14, "#111", "bold")
tx(1360, 44, "connected: nest-desktop-mcp · nest-mcp · elephant-mcp", 12, "#6b7280", anchor="end")
rc(40, 70, 560, 30, "#ecfdf5", "#10b981", 6, 1.2)
tx(52, 90, f"Data: down-scaled HuMAM ({int(D25['N_down']):,} neurons) simulated with NEST 3.10".replace(",", " "), 12, "#065f46", "bold")
rc(640, 66, 720, 52, "#374151", rx=12)
tx(658, 88, "Load the Human Multi-Area Model (HuMAM), run it down-scaled in my session", 12.5, "#fff")
tx(658, 106, "and compare the base and best-fit versions. Also start the full-scale run.", 12.5, "#fff")
chips = [("nest-desktop-mcp.load_project", "HuMAM v2.0.2 · 34 areas · layers 2/3–6 · E/I", "#c2410c", "#fff7ed"),
         ("nest-mcp.simulate_network", f"scaling 0.004 · χ = 1.0 and 2.5 · 2 s · {D25['wall']:.0f} s wall", "#1d4ed8", "#eff6ff"),
         ("elephant-mcp.correlation_coefficient", "synaptic-current FC vs. 7T fMRI (19 subj.)", "#15803d", "#f0fdf4"),
         ("nest-mcp.submit_hpc_job", "full scale · 3.47 M neurons · queued", "#7c3aed", "#f5f3ff")]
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
sel = ["caudalanteriorcingulate", "pericalcarine", "fusiform"]

# ---- card 1: area network graph (real inter-area synapse numbers) ----
x1, w1 = 40, 430
card(x1, cy, w1, ch, "ui://nest-desktop/network-graph", "Area network (HuMAM)", "#c2410c")
gcx, gcy, R = x1 + 215, cy + 240, 110
pos = {}
for i, a in enumerate(ordering):
    ang = -math.pi/2 + 2*math.pi*i/NA
    pos[a] = (gcx + R*math.cos(ang), gcy + R*math.sin(ang), ang)
Ssym = np.maximum(SA, SA.T).astype(float); np.fill_diagonal(Ssym, 0)
iu = np.triu_indices(NA, 1); thr = np.quantile(Ssym[iu], 0.92); smax = Ssym.max()
for i in range(NA):
    for j in range(i+1, NA):
        if Ssym[i, j] < thr: continue
        a, b = areas[i], areas[j]
        xa, ya, _ = pos[a]; xb, yb, _ = pos[b]
        col = ccol[cl_of[a]] if cl_of[a] == cl_of[b] else "#9ca3af"
        o.append(f'<path d="M{xa:.1f},{ya:.1f} Q{gcx:.1f},{gcy:.1f} {xb:.1f},{yb:.1f}" fill="none" stroke="{col}" stroke-opacity="0.5" stroke-width="{0.6+2.4*(Ssym[i,j]-thr)/(smax-thr):.2f}"/>')
for a in ordering:
    xa, ya, ang = pos[a]; s_ = a in sel
    o.append(f'<circle cx="{xa:.1f}" cy="{ya:.1f}" r="{7.5 if s_ else 5.5}" fill="{ccol[cl_of[a]]}" stroke="{"#111" if s_ else "#fff"}" stroke-width="{2 if s_ else 1}"/>')
    lx, ly = gcx + (R+12)*math.cos(ang), gcy + (R+12)*math.sin(ang); deg = math.degrees(ang)
    if -90 <= deg <= 90: tx(lx, ly+3, a, 8 if s_ else 7, "#111" if s_ else "#4b5563", "bold" if s_ else "normal", "start", rot=deg)
    else: tx(lx, ly+3, a, 8 if s_ else 7, "#111" if s_ else "#4b5563", "bold" if s_ else "normal", "end", rot=deg+180)
ly0 = cy + 448
for i, (c, col) in enumerate(ccol.items()):
    xx = x1 + 20 + (i % 3)*136; yy = ly0 + (i // 3)*18
    o.append(f'<circle cx="{xx}" cy="{yy}" r="5" fill="{col}"/>'); tx(xx+10, yy+4, cl_names[c], 11, "#374151")
iy = cy + 482
rc(x1+14, iy, w1-28, 64, "#fafafa", "#e5e7eb", 6, 1)
tx(x1+26, iy+18, "Edges: strongest 8 % of inter-area synapse numbers (model data)", 10.5, "#374151")
for k, lay in enumerate(["2/3", "4", "5", "6"]):
    bx = x1 + 30 + k*96
    rc(bx, iy+28, 40, 26, "#dbeafe", "#1d4ed8", 4); tx(bx+20, iy+45, f"E{lay}", 10, "#1e3a8a", "bold", "middle")
    rc(bx+44, iy+28, 34, 26, "#fee2e2", "#dc2626", 4); tx(bx+61, iy+45, f"I{lay}", 10, "#7f1d1d", "bold", "middle")

# ---- card 2: activity explorer (real spikes, best fit) ----
x2, w2 = 485, 430
card(x2, cy, w2, ch, "ui://nest-desktop/activity-explorer", "Activity explorer · 3 areas", "#c2410c")
rc(x2+14, cy+44, 196, 24, "#ffffff", "#d1d5db", 12); rc(x2+112, cy+44, 98, 24, "#1d4ed8", rx=12)
tx(x2+63, cy+60, "base χ = 1.0", 10.5, "#374151", anchor="middle"); tx(x2+161, cy+60, "best fit χ = 2.5", 10.5, "#fff", "bold", "middle")
ax0, ax1 = x2+120, x2+w2-16; ry0 = cy + 84; seg = 120
rt, ry, re_ = D25["r_t"], D25["r_y"], D25["r_e"]
isE = {}
for yv, ev in zip(ry, re_): isE[int(yv)] = int(ev)
for k, tk in enumerate(D25["ticks"]):
    a, s0, s1 = str(tk).split("|"); s0, s1 = int(s0), int(s1)
    rows = np.unique(np.linspace(s0, s1-1, min(48, s1-s0)).astype(int))
    y0 = ry0 + k*(seg+12); rc(ax0, y0, ax1-ax0, seg, "#fafafa")
    rh = seg/len(rows)
    for q, rw in enumerate(rows):
        m = ry == rw
        col = "#1d4ed8" if isE.get(int(rw), 1) else "#dc2626"
        for s in rt[m]:
            o.append(f'<rect x="{ax0+(ax1-ax0)*(s-1600)/400:.1f}" y="{y0+q*rh:.1f}" width="1.4" height="{max(rh-0.5,0.8):.1f}" fill="{col}"/>')
    o.append(f'<circle cx="{x2+24}" cy="{y0+seg/2-12}" r="5" fill="{ccol[cl_of[a]]}"/>')
    name = {"caudalanteriorcingulate": ["caudal anterior", "cingulate"]}.get(a, [a])
    for q, s in enumerate(name): tx(x2+34, y0+seg/2-8+q*14, s, 10.5, "#111", "bold")
    tx(x2+34, y0+seg/2+22, f"{len(rows)} of {s1-s0} neurons", 9.5, "#6b7280")
    ln(ax0, y0+seg, ax1, y0+seg, "#d1d5db")
for tt in (1600, 1800, 2000):
    tx(ax0+(ax1-ax0)*(tt-1600)/400, ry0+3*(seg+12)+4, str(tt), 10, "#6b7280", anchor="middle")
tx((ax0+ax1)/2, ry0+3*(seg+12)+18, "time (ms) · E blue, I red", 10.5, "#374151", anchor="middle")
rc(x2+14, cy+ch-48, w2-28, 34, "#f8fafc", "#e5e7eb", 6, 1)
tx(x2+26, cy+ch-27, f"mean area rate: base {rate1:.0f} 1/s · best fit {rate25:.0f} 1/s (down-scaled)", 11, "#1f2937")

# ---- card 3: functional connectivity (real) ----
x3, w3 = 930, 430
card(x3, cy, w3, ch, "ui://nest-desktop/analysis-view", "Functional connectivity", "#15803d")
def cmap(v, vm=0.8):
    if np.isnan(v): return "#e5e7eb"
    v = max(-vm, min(vm, v))/vm
    if v >= 0: return f"rgb(255,{int(255*(1-0.8*v))},{int(255*(1-0.9*v))})"
    return f"rgb({int(255*(1+0.85*v))},{int(255*(1+0.5*v))},255)"
size = 168
for k, (M, title) in enumerate([(F["sim_fc_2.5"], "simulated (best fit)"), (F["exp_fc"], f"resting-state fMRI (n = {int(F['n_subjects'])})")]):
    mx0 = x3 + 22 + k*(size+24); my0 = cy + 74; cs = size/NA
    for i in range(NA):
        for j in range(NA):
            rc(mx0+j*cs, my0+i*cs, cs+0.3, cs+0.3, cmap(M[i, j]))
    o.append(f'<rect x="{mx0}" y="{my0}" width="{size}" height="{size}" fill="none" stroke="#6b7280"/>')
    c0 = 0
    while c0 < NA:
        c1 = c0
        while c1 < NA and clusters[c1] == clusters[c0]: c1 += 1
        rc(mx0+c0*cs, my0-6, (c1-c0)*cs, 4, ccol[clusters[c0]]); rc(mx0-6, my0+c0*cs, 4, (c1-c0)*cs, ccol[clusters[c0]]); c0 = c1
    tx(mx0+size/2, my0+size+16, title, 11, "#374151", "bold", "middle")
tx(x3+22, cy+60, "34 × 34 areas, ordered by resting-state network", 10.5, "#6b7280")
by = cy + 300
tx(x3+22, by, "Similarity to fMRI functional connectivity", 12, "#111", "bold")
for k, (lab, val, col) in enumerate([("base χ = 1.0", r1, "#9ca3af"), ("best fit χ = 2.5", r25, "#15803d")]):
    yy = by + 22 + k*34
    tx(x3+22, yy+14, lab, 11, "#374151")
    rc(x3+130, yy, 250, 20, "#f3f4f6", rx=4); rc(x3+130, yy, max(250*val/0.5, 2), 20, col, rx=4)
    tx(x3+136+max(250*val/0.5, 2), yy+14, f"r = {val:.2f}", 11, "#111", "bold")
tx(x3+22, by+102, "r: correlation of off-diagonal FC entries", 10, "#6b7280")
hy = cy + 420
rc(x3+14, hy, w3-28, 78, "#f5f3ff", "#c4b5fd", 8, 1)
tx(x3+26, hy+20, "Full-scale run on HPC", 12, "#4c1d95", "bold")
tx(x3+26, hy+38, "3.47 M neurons · 42.8 G synapses · NEST on HPC", 11, "#374151")
tx(x3+26, hy+55, "status: queued · results return to this session", 11, "#374151")
rc(x3+w3-122, hy+50, 96, 20, "#ffffff", "#7c3aed", 10); tx(x3+w3-74, hy+64, "queued", 10.5, "#6d28d9", "bold", "middle")
rc(x3+14, cy+ch-48, w3-28, 34, "#f0fdf4", "#bbf7d0", 6, 1)
tx(x3+26, cy+ch-27, "FC from area-averaged synaptic input currents (HuMAM)", 11, "#14532d")

ay = cy + ch + 16
rc(40, ay, 1000, 132, "#f9fafb", "#e5e7eb", 12, 1)
lines = ["I loaded HuMAM (34 Desikan-Killiany areas, layered E/I populations) and ran it down-scaled to 0.4 % of the neurons",
         f"and synapses ({int(D25['N_down'])} neurons, 2 s). With stronger inter-area connections (best fit, χ = 2.5) the functional",
         f"connectivity becomes more similar to resting-state fMRI: r = {r1:.2f} (base) → r = {r25:.2f} (best fit), the trend reported by",
         "Pronold et al. (2024). Note: the down-scaled model fires faster than the full-scale one, so treat these numbers as a preview.",
         "The full-scale run is queued on HPC; I'll add its results to this session when it finishes."]
for i, s in enumerate(lines): tx(58, ay+26+i*20, s, 12.5, "#1f2937")
rc(1056, ay, 304, 40, "#ffffff", "#c2410c", 8, 1.2); tx(1208, ay+25, "Open in NEST Desktop", 12, "#c2410c", "bold", "middle")
rc(1056, ay+46, 304, 40, "#ffffff", "#1d4ed8", 8, 1.2); tx(1208, ay+71, "Open notebook (EBRAINS Lab)", 12, "#1d4ed8", "bold", "middle")
rc(1056, ay+92, 304, 40, "#ffffff", "#15803d", 8, 1.2); tx(1208, ay+117, "Export data + provenance", 12, "#15803d", "bold", "middle")
rc(40, 932, 1320, 44, "#ffffff", "#d1d5db", 10, 1.2); tx(58, 959, "Reply…", 12.5, "#9ca3af")
tx(1360, 1003, f"Data: {versions} · scaling 0.004 · seed 2903 · fMRI: HuMAM experimental_data (7T, DK) · HPC job status illustrative", 10, "#9ca3af", anchor="end")
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o))
print(f"r1={r1:.3f} r25={r25:.3f} rate1={rate1:.1f} rate25={rate25:.1f}")
