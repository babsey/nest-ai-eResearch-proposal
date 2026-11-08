"""Mockup: clinical digital-twin workflow (Parkinson's disease, DBS) with NEST AI.
Data: dbs_twin.npz from dbs_twin.py (NEST STN-GPe toy model, Elephant welch_psd).
The patient spectrum is SYNTHETIC. Research illustration only, not a medical device.
Usage: python make_dbs_twin_example.py out.svg dbs_twin.npz
"""
import sys, html
import numpy as np
out, D = sys.argv[1], np.load(sys.argv[2])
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
best, cand = int(D["best"]), float(D["cand"])
levels = list(D["levels"]); bi = levels.index(best)
freqs, amps, B, R = list(D["freqs"]), list(D["amps"]), D["B"], D["R"]
b_off, r_off = float(D["b_off"]), float(D["r_off"])
j130 = freqs.index(130); i_c = amps.index(cand)

W, H = 1400, 1010
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
o.append('<defs>'
         '<marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#6b7280"/></marker>'
         '<marker id="ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d4ed8"/></marker>'
         '<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#dc2626"/></marker>'
         '<marker id="ay" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d97706"/></marker></defs>')
rc(0, 0, W, H, "#ffffff")
rc(20, 20, 1360, 970, "#ffffff", "#9ca3af", 10, 1.5)
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "MCP client · clinical research workstation", 14, "#111", "bold")
tx(1360, 44, "connected: nest-desktop-mcp · nest-mcp · elephant-mcp", 12, "#6b7280", anchor="end")
rc(40, 68, 580, 52, "#fef2f2", "#dc2626", 6, 1.2)
tx(52, 88, "RESEARCH USE ONLY — not a medical device · synthetic patient data", 12, "#991b1b", "bold")
tx(52, 106, "Model predictions support, but never replace, the clinician's decision.", 11.5, "#7f1d1d")
rc(640, 66, 720, 54, "#374151", rx=12)
tx(658, 88, "Build a digital twin for patient P-07 (pseudonymised) from the STN-LFP beta", 12.5, "#fff")
tx(658, 106, "peak and compare DBS settings: frequency and amplitude.", 12.5, "#fff")
chips = [("nest-desktop-mcp.load_project", "basal ganglia STN–GPe model (template)", "#c2410c", "#fff7ed"),
         ("elephant-mcp.welch_psd", "patient LFP vs. model spectra · 2 Hz", "#15803d", "#f0fdf4"),
         ("nest-mcp.simulate_network", f"calibration {len(levels)} runs · DBS sweep {len(freqs)*len(amps)} runs", "#1d4ed8", "#eff6ff"),
         ("nest-desktop-mcp.export_report", "twin + provenance for clinical review", "#7c3aed", "#f5f3ff")]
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

# ---- card 1: network graph ----
x1, w1 = 40, 430
card(x1, cy, w1, ch, "ui://nest-desktop/network-graph", "Twin model: basal ganglia loop", "#c2410c")
N = {"ctx": (x1+90, cy+110, 30, "#fde68a", "#b45309", "Cortex"), "str": (x1+340, cy+110, 30, "#fde68a", "#b45309", "Striatum"),
     "stn": (x1+120, cy+270, 44, "#bfdbfe", "#1d4ed8", "STN"), "gpe": (x1+310, cy+270, 44, "#fecaca", "#dc2626", "GPe")}
def arrow(a, b, col, mk, bend=0):
    xa, ya, ra = N[a][:3]; xb, yb, rb = N[b][:3]
    d = np.hypot(xb-xa, yb-ya); ux, uy = (xb-xa)/d, (yb-ya)/d
    sx, sy, ex, ey = xa+ux*ra, ya+uy*ra, xb-ux*(rb+3), yb-uy*(rb+3)
    mx, my = (sx+ex)/2 - uy*bend, (sy+ey)/2 + ux*bend
    o.append(f'<path d="M{sx:.1f},{sy:.1f} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="{col}" stroke-width="2" marker-end="url(#{mk})"/>')
