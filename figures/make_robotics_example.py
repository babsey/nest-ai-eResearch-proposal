"""Mockup: NEST AI for neurorobotics and neuromorphic deployment.
Closed-loop data: braitenberg.npz from braitenberg_nest.py (real NEST simulation).
Deployment targets (SpiNNaker, NRP, ROS 2) are ILLUSTRATIVE / planned.
Usage: python make_robotics_example.py out.svg braitenberg.npz
"""
import sys, html, math
import numpy as np
out, D = sys.argv[1], np.load(sys.argv[2])
traj, light = D["traj"], D["light"]; steps, dt = int(D["steps"]), float(D["dt"])
rL, rR, iL, iR = D["rL"], D["rR"], D["iL"], D["iR"]
T = steps * dt / 1000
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
         '<marker id="ay" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#b45309"/></marker>'
         '<marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#6b7280"/></marker>'
         '<radialGradient id="glow"><stop offset="0" stop-color="#fde047" stop-opacity="0.95"/><stop offset="1" stop-color="#fde047" stop-opacity="0"/></radialGradient></defs>')
rc(0, 0, W, H, "#ffffff")
rc(20, 20, 1360, 970, "#ffffff", "#9ca3af", 10, 1.5)
rc(20, 20, 1360, 38, "#f3f4f6", "#9ca3af", 10, 1.5); rc(21, 45, 1358, 13, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{42+i*18}" cy="39" r="6" fill="{c}"/>')
tx(110, 44, "MCP client (e.g. Claude Code, VS Code) · neurorobotics project", 14, "#111", "bold")
tx(1360, 44, "connected: nest-desktop-mcp · nest-mcp · nestml-mcp", 12, "#6b7280", anchor="end")
rc(40, 68, 580, 52, "#ecfdf5", "#10b981", 6, 1.2)
tx(52, 88, "Closed loop simulated with NEST 3.10 (real data)", 12, "#065f46", "bold")
tx(52, 106, "Deployment targets (SpiNNaker, NRP, ROS 2) are illustrative / planned", 11.5, "#065f46")
rc(640, 66, 720, 54, "#374151", rx=12)
tx(658, 88, "Build a spiking controller that steers my robot towards a light, test it in", 12.5, "#fff")
tx(658, 106, "closed loop, and prepare it for neuromorphic hardware.", 12.5, "#fff")
chips = [("nest-desktop-mcp.build_network", "Braitenberg 2b · crossed excitation", "#c2410c", "#fff7ed"),
         ("nest-mcp.run_closed_loop", f"20 ms steps · sensors → NEST → motors · {steps}", "#1d4ed8", "#eff6ff"),
         ("nestml-mcp.generate_code", "targets: NEST · SpiNNaker (illustrative)", "#7c3aed", "#f5f3ff"),
         ("nest-desktop-mcp.export_script", "PyNEST controller + robot loop", "#c2410c", "#fff7ed")]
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

# ---- card 1: controller network ----
x1, w1 = 40, 430
card(x1, cy, w1, ch, "ui://nest-desktop/network-graph", "Spiking controller", "#c2410c")
nodes = {"sL": (x1+110, cy+110, 30, "#fde68a", "#b45309", "light L"), "sR": (x1+320, cy+110, 30, "#fde68a", "#b45309", "light R"),
         "mL": (x1+110, cy+300, 40, "#bfdbfe", "#1d4ed8", "motor L"), "mR": (x1+320, cy+300, 40, "#bfdbfe", "#1d4ed8", "motor R"),
         "b": (x1+215, cy+390, 24, "#e5e7eb", "#4b5563", "bias")}
def edge(a, b, col, mk, w=2):
    xa, ya, ra = nodes[a][:3]; xb, yb, rb = nodes[b][:3]
    d = math.hypot(xb-xa, yb-ya); ux, uy = (xb-xa)/d, (yb-ya)/d
    o.append(f'<line x1="{xa+ux*ra:.1f}" y1="{ya+uy*ra:.1f}" x2="{xb-ux*(rb+3):.1f}" y2="{yb-uy*(rb+3):.1f}" stroke="{col}" stroke-width="{w}" marker-end="url(#{mk})"/>')
edge("sL", "mR", "#b45309", "ay", 2.6); edge("sR", "mL", "#b45309", "ay", 2.6)
edge("b", "mL", "#6b7280", "ag"); edge("b", "mR", "#6b7280", "ag")
for k, (xx, yy, rr, fc, sc, lab) in nodes.items():
    o.append(f'<circle cx="{xx}" cy="{yy}" r="{rr}" fill="{fc}" stroke="{sc}" stroke-width="2"/>')
    tx(xx, yy+4, lab, 11 if rr < 35 else 12, "#111", "bold", "middle")
tx(x1+110, cy+68, "Poisson rate ∝ light", 10.5, "#78350f", anchor="middle"); tx(x1+320, cy+68, "Poisson rate ∝ light", 10.5, "#78350f", anchor="middle")
tx(x1+110, cy+356, f"{int(D['N'])} × iaf_psc_alpha", 10.5, "#1e3a8a", anchor="middle"); tx(x1+320, cy+356, f"{int(D['N'])} × iaf_psc_alpha", 10.5, "#1e3a8a", anchor="middle")
tx(x1+215, cy+104, "crossed excitation", 11, "#92400e", "bold", "middle")
tx(x1+215, cy+118, "→ turns towards the light", 10.5, "#92400e", anchor="middle")
# robot inset
py = cy + 432
rc(x1+14, py, w1-28, 72, "#fafafa", "#e5e7eb", 6, 1)
rx_, ry_ = x1+70, py+36
o.append(f'<rect x="{rx_-22}" y="{ry_-16}" width="44" height="32" rx="8" fill="#e5e7eb" stroke="#374151" stroke-width="1.5"/>')
for sx in (-1, 1):
    o.append(f'<rect x="{rx_-18}" y="{ry_+sx*16-4 if sx>0 else ry_-20}" width="20" height="6" rx="2" fill="#374151"/>')
    o.append(f'<circle cx="{rx_+22}" cy="{ry_+sx*9}" r="4" fill="#fde047" stroke="#b45309"/>')
tx(x1+110, py+26, "2 light sensors (±35°) → 2 motor populations", 10.5, "#374151")
tx(x1+110, py+42, "→ left / right wheel speed ∝ motor rate", 10.5, "#374151")
tx(x1+110, py+58, "loop: 20 ms per step (NEST ↔ robot)", 10.5, "#374151")
rc(x1+14, cy+ch-40, w1-28, 28, "#ffffff", "#c2410c", 6, 1.2); tx(x1+w1/2, cy+ch-21, "Open in NEST Desktop", 12, "#c2410c", "bold", "middle")

# ---- card 2: closed loop ----
x2, w2 = 485, 430
card(x2, cy, w2, ch, "ui://nest-desktop/activity-explorer", "Closed loop: robot and spikes", "#c2410c")
ax0, ay0, size = x2+60, cy+50, 250
xs = np.concatenate([traj[:, 0], [light[0], 0.25]]); ys = np.concatenate([traj[:, 1], [light[1], 0.3]])
lo = min(xs.min(), ys.min()) - 0.2; hi = max(xs.max(), ys.max()) + 0.2
def P(x, y): return ax0 + size*(x-lo)/(hi-lo), ay0 + size - size*(y-lo)/(hi-lo)
rc(ax0, ay0, size, size, "#f8fafc", "#d1d5db", 4)
lx, ly = P(*light)
o.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="46" fill="url(#glow)"/>'); o.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="7" fill="#facc15" stroke="#a16207" stroke-width="1.5"/>')
tx(lx, ly-14, "light", 10.5, "#854d0e", "bold", "middle")
for k in range(1, steps):
    x0_, y0_ = P(*traj[k-1]); x1_, y1_ = P(*traj[k]); c = k/steps
    o.append(f'<line x1="{x0_:.1f}" y1="{y0_:.1f}" x2="{x1_:.1f}" y2="{y1_:.1f}" stroke="rgb({int(29+170*c)},{int(78-40*c)},{int(216-150*c)})" stroke-width="2.4"/>')
