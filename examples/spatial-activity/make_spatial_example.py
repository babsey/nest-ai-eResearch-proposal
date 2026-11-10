"""Mockup: spatial spike activity component (animated in the client; frame strip here).
Data: spatial_waves.npz from spatial_waves.py (real NEST simulation); frame strip from
make_spatial_frames.py. Usage: python make_spatial_example.py out.svg spatial_waves.npz spatial_frames.png
"""
import sys, html, base64, math
import numpy as np
out, D, png = sys.argv[1], np.load(sys.argv[2]), sys.argv[3]
t, x, y = D["t"], D["x"], D["y"]
o = []; E = html.escape
MONO = "DejaVu Sans Mono, Menlo, monospace"
def tx(xx, yy, s, size=12, fill="#111", w="normal", anchor="start", fam=None, rot=None):
    if fam: s = s.replace(" ", " ")
    f = f' font-family="{fam}"' if fam else ''
    tr = f' transform="rotate({rot} {xx:.1f} {yy:.1f})"' if rot is not None else ''
    o.append(f'<text x="{xx:.1f}" y="{yy:.1f}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}"{f}{tr}>{E(s)}</text>')
def rc(xx, yy, w, h, fill, stroke="none", rx=0, sw=1, extra=""):
    o.append(f'<rect x="{xx:.1f}" y="{yy:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def ln(x1, y1, x2, y2, col="#6b7280", sw=1, extra=""):
    o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}" {extra}/>')
W, H = 1400, 1010
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
rc(0, 0, W, H, "#ffffff")
rc(20, 20, 1360, 970, "#ffffff", "#9ca3af", 10, 1.5)
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "MCP client (e.g. Claude Desktop, VS Code) · spatial network", 14, "#111", "bold")
tx(1360, 44, "connected: nest-desktop-mcp · nest-mcp · elephant-mcp", 12, "#6b7280", anchor="end")
rc(40, 68, 580, 52, "#ecfdf5", "#10b981", 6, 1.2)
tx(52, 88, f"Data: {D['versions']} spatial module, real simulation", 12, "#065f46", "bold")
tx(52, 106, "Animated in the client (spatial_activity.gif); key frames shown here", 11.5, "#065f46")
rc(640, 66, 720, 54, "#374151", rx=12)
tx(658, 88, "Build a 2D sheet of neurons with local excitation and wider inhibition,", 12.5, "#fff")
tx(658, 106, "stimulate the centre and show how the activity spreads in space.", 12.5, "#fff")
chips = [("nest-desktop-mcp.build_network", "spatial layers 60×60 E, 30×30 I · torus", "#c2410c", "#fff7ed"),
         ("nest-mcp.simulate_network", "stimulus at centre 100–130 ms · 400 ms", "#1d4ed8", "#eff6ff"),
         ("nest-mcp.get_activity", f"{len(t)} spikes with positions", "#1d4ed8", "#eff6ff"),
         ("elephant-mcp.spatial_rate", "activity and distance from stimulus", "#15803d", "#f0fdf4")]
xx = 40
for name, det, col, bg in chips:
    rc(xx, 132, 322, 40, bg, col, 6, 1)
    tx(xx+12, 149, "✓ " + name, 11, col, "bold", fam=MONO); tx(xx+12, 165, det, 11, "#374151")
    xx += 330
def card(xx, yy, w, h, uri, title, col):
    rc(xx, yy, w, h, "#ffffff", "#d1d5db", 10, 1.3)
    rc(xx, yy, w, 34, "#f9fafb", "#d1d5db", 10, 1.3); rc(xx+1, yy+20, w-2, 14, "#f9fafb")
    tx(xx+14, yy+22, title, 13, "#111", "bold"); tx(xx+w-12, yy+22, uri, 9, col, anchor="end", fam=MONO)
cy, ch = 186, 560

# ---- card 1: spatial network ----
x1, w1 = 40, 400
card(x1, cy, w1, ch, "ui://nest-desktop/network-graph", "Spatial network", "#c2410c")
sx, sy, ss = x1+60, cy+60, 280
rc(sx, sy, ss, ss, "#f8fafc", "#9ca3af")
rng = np.random.default_rng(1)
for i in range(0, 60, 3):
    for j in range(0, 60, 3):
        o.append(f'<circle cx="{sx+ss*(i+0.5)/60:.1f}" cy="{sy+ss*(j+0.5)/60:.1f}" r="1.6" fill="#93c5fd"/>')
