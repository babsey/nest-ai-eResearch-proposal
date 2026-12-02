import html
import math
import sys

out = sys.argv[1]

# ---------- AdEx simulation ----------
P = {'C': 281.0, 'gL': 30.0, 'EL': -70.6, 'DT': 2.0, 'VT': -50.4, 'a': 4.0, 'b': 80.5, 'tw': 144.0, 'Vpeak': 0.0, 'Vr': -70.6}
def sim(I_of_t, T, a, b, dt=0.05):
    V, w = P['EL'], 0.0
    ts, Vs, spikes = [], [], []
    t = 0.0
    while t < T:
        I = I_of_t(t)
        dV = (-P['gL']*(V-P['EL']) + P['gL']*P['DT']*math.exp(min((V-P['VT'])/P['DT'], 50)) - w + I) / P['C']
        dw = (a*(V-P['EL']) - w) / P['tw']
        V += dt*dV; w += dt*dw
        if V >= P['Vpeak']:
            ts.append(t); Vs.append(P['Vpeak']); spikes.append(t)
            V = P['Vr']; w += b
        ts.append(t); Vs.append(V)
        t += dt
    return ts, Vs, spikes

step = lambda t: 800.0 if 50 <= t < 550 else 0.0
ts, Vs, spk = sim(step, 600, P['a'], P['b'])
isis = [round(spk[i+1]-spk[i]) for i in range(len(spk)-1)]

def rate(I, a, b):
    _, _, s = sim(lambda t: I, 1200, a, b, dt=0.1)
    return len([x for x in s if x >= 200]) / 1.0
currents = list(range(0, 1001, 100))
fa = [rate(I, P['a'], P['b']) for I in currents]
fn = [rate(I, 0.0, 0.0) for I in currents]

