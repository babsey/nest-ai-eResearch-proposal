"""Mockup: JupyterLab with Jupyter AI using the NEST AI MCP servers.
Data: nest_ei_network.npz (g = 8) and nest_ei_network_g4.npz (g = 4), both
from nest_ei_network.py (NEST simulation, Elephant analysis).
Usage: python make_jupyter_ai_example.py out.svg nest_ei_network.npz nest_ei_network_g4.npz
"""
import sys, html
import numpy as np
out = sys.argv[1]
D = {8: np.load(sys.argv[2]), 4: np.load(sys.argv[3])}
versions = str(D[8]["versions"])
st = {g: dict(rE=float(d["rE"]), rI=float(d["rI"]), cv=float(d["cv"]), cc=float(d["ccEE"].mean()), sd=float(d["ccEE"].std())) for g, d in D.items()}

o = []; E = html.escape
MONO = "DejaVu Sans Mono, Menlo, monospace"
def tx(x, y, s, size=12, fill="#111", w="normal", anchor="start", fam=None, rot=None):
    if fam: s = s.replace(" ", " ")
    f = f' font-family="{fam}"' if fam else ''
    tr = f' transform="rotate({rot} {x} {y})"' if rot else ''
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}"{f}{tr}>{E(s)}</text>')
def rc(x, y, w, h, fill, stroke="none", rx=0, sw=1):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ln(x1, y1, x2, y2, col="#6b7280", sw=1, extra=""):
    o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}" {extra}/>')

W, H = 1400, 940
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
rc(0, 0, W, H, "#ffffff")
rc(20, 20, 1360, 900, "#ffffff", "#9ca3af", 10, 1.5)
# top bar
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "JupyterLab + Jupyter AI", 14, "#111", "bold")
tx(1360, 44, "EBRAINS Lab · kernel: Python 3 (NEST 3.10, Elephant 1.2)", 12, "#6b7280", anchor="end")
# menu
rc(21, 58, 1358, 26, "#ffffff"); ln(21, 84, 1379, 84, "#e5e7eb")
for i, m in enumerate(["File", "Edit", "View", "Run", "Kernel", "Tabs", "Settings", "Help"]):
    tx(40 + i*62, 76, m, 12, "#374151")

# ---------- left: file browser ----------
rc(21, 85, 200, 834, "#fafafa"); ln(221, 85, 221, 919, "#e5e7eb")
tx(36, 108, "File browser", 12.5, "#111", "bold")
files = [("nest_ai_demo.ipynb", True), ("ei_network_session.py", False), ("results/", False), ("  provenance.json", False), (".jupyter/", False), ("  mcp_settings.json", False)]
for i, (f, sel) in enumerate(files):
    yy = 122 + i*24
    if sel: rc(28, yy, 186, 22, "#e0f2fe")
    tx(40, yy+15, f, 11.5, "#0c4a6e" if sel else "#374151", "bold" if sel else "normal", fam=MONO if f.strip().endswith((".json", ".py")) else None)
# mcp settings snippet
rc(30, 290, 182, 216, "#1f2937", rx=6)
tx(40, 310, "mcp_settings.json", 11, "#9ca3af", "bold")
cfg = ['{ "mcpServers": {', '  "nest-ai": {', '    "url": "https://',
       '      nest-ai.ebrains.eu',
       '      /mcp",', '    "auth": "oauth"', '  }', '} }']
for i, s in enumerate(cfg):
    tx(40, 332 + i*19, s, 10.5, "#e5e7eb", fam=MONO)
tx(36, 530, "Connected MCP tools", 12, "#111", "bold")
for i, (nm, col) in enumerate([("nest-mcp", "#1d4ed8"), ("nestml-mcp", "#7c3aed"), ("elephant-mcp", "#15803d"), ("nest-desktop-mcp", "#c2410c")]):
    o.append(f'<circle cx="44" cy="{552+i*22}" r="5" fill="{col}"/>')
    tx(56, 556+i*22, nm, 11.5, "#374151", fam=MONO)

# ---------- centre: notebook ----------
nx0, nx1 = 232, 930
rc(nx0, 92, 160, 28, "#ffffff", "#d1d5db", 4); tx(nx0+12, 111, "nest_ai_demo.ipynb", 12, "#111", "bold")
def cell(y, prompt, lines, h=None, ai=False):
    hh = h or (len(lines)*16 + 16)
    tx(nx0+40, y+16, prompt, 11, "#1d4ed8", anchor="end", fam=MONO)
    rc(nx0+46, y, nx1-nx0-46, hh, "#f7f7f7", "#e5e7eb", 3)
    if ai:
        rc(nx1-150, y+4, 144, 18, "#ede9fe", "#c4b5fd", 9); tx(nx1-78, y+17, "inserted by Jupyter AI", 10, "#5b21b6", anchor="middle")
    for i, s in enumerate(lines):
        col = "#6b7280" if s.lstrip().startswith("#") else "#1f2937"
        tx(nx0+56, y+19+i*16, s, 11.2, col, fam=MONO)
    return y + hh + 10