sx_, sy_ = P(0.25, 0.3); o.append(f'<circle cx="{sx_:.1f}" cy="{sy_:.1f}" r="5" fill="#1d4ed8"/>'); tx(sx_-8, sy_+4, "start", 10, "#1e3a8a", "bold", "end"); tx(sx_-8, sy_+16, "(−75°)", 9.5, "#1e3a8a", anchor="end")
for k in range(2*max(steps//6, 1), steps, max(steps//6, 1)):
    xx, yy = P(*traj[k]); tx(xx-8, yy-6, f"{k*dt/1000:.0f}s", 9, "#6b7280", anchor="end")
tx(ax0+size/2, ay0+size+14, f"reached the light after {T:.1f} s (distance < 8 cm)", 10.5, "#374151", anchor="middle")
# rates over time
gx0, gx1, gy0, gy1 = x2+60, x2+w2-20, cy+342, cy+432
tt = np.arange(steps)*dt/1000
mx = max(rL.max(), rR.max())*1.1
def G(t, r): return gx0+(gx1-gx0)*t/T, gy1-(gy1-gy0)*r/mx
for arr, col in ((rL, "#60a5fa"), (rR, "#1e3a8a")):
    o.append('<polyline points="' + " ".join(f"{G(t, r)[0]:.1f},{G(t, r)[1]:.1f}" for t, r in zip(tt, arr)) + f'" fill="none" stroke="{col}" stroke-width="1.3"/>')
ln(gx0, gy1, gx1, gy1); ln(gx0, gy0, gx0, gy1)
tx(gx0-6, gy0+8, f"{int(mx)}", 10, "#6b7280", anchor="end"); tx(gx0-6, gy1, "0", 10, "#6b7280", anchor="end")
tx(gx0-34, (gy0+gy1)/2, "motor rate (1/s)", 10, "#374151", anchor="middle", rot=-90)
ln(gx0+10, gy0-6, gx0+30, gy0-6, "#60a5fa", 2); tx(gx0+35, gy0-2, "left motor", 10, "#374151")
ln(gx0+110, gy0-6, gx0+130, gy0-6, "#1e3a8a", 2); tx(gx0+135, gy0-2, "right motor", 10, "#374151")
# sensor
sy0, sy1 = cy+452, cy+500
ms = max(iL.max(), iR.max())*1.1
for arr, col in ((iL, "#f59e0b"), (iR, "#92400e")):
    o.append('<polyline points="' + " ".join(f"{gx0+(gx1-gx0)*t/T:.1f},{sy1-(sy1-sy0)*v/ms:.1f}" for t, v in zip(tt, arr)) + f'" fill="none" stroke="{col}" stroke-width="1.3"/>')
ln(gx0, sy1, gx1, sy1); ln(gx0, sy0, gx0, sy1)
tx(gx0-34, (sy0+sy1)/2, "light", 10, "#374151", anchor="middle", rot=-90)
for t in range(0, int(T)+1, 2): tx(gx0+(gx1-gx0)*t/T, sy1+14, f"{t}", 10, "#6b7280", anchor="middle")
tx((gx0+gx1)/2, sy1+28, "time (s) · light at left (orange) and right (brown) sensor", 10, "#374151", anchor="middle")

# ---- card 3: deployment ----
x3, w3 = 930, 430
card(x3, cy, w3, ch, "ui://nest-desktop/analysis-view", "From simulation to hardware", "#7c3aed")
tx(x3+22, cy+58, "One NESTML controller, several targets", 12, "#111", "bold")
rows = [("NEST (CPU)", "closed loop simulated", "done", "#15803d", "#dcfce7"),
        ("NEST Server on HPC", "large controllers, batch tests", "planned", "#6d28d9", "#ede9fe"),
        ("SpiNNaker (NESTML target)", "code generation for neuromorphic chips", "illustrative", "#b45309", "#fef3c7"),
        ("EBRAINS Neurorobotics Platform", "simulated robot in a 3D world", "planned", "#6d28d9", "#ede9fe"),
        ("Physical robot (ROS 2)", "same loop on real hardware", "planned", "#6d28d9", "#ede9fe")]
for i, (t1, t2, st, col, bg) in enumerate(rows):
    yy = cy + 74 + i*54
    rc(x3+14, yy, w3-28, 46, "#ffffff", "#e5e7eb", 6, 1)
    tx(x3+26, yy+19, t1, 12, "#111", "bold"); tx(x3+26, yy+36, t2, 10.5, "#4b5563")
    rc(x3+w3-118, yy+13, 92, 20, bg, col, 10); tx(x3+w3-72, yy+27, st, 10.5, col, "bold", "middle")
ky = cy + 354
rc(x3+14, ky, w3-28, 110, "#1f2937", rx=6)
code = ["# nestml-mcp.generate_code (illustrative)", "generate_target(", "    input_path=\"motor_neuron.nestml\",",
        "    target_platform=\"SPINNAKER\",", "    module_name=\"braitenberg_ctrl\")"]
for i, s in enumerate(code):
    tx(x3+26, ky+22+i*18, s, 11, "#9ca3af" if s.startswith("#") else "#e5e7eb", fam=MONO)
rc(x3+14, cy+ch-48, w3-28, 34, "#f5f3ff", "#c4b5fd", 6, 1)
tx(x3+26, cy+ch-27, "Same model description → simulation, robot, neuromorphic chip", 11, "#4c1d95")

ay = cy + ch + 16
rc(40, ay, 1000, 132, "#f9fafb", "#e5e7eb", 12, 1)
lines = [f"I built a Braitenberg-type controller: each light sensor drives the opposite motor population ({int(D['N'])} neurons each).",
         f"In the closed-loop test (NEST, 20 ms steps) the robot started facing away, turned and reached the light after {T:.1f} s.",
         f"The right motor fired more on average ({rR.mean():.0f} vs. {rL.mean():.0f} spikes/s), which turned the robot to the left, towards the light.",
         "Next steps: run the same controller in the Neurorobotics Platform and generate code for SpiNNaker from the NESTML model.",
         "Shall I add obstacle avoidance (a second, uncrossed inhibitory pathway)?"]
for i, s in enumerate(lines): tx(58, ay+26+i*20, s, 12.5, "#1f2937")
rc(1056, ay, 304, 40, "#ffffff", "#c2410c", 8, 1.2); tx(1208, ay+25, "Show simulation script", 12, "#c2410c", "bold", "middle")
rc(1056, ay+46, 304, 40, "#ffffff", "#6d28d9", 8, 1.2); tx(1208, ay+71, "Open in Neurorobotics Platform", 12, "#6d28d9", "bold", "middle")
rc(1056, ay+92, 304, 40, "#ffffff", "#15803d", 8, 1.2); tx(1208, ay+117, "Export controller + provenance", 12, "#15803d", "bold", "middle")
rc(40, 932, 1320, 44, "#ffffff", "#d1d5db", 10, 1.2); tx(58, 959, "Reply…", 12.5, "#9ca3af")
tx(1360, 1003, f"Closed loop: {D['versions']} · deployment targets illustrative", 10, "#9ca3af", anchor="end")
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o)); print("ok", T, rL.mean(), rR.mean())