# ---------- SVG helpers ----------
o = []
E = html.escape
def t(x, y, s, size=12, fill="#111", w="normal", anchor="start", fam=None):
    f = f' font-family="{fam}"' if fam else ''
    if fam: s = s.replace(' ', '\u00a0')
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}"{f}>{E(s)}</text>')
def r(x, y, w, h, fill, stroke="none", rx=0, sw=1, extra=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

W, H = 1400, 900
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
r(0, 0, W, H, "#ffffff")
# window
r(20, 20, 1360, 860, "#ffffff", "#9ca3af", 10, 1.5)
r(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5)
r(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
t(110, 44, "NESTML model builder", 14, "#111", "bold")
t(1360, 44, "Session: course-demo · NEST 3.10 · NESTML 8", 12, "#6b7280", anchor="end")

# ---------- left: model list ----------
r(20, 58, 200, 822, "#fafafa")
o.append('<line x1="220" y1="58" x2="220" y2="880" stroke="#e5e7eb"/>')
t(36, 86, "Neuron models", 13, "#111", "bold")
items = [("iaf_psc_exp", "built-in", "#6b7280", False), ("aeif_cond_exp", "built-in", "#6b7280", False),
         ("aeif_adapt_neuron", "session · compiled", "#7c3aed", True), ("my_lif_test", "session · draft", "#7c3aed", False)]
y = 104
for name, sub, col, sel in items:
    if sel: r(28, y-2, 184, 44, "#ede9fe", "#7c3aed", 6, 1.2)
    t(40, y+16, name, 12, "#111", "bold" if sel else "normal")
    t(40, y+32, sub, 10.5, col)
    y += 52
r(32, y+6, 176, 30, "#ffffff", "#c4b5fd", 6, 1.2); t(120, y+26, "+ New model", 12, "#5b21b6", anchor="middle")
r(32, y+44, 176, 30, "#ffffff", "#c4b5fd", 6, 1.2); t(120, y+64, "Import from library", 12, "#5b21b6", anchor="middle")

# ---------- center: editor ----------
tabs = [("Visual editor", False), ("NESTML code", True), ("Phase plane", False)]
x = 236
for name, act in tabs:
    wdt = 118
    r(x, 68, wdt, 28, "#ffffff" if act else "#f3f4f6", "#7c3aed" if act else "#e5e7eb", 6, 1.2)
    t(x+wdt/2, 87, name, 12, "#4c1d95" if act else "#6b7280", "bold" if act else "normal", "middle")
    x += wdt + 6
t(925, 87, "AI change shown as diff: 9 added · 1 removed", 11, "#6b7280", anchor="end")
r(236, 100, 694, 420, "#ffffff", "#d1d5db", 6, 1.2)
code = [
 (" ", "model aeif_adapt_neuron:"),
 (" ", "    state:"),
 (" ", "        V_m mV = E_L"),
 ("+", "        w pA = 0 pA"),
 (" ", "    equations:"),
 (" ", "        V_m' = (-g_L*(V_m - E_L) + g_L*Delta_T*exp((V_m - V_T)/Delta_T)"),
 ("-", "                + I_e + I_syn) / C_m"),
 ("+", "                - w + I_e + I_syn) / C_m"),
 ("+", "        w' = (a*(V_m - E_L) - w) / tau_w"),
 (" ", "    parameters:"),
 (" ", "        C_m pF = 281 pF"),
 (" ", "        g_L nS = 30 nS"),
 (" ", "        E_L mV = -70.6 mV"),
 (" ", "        Delta_T mV = 2 mV"),
 (" ", "        V_T mV = -50.4 mV"),
 ("+", "        V_peak mV = 0 mV"),
 ("+", "        a nS = 4 nS"),
 ("+", "        b pA = 80.5 pA"),
 ("+", "        tau_w ms = 144 ms"),
 (" ", "    onCondition(V_m >= V_peak):"),
 (" ", "        V_m = E_L"),
 ("+", "        w += b"),
 (" ", "        emit_spike()"),
 ("#", "    # input and update blocks unchanged"),
]
y0, lh = 108, 17
for i, (k, line) in enumerate(code):
    yy = y0 + i*lh
    if k == "+": r(237, yy, 692, lh, "#dcfce7")
    if k == "-": r(237, yy, 692, lh, "#fee2e2")
    t(262, yy+12.5, str(i+1), 10.5, "#9ca3af", anchor="end", fam="DejaVu Sans Mono, Menlo, monospace")
    t(270, yy+12.5, k if k in "+-" else " ", 11.5, "#15803d" if k == "+" else "#b91c1c", "bold", fam="DejaVu Sans Mono, Menlo, monospace")
    col = "#9ca3af" if k == "#" else ("#7f1d1d" if k == "-" else "#1f2937")
    t(284, yy+12.5, line, 11.5, col, fam="DejaVu Sans Mono, Menlo, monospace")
# annotation for V_peak
iv = 15
yy = y0 + iv*lh
r(640, yy+1, 270, 15, "#fef3c7", "#d97706", 3, 1)
t(648, yy+12, "← added after validation error", 10.5, "#92400e")

# ---------- bottom plots ----------
def panel(x, y, w, h, title):
    r(x, y, w, h, "#ffffff", "#d1d5db", 6, 1.2)
    t(x+12, y+20, title, 12, "#111", "bold")
def axes(x0, y0, x1, y1):
    o.append(f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="#6b7280"/>')
    o.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#6b7280"/>')

# membrane trace
panel(236, 532, 344, 338, "Membrane potential · step current 800 pA")
ax0, ay0, ax1, ay1 = 284, 560, 568, 830
axes(ax0, ay0, ax1, ay1)
def mx(tt): return ax0 + (ax1-ax0)*tt/600
def my(v): return ay1 - (ay1-ay0)*(v+80)/85
pts = " ".join(f"{mx(a):.1f},{my(b):.1f}" for a, b in zip(ts[::4], Vs[::4]))
# ensure spikes peaks visible: use full res around spikes
pts = []
last = -1
for i,(a,b) in enumerate(zip(ts, Vs)):
    if i % 4 == 0 or b >= -1:
        pts.append(f"{mx(a):.1f},{my(b):.1f}")
o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#1d4ed8" stroke-width="1"/>')
o.append(f'<rect x="{mx(50):.1f}" y="{ay1+6}" width="{mx(550)-mx(50):.1f}" height="5" fill="#f59e0b"/>')
for v in (-80, -40, 0):
    t(ax0-6, my(v)+4, str(v), 10, "#6b7280", anchor="end")
for tt in (0, 200, 400, 600):
    t(mx(tt), ay1+26, str(tt), 10, "#6b7280", anchor="middle")
t((ax0+ax1)/2, ay1+38, "time (ms)", 10.5, "#374151", anchor="middle")
o.append(f'<text x="{ax0-36}" y="{(ay0+ay1)/2}" font-size="10.5" fill="#374151" text-anchor="middle" transform="rotate(-90 {ax0-36} {(ay0+ay1)/2})">V_m (mV)</text>')
t(ax1-4, ay0+10, f"ISI {isis[0]} → {isis[-1]} ms", 10.5, "#1d4ed8", anchor="end")

# f-I curve
panel(588, 532, 342, 338, "f–I curve · compared with reference")
bx0, by0, bx1, by1 = 634, 560, 916, 830
axes(bx0, by0, bx1, by1)
fmax = max(fn + fa) * 1.1 or 1
def fx(I): return bx0 + (bx1-bx0)*I/1000
def fy(f): return by1 - (by1-by0)*f/fmax
def line(vals, col, dash=""):
    pts = " ".join(f"{fx(I):.1f},{fy(f):.1f}" for I, f in zip(currents, vals))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2" {dash}/>')
    for I, f in zip(currents, vals):
        o.append(f'<circle cx="{fx(I):.1f}" cy="{fy(f):.1f}" r="2.8" fill="{col}"/>')
line(fn, "#9ca3af", 'stroke-dasharray="5 4"')
line(fa, "#7c3aed")
for I in (0, 500, 1000):
    t(fx(I), by1+18, str(I), 10, "#6b7280", anchor="middle")
t((bx0+bx1)/2, by1+34, "input current (pA)", 10.5, "#374151", anchor="middle")
step_f = 20 if fmax < 120 else 50
f = 0
while f <= fmax:
    t(bx0-6, fy(f)+4, str(int(f)), 10, "#6b7280", anchor="end"); f += step_f
o.append(f'<text x="{bx0-34}" y="{(by0+by1)/2}" font-size="10.5" fill="#374151" text-anchor="middle" transform="rotate(-90 {bx0-34} {(by0+by1)/2})">rate (spikes/s)</text>')
r(bx0+12, by0+4, 196, 40, "#ffffff", "#e5e7eb", 4)
o.append(f'<line x1="{bx0+20}" y1="{by0+18}" x2="{bx0+44}" y2="{by0+18}" stroke="#7c3aed" stroke-width="2"/>')
t(bx0+50, by0+22, "aeif_adapt_neuron (new)", 10.5, "#4c1d95")
o.append(f'<line x1="{bx0+20}" y1="{by0+35}" x2="{bx0+44}" y2="{by0+35}" stroke="#9ca3af" stroke-width="2" stroke-dasharray="5 4"/>')
t(bx0+50, by0+39, "without adaptation (a = b = 0)", 10.5, "#4b5563")

# ---------- right: MCP client chat ----------
cx = 940
r(cx, 68, 430, 802, "#fafafa", "#c4b5fd", 8, 1.5)
r(cx, 68, 430, 40, "#ede9fe", "#c4b5fd", 8, 1.5)
r(cx+1, 96, 428, 12, "#ede9fe")
t(cx+16, 93, "AI model builder", 14, "#4c1d95", "bold")
t(cx+414, 93, "MCP client · nestml-mcp, nest-mcp", 10.5, "#6d28d9", anchor="end")

def bubble(y, lines, user=False, h=None):
    lh = 16
    hh = h or (len(lines)*lh + 14)
    if user:
        r(cx+90, y, 326, hh, "#7c3aed", rx=10)
        for i, s in enumerate(lines): t(cx+104, y+20+i*lh, s, 12, "#ffffff")
    else:
        r(cx+14, y, 340, hh, "#ffffff", "#e5e7eb", 10, 1)
        for i, s in enumerate(lines): t(cx+28, y+20+i*lh, s, 12, "#1f2937")
    return y + hh + 10
def tool(y, icon, name, detail, col, bg):
    r(cx+14, y, 402, 40, bg, col, 6, 1)
    t(cx+26, y+17, f"{icon}  {name}", 11.5, col, "bold", fam="DejaVu Sans Mono, Menlo, monospace")
    t(cx+26, y+33, detail, 11, "#374151")
    return y + 48

y = 122
y = bubble(y, ["Start from my exponential IF neuron and add", "spike-frequency adaptation."], user=True)
y = bubble(y, ["I added an adaptation current w with", "parameters a, b and tau_w (AdEx model).", "The change is shown as a diff in the editor."])
y = tool(y, "✓", "validate_model", "1 error fixed: undeclared variable V_peak → added", "#15803d", "#f0fdf4")
r(cx+14, y, 402, 44, "#fffbeb", "#d97706", 6, 1)
t(cx+26, y+18, "Compile this model into the session?", 11.5, "#92400e", "bold")
r(cx+26, y+24, 118, 16, "#7c3aed", rx=4); t(cx+85, y+36, "Accept & compile", 10.5, "#fff", "bold", "middle")
r(cx+152, y+24, 60, 16, "#ffffff", "#9ca3af", 4); t(cx+182, y+36, "Reject", 10.5, "#374151", anchor="middle")
t(cx+404, y+36, "accepted ✓", 10.5, "#15803d", "bold", "end")
y += 54
y = tool(y, "◆", "compile_model", "NESTML → C++ → module, installed in session NEST Server", "#6d28d9", "#f5f3ff")
y = tool(y, "▸", "simulate", "step 800 pA, 0.5 s · f-I sweep 0-1000 pA", "#1d4ed8", "#eff6ff")
y = bubble(y, ["Firing adapts: the inter-spike interval grows", f"from {isis[0]} ms to {isis[-1]} ms. At 1000 pA the rate is",
               f"{fa[-1]:.0f} spikes/s instead of {fn[-1]:.0f} without adaptation.", "Use the model in your network?"])
r(cx+14, y, 190, 28, "#ffffff", "#7c3aed", 6, 1.2); t(cx+109, y+18, "Add to network graph", 11.5, "#5b21b6", "bold", "middle")
r(cx+212, y, 204, 28, "#ffffff", "#7c3aed", 6, 1.2); t(cx+314, y+18, "Export NESTML + provenance", 11.5, "#5b21b6", "bold", "middle")
# build loop progress
py = 590
r(cx+14, py, 402, 200, "#ffffff", "#e5e7eb", 8, 1)
t(cx+28, py+24, "Build loop", 12.5, "#111", "bold")
steps = ["Describe", "Draft (diff)", "Validate", "Confirm", "Compile", "Test", "Compare", "Use / export"]
for i, name in enumerate(steps):
    col_i, row = i % 2, i // 2
    sx = cx + 34 + col_i*196
    sy = py + 52 + row*36
    done = i < 7
    o.append(f'<circle cx="{sx}" cy="{sy}" r="10" fill="{'#7c3aed' if done else '#ffffff'}" stroke="#7c3aed" stroke-width="1.5"/>')
    t(sx, sy+4, "✓" if done else str(i+1), 11, "#ffffff" if done else "#7c3aed", "bold", "middle")
    t(sx+18, sy+4, f"{i+1}. {name}", 12, "#1f2937" if done else "#7c3aed", "bold" if not done else "normal")
# input box
r(cx+14, 812, 402, 44, "#ffffff", "#d1d5db", 8, 1.2)
t(cx+28, 839, "Ask the model builder…", 12, "#9ca3af")
t(cx+402, 839, "LLM: open model (KISSKI)", 10.5, "#6b7280", anchor="end")

o.append('</svg>')
with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(o))
print("ISIs", isis[:3], isis[-3:], "fa", fa, "fn", fn, "chat end y", y)