for i in range(0, 30, 3):
    for j in range(0, 30, 3):
        o.append(f'<circle cx="{sx+ss*(i+1)/30:.1f}" cy="{sy+ss*(j+1)/30:.1f}" r="1.8" fill="#fca5a5"/>')
cx_, cy_ = sx+ss/2, sy+ss/2
o.append(f'<circle cx="{cx_}" cy="{cy_}" r="{ss*0.15:.1f}" fill="#1d4ed8" fill-opacity="0.12" stroke="#1d4ed8" stroke-width="1.5"/>')
o.append(f'<circle cx="{cx_}" cy="{cy_}" r="{ss*0.35:.1f}" fill="none" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="5 3"/>')
o.append(f'<circle cx="{cx_}" cy="{cy_}" r="{ss*0.06:.1f}" fill="#facc15" stroke="#a16207" stroke-width="1.5"/>')
tx(cx_, cy_+4, "stim", 9, "#713f12", "bold", "middle")
tx(cx_+ss*0.15+4, cy_-ss*0.08, "E reach", 10, "#1d4ed8", "bold")
tx(cx_+ss*0.24, cy_-ss*0.30, "I reach", 10, "#dc2626", "bold")
py = cy + 362
for i, s in enumerate(["3 600 E (60×60) + 900 I (30×30) iaf_psc_delta on a torus",
                       "Gaussian connection probability: E σ = 0.05, I σ = 0.12",
                       "delay = 1 ms + 40 ms × distance (sheet size 1)",
                       "local excitation, wider inhibition (Mexican hat)",
                       "Poisson stimulus to 44 central neurons, 100–130 ms"]):
    tx(x1+26, py+i*17, s, 10.5, "#374151")
rc(x1+14, cy+ch-40, w1-28, 28, "#ffffff", "#c2410c", 6, 1.2); tx(x1+w1/2, cy+ch-21, "Open in NEST Desktop", 12, "#c2410c", "bold", "middle")

# ---- card 2: spatial activity (frames) ----
x2, w2 = 455, 490
card(x2, cy, w2, ch, "ui://nest-desktop/spatial-activity", "Spatial spike activity (animated)", "#c2410c")
b64 = base64.b64encode(open(png, "rb").read()).decode()
o.append(f'<image x="{x2+20}" y="{cy+48}" width="450" height="307" href="data:image/png;base64,{b64}" xlink:href="data:image/png;base64,{b64}"/>')
# player controls
pyc = cy + 372
rc(x2+20, pyc, 450, 34, "#f3f4f6", "#d1d5db", 17, 1)
o.append(f'<circle cx="{x2+40}" cy="{pyc+17}" r="11" fill="#c2410c"/>'); o.append(f'<polygon points="{x2+36},{pyc+11} {x2+36},{pyc+23} {x2+46},{pyc+17}" fill="#fff"/>')
rc(x2+62, pyc+15, 330, 4, "#d1d5db", rx=2); rc(x2+62, pyc+15, 140, 4, "#c2410c", rx=2)
o.append(f'<circle cx="{x2+202}" cy="{pyc+17}" r="6" fill="#c2410c"/>')
tx(x2+456, pyc+21, "172 / 400 ms", 10.5, "#374151", anchor="end")
for i, s in enumerate(["Colour: recent spikes per neuron (8 ms decay). The stimulus starts a",
                       "self-sustained activity bump at the centre; later a second bump",
                       "forms and moves across the sheet. Play, scrub or export as GIF/MP4."]):
    tx(x2+22, cy+428+i*16, s, 10.5, "#374151")
rc(x2+14, cy+ch-48, w2-28, 34, "#f8fafc", "#e5e7eb", 6, 1)
tx(x2+26, cy+ch-27, "Same component in NEST Desktop and in the chat (MCP Apps)", 11, "#1f2937")

