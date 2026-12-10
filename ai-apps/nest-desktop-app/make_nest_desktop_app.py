"""Mockup: NEST Desktop as a fail-safe environment for students (no chat interface,
no free prompts); its backend is only NEST via nest-mcp. Tabs "Network graph"
and "Activity explorer", a separate Session overview screen, session management and a code editor tab. The model is the Brunel (2000) network; the spikes in the activity
explorer are REAL NEST 3.10 data of state B (one spike recorder on all 10 000 neurons, 700-900 ms shown). The user interface itself is illustrative. Usage:
    python make_nest_desktop_app.py out.svg brunel_states.npz network|activity|session|code brunel_state_b_ei.npz
(brunel_states.npz: ../../usecases/brunel-publication/; brunel_state_b_ei.npz: made by brunel_state_b_ei.py)
"""
import html
import re
import sys

import numpy as np

out, D, tab, EI = sys.argv[1], np.load(sys.argv[2]), sys.argv[3], np.load(sys.argv[4])
assert tab in ("network", "activity", "session", "code")
ctab = "network" if tab == "code" else tab      # centre tab: the code figure shows the network graph
ST = "B"
g, eta = float(D[f"{ST}_g"]), float(D[f"{ST}_eta"])
rateE, rateI, cvE, cvI = (float(EI[k]) for k in ("E_rate", "I_rate", "E_cv", "I_cv"))
fano, fpk, ver = float(EI["E_fano"]), float(EI["E_fpk"]), str(EI["versions"])
tE, nE, tI, nI = EI["E_t"], EI["E_n"].astype(int), EI["I_t"], EI["I_n"].astype(int)
NE, NI, CE, CI = (int(D[k]) for k in ("NE", "NI", "CE", "CI"))
MONO = "DejaVu Sans Mono, Menlo, monospace"
o = []; E = html.escape

def tx(x, y, s, size=12, fill="#111", w="normal", anchor="start", fam=None):
    f = f' font-family="{fam}"' if fam else ''
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}"{f}>{E(s)}</text>')
def rc(x, y, w, h, fill, stroke="none", rx=0, sw=1, extra=""):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def ln(x1, y1, x2, y2, col="#9ca3af", sw=1, extra=""):
    o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}" {extra}/>')
def btn(x, y, w, h, lab, col, size=11):
    rc(x, y, w, h, "#ffffff", col, 5, 1.1); tx(x+w/2, y+h/2+4, lab, size, col, "bold", "middle")

Wd, Ht = 1400, 638
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{Ht}" viewBox="0 0 {Wd} {Ht}" font-family="Helvetica, Arial, sans-serif">')
o.append('<defs>' + ''.join(f'<marker id="{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
         for k, c in [("g", "#6b7280"), ("b", "#1d4ed8"), ("r", "#dc2626"), ("y", "#b45309")]) + '</defs>')
rc(0, 0, Wd, Ht, "#ffffff")
rc(20, 20, 1360, 598, "#ffffff", "#9ca3af", 10, 1.5)
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "NEST Desktop · student environment (backend: nest-mcp only)", 14, "#111", "bold")
tx(1360, 44, ("session data and user interface illustrative" if tab == "session" else f"script of the real run (Brunel 2000, state {ST}) · user interface illustrative" if tab == "code" else f"activity: real {ver} data (Brunel 2000, state {ST}) · user interface illustrative"), 11, "#9ca3af", anchor="end")
rc(21, 58, 1358, 30, "#fafafa")
for i, m in enumerate(["File", "Edit", "Session", "Help"]):
    tx(40+i*72, 78, m, 12, "#374151")