arrow("ctx", "stn", "#b45309", "ay"); arrow("str", "gpe", "#dc2626", "ar")
arrow("stn", "gpe", "#1d4ed8", "ab", -30); arrow("gpe", "stn", "#dc2626", "ar", -30)
gx, gy, gr = N["gpe"][:3]
o.append(f'<path d="M{gx+gr*0.6:.1f},{gy+gr*0.8:.1f} C{gx+gr*1.9:.1f},{gy+gr*2.2:.1f} {gx-gr*0.2:.1f},{gy+gr*2.6:.1f} {gx-gr*0.1:.1f},{gy+gr*1.08:.1f}" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#ar)"/>')
for k, (xx, yy, rr, fc, sc, lab) in N.items():
    o.append(f'<circle cx="{xx}" cy="{yy}" r="{rr}" fill="{fc}" stroke="{sc}" stroke-width="2"/>')
    tx(xx, yy+5 if rr < 40 else yy-2, lab, 12 if rr < 40 else 15, "#111", "bold", "middle")
tx(N["stn"][0], N["stn"][1]+15, "n = 200", 10.5, "#1e3a8a", anchor="middle"); tx(N["gpe"][0], N["gpe"][1]+15, "n = 400", 10.5, "#7f1d1d", anchor="middle")
tx(x1+340, cy+160, "↑ inhibition in PD", 10.5, "#991b1b", "bold", "middle")
tx(x1+340, cy+174, f"(calibrated: {best} /s)", 10.5, "#991b1b", anchor="middle")
# DBS electrode
ex, ey = x1+40, cy+250
rc(ex-6, ey-60, 12, 70, "#9ca3af", "#4b5563", 3); o.append(f'<circle cx="{ex}" cy="{ey+14}" r="7" fill="#fbbf24" stroke="#b45309" stroke-width="2"/>')
o.append(f'<path d="M{ex+8},{ey+20} L{N["stn"][0]-38},{N["stn"][1]-24}" stroke="#d97706" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#ay)"/>')
tx(ex-6, ey-68, "DBS", 12, "#92400e", "bold")
py = cy + 390
rc(x1+14, py, w1-28, 112, "#fafafa", "#e5e7eb", 6, 1)
tx(x1+26, py+20, "Twin parameters", 12, "#111", "bold")
rows = [("neuron model", "iaf_psc_delta (NEST)"), ("STN → GPe / GPe → STN", "+1.2 / −1.5 mV, delay 6 ms"),
        ("GPe → GPe", "−0.6 mV, delay 3 ms"), ("disease parameter", f"striatal input {best} /s (fitted)"), ("DBS", "pulse train to STN, f × amplitude")]
for i, (k, v) in enumerate(rows):
    tx(x1+26, py+40+i*16, k, 10.5, "#6b7280"); tx(x1+200, py+40+i*16, v, 10.5, "#111")
rc(x1+14, cy+ch-40, w1-28, 28, "#ffffff", "#c2410c", 6, 1.2); tx(x1+w1/2, cy+ch-21, "Open in NEST Desktop", 12, "#c2410c", "bold", "middle")

# ---- card 2: calibration ----
x2, w2 = 485, 430
card(x2, cy, w2, ch, "ui://nest-desktop/analysis-view", "Calibration to the patient", "#15803d")
ax0, ax1, ay0, ay1 = x2+56, x2+w2-20, cy+70, cy+300
fmax = 50
def X(f): return ax0 + (ax1-ax0)*f/fmax
def nmax(f, p):
    m = (f >= 4) & (f <= 45); return p / p[m].max()