# ---- card 3: activity analysis ----
x3, w3 = 960, 400
card(x3, cy, w3, ch, "ui://nest-desktop/analysis-view", "Activity in space and time", "#15803d")
bins = np.arange(50, 401, 5.0)
cnt = np.histogram(t, bins)[0]
r = np.hypot(x, y)
gx0, gx1 = x3+56, x3+w3-20
ay0, ay1 = cy+60, cy+200
mx = cnt.max()*1.1
def X(tt): return gx0 + (gx1-gx0)*(tt-50)/350
rc(X(100), ay0, X(130)-X(100), ay1-ay0, "#fef3c7")
o.append('<polyline points="' + " ".join(f"{X(b+2.5):.1f},{ay1-(ay1-ay0)*c/mx:.1f}" for b, c in zip(bins[:-1], cnt)) + '" fill="none" stroke="#c2410c" stroke-width="1.5"/>')
ln(gx0, ay1, gx1, ay1); ln(gx0, ay0, gx0, ay1)
tx(gx0-6, ay0+8, f"{int(mx)}", 10, "#6b7280", anchor="end"); tx(gx0-6, ay1, "0", 10, "#6b7280", anchor="end")
tx(gx0-34, (ay0+ay1)/2, "spikes / 5 ms", 10, "#374151", anchor="middle", rot=-90)
tx(X(115), ay0+12, "stim", 9.5, "#92400e", "bold", "middle")
# distance-time density
dy0, dy1 = cy+230, cy+420
H2, xe, ye = np.histogram2d(t, r, bins=[np.arange(48, 401, 8.0), np.linspace(0, 0.7, 29)])
H2 = H2 / H2.max()
cw = (gx1-gx0)/H2.shape[0]; chh = (dy1-dy0)/H2.shape[1]
for i in range(H2.shape[0]):
    for j in range(H2.shape[1]):
        v = H2[i, j]
        if v > 0.02:
            o.append(f'<rect x="{X(xe[i]):.1f}" y="{dy1-(j+1)*chh:.1f}" width="{cw+0.3:.1f}" height="{chh+0.3:.1f}" fill="#7c2d12" fill-opacity="{min(1, 0.15+v):.2f}"/>')
ln(gx0, dy1, gx1, dy1); ln(gx0, dy0, gx0, dy1)
for tt in (50, 100, 200, 300, 400): tx(X(tt), dy1+14, str(tt), 10, "#6b7280", anchor="middle")
tx((gx0+gx1)/2, dy1+28, "time (ms) · start-up transient (< 50 ms) excluded", 10, "#374151", anchor="middle")
tx(gx0-6, dy0+8, "0.7", 10, "#6b7280", anchor="end"); tx(gx0-6, dy1, "0", 10, "#6b7280", anchor="end")
tx(gx0-34, (dy0+dy1)/2, "distance from stimulus", 10, "#374151", anchor="middle", rot=-90)
early = r[(t >= 120) & (t < 140)].mean(); late = r[(t >= 250) & (t < 300)].mean()
tx(x3+24, cy+470, f"mean distance of active neurons: {early:.2f} (120–140 ms)", 10.5, "#374151")
tx(x3+24, cy+486, f"→ {late:.2f} (250–300 ms): activity leaves the stimulus site", 10.5, "#374151")
rc(x3+14, cy+ch-48, w3-28, 34, "#f0fdf4", "#bbf7d0", 6, 1)
tx(x3+26, cy+ch-27, "Spikes with positions → space-time analysis", 11, "#14532d", "bold")

ay = cy + ch + 16
rc(40, ay, 1000, 132, "#f9fafb", "#e5e7eb", 12, 1)
lines = ["I built a 2D sheet with 3 600 excitatory and 900 inhibitory neurons, local excitation and wider inhibition, and stimulated",
         "44 neurons at the centre for 30 ms. Instead of a ring wave, the stimulus starts a self-sustained activity bump at the centre,",
         f"and later a second bump forms and moves through the sheet (mean distance of activity {early:.2f} → {late:.2f}).",
         "Such localised, moving bumps are typical for networks with this connectivity. Press play to watch the animation.",
         "Shall I make the connectivity slightly asymmetric, so that bumps move in a preferred direction (spatiotemporal sequences)?"]
for i, s in enumerate(lines): tx(58, ay+26+i*20, s, 12.5, "#1f2937")
rc(1056, ay, 304, 40, "#ffffff", "#c2410c", 8, 1.2); tx(1208, ay+25, "Export animation (GIF / MP4)", 12, "#c2410c", "bold", "middle")
rc(1056, ay+46, 304, 40, "#ffffff", "#1d4ed8", 8, 1.2); tx(1208, ay+71, "Show simulation script", 12, "#1d4ed8", "bold", "middle")
rc(1056, ay+92, 304, 40, "#ffffff", "#15803d", 8, 1.2); tx(1208, ay+117, "Export data + provenance", 12, "#15803d", "bold", "middle")
rc(40, 932, 1320, 44, "#ffffff", "#d1d5db", 10, 1.2); tx(58, 959, "Reply…", 12.5, "#9ca3af")
tx(1360, 1003, f"Data: {D['versions']} spatial module (real) · animation: spatial_activity.gif", 10, "#9ca3af", anchor="end")
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o)); print("ok", round(early, 3), round(late, 3))