y = 132
rc(nx0+46, y, nx1-nx0-46, 36, "#ffffff"); tx(nx0+56, y+24, "Balanced E/I network: effect of inhibition g", 17, "#111", "bold"); y += 44
y = cell(y, "[3]:", [
    "# Exported from the session by nest-desktop-mcp.export_script",
    "from ei_network_session import simulate_ei_network   # NEST 3.10, iaf_psc_delta",
    "",
    "results = {g: simulate_ei_network(g=g, eta=1.1, J=0.8, T=5000.0) for g in (8.0, 4.0)}",
], ai=True)
y = cell(y, "[4]:", [
    "import quantities as pq",
    "from elephant.conversion import BinnedSpikeTrain",
    "from elephant.spike_train_correlation import correlation_coefficient",
    "from elephant.statistics import cv, isi",
    "",
    "for g, trains in results.items():",
    "    C = correlation_coefficient(BinnedSpikeTrain(trains[:200], bin_size=10 * pq.ms))",
    "    summary(g, trains, C)          # rates, CV, mean correlation",
], ai=True)
# output table
tx(nx0+56, y+14, "g      rate E (1/s)   rate I (1/s)   CV(ISI)   mean corr. (E–E)", 11.2, "#374151", fam=MONO)
for i, g in enumerate((8, 4)):
    s = st[g]
    tx(nx0+56, y+32+i*17, f"{g:<6.1f} {s['rE']:>10.1f}   {s['rI']:>12.1f}   {s['cv']:>7.2f}   {s['cc']:>8.3f} ± {s['sd']:.3f}", 11.2, "#111", fam=MONO)
y += 66
y = cell(y, "[5]:", ["plot_comparison(results)   # rasters and correlation histograms"], ai=True)

# ---------- output plots ----------
py0 = y + 4
def raster(x0, x1, y0, y1, d, g, col):
    t, n = d["t"], d["n"].astype(int); NE = int(d["NE"])
    rows = list(range(60)); T = 500.0
    rh = (y1-y0)/len(rows)
    for r_i, nid in enumerate(rows):
        for s in t[(n == nid) & (t < T)]:
            o.append(f'<rect x="{x0+(x1-x0)*s/T:.1f}" y="{y0+r_i*rh:.1f}" width="1.5" height="{max(rh-0.5,1):.1f}" fill="{col}"/>')
    ln(x0, y1, x1, y1); ln(x0, y0, x0, y1)
    tx((x0+x1)/2, y0-8, f"g = {g:g}", 12, col, "bold", "middle")
    for tt in (0, 250, 500):
        tx(x0+(x1-x0)*tt/T, y1+14, str(tt), 10, "#6b7280", anchor="middle")
    tx((x0+x1)/2, y1+28, "time (ms)", 10.5, "#374151", anchor="middle")
ox = nx0 + 56
raster(ox+28, ox+218, py0+22, py0+190, D[8], 8, "#1d4ed8")
raster(ox+248, ox+438, py0+22, py0+190, D[4], 4, "#b45309")
tx(ox+14, py0+106, "E neurons", 10.5, "#374151", anchor="middle", rot=-90)
# histogram overlay
hx0, hx1, hy0, hy1 = ox+490, nx1-14, py0+22, py0+190
bins = np.linspace(-0.15, 0.3, 31)
hs = {g: np.histogram(D[g]["ccEE"], bins)[0] for g in D}
hm = max(h.max() for h in hs.values())*1.55
def HX(v): return hx0 + (hx1-hx0)*(v-bins[0])/(bins[-1]-bins[0])
for g, col in ((8, "#1d4ed8"), (4, "#b45309")):
    pts = []
    for i, c in enumerate(hs[g]):
        yy = hy1 - (hy1-hy0)*c/hm
        pts += [f"{HX(bins[i]):.1f},{yy:.1f}", f"{HX(bins[i+1]):.1f},{yy:.1f}"]
    o.append(f'<polyline points="{HX(bins[0]):.1f},{hy1} {" ".join(pts)} {HX(bins[-1]):.1f},{hy1}" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="1.5"/>')
    ln(HX(st[g]["cc"]), hy0, HX(st[g]["cc"]), hy1, col, 1.3, 'stroke-dasharray="4 3"')
ln(hx0, hy1, hx1, hy1); ln(hx0, hy0, hx0, hy1)
for v in (-0.1, 0, 0.1, 0.2, 0.3):
    tx(HX(v), hy1+14, f"{v:g}", 10, "#6b7280", anchor="middle")