# session toolbar to the right of the menu bar: current session and actions
btn(1268, 64, 100, 22, "Simulate", "#1d4ed8")
o.append('<g transform="translate(0,0)">')
# left: model tree, sessions, simulation
if tab != "session":
    rc(20, 88, 230, 500, "#f9fafb"); ln(250, 88, 250, 588)
    tx(36, 112, "Model", 13, "#111", "bold")
    tree = [("Populations", 0, "#111", "bold"), (f"E  ·  {NE} neurons", 1, "#1d4ed8", "normal"), (f"I  ·  {NI} neurons", 1, "#dc2626", "normal"),
            ("Input", 0, "#111", "bold"), ("Poisson generator", 1, "#78350f", "normal"),
            ("Recorders", 0, "#111", "bold"), ("spike recorder (all neurons)", 1, "#1f2937", "normal"),
            ("Connections", 0, "#111", "bold"), (f"E → E + I  (indegree {CE})", 1, "#1d4ed8", "normal"), (f"I → E + I  (indegree {CI})", 1, "#dc2626", "normal")]
    for i, (s, lvl, col, w) in enumerate(tree):
        tx(36+lvl*18, 140+i*20, s, 12, col, w)
    rc(36, 352, 198, 112, "#ffffff", "#e5e7eb", 6, 1)
    tx(48, 370, "Simulation", 12, "#111", "bold")
    for i, s in enumerate(["duration    1000 ms", "resolution  0.1 ms", "seed        12", "threads     4", f"state       {ST}: g {g:g}, η {eta:g}"]):
        tx(48, 388+i*16, s, 10.5, "#374151", fam=MONO)

if tab == "session":
    # left: list of sessions; a click joins the session and opens the network graph
    rc(20, 88, 230, 500, "#f9fafb"); ln(250, 88, 250, 588)
    tx(36, 112, "Sessions", 13, "#111", "bold"); tx(36, 129, "click a session to join it", 10.5, "#6b7280")
    for i, (nm, st, col, last, act) in enumerate([("brunel-2000", "running", "#16a34a", "now", "Join"), ("course-demo", "paused 12 min", "#f59e0b", "14:29", "Join"),
                                                  ("stdp-test", "saved", "#9ca3af", "13:35", "Reopen")]):
        y = 142 + i*72
        rc(32, y, 198, 64, "#ffffff", "#1d4ed8" if i == 0 else "#e5e7eb", 8, 1.6 if i == 0 else 1)
        o.append(f'<circle cx="46" cy="{y+17}" r="5" fill="{col}"/>')
        tx(58, y+21, nm, 11, "#111", "bold", fam=MONO); tx(222, y+21, st, 10, "#6b7280", anchor="end")
        tx(46, y+42, f"last activity {last}", 10, "#6b7280")
        btn(160, y+38, 62, 18, act, "#1d4ed8", 10.5)
    btn(32, 362, 198, 24, "+ New session", "#1d4ed8", 11)
    rc(32, 398, 198, 180, "#ffffff", "#e5e7eb", 8, 1)
    tx(44, 418, "Join opens the network graph", 11, "#111", "bold")
    rc(44, 428, 174, 138, "#ffffff", "#d1d5db", 4, 1); rc(44, 428, 174, 16, "#f3f4f6", rx=4)
    rc(48, 430, 76, 14, "#ffffff", "#d1d5db", 3, 1); rc(48, 430, 76, 3, "#1d4ed8", rx=1.5)
    tx(86, 441, "Network graph", 8.5, "#111", "bold", "middle"); tx(172, 441, "Activity explorer", 8.5, "#6b7280", anchor="middle")
    nd = {"pg": (70, 520, 7, "#fde68a", "#b45309"), "e": (120, 484, 14, "#bfdbfe", "#1d4ed8"), "i": (120, 544, 10, "#fecaca", "#dc2626"), "sr": (190, 514, 8, "#e5e7eb", "#4b5563")}
    for a_, b_, c_, mk in [("pg", "e", "#b45309", "y"), ("pg", "i", "#b45309", "y"), ("e", "sr", "#6b7280", "g"), ("i", "sr", "#6b7280", "g")]:
        (xa, ya, ra), (xb, yb, rb) = nd[a_][:3], nd[b_][:3]; d_ = ((xb-xa)**2 + (yb-ya)**2) ** 0.5
        ln(xa+(xb-xa)/d_*ra, ya+(yb-ya)/d_*ra, xb-(xb-xa)/d_*(rb+3), yb-(yb-ya)/d_*(rb+3), c_, 1.2, f'marker-end="url(#{mk})"')
    ln(114, 497, 114, 533, "#1d4ed8", 1.2, 'marker-end="url(#b)"'); ln(126, 533, 126, 497, "#dc2626", 1.2, 'marker-end="url(#r)"')
    for k_, col_, mk_, sg in (("e", "#1d4ed8", "b", -1), ("i", "#dc2626", "r", 1)):         # self-connections
        xx, yy, rr = nd[k_][:3]
        o.append(f'<path d="M{xx-sg*rr*0.5:.1f},{yy+sg*rr*0.87:.1f} C{xx-sg*rr*1.3:.1f},{yy+sg*rr*2.0:.1f} {xx+sg*rr*1.3:.1f},{yy+sg*rr*2.0:.1f} {xx+sg*rr*0.5:.1f},{yy+sg*rr*0.87:.1f}" fill="none" stroke="{col_}" stroke-width="1.1" marker-end="url(#{mk_})"/>')
    for k_, (xx, yy, rr, fc, sc) in nd.items():
        o.append(f'<circle cx="{xx}" cy="{yy}" r="{rr}" fill="{fc}" stroke="{sc}" stroke-width="1.4"/>')
    tx(131, 575, "brunel-2000: 8000 E + 2000 I", 8.5, "#6b7280", anchor="middle")

