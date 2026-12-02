"""Network diagrams in the graphical notation of Senk et al. (2022), PLoS Comput Biol 18(9):
e1010086: node shapes (triangle E, circle I, hexagon stimulator, parallelogram recorder,
double frame = population), solid = deterministic / dashed = probabilistic edges,
triangle / filled-circle / arrow endings, rule symbols (Omega, p, K_in ...) with A/M,
overline = constant, p(r)/d(r) = distance dependence. Parameters taken from our NEST
scripts (nest_ei_network.py, spatial_waves.py, stn_gpe_model.py).
Usage: python make_notation_usecase.py out.svg
"""
import html
import math
import sys

out = sys.argv[1]
o = []; E = html.escape
BLUE, RED, GREY, DEV = "#1d4ed8", "#dc2626", "#374151", "#b45309"
def raw(s): o.append(s)
def tx(x, y, s, size=12, fill="#111", w="normal", anchor="start", style=""):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}" {style}>{s}</text>')
def rc(x, y, w, h, fill, stroke="none", rx=0, sw=1, extra=""):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
# --- notation helpers -------------------------------------------------------
def ol(s):     # overline = constant parameter
    return f'<tspan text-decoration="overline">{s}</tspan>'
def sub(s):
    return f'<tspan baseline-shift="sub" font-size="75%">{s}</tspan>'
def strike(s): # prohibited constraint
    return f'<tspan text-decoration="line-through">{s}</tspan>'
def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'
def shape_pts(kind, cx, cy, r):
    if kind == "E":   # triangle
        return [(cx, cy - r), (cx + r * 0.95, cy + r * 0.72), (cx - r * 0.95, cy + r * 0.72)]
    if kind == "dev": # hexagon
        return [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in [math.pi / 3 * k for k in range(6)]]
    if kind == "rec": # parallelogram
        return [(cx - r * 1.1, cy + r * 0.6), (cx - r * 0.6, cy - r * 0.6), (cx + r * 1.1, cy - r * 0.6), (cx + r * 0.6, cy + r * 0.6)]
    if kind == "gen": # square
        return [(cx - r * 0.75, cy - r * 0.75), (cx + r * 0.75, cy - r * 0.75), (cx + r * 0.75, cy + r * 0.75), (cx - r * 0.75, cy + r * 0.75)]
