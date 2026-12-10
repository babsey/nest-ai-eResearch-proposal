"""Illustration: login of the NEST Desktop student environment with EBRAINS to get
authorization (OAuth 2.1, authorization code + PKCE; token validation at nest-mcp;
token exchange to a short-lived per-session token for the session backend: the NEST
workspace (nest-codium), or NEST Server for runs on a remote machine, plan D11), as
described in NEST_AI_servers.md (section "Access to the backends only through the MCP
server, with OAuth"). Illustrative: no real tokens, no real EBRAINS screens. Usage:
    python make_ebrains_login.py nest_desktop_app_login.svg
"""
import html
import sys

out = sys.argv[1]
MONO = "DejaVu Sans Mono, Menlo, monospace"
o = []; E = html.escape
def tx(x, y, s, size=12, fill="#111", w="normal", anchor="start", fam=None):
    f = f' font-family="{fam}"' if fam else ''
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}"{f}>{E(s)}</text>')
def rc(x, y, w, h, fill, stroke="none", rx=0, sw=1, extra=""):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def ln(x1, y1, x2, y2, col="#9ca3af", sw=1, extra=""):
    o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}" {extra}/>')

Wd, Ht = 1400, 900
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{Ht}" viewBox="0 0 {Wd} {Ht}" font-family="Helvetica, Arial, sans-serif">')
o.append('<defs>' + ''.join(f'<marker id="{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
         for k, c in [("m", "#374151"), ("t", "#16a34a")]) + '</defs>')
rc(0, 0, Wd, Ht, "#ffffff")
rc(20, 20, 1360, 860, "#ffffff", "#9ca3af", 10, 1.5)
tx(40, 54, "Login with EBRAINS to get authorization", 18, "#111", "bold")
tx(40, 76, "OAuth 2.1 authorization code with PKCE · the gateway validates the token · the session manager issues a short-lived per-session token", 12, "#6b7280")
tx(1360, 54, "illustrative flow, no real tokens or screens", 11, "#9ca3af", anchor="end")

# left: login screen of NEST Desktop (student environment)
wx, wy, ww, wh = 40, 110, 330, 520
rc(wx, wy, ww, wh, "#ffffff", "#9ca3af", 10, 1.5)
rc(wx, wy, ww, 34, "#f3f4f6", "#9ca3af", 10, 1.5); rc(wx+1, wy+20, ww-2, 14, "#f3f4f6")
for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
    o.append(f'<circle cx="{wx+20+i*18}" cy="{wy+17}" r="6" fill="{c}"/>')
tx(wx+ww/2, wy+22, "NEST Desktop", 12, "#374151", "bold", "middle")
tx(wx+ww/2, wy+112, "NEST Desktop", 26, "#111", "bold", "middle")
tx(wx+ww/2, wy+136, "student environment", 13, "#6b7280", anchor="middle")
rc(wx+30, wy+170, ww-60, 250, "#f9fafb", "#e5e7eb", 10, 1)
tx(wx+ww/2, wy+204, "Sign in to continue", 14, "#111", "bold", "middle")
rc(wx+54, wy+226, ww-108, 44, "#1d4ed8", rx=8)
tx(wx+ww/2, wy+253, "Sign in with EBRAINS", 14, "#ffffff", "bold", "middle")
tx(wx+ww/2, wy+302, "This app asks for access to:", 11, "#6b7280", anchor="middle")
for px_, pw_, sc in [(wx+50, 94, "nest:read"), (wx+154, 126, "nest:simulate")]:
    rc(px_, wy+314, pw_, 24, "#fff7ed", "#c2410c", 12, 1); tx(px_+pw_/2, wy+330, sc, 10.5, "#c2410c", "bold", "middle", MONO)
tx(wx+ww/2, wy+372, "No password is stored in NEST Desktop;", 11, "#6b7280", anchor="middle")
tx(wx+ww/2, wy+388, "the login is handled by EBRAINS IAM.", 11, "#6b7280", anchor="middle")
tx(wx+ww/2, wy+470, "After login: session brunel-2000 opens", 11.5, "#16a34a", "bold", "middle")
tx(wx+ww/2, wy+488, "(see the session overview)", 11, "#6b7280", anchor="middle")