# centre: tabs + view
cx0, cy0, chh = 262, 88, 500
cw = 1118 if tab == "session" else 620       # session overview: dashboard over centre + right area
rc(cx0, cy0, cw, chh, "#ffffff", "#d1d5db", 0, 1)
if tab != "session":      # the session overview has no tab strip
    rc(cx0, cy0, cw, 30, "#f3f4f6"); ln(cx0, cy0+30, cx0+cw, cy0+30, "#d1d5db")
    tabs_ = [("Network graph", "network", 128), ("Activity explorer", "activity", 150)]
    for i, (lab, key, tw) in enumerate(tabs_):
        tx0 = cx0 + [8, 144][i]
        if key == ctab:
            rc(tx0, cy0+3, tw, 28, "#ffffff", "#d1d5db", 4, 1); rc(tx0+1, cy0+25, tw-2, 8, "#ffffff"); rc(tx0, cy0+3, tw, 3, "#1d4ed8", rx=2)
            tx(tx0+tw/2, cy0+22, lab, 12, "#111", "bold", "middle")
        else:
            tx(tx0+tw/2, cy0+22, lab, 12, "#6b7280", anchor="middle")

    uri = {"network": "ui://nest/network-graph", "activity": "ui://nest/activity-explorer"}[ctab]
    tx(cx0+cw-12, cy0+20, uri, 9, "#c2410c", anchor="end", fam=MONO)   # component shown in this view

else:
    cy0 = 64                 # dashboard starts higher without the tab strip