tx((hx0+hx1)/2, hy1+28, "correlation coefficient (E–E)", 10.5, "#374151", anchor="middle")
tx((hx0+hx1)/2, hy0-8, "Elephant: spike correlations", 12, "#14532d", "bold", "middle")
rc(hx1-92, hy0+4, 86, 36, "#ffffff", "#e5e7eb", 3)
ln(hx1-86, hy0+16, hx1-70, hy0+16, "#1d4ed8", 2); tx(hx1-64, hy0+20, "g = 8", 10.5, "#1d4ed8")
ln(hx1-86, hy0+32, hx1-70, hy0+32, "#b45309", 2); tx(hx1-64, hy0+36, "g = 4", 10.5, "#b45309")
tx(nx0+40, py0+16, "[5]:", 11, "#b91c1c", anchor="end", fam=MONO)
y = py0 + 236
y = cell(y, "[ ]:", [""], h=28)

# ---------- right: Jupyter AI chat ----------
cx = 942; cw = 428
rc(cx, 92, cw, 818, "#fafafa", "#c4b5fd", 8, 1.5)
rc(cx, 92, cw, 40, "#ede9fe", "#c4b5fd", 8, 1.5); rc(cx+1, 120, cw-2, 12, "#ede9fe")
tx(cx+16, 117, "Jupyter AI", 14, "#4c1d95", "bold")
tx(cx+cw-14, 117, "MCP: nest-ai (4 servers)", 10.5, "#6d28d9", anchor="end")
def bubble(y, lines, user=False):
    hh = len(lines)*16 + 16
    if user:
        rc(cx+70, y, cw-84, hh, "#6d28d9", rx=10)
        for i, s in enumerate(lines): tx(cx+84, y+21+i*16, s, 12, "#ffffff")
    else:
        rc(cx+14, y, cw-60, hh, "#ffffff", "#e5e7eb", 10, 1)
        for i, s in enumerate(lines): tx(cx+28, y+21+i*16, s, 12, "#1f2937")
    return y + hh + 10
def tool(y, name, det, col, bg):
    rc(cx+14, y, cw-28, 38, bg, col, 6, 1)
    tx(cx+26, y+16, "✓ " + name, 11, col, "bold", fam=MONO)
    tx(cx+26, y+31, det, 10.5, "#374151")
    return y + 45
y = 146
y = bubble(y, ["Take the E/I network from my NEST Desktop", "session, lower g from 8 to 4 and compare", "activity and spike correlations. Put the code", "into the notebook."], user=True)
y = tool(y, "nest-desktop-mcp.get_project", "session course-demo · E 400, I 100, Poisson input", "#c2410c", "#fff7ed")
y = tool(y, "nest-mcp.simulate_network", "g = 8 and g = 4 · 5 s each · session NEST Server", "#1d4ed8", "#eff6ff")
y = tool(y, "elephant-mcp.correlation_coefficient", "BinnedSpikeTrain, 10 ms · 200 E neurons · 2 runs", "#15803d", "#f0fdf4")
y = tool(y, "nest-desktop-mcp.export_script", "→ ei_network_session.py (PyNEST)", "#c2410c", "#fff7ed")
s8, s4 = st[8], st[4]
y = bubble(y, ["Done. I exported the session as a PyNEST script",
               "and added cells [3]–[5] to your notebook.",
               "",
               f"With weaker inhibition (g = 4) the network fires",
               f"faster ({s4['rE']:.0f} vs. {s8['rE']:.0f} spikes/s), more regularly",
               f"(CV {s4['cv']:.2f} vs. {s8['cv']:.2f}) and more synchronously:",
               f"the mean pairwise correlation rises from",
               f"{s8['cc']:.3f} to {s4['cc']:.3f}.",
               "",
               "Shall I scan g from 3 to 8 and plot the", "correlation as a function of g?"])
for i, (lab, col) in enumerate([("Insert into notebook ✓", "#15803d"), ("Open session in NEST Desktop", "#c2410c")]):
    rc(cx+14, y + i*36, cw-28, 28, "#ffffff", col, 6, 1.2); tx(cx+cw/2, y+18+i*36, lab, 11.5, col, "bold", "middle")
y += 80
rc(cx+14, 848, cw-28, 48, "#ffffff", "#d1d5db", 8, 1.2)
tx(cx+28, 877, "Ask Jupyter AI…", 12, "#9ca3af")
tx(cx+cw-28, 877, "model: open model (KISSKI)", 10.5, "#6b7280", anchor="end")
tx(1360, 933, f"Data: {versions} · seed 1", 10, "#9ca3af", anchor="end")
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o))
print({g: {k: round(v, 3) for k, v in s.items()} for g, s in st.items()}, "chat end", y, "nb end", y)