# right: sequence diagram
parts = [("NEST Desktop", "in the browser", "#1d4ed8", 520), ("EBRAINS IAM", "Keycloak", "#7c3aed", 760),
         ("nest-mcp", "gateway + session manager", "#c2410c", 1000), ("NEST workspace", "nest-codium · remote runs: NEST Server", "#374151", 1240)]
bottom = 800
for nm, sub, col, x in parts:
    bw = 210 if x == 1240 else 160
    rc(x-bw/2, 100, bw, 46, "#ffffff", col, 8, 1.6)
    tx(x, 120, nm, 13, col, "bold", "middle"); tx(x, 136, sub, 10, "#6b7280", anchor="middle")
    ln(x, 146, x, bottom, col, 1.2, 'stroke-dasharray="5 4"')
X = {i: parts[i][3] for i in range(4)}
y0, dy = 200, 58
def num(x, y, k):
    o.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#111"/>'); tx(x, y+4, str(k), 10.5, "#fff", "bold", "middle")
def msg(k, a, b, lines, col="#374151"):
    y = y0 + (k-1)*dy
    xa, xb = X[a], X[b]; d = 1 if xb > xa else -1
    ln(xa+d*10, y, xb-d*3, y, col, 1.8, 'marker-end="url(#m)"')
    num(xa, y, k)
    for i, t in enumerate(lines):          # stacked above the arrow, bold first line on top
        tx((xa+xb)/2, y-7-14*(len(lines)-1-i), t, 12 if i == 0 else 10.5, "#111" if i == 0 else "#6b7280", "bold" if i == 0 else "normal", "middle")
def note(k, a, label, sub, col):
    y = y0 + (k-1)*dy; x = X[a]
    rc(x-120, y-22, 240, 42, "#ffffff", col, 8, 1.4)
    num(x-120, y-22, k)
    tx(x, y-4, label, 12, "#111", "bold", "middle"); tx(x, y+11, sub, 10.5, "#6b7280", anchor="middle")
msg(1, 0, 1, ["authorization request", "code challenge (PKCE) · scopes"])
note(2, 1, "login and consent", "EBRAINS account · scopes shown", "#7c3aed")
msg(3, 1, 0, ["authorization code", "redirect back to NEST Desktop"])
msg(4, 0, 1, ["code + code verifier", "token request"])
msg(5, 1, 0, ["access token", "audience: gateway", "scopes: nest:read nest:simulate"], "#16a34a")
msg(6, 0, 2, ["MCP request + Bearer token"])
note(7, 2, "validate token", "signature · expiry · audience · scopes", "#c2410c")
note(8, 2, "token exchange (RFC 8693)", "short-lived token, this session only", "#c2410c")
msg(9, 2, 3, ["request + session token", "the user token is never forwarded"])
note(10, 3, "checks token and session id", "no public port, private network", "#374151")
yr = y0 + 10*dy - 10
ln(X[3], yr, X[0]+12, yr, "#16a34a", 1.6, 'stroke-dasharray="5 4" marker-end="url(#t)"')
tx((X[0]+X[3])/2, yr-8, "results come back through nest-mcp", 10.5, "#166534", anchor="middle")
rc(X[0]-120, yr+16, 240, 40, "#f0fdf4", "#16a34a", 8, 1.4)
tx(X[0], yr+33, "signed in", 12, "#166534", "bold", "middle"); tx(X[0], yr+48, "session brunel-2000 running", 10.5, "#166534", anchor="middle")
# connector: the click on "Sign in with EBRAINS" starts step 1
o.append(f'<path d="M {wx+ww-54},{wy+248} C {wx+ww+60},{wy+248} {X[0]-90},{y0-4} {X[0]-12},{y0}" fill="none" stroke="#1d4ed8" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#m)"/>')
tx(wx+ww-44, wy+272, "click", 10.5, "#1d4ed8")
# footer
tx(40, 846, "Source: NEST_AI_servers.md, section \"Access to the backends only through the MCP server, with OAuth\" (steps 1-5 there; the login steps in between are the standard authorization code flow).", 10.5, "#6b7280")
tx(40, 862, "Session backend (plan D11): the session's NEST workspace (nest-codium); for a run on a remote machine the same session token goes to a NEST Server instead.", 10.5, "#6b7280")
o.append("</svg>")
with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(o)); print("written", out)