if ctab == "network":
    nodes = {"noise": (cx0+90, 340, 30, "#fde68a", "#b45309", "PG", "Poisson"),
             "E": (cx0+300, 240, 50, "#bfdbfe", "#1d4ed8", "E", str(NE)),
             "I": (cx0+300, 450, 38, "#fecaca", "#dc2626", "I", str(NI)),
             "rec": (cx0+520, 340, 28, "#e5e7eb", "#4b5563", "SR", "all neurons")}
    def edge(a, b, col, mk, bend=0):
        xa, ya, ra = nodes[a][:3]; xb, yb, rb = nodes[b][:3]
        d = (((xb-xa)**2 + (yb-ya)**2) ** 0.5); ux, uy = (xb-xa)/d, (yb-ya)/d
        sx, sy = xa+ux*ra, ya+uy*ra; ex, ey = xb-ux*(rb+3), yb-uy*(rb+3)
        mx, my = (sx+ex)/2 - uy*bend, (sy+ey)/2 + ux*bend
        o.append(f'<path d="M{sx:.1f},{sy:.1f} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="{col}" stroke-width="1.8" marker-end="url(#{mk})"/>')
    edge("noise", "E", "#b45309", "y"); edge("noise", "I", "#b45309", "y")
    edge("E", "I", "#1d4ed8", "b", -30); edge("I", "E", "#dc2626", "r", -30)
    edge("E", "rec", "#6b7280", "g"); edge("I", "rec", "#6b7280", "g")
    for k_, col_, mk_, sg in (("E", "#1d4ed8", "b", -1), ("I", "#dc2626", "r", 1)):        # self-connections E -> E and I -> I
        xx, yy, rr = nodes[k_][:3]
        o.append(f'<path d="M{xx-sg*rr*0.5:.1f},{yy+sg*rr*0.87:.1f} C{xx-sg*rr*1.3:.1f},{yy+sg*rr*2.3:.1f} {xx+sg*rr*1.3:.1f},{yy+sg*rr*2.3:.1f} {xx+sg*rr*0.5:.1f},{yy+sg*rr*0.87:.1f}" fill="none" stroke="{col_}" stroke-width="1.8" marker-end="url(#{mk_})"/>')
    for k, (xx, yy, rr, fc, sc, big, small) in nodes.items():
        o.append(f'<circle cx="{xx}" cy="{yy}" r="{rr}" fill="{fc}" stroke="{sc}" stroke-width="2"/>')
        if rr > 30:
            tx(xx, yy-3, big, 16, sc, "bold", "middle"); tx(xx, yy+14, small, 10.5, sc, anchor="middle")
        else:
            tx(xx, yy+4, big, 12, sc, "bold", "middle"); tx(xx, yy+rr+16, small, 11, "#374151", anchor="middle")
    ex_, ey_, er_ = nodes["E"][:3]
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        rc(ex_+dx*er_-3, ey_+dy*er_-3, 6, 6, "#ffffff", "#1d4ed8", 0, 1.2)
    tx(cx0+12, cy0+chh-14, "drag nodes · click a connection to edit weight and delay", 10.5, "#6b7280")
elif tab == "activity":
    # state selector
    tx(cx0+14, cy0+54, "state", 11, "#374151")
    for i, k in enumerate("ABCD"):
        sel = (k == ST); bx = cx0 + 56 + i*120
        rc(bx, cy0+40, 110, 20, "#dbeafe" if sel else "#ffffff", "#1d4ed8" if sel else "#d1d5db", 10, 1.1)
        tx(bx+55, cy0+54, f"{k}  g {float(D[k+'_g']):g}, η {float(D[k+'_eta']):g}", 10.5, "#1e3a8a" if sel else "#6b7280", "bold" if sel else "normal", "middle")
    # raster: 60 E and 20 I neurons, 700-900 ms
    t0, t1 = 700.0, 900.0
    ax0, ax1 = cx0+64, cx0+cw-20
    ry0, ry1 = cy0+80, cy0+300
    NSE, NSI, GAP = 60, 20, 6
    rowh = (ry1-ry0-GAP)/(NSE+NSI)
    yI0 = ry0 + NSE*rowh + GAP
    X = lambda tt: ax0 + (ax1-ax0)*(tt-t0)/(t1-t0)
    for tt, nid in zip(tE, nE):
        if nid < NSE: o.append(f'<rect x="{X(tt):.1f}" y="{ry0+nid*rowh:.1f}" width="1.6" height="{max(rowh-0.4,1):.1f}" fill="#1d4ed8"/>')
    for tt, nid in zip(tI, nI):
        if nid < NSI: o.append(f'<rect x="{X(tt):.1f}" y="{yI0+nid*rowh:.1f}" width="1.6" height="{max(rowh-0.4,1):.1f}" fill="#dc2626"/>')
    ln(ax0, ry1, ax1, ry1, "#9ca3af"); ln(ax0, ry0, ax0, ry1, "#9ca3af")
    tx(ax0-6, ry0+14, "E", 11, "#1d4ed8", "bold", "end"); tx(ax0-6, yI0+14, "I", 11, "#dc2626", "bold", "end")
    for v in (700, 750, 800, 850, 900):
        tx(X(v), ry1+15, str(v), 10, "#6b7280", anchor="middle")
    tx((ax0+ax1)/2, ry1+30, "time (ms)", 10.5, "#374151", anchor="middle")
    tx(ax0-30, (ry0+ry1)/2, f"neurons ({NSE} E, {NSI} I shown)", 10.5, "#374151", anchor="middle")
    o[-1] = o[-1].replace(f'y="{(ry0+ry1)/2:.1f}"', f'y="{(ry0+ry1)/2:.1f}" transform="rotate(-90 {ax0-30:.1f} {(ry0+ry1)/2:.1f})"')
    # population rates of all E and all I neurons (5 ms bins)
    bins = np.arange(t0, t1 + 5.0, 5.0)
    prE, prI = np.histogram(tE, bins)[0] / NE / 0.005, np.histogram(tI, bins)[0] / NI / 0.005
    hy0, hy1 = cy0+346, cy0+426
    mx = max(prE.max(), prI.max())*1.15
    for pr, col in ((prE, "#1d4ed8"), (prI, "#dc2626")):
        pts = " ".join(f"{X(bins[i]+2.5):.1f},{hy1-(hy1-hy0)*pr[i]/mx:.1f}" for i in range(len(pr)))
        o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="1.3"/>')
    ln(ax0, hy1, ax1, hy1, "#9ca3af"); ln(ax0, hy0, ax0, hy1, "#9ca3af")
    tx(ax0-8, hy0+8, f"{int(mx)}", 10, "#6b7280", anchor="end"); tx(ax0-8, hy1, "0", 10, "#6b7280", anchor="end")
    tx(ax1-30, hy0+12, "E", 11, "#1d4ed8", "bold"); tx(ax1-14, hy0+12, "I", 11, "#dc2626", "bold")
    for v in (700, 800, 900):
        tx(X(v), hy1+15, str(v), 10, "#6b7280", anchor="middle")
    tx((ax0+ax1)/2, hy1+30, "time (ms) · rate per neuron of all E and all I neurons (1/s, 5 ms bins)", 10.5, "#374151", anchor="middle")
    tx(cx0+12, cy0+chh-12, "one spike recorder on all neurons · 60 E and 20 I neurons shown in the raster", 10.5, "#6b7280")

