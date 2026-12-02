"""Brunel (2000) sparse E/I network: the four example states (synchronous regular,
asynchronous irregular, synchronous irregular fast/slow), simulated with NEST
(down-scaled: N = 10 000, C_E = 800, C_I = 200, J = 0.1 mV, D = 1.5 ms).
Usage: python brunel_states.py brunel_states.npz
"""
import sys

import nest
import numpy as np

nest.set_verbosity("M_ERROR")
out = sys.argv[1]
NE, NI = 8000, 2000
CE, CI = 800, 200
J, D, theta, Vr, tau, tref = 0.1, 1.5, 20.0, 10.0, 20.0, 2.0
T, t0 = 1000.0, 300.0
states = [("A", "synchronous regular", 3.0, 2.0), ("B", "asynchronous irregular", 5.0, 2.0),
          ("C", "synchronous irregular, fast", 6.0, 4.0), ("D", "synchronous irregular, slow", 4.5, 0.9)]
res = {}
for key, name, g, eta in states:
    nest.ResetKernel(); nest.set(resolution=0.1, rng_seed=12, local_num_threads=4, print_time=False)
    p = {"C_m": 1.0, "tau_m": tau, "t_ref": tref, "E_L": 0.0, "V_reset": Vr, "V_th": theta}
    E = nest.Create("iaf_psc_delta", NE, params=p); I = nest.Create("iaf_psc_delta", NI, params=p)
    (E + I).V_m = nest.random.uniform(0.0, theta)
    nu_thr = theta / (J * CE * tau)
    pg = nest.Create("poisson_generator", params={"rate": eta * nu_thr * CE * 1000.0})
    nest.Connect(pg, E + I, syn_spec={"weight": J, "delay": D})
    nest.Connect(E, E + I, {"rule": "fixed_indegree", "indegree": CE}, {"weight": J, "delay": D})
    nest.Connect(I, E + I, {"rule": "fixed_indegree", "indegree": CI}, {"weight": -g * J, "delay": D})
    rec = nest.Create("spike_recorder"); nest.Connect(E[:500], rec)
    nest.Simulate(T)
    ev = rec.get("events"); t, n = np.asarray(ev["times"]), np.asarray(ev["senders"]) - E[0].global_id
    m = t >= t0
    rate = m.sum() / 500 / ((T - t0) / 1000)
    cvs = []
    for i in range(500):
        x = np.sort(t[m & (n == i)])
        if len(x) > 3: d = np.diff(x); cvs.append(d.std() / d.mean())
    pop = np.histogram(t[m], np.arange(t0, T + 1, 1.0))[0].astype(float)
    sync = pop.var() / max(pop.mean(), 1e-9)          # Fano factor of population count (1 ms bins)
    f = np.fft.rfftfreq(len(pop), 1e-3); P = np.abs(np.fft.rfft(pop - pop.mean())) ** 2
    band = f > 5
    fpk = f[band][np.argmax(P[band])]
    res[key] = {"name": name, "g": g, "eta": eta, "rate": rate, "cv": float(np.mean(cvs)) if cvs else np.nan, "sync": sync, "fpk": fpk,
                    "t": t[(t >= 700) & (t < 900) & (n < 60)], "n": n[(t >= 700) & (t < 900) & (n < 60)]}
    print(f"{key} {name:30s} g={g} eta={eta}: rate={rate:6.1f} CV={res[key]['cv']:.2f} popFano={sync:6.1f} peak={fpk:5.0f} Hz")
np.savez(out, **{f"{k}_{f}": v[f] for k, v in res.items() for f in v}, keys=np.array(list(res)),
         versions=f"NEST {nest.__version__}", NE=NE, NI=NI, CE=CE, CI=CI)