def node(kind, cx, cy, r, label, col, population=True, fill="#ffffff"):
    def draw(rr, sw):
        if kind == "I":
            raw(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>')
        else:
            pts = " ".join(f"{a:.1f},{b:.1f}" for a, b in shape_pts(kind, cx, cy, rr))
            raw(f'<polygon points="{pts}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/>')
    draw(r, 1.6)
    if population: draw(r - 5, 1.6)        # double frame = population
    if label: tx(cx, cy + (r * 0.28 if kind == "E" else 4), label, 11, col, "bold", "middle")
def edge(p1, p2, kind, prob, col, r1=0, r2=0, bend=0, both=False):
    (x1, y1), (x2, y2) = p1, p2
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
    sx, sy = x1 + ux * r1, y1 + uy * r1
    ex, ey = x2 - ux * (r2 + 2), y2 - uy * (r2 + 2)
    mx, my = (sx + ex) / 2 - uy * bend, (sy + ey) / 2 + ux * bend
    dash = 'stroke-dasharray="7 4"' if prob else ""
    # direction at the end of the quadratic curve
    tx_, ty_ = ex - mx, ey - my; tl = math.hypot(tx_, ty_); tx_, ty_ = tx_ / tl, ty_ / tl
    L = 11 if kind != "I" else 0
    raw(f'<path d="M{sx:.1f},{sy:.1f} Q{mx:.1f},{my:.1f} {ex - tx_ * (L if kind == "E" else (5 if kind == "I" else 0)):.1f},{ey - ty_ * (L if kind == "E" else (5 if kind == "I" else 0)):.1f}" fill="none" stroke="{col}" stroke-width="1.8" {dash}/>')
    nx, ny = -ty_, tx_
    if kind == "E":     # triangle arrowhead
        bx, by = ex - tx_ * L, ey - ty_ * L
        raw(f'<polygon points="{ex:.1f},{ey:.1f} {bx + nx * 6:.1f},{by + ny * 6:.1f} {bx - nx * 6:.1f},{by - ny * 6:.1f}" fill="{col}"/>')
    elif kind == "I":   # filled circle
        raw(f'<circle cx="{ex - tx_ * 5:.1f}" cy="{ey - ty_ * 5:.1f}" r="5" fill="{col}"/>')
    else:               # generic arrow (open barbs)
        raw(f'<path d="M{ex - tx_ * 11 + nx * 6:.1f},{ey - ty_ * 11 + ny * 6:.1f} L{ex:.1f},{ey:.1f} L{ex - tx_ * 11 - nx * 6:.1f},{ey - ty_ * 11 - ny * 6:.1f}" fill="none" stroke="{col}" stroke-width="1.8"/>')
    return mx, my
def label(x, y, s, col="#111", anchor="middle", size=11):
    tx(x, y, s, size, col, "normal", anchor)
# --- canvas ----------------------------------------------------------------
W, H = 1400, 900
raw(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Serif, Times New Roman, serif">')
rc(0, 0, W, H, "#ffffff")
tx(30, 40, "Network diagrams in the graphical notation of Senk et al. (2022)", 20, "#111", "bold")
tx(30, 62, "Connectivity concepts in neuronal network modeling, PLoS Comput Biol 18(9): e1010086 · parameters from the NEST scripts of this project", 12.5, "#4b5563")
# --- legend ----------------------------------------------------------------
lx, ly = 30, 90
rc(lx, ly, 330, 780, "#f8fafc", "#cbd5e1", 8)
tx(lx + 16, ly + 26, "Quick reference", 14, "#111", "bold")
tx(lx + 16, ly + 52, "Nodes", 12, "#111", "bold")
items = [("E", "excitatory population", BLUE, True), ("I", "inhibitory population", RED, True), ("E", "excitatory unit (single frame)", BLUE, False),
         ("dev", "stimulating device", DEV, False), ("rec", "recording device", GREY, False), ("gen", "generic node", GREY, False)]
for k, (kind, txt, col, pop) in enumerate(items):
    y = ly + 80 + k * 42
    node(kind, lx + 40, y, 15, "", col, pop)
    tx(lx + 70, y + 4, txt, 11.5, "#111")
tx(lx + 16, ly + 345, "Edges", 12, "#111", "bold")
eds = [("E", False, "excitatory, deterministic", BLUE), ("E", True, "excitatory, probabilistic", BLUE), ("I", True, "inhibitory, probabilistic", RED), ("G", False, "generic, deterministic", GREY)]
for k, (kind, prob, txt, col) in enumerate(eds):
    y = ly + 370 + k * 30
    edge((lx + 20, y), (lx + 90, y), kind, prob, col)
    tx(lx + 104, y + 4, txt, 11.5, "#111")
tx(lx + 16, ly + 510, "Rules and annotations", 12, "#111", "bold")
rules = [("Ω", "all-to-all"), ("δ", "one-to-one"), ("p", "pairwise Bernoulli"), (f"K{sub('in')}", "random, fixed in-degree"),
         (f"K{sub('out')}", "random, fixed out-degree"), (f"N{sub('syn')}", "random, fixed total number"),
         ("A, M", "autapses, multapses allowed"), (strike("A"), "autapses prohibited"), (ol("w"), "constant parameter"),
         (f"p({it('r')}), d({it('r')})", "distance-dependent"), ("w ~ 𝒩", "distributed parameter")]
for k, (sym, txt) in enumerate(rules):
    y = ly + 536 + k * 21
    tx(lx + 24, y, sym, 12, "#111", "bold"); tx(lx + 110, y, txt, 11.5, "#374151")
# --- panels ----------------------------------------------------------------
def panel(x, y, w, h, letter, title, sub_):
    rc(x, y, w, h, "#ffffff", "#cbd5e1", 8)
    tx(x + 16, y + 28, f"{letter}", 18, "#111", "bold"); tx(x + 40, y + 28, title, 14, "#111", "bold")
    tx(x + 40, y + 46, sub_, 11, "#6b7280")
# A: balanced E/I network
ax, ay, aw, ah = 380, 90, 490, 380
panel(ax, ay, aw, ah, "A", "Balanced E/I network", "nest_ei_network.py · chat and Jupyter AI examples")
pg, Ep, Ip, sr = (ax + 245, ay + 90), (ax + 135, ay + 220), (ax + 355, ay + 220), (ax + 245, ay + 335)
node("dev", *pg, 22, "PG", DEV, False); tx(pg[0] + 30, pg[1] + 4, f"ν{sub('ext')}", 11, DEV)
node("E", *Ep, 44, "E", BLUE); tx(Ep[0], Ep[1] + 58, "N = 400", 10.5, BLUE, anchor="middle")
node("I", *Ip, 34, "I", RED); tx(Ip[0], Ip[1] + 50, "N = 100", 10.5, RED, anchor="middle")
node("rec", *sr, 16, "SR", GREY, False)
edge(pg, Ep, "E", False, DEV, 22, 40); label(ax + 160, ay + 140, f"Ω, {ol('w')} = 0.8 mV", DEV, size=10)
edge(pg, Ip, "E", False, DEV, 22, 36); label(ax + 330, ay + 140, f"Ω, {ol('w')} = 0.8 mV", DEV, size=10)
m = edge(Ep, Ip, "E", True, BLUE, 46, 36, bend=-34)
label(m[0], m[1] - 6, f"K{sub('in')} = 40, A, M", BLUE); label(m[0], m[1] + 10, f"{ol('w')} = 0.8 mV, {ol('d')} = 1.5 ms", BLUE, size=10)
m = edge(Ip, Ep, "I", True, RED, 36, 46, bend=-34)
label(m[0], m[1] + 14, f"K{sub('in')} = 10, A, M", RED); label(m[0], m[1] + 30, f"{ol('w')} = −6.4 mV, {ol('d')} = 1.5 ms", RED, size=10)
raw(f'<path d="M{Ep[0]-30:.1f},{Ep[1]-30:.1f} C{Ep[0]-95:.1f},{Ep[1]-80:.1f} {Ep[0]-110:.1f},{Ep[1]+10:.1f} {Ep[0]-45:.1f},{Ep[1]+12:.1f}" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="7 4"/>')
raw(f'<polygon points="{Ep[0]-40},{Ep[1]+12} {Ep[0]-52},{Ep[1]+5} {Ep[0]-51},{Ep[1]+19}" fill="{BLUE}"/>')
label(Ep[0] - 88, Ep[1] - 52, f"K{sub('in')} = 40, A, M", BLUE, size=10)
raw(f'<path d="M{Ip[0]+28:.1f},{Ip[1]-20:.1f} C{Ip[0]+95:.1f},{Ip[1]-70:.1f} {Ip[0]+105:.1f},{Ip[1]+20:.1f} {Ip[0]+40:.1f},{Ip[1]+14:.1f}" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="7 4"/>')
raw(f'<circle cx="{Ip[0]+39}" cy="{Ip[1]+14}" r="5" fill="{RED}"/>')
label(Ip[0] + 85, Ip[1] - 50, f"K{sub('in')} = 10, A, M", RED, size=10)
edge(Ep, sr, "G", False, GREY, 44, 18); edge(Ip, sr, "G", False, GREY, 34, 18)
label(ax + 245, ay + 300, "Ω", GREY)
# B: spatial network
bx, by, bw, bh = 890, 90, 480, 380
panel(bx, by, bw, bh, "B", "Spatial network (torus, 1 × 1)", "spatial_waves.py · spatial activity example")
st, Eb, Ib = (bx + 120, by + 100), (bx + 145, by + 250), (bx + 365, by + 250)
node("dev", *st, 22, "PG", DEV, False); tx(st[0] - 28, st[1] - 4, "stimulus", 10.5, DEV, anchor="end"); tx(st[0] - 28, st[1] + 10, "100–130 ms", 10.5, DEV, anchor="end")
node("E", *Eb, 44, "E", BLUE); tx(Eb[0], Eb[1] + 58, "60 × 60", 10.5, BLUE, anchor="middle")
node("I", *Ib, 34, "I", RED); tx(Ib[0], Ib[1] + 50, "30 × 30", 10.5, RED, anchor="middle")
edge(st, Eb, "E", False, DEV, 22, 42); label(st[0] - 4, st[1] + 52, "Ω (44 central)", DEV, "end", 10)
m = edge(Eb, Ib, "E", True, BLUE, 46, 36, bend=-36)
label(m[0], m[1] - 6, f"p({it('r')}), {strike('A')}", BLUE); label(m[0], m[1] + 10, f"{ol('w')} = 1 mV, d({it('r')})", BLUE, size=10)
m = edge(Ib, Eb, "I", True, RED, 36, 46, bend=-36)
label(m[0], m[1] + 14, f"p({it('r')}), {strike('A')}", RED); label(m[0], m[1] + 30, f"{ol('w')} = −4 mV, d({it('r')})", RED, size=10)
raw(f'<path d="M{Eb[0]-30:.1f},{Eb[1]-30:.1f} C{Eb[0]-95:.1f},{Eb[1]-80:.1f} {Eb[0]-110:.1f},{Eb[1]+10:.1f} {Eb[0]-45:.1f},{Eb[1]+12:.1f}" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="7 4"/>')
raw(f'<polygon points="{Eb[0]-40},{Eb[1]+12} {Eb[0]-52},{Eb[1]+5} {Eb[0]-51},{Eb[1]+19}" fill="{BLUE}"/>')
label(Eb[0] - 70, Eb[1] - 62, f"p({it('r')}), {strike('A')}, {ol('w')} = 2.5 mV", BLUE, size=10)
raw(f'<path d="M{Ib[0]+28:.1f},{Ib[1]-20:.1f} C{Ib[0]+95:.1f},{Ib[1]-70:.1f} {Ib[0]+105:.1f},{Ib[1]+20:.1f} {Ib[0]+40:.1f},{Ib[1]+14:.1f}" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="7 4"/>')
raw(f'<circle cx="{Ib[0]+39}" cy="{Ib[1]+14}" r="5" fill="{RED}"/>')
label(Ib[0] + 70, Ib[1] - 52, f"p({it('r')}), {strike('A')}", RED, size=10)
tx(bx + 222, by + 92, f"p({it('r')}) = p{sub('0')} exp(−r²/2σ²), r ≤ R", 10, "#111")
tx(bx + 222, by + 110, "E→E: p₀ = 0.5, σ = 0.05, R = 0.15", 10, BLUE)
tx(bx + 222, by + 126, "E→I: p₀ = 0.5, σ = 0.06, R = 0.18", 10, BLUE)
tx(bx + 222, by + 142, "I→E, I→I: p₀ = 0.5 / 0.3, σ = 0.12, R = 0.35", 10, RED)
tx(bx + 222, by + 160, f"d({it('r')}) = 1 ms + 40 ms · r", 10, "#111")
tx(bx + 222, by + 178, f"background: Poisson → E, I (Ω, {ol('w')} = 0.1 mV)", 10, DEV)
# C: STN-GPe
cx0, cy0, cw, chh = 380, 490, 990, 380
panel(cx0, cy0, cw, chh, "C", "Basal ganglia loop for the DBS twin (STN–GPe)", "stn_gpe_model.py · clinical digital twin example")
ctx, strn, dbs = (cx0 + 140, cy0 + 120), (cx0 + 620, cy0 + 120), (cx0 + 140, cy0 + 290)
STN, GPe = (cx0 + 330, cy0 + 220), (cx0 + 620, cy0 + 270)
node("dev", *ctx, 24, "Ctx", DEV, False); tx(ctx[0], ctx[1] - 32, "cortex, ν = 6.4 kHz", 10.5, DEV, anchor="middle")
node("dev", *strn, 24, "Str", DEV, False); tx(strn[0], strn[1] - 32, "striatum, ν = 3 kHz (fitted)", 10.5, DEV, anchor="middle")
node("dev", *dbs, 24, "DBS", DEV, False); tx(dbs[0], dbs[1] + 40, "pulse train, f × amplitude", 10.5, DEV, anchor="middle")
node("E", *STN, 44, "STN", BLUE); tx(STN[0], STN[1] + 58, "N = 200", 10.5, BLUE, anchor="middle")
node("I", *GPe, 38, "GPe", RED); tx(GPe[0], GPe[1] + 54, "N = 400", 10.5, RED, anchor="middle")
edge(ctx, STN, "E", False, DEV, 24, 42); label(cx0 + 225, cy0 + 150, f"Ω, {ol('w')} = 0.2 mV", DEV, size=10)
edge(strn, GPe, "I", False, DEV, 24, 38); label(strn[0] + 50, cy0 + 200, f"Ω, {ol('w')} = −0.2 mV", DEV, size=10)
edge(dbs, STN, "E", False, DEV, 24, 42); label(cx0 + 245, cy0 + 300, f"Ω, {ol('w')} = 5–30 mV", DEV, size=10)
m = edge(STN, GPe, "E", True, BLUE, 46, 38, bend=-40)
label(m[0], m[1] - 8, f"K{sub('in')} = 30, A, M", BLUE); label(m[0], m[1] + 8, f"{ol('w')} = 1.2 mV, {ol('d')} = 6 ms", BLUE, size=10)
m = edge(GPe, STN, "I", True, RED, 38, 46, bend=-40)
label(m[0], m[1] + 16, f"K{sub('in')} = 30, A, M", RED); label(m[0], m[1] + 32, f"{ol('w')} = −1.5 mV, {ol('d')} = 6 ms", RED, size=10)
raw(f'<path d="M{GPe[0]+30:.1f},{GPe[1]-22:.1f} C{GPe[0]+110:.1f},{GPe[1]-80:.1f} {GPe[0]+120:.1f},{GPe[1]+30:.1f} {GPe[0]+42:.1f},{GPe[1]+16:.1f}" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="7 4"/>')
raw(f'<circle cx="{GPe[0]+41}" cy="{GPe[1]+16}" r="5" fill="{RED}"/>')
label(GPe[0] + 160, GPe[1] - 40, f"K{sub('in')} = 30, A, M", RED); label(GPe[0] + 160, GPe[1] - 24, f"{ol('w')} = −0.6 mV, {ol('d')} = 3 ms", RED, size=10)
tx(cx0 + 760, cy0 + 300, "All neurons: iaf_psc_delta, τ = 20 ms,", 10.5, "#374151")
tx(cx0 + 760, cy0 + 316, "θ = 20 mV, V_r = 10 mV, τ_ref = 2 ms", 10.5, "#374151")
tx(cx0 + 760, cy0 + 332, "Colours: excitatory blue, inhibitory red", 10.5, "#374151")
tx(cx0 + 760, cy0 + 348, "(“bank account” scheme)", 10.5, "#374151")
raw("</svg>")
with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(o)); print("ok")