else:
    # session overview for non-technical students: plain words, few numbers (illustrative session data)
    NOW = (14, 41)
    sess = [("brunel-2000", "Running", "#16a34a", (14, 2), NOW, "Running since 14:02", "#ffffff"),
            ("course-demo", "Paused", "#f59e0b", (13, 20), NOW, "Started 13:20 · paused since 14:29", "#1f2937"),
            ("stdp-test", "Saved", "#9ca3af", (13, 5), (13, 35), "Saved at 13:35", "#1f2937")]
    gx, gw = cx0+8, cw-16
    def dcard(x, y, w, h, title):
        rc(x, y, w, h, "#ffffff", "#e5e7eb", 8, 1.2); tx(x+14, y+23, title, 13, "#111", "bold")
    # row 1: how many sessions are in which state
    names = lambda st: ", ".join(r[0] for r in sess if r[1] == st)
    tiles = [("Running now", "1", names("Running"), "#16a34a"), ("Paused", "1", names("Paused"), "#f59e0b"), ("Saved for later", "1", names("Saved"), "#9ca3af")]
    ty0, tw_ = cy0+40, (gw-20)/3
    for i, (lab, val, sub, col) in enumerate(tiles):
        x = gx + i*(tw_+10)
        rc(x, ty0, tw_, 56, "#ffffff", "#e5e7eb", 8, 1.2); rc(x, ty0, 4, 56, col, rx=2)
        tx(x+18, ty0+20, lab, 11.5, "#6b7280"); tx(x+18, ty0+45, val, 24, "#111", "bold"); tx(x+tw_-14, ty0+45, sub, 11.5, "#374151", "bold", "end")
    # row 2: when I worked today
    r2, r2h = cy0+104, 190
    dcard(gx, r2, gw, r2h, "When I worked today")
    for i, (lab, col) in enumerate([("Running", "#16a34a"), ("Paused", "#f59e0b"), ("Saved", "#9ca3af")]):
        lx_ = gx+200+i*84
        rc(lx_, r2+14, 11, 11, col, rx=2); tx(lx_+16, r2+24, lab, 11, "#374151")
    lx0, lx1 = gx+130, gx+gw-24
    m0, m1 = 13*60, 15*60
    TX = lambda hh, mm: lx0 + (lx1-lx0)*((hh*60+mm)-m0)/(m1-m0)
    for i, (nm, st, col, a_, b_, lab, tcol) in enumerate(sess):
        yy = r2 + 66 + i*34
        tx(gx+14, yy+4, nm, 11, "#1f2937", "bold" if i == 0 else "normal", fam=MONO)
        ln(lx0, yy, lx1, yy, "#f3f4f6", 1)
        rc(TX(*a_), yy-11, TX(*b_)-TX(*a_), 22, col, rx=5, extra='fill-opacity="0.9"')
        tx(TX(*a_)+10, yy+4, lab, 10.5, tcol, "bold")
    ay_ = r2 + 66 + 2*34 + 22
    ln(lx0, ay_, lx1, ay_, "#9ca3af")
    for hh, mm in [(13, 0), (13, 30), (14, 0), (14, 30), (15, 0)]:
        ln(TX(hh, mm), ay_, TX(hh, mm), ay_+4, "#9ca3af"); tx(TX(hh, mm), ay_+17, f"{hh}:{mm:02d}", 10.5, "#6b7280", anchor="middle")
    ln(TX(*NOW), r2+40, TX(*NOW), ay_, "#dc2626", 1.2, 'stroke-dasharray="4 3"')
    tx(TX(*NOW), r2+36, "now 14:41", 10.5, "#dc2626", anchor="middle")
    # row 3: what I did, and tips
    r3, r3h, lw = cy0+302, 198, 690
    dcard(gx, r3, lw, r3h, "What I did in brunel-2000")
    done = [("14:03", "Built the network", f"{NE} excitatory and {NI} inhibitory neurons, connected as in Brunel (2000)"),
            ("14:04", "Ran the simulation", "1 second of activity in the asynchronous irregular state"),
            ("14:05", "Looked at the spikes", "Activity explorer: 60 E and 20 I neurons, 700–900 ms")]
    for i, (tm, what, sub) in enumerate(done):
        yy = r3 + 56 + i*40
        if i < 2: ln(gx+86, yy+9, gx+86, yy+31, "#bbf7d0", 2)
        tx(gx+14, yy+4, tm, 11, "#6b7280", fam=MONO)
        o.append(f'<circle cx="{gx+86}" cy="{yy}" r="9" fill="#16a34a"/>'); tx(gx+86, yy+4, "✓", 11, "#ffffff", "bold", "middle")
        tx(gx+108, yy-2, what, 12.5, "#111", "bold"); tx(gx+108, yy+13, sub, 10.5, "#6b7280")
    btn(gx+14, r3+r3h-40, 200, 26, "Download my work (Python file)", "#1d4ed8", 11)
    bx, bw_ = gx+lw+10, gw-lw-10
    dcard(bx, r3, bw_, r3h, "Good to know")
    tips = [("A session is your workspace.", "Your network, settings and results stay in it."),
            ("Save before you leave.", "Saved sessions can be reopened any time."),
            ("Running sessions pause by themselves", "after 30 minutes without activity.")]
    for i, (t1, t2) in enumerate(tips):
        yy = r3 + 56 + i*44
        o.append(f'<circle cx="{bx+24}" cy="{yy}" r="10" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1"/>'); tx(bx+24, yy+4, str(i+1), 10.5, "#1e3a8a", "bold", "middle")
        tx(bx+44, yy-2, t1, 11.5, "#111", "bold"); tx(bx+44, yy+13, t2, 11, "#374151")