f_p = D["f_p"]; pat = 0.15 * (10.0 / f_p) + np.exp(-0.5 * ((f_p - 18) / 3.0) ** 2)   # synthetic patient spectrum
pat_n = nmax(f_p, pat)
cal_psd = [nmax(f, p) for f, p in zip(D["cal_f"], D["cal_psd"])]
pm = 1.15
def Y(p): return ay1 - (ay1-ay0)*p/pm
rc(X(13), ay0, X(30)-X(13), ay1-ay0, "#fef3c7"); tx((X(13)+X(30))/2, ay0+14, "beta 13–30 Hz", 10, "#92400e", anchor="middle")
cols = ["#9ca3af", "#93c5fd", "#1d4ed8", "#1e3a8a"]
for k, (f, p, lv) in enumerate(zip(D["cal_f"], cal_psd, levels)):
    m = (f >= 4) & (f <= fmax)
    pts = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in zip(f[m], p[m]))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{cols[k]}" stroke-width="{3 if lv == best else 1.4}"/>')
m = (f_p >= 4) & (f_p <= fmax)
pts = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in zip(f_p[m], pat_n[m]))
o.append(f'<polyline points="{pts}" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="6 4"/>')
ln(ax0, ay1, ax1, ay1); ln(ax0, ay0, ax0, ay1)
for f in (0, 10, 20, 30, 40, 50): tx(X(f), ay1+15, str(f), 10, "#6b7280", anchor="middle")
tx((ax0+ax1)/2, ay1+30, "frequency (Hz)", 10.5, "#374151", anchor="middle")
tx(ax0-30, (ay0+ay1)/2, "power (norm. to max, 4–45 Hz)", 10.5, "#374151", anchor="middle", rot=-90)
ly = cy + 350
o.append(f'<line x1="{x2+24}" y1="{ly}" x2="{x2+50}" y2="{ly}" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="6 4"/>')
tx(x2+56, ly+4, "patient P-07 STN-LFP (synthetic)", 11, "#991b1b", "bold")
for k, lv in enumerate(levels):
    yy = ly + 20 + k*18
    ln(x2+24, yy, x2+50, yy, cols[k], 3 if lv == best else 1.4)
    tx(x2+56, yy+4, f"model, striatal input {lv} /s · peak {int(D['cal_peak'][k])} Hz · beta {D['cal_beta'][k]:.2f}", 10.5, "#111" if lv == best else "#4b5563", "bold" if lv == best else "normal")
rc(x2+14, cy+ch-48, w2-28, 34, "#f0fdf4", "#bbf7d0", 6, 1)
tx(x2+26, cy+ch-27, f"Selected: striatal input {best} /s — beta peak 18 Hz as in the patient", 11, "#14532d", "bold")

# ---- card 3: DBS sweep ----
x3, w3 = 930, 430
card(x3, cy, w3, ch, "ui://nest-desktop/analysis-view", "DBS settings in silico", "#7c3aed")
hx0, hy0 = x3+70, cy+64; cw_, chh = 52, 30
def cmap(v):
    v = min(max(v/0.6, 0), 1)
    return f"rgb({int(240-30*v)},{int(249-190*v)},{int(232-170*v)})"
for i, a in enumerate(amps):
    for j, fq in enumerate(freqs):
        yy = hy0 + (len(amps)-1-i)*chh
        rc(hx0+j*cw_, yy, cw_-2, chh-2, cmap(B[i, j]))
        tx(hx0+j*cw_+cw_/2-1, yy+13, f"{B[i,j]:.2f}", 9.5, "#111", anchor="middle")
        if R[i, j] > 60:
            tx(hx0+j*cw_+cw_/2-1, yy+25, f"{R[i,j]:.0f}/s ⚠", 8.5, "#991b1b", "bold", "middle")
