"""Brunel (2000) state B (asynchronous irregular, g = 5, eta = 2) with ONE spike recorder
connected to ALL neurons (E and I), simulated with NEST (down-scaled as in
usecases/brunel-publication/brunel_states.py: N = 10 000, C_E = 800, C_I = 200,
J = 0.1 mV, D = 1.5 ms, seed 12, 4 threads). The original script recorded only 500 E
neurons; this one records all neurons so that the NEST Desktop activity explorer can
show both populations. Usage: python brunel_state_b_ei.py brunel_state_b_ei.npz
"""
import sys

import nest
import numpy as np

nest.set_verbosity("M_ERROR")
out = sys.argv[1]
NE, NI, CE, CI = 8000, 2000, 800, 200
J, D, theta, Vr, tau, tref = 0.1, 1.5, 20.0, 10.0, 20.0, 2.0
T, t0, g, eta = 1000.0, 300.0, 5.0, 2.0
nest.ResetKernel(); nest.set(resolution=0.1, rng_seed=12, local_num_threads=4, print_time=False)
p = {"C_m": 1.0, "tau_m": tau, "t_ref": tref, "E_L": 0.0, "V_reset": Vr, "V_th": theta}
E = nest.Create("iaf_psc_delta", NE, params=p); I = nest.Create("iaf_psc_delta", NI, params=p)
(E + I).V_m = nest.random.uniform(0.0, theta)
nu_thr = theta / (J * CE * tau)
pg = nest.Create("poisson_generator", params={"rate": eta * nu_thr * CE * 1000.0})
nest.Connect(pg, E + I, syn_spec={"weight": J, "delay": D})
nest.Connect(E, E + I, {"rule": "fixed_indegree", "indegree": CE}, {"weight": J, "delay": D})
nest.Connect(I, E + I, {"rule": "fixed_indegree", "indegree": CI}, {"weight": -g * J, "delay": D})
rec = nest.Create("spike_recorder")
nest.Connect(E + I, rec)
nest.Simulate(T)

ev = rec.get("events"); t_all, id_all = np.asarray(ev["times"]), np.asarray(ev["senders"]) - E[0].global_id   # 0-based, E first

def stats(sel, shift, N):
    t, n = t_all[sel], id_all[sel] - shift
    m = t >= t0
    rate = m.sum() / N / ((T - t0) / 1000)
    cvs = []
    order = np.lexsort((t[m], n[m])); tm, nm = t[m][order], n[m][order]
    for i, (a_, b_) in enumerate(zip(np.searchsorted(nm, np.arange(N)), np.searchsorted(nm, np.arange(N), side="right"))):
        if b_ - a_ > 3: d = np.diff(tm[a_:b_]); cvs.append(d.std() / d.mean())
    pop = np.histogram(t[m], np.arange(t0, T + 1, 1.0))[0].astype(float)
    fano = pop.var() / max(pop.mean(), 1e-9)
    f = np.fft.rfftfreq(len(pop), 1e-3); P = np.abs(np.fft.rfft(pop - pop.mean())) ** 2
    fpk = f[f > 5][np.argmax(P[f > 5])]
    w = (t >= 700) & (t < 900)
    return {"rate": rate, "cv": float(np.mean(cvs)), "fano": fano, "fpk": fpk, "t": t[w], "n": n[w]}
rE, rI = stats(id_all < NE, 0, NE), stats(id_all >= NE, NE, NI)
print(f"all neurons recorded: {len(t_all)} spikes")
for k, r in (("E", rE), ("I", rI)):
    print(f"{k}: rate={r['rate']:.2f} CV={r['cv']:.3f} popFano={r['fano']:.2f} peak={r['fpk']:.1f} Hz spikes(700-900)={len(r['t'])}")
np.savez(out, **{f"{k}_{f}": v for k, r in (("E", rE), ("I", rI)) for f, v in r.items()},
         g=g, eta=eta, versions=f"NEST {nest.__version__}", NE=NE, NI=NI, CE=CE, CI=CI)