# right: tabs "Parameter editor" / "Activity stats" (ui://nest/parameter-editor, ui://nest/activity-stats)
px0, pw = 896, 484
if tab != "session":
    rc(px0, 88, pw, 500, "#f9fafb"); ln(px0, 88, px0, 588)
    rc(px0+1, 88, pw-1, 30, "#f3f4f6"); ln(px0+1, 118, px0+pw, 118, "#d1d5db")
    for i, (lab, key, tw, uri_) in enumerate([("Parameter editor", "network", 118, "ui://nest/parameter-editor"), ("Activity stats", "activity", 104, "ui://nest/activity-stats"),
                                              ("Code editor", "code", 90, "ui://nest/code-editor")]):
        tx0 = px0 + [8, 132, 242][i]
        if key == tab:
            rc(tx0, 91, tw, 28, "#ffffff", "#d1d5db", 4, 1); rc(tx0+1, 113, tw-2, 8, "#f9fafb"); rc(tx0, 91, tw, 3, "#1d4ed8", rx=2)
            tx(tx0+tw/2, 110, lab, 12, "#111", "bold", "middle")
            tx(px0+pw-12, 108, uri_, 8.5, "#c2410c", anchor="end", fam=MONO)
        else:
            tx(tx0+tw/2, 110, lab, 12, "#6b7280", anchor="middle")
