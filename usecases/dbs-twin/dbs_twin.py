"""Toy 'digital twin' of Parkinsonian beta oscillations and DBS (STN-GPe network,
iaf_psc_delta, NEST) with Elephant spectral analysis. RESEARCH ILLUSTRATION ONLY.
The 'patient' spectrum is SYNTHETIC (no patient data).
Usage: python dbs_twin.py dbs_twin.npz   (in .venv-nest, with stn_gpe_model.py next to it)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elephant
import nest
from stn_gpe_model import beta, run

out = sys.argv[1]
G = (200, 600)

# synthetic patient STN-LFP spectrum: 1/f background + beta peak at 18 Hz
f_p = np.arange(2, 101, 2.0)
pat = 0.15 * (10.0 / f_p) + np.exp(-0.5 * ((f_p - 18) / 3.0) ** 2)   # same as in the figure
def norm(f, p):
    m = (f >= 4) & (f <= 40); return p / p[m].sum()
pat_n = norm(f_p, pat)

# calibration: striatal input level (disease severity parameter)
levels = [0, 1500, 3000, 4500]
cal = {}
for sr in levels:
    t, n = run(str_rate=sr, T=2500)
    f, psd, bfrac, pk, rG = beta(t, n, 500, 2500, G)
    pn = norm(f, psd)
    pi = np.interp(f, f_p, pat_n)
    m = (f >= 4) & (f <= 40)
    err = float(np.sqrt(np.mean((pn[m] - pi[m]) ** 2)))
    cal[sr] = {"f": f, "psd": pn, "bfrac": bfrac, "peak": pk, "err": err}
    print(f"calibration striatal={sr}: peak={pk:.0f} Hz beta={bfrac:.2f} err={err:.4f}")
best = min(levels[1:], key=lambda s: cal[s]["err"])

# DBS sweep on the calibrated twin
freqs = [20, 60, 90, 130, 180]
amps = [5.0, 10.0, 15.0, 20.0, 25.0, 30.0]
B = np.zeros((len(amps), len(freqs))); R = np.zeros_like(B)
for j, fq in enumerate(freqs):
    for i, a in enumerate(amps):
        t, n = run(str_rate=best, dbs_f=fq, dbs_w=a, T=3000)
        _, _, b1, _, rG = beta(t, n, 1700, 3000, G)
        B[i, j], R[i, j] = b1, rG
        print(f"dbs f={fq} amp={a}: beta={b1:.2f} GPe rate={rG:.1f}")
t0, n0 = run(str_rate=best, T=3000)
_, _, b_off, _, r_off = beta(t0, n0, 1700, 3000, G)

# example trace for a candidate setting (lowest amplitude at 130 Hz with beta < 0.1)
j130 = freqs.index(130)
cand = next((amps[i] for i in range(len(amps)) if B[i, j130] < 0.1), amps[-1])
t1, n1 = run(str_rate=best, dbs_f=130, dbs_w=cand, T=3000)
def poprate(t, n, pop=G, t0=1000, t1=2400, bw=2.0):
    m = (n >= pop[0]) & (n < pop[1]); e = np.arange(t0, t1 + bw, bw)
    return e[:-1], np.histogram(t[m], e)[0] / (pop[1] - pop[0]) / (bw / 1000)
tt, rate_ts = poprate(t1, n1)
# raster snippet (40 STN, 40 GPe) 1000-2400 ms
sel = list(range(40)) + list(range(200, 240))
mk = np.isin(n1, sel) & (t1 >= 1000) & (t1 < 2400)
np.savez(out, f_p=f_p, pat_n=pat_n, levels=np.array(levels), best=best,
         cal_f=np.array([cal[s]["f"] for s in levels]), cal_psd=np.array([cal[s]["psd"] for s in levels]),
         cal_err=np.array([cal[s]["err"] for s in levels]), cal_peak=np.array([cal[s]["peak"] for s in levels]),
         cal_beta=np.array([cal[s]["bfrac"] for s in levels]),
         freqs=np.array(freqs), amps=np.array(amps), B=B, R=R, b_off=b_off, r_off=r_off, cand=cand,
         tt=tt, rate_ts=rate_ts, r_t=t1[mk], r_n=n1[mk],
         versions=f"NEST {nest.__version__} · Elephant {elephant.__version__}")
print(f"best striatal={best} beta_off={b_off:.2f} rate_off={r_off:.1f} candidate 130 Hz amp={cand}")