yy = hy0 + (len(amps)-1-i_c)*chh
rc(hx0+j130*cw_-1, yy-1, cw_, chh, "none", "#111", 2, 2.4)
for j, fq in enumerate(freqs): tx(hx0+j*cw_+cw_/2, hy0+len(amps)*chh+14, str(fq), 10, "#374151", anchor="middle")
tx(hx0+len(freqs)*cw_/2, hy0+len(amps)*chh+29, "DBS frequency (Hz)", 10.5, "#374151", anchor="middle")
for i, a in enumerate(amps): tx(hx0-6, hy0+(len(amps)-1-i)*chh+19, f"{a:g}", 10, "#374151", anchor="end")
tx(hx0-40, hy0+len(amps)*chh/2, "amplitude (mV)", 10.5, "#374151", anchor="middle", rot=-90)
lg = hy0 + len(amps)*chh + 44
tx(x3+22, lg, f"cell: beta fraction of GPe activity (off: {b_off:.2f}) · ⚠ GPe > 60 /s", 10.5, "#374151")
tx(x3+22, lg+15, "(over-activation, side-effect proxy) · frame: candidate", 10.5, "#374151")
# trace
tx0, tx1, ty0, ty1 = x3+50, x3+w3-20, lg+34, lg+124
tt, rt = D["tt"], D["rate_ts"]
rm = rt.max()*1.05
def TX(t): return tx0 + (tx1-tx0)*(t-1000)/1400
rc(TX(1500), ty0, TX(2400)-TX(1500), ty1-ty0, "#f5f3ff")
tx(TX(1950), ty0-5, f"DBS on: 130 Hz, {cand:g} mV", 10, "#6d28d9", "bold", "middle")
pts = " ".join(f"{TX(a):.1f},{ty1-(ty1-ty0)*b/rm:.1f}" for a, b in zip(tt, rt))
o.append(f'<polyline points="{pts}" fill="none" stroke="#dc2626" stroke-width="1"/>')
ln(tx0, ty1, tx1, ty1); ln(tx0, ty0, tx0, ty1)
for t in (1000, 1500, 2000): tx(TX(t), ty1+14, str(t), 10, "#6b7280", anchor="middle")
tx((tx0+tx1)/2, ty1+27, "time (ms) · GPe population rate", 10.5, "#374151", anchor="middle")

# AI answer
ay = cy + ch + 16
rc(40, ay, 1000, 132, "#f9fafb", "#e5e7eb", 12, 1)
r_c = R[i_c, j130]
lines = [f"I calibrated the twin to the patient's beta peak (18 Hz): best match with striatal input {best} /s (beta fraction {b_off:.2f}).",
         f"In the model, 130 Hz stimulation suppresses beta from {cand:g} mV on (beta {B[i_c, j130]:.2f}), with GPe firing at {r_c:.0f} /s.",
         "Higher frequencies or amplitudes also remove beta but over-activate the network (⚠), which I use as a side-effect proxy.",
         "These are research predictions from a simplified toy model with synthetic patient data — not a treatment recommendation.",
         "I prepared a report with the model, data and provenance for review by the treating clinician."]
for i, s in enumerate(lines): tx(58, ay+26+i*20, s, 12.5, "#1f2937")
rc(1056, ay, 304, 40, "#ffffff", "#7c3aed", 8, 1.2); tx(1208, ay+25, "Send to clinician for review", 12, "#6d28d9", "bold", "middle")
rc(1056, ay+46, 304, 40, "#ffffff", "#15803d", 8, 1.2); tx(1208, ay+71, "Export twin + provenance", 12, "#15803d", "bold", "middle")
rc(1056, ay+92, 304, 40, "#ffffff", "#c2410c", 8, 1.2); tx(1208, ay+117, "Open in NEST Desktop", 12, "#c2410c", "bold", "middle")
rc(40, 932, 1320, 44, "#ffffff", "#d1d5db", 10, 1.2); tx(58, 959, "Reply…", 12.5, "#9ca3af")
tx(1360, 1003, f"Data: {D['versions']} · toy STN–GPe model · synthetic patient spectrum · research illustration only", 10, "#9ca3af", anchor="end")
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o)); print("ok")