if tab == "network":
    tx(px0+16, 138, "Population E", 12, "#111", "bold")
    props = [("model", "iaf_psc_delta"), ("n", str(NE)), ("C_m", "1.0 pF"), ("tau_m", "20.0 ms"), ("V_th", "20.0 mV"),
             ("V_reset", "10.0 mV"), ("t_ref", "2.0 ms"), ("E_L", "0.0 mV")]
    tx(px0+16, 400, "Connections from E", 12, "#111", "bold")
    # each row: the rule as used in the run (fixed indegree) and the resulting mean number of targets per E neuron
    # rows as specified for this mockup: E -> E indegree 800, E -> I indegree 200 (the NEST run behind the data used 800 for both)
    for i, s_ in enumerate(["E → E  fixed indegree 800, w = +0.1 mV, delay 1.5 ms", "E → I  fixed indegree 200, w = +0.1 mV, delay 1.5 ms"]):
        yy = 424 + i*32
        rc(px0+16, yy-16, pw-32, 26, "#ffffff", "#e5e7eb", 4, 1)
        tx(px0+26, yy, s_, 10.5, "#1d4ed8", fam=MONO)
        btn(px0+pw-16-62, yy-13, 54, 20, "Edit", "#1d4ed8", 10.5)        # edit the parameters of this connection
elif tab == "activity":
    tx(px0+16, 138, f"State {ST} (g = {g:g}, η = {eta:g})", 12, "#111", "bold")
    props = [("rate per E neuron", f"{rateE:.1f} 1/s"), ("rate per I neuron", f"{rateI:.1f} 1/s"), ("CV(ISI) of E", f"{cvE:.2f}"), ("CV(ISI) of I", f"{cvI:.2f}"),
             ("Fano factor (E population)", f"{fano:.1f}"), ("spectral peak (E)", f"{fpk:.0f} Hz"), ("window", "700–900 ms"), ("recorded", f"all {NE+NI} neurons")]
    tx(px0+16, 400, "Spike data", 12, "#111", "bold")
    tx(px0+16, 422, "senders and times of the spike recorder", 10.5, "#374151")
    tx(px0+16, 442, f"NEST {ver.split()[-1]} · seed 12 · rate and CV after 300 ms", 10.5, "#6b7280")
else:
    props = []
for i, (k, v) in enumerate(props):
    yy = 168 + i*26
    rc(px0+16, yy-16, pw-32, 22, "#ffffff", "#e5e7eb", 4, 1)
    tx(px0+28, yy, k, 12, "#374151"); tx(px0+pw-28, yy, v, 12, "#111", "bold", "end", MONO)
if tab == "activity":
    btn(px0+16, 470, 190, 28, "Download spike data", "#1d4ed8", 12)

if tab == "code":
    # code editor that looks like CodeMirror: gutter with line numbers, highlighted active line, cursor, syntax colours
    code = ["# session brunel-2000 · exported by nest-mcp", "import nest", "", "J, D, g, eta = 0.1, 1.5, 5.0, 2.0", f"theta, tau, CE = 20.0, 20.0, {CE}",
            "nu_thr = theta / (J * CE * tau)", "nest.ResetKernel()", "nest.set(resolution=0.1, rng_seed=12, local_num_threads=4)",
            "p = dict(C_m=1.0, tau_m=tau, t_ref=2.0, E_L=0.0,", "         V_reset=10.0, V_th=theta)",
            f'E = nest.Create("iaf_psc_delta", {NE}, params=p)', f'I = nest.Create("iaf_psc_delta", {NI}, params=p)', "(E + I).V_m = nest.random.uniform(0.0, theta)",
            'pg = nest.Create("poisson_generator",', '                 params={"rate": eta * nu_thr * CE * 1000.0})', 'nest.Connect(pg, E + I, syn_spec={"weight": J, "delay": D})',
            "nest.Connect(E, E + I,", f'             {{"rule": "fixed_indegree", "indegree": {CE}}},', '             {"weight": J, "delay": D})',
            "nest.Connect(I, E + I,", f'             {{"rule": "fixed_indegree", "indegree": {CI}}},', '             {"weight": -g * J, "delay": D})',
            'rec = nest.Create("spike_recorder")', "nest.Connect(E + I, rec)", "nest.Simulate(1000.0)"]
    TOK = re.compile(r'(#.*$)|("(?:[^"\\]|\\.)*")|(\b\d+\.?\d*\b)|(\b(?:import|as|from|def|return)\b)|(\.[A-Za-z_]+)|(\bdict\b)')
    COL = {1: "#aa5500", 2: "#aa1111", 3: "#116644", 4: "#770088", 5: "#0055aa", 6: "#3300aa"}
    ex, ey, ew, eh, lh, AL = px0+16, 126, pw-32, 410, 16, 15
    rc(ex, ey, ew, eh, "#ffffff", "#d1d5db", 4, 1)
    rc(ex+1, ey+1, 40, eh-2, "#f7f7f7"); ln(ex+41, ey+1, ex+41, ey+eh-1, "#dddddd")
    rc(ex+42, ey+6+AL*lh, ew-44, lh, "#e8f2ff")                      # active line
    for i, line in enumerate(code):
        y = ey + 18 + i*lh
        tx(ex+34, y, str(i+1), 10, "#111" if i == AL else "#999999", "bold" if i == AL else "normal", "end", MONO)
        parts, pos = [], 0
        for m in TOK.finditer(line):
            if m.start() > pos: parts.append((line[pos:m.start()], "#1f2937"))
            parts.append((m.group(0), COL[m.lastindex])); pos = m.end()
        if pos < len(line): parts.append((line[pos:], "#1f2937"))
        spans = "".join(f'<tspan fill="{c}">{E(t_.replace(" ", chr(0xa0)))}</tspan>' for t_, c in parts)
        o.append(f'<text x="{ex+50}" y="{y}" font-size="10" font-family="{MONO}" xml:space="preserve">{spans}</text>')
    rc(ex+50+len(code[AL])*6.02, ey+6+AL*lh+1, 1.5, lh-2, "#111")      # cursor
    tx(px0+16, 553, f"Python · Ln {AL+1}, Col {len(code[AL])+1} · only allowed PyNEST calls, checked by nest-mcp", 10.5, "#6b7280")
    btn(px0+16, 559, 130, 25, "Download script", "#1d4ed8", 12); btn(px0+156, 559, 90, 25, "Revert", "#374151", 12)
o.append("</g>")
# bottom status bar: login, backends, session
rc(21, 588, 1358, 29, "#f3f4f6", "none", 9); rc(21, 588, 1358, 12, "#f3f4f6"); ln(21, 588, 1379, 588, "#e5e7eb")
G = "#16a34a"
o.append(f'<circle cx="45" cy="603" r="5" fill="{G}"/>'); tx(56, 607, "Login:", 11, "#111", "bold"); tx(100, 607, "signed in with EBRAINS", 11, "#6b7280")
o.append(f'<circle cx="262" cy="603" r="5" fill="{G}"/>'); tx(273, 607, "Backends:", 11, "#111", "bold"); tx(336, 607, f"nest-mcp connected · NEST workspace ready ({ver})", 11, "#6b7280")
# session: dropdown with the current session, state and idle rule (session manager: one NEST workspace per session, plan D11)
o.append(f'<circle cx="660" cy="603" r="5" fill="{G}"/>'); tx(671, 607, "Session:", 11, "#111", "bold")
tx(720, 607, "brunel-2000", 12, "#111", "bold"); tx(796, 607, "▾", 11, "#6b7280")
tx(816, 607, "running since 14:02 · pauses after 30 min without activity", 11, "#6b7280")
o.append("</svg>")
with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(o))
print("written", out, f"tab={tab} rateE={rateE:.1f} rateI={rateI:.1f}")
