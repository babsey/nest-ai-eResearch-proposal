"""Balanced E/I network (Brunel-type, iaf_psc_delta) simulated with NEST,
analysed with Elephant. Writes the data for the NEST AI chat mockup.

Usage: python nest_ei_network.py <out.npz> [g]
"""
import sys

import neo
import nest
import numpy as np
import quantities as pq
from elephant.conversion import BinnedSpikeTrain
from elephant.spike_train_correlation import correlation_coefficient
from elephant.statistics import cv, isi

out = sys.argv[1]
NE, NI = 400, 100
CE, CI = int(0.1 * NE), int(0.1 * NI)
J, g, eta = 0.8, (float(sys.argv[2]) if len(sys.argv) > 2 else 8.0), 1.1          # mV, relative inhibition, external drive
tau_m, theta, V_reset, t_ref, delay = 20.0, 20.0, 10.0, 2.0, 1.5
T, t_start, bin_ms = 5000.0, 200.0, 10.0

nest.ResetKernel()
nest.set(resolution=0.1, rng_seed=1, print_time=False)
params = {"C_m": 1.0, "tau_m": tau_m, "t_ref": t_ref, "E_L": 0.0, "V_reset": V_reset, "V_th": theta, "V_m": 0.0}
E = nest.Create("iaf_psc_delta", NE, params=params)
I = nest.Create("iaf_psc_delta", NI, params=params)
nest.SetStatus(E + I, "V_m", np.random.default_rng(1).uniform(0, theta, NE + NI).tolist())
nu_thr = theta / (J * CE * tau_m)              # 1/ms
noise = nest.Create("poisson_generator", params={"rate": eta * nu_thr * CE * 1000.0})
rec = nest.Create("spike_recorder")
nest.Connect(noise, E + I, syn_spec={"weight": J, "delay": delay})
nest.Connect(E, E + I, {"rule": "fixed_indegree", "indegree": CE}, {"weight": J, "delay": delay})
nest.Connect(I, E + I, {"rule": "fixed_indegree", "indegree": CI}, {"weight": -g * J, "delay": delay})
nest.Connect(E + I, rec)
nest.Simulate(T)

ev = rec.get("events")
t, n = np.asarray(ev["times"]), np.asarray(ev["senders"]) - E[0].global_id   # 0-based ids, E first

def trains(ids):
    return [neo.SpikeTrain(np.sort(t[(n == i) & (t >= t_start)]) * pq.ms, t_start=t_start * pq.ms, t_stop=T * pq.ms) for i in ids]

trE = trains(range(NE))
rE = np.mean([len(s) for s in trE]) / ((T - t_start) / 1000)
rI = np.mean([len(s) for s in trains(range(NE, NE + NI))]) / ((T - t_start) / 1000)
cvs = [cv(isi(s)) for s in trE if len(s) > 3]
idsE = list(range(200))
C = correlation_coefficient(BinnedSpikeTrain(trains(idsE), bin_size=bin_ms * pq.ms))
show = list(range(24)) + list(range(NE, NE + 8))
Cs = correlation_coefficient(BinnedSpikeTrain(trains(show), bin_size=bin_ms * pq.ms))
iu = np.triu_indices(len(idsE), 1)
ccEE = C[iu]; ccEE = ccEE[~np.isnan(ccEE)]

np.savez(out, t=t, n=n, NE=NE, NI=NI, T=T, rE=rE, rI=rI, cv=float(np.mean(cvs)),
         ccEE=ccEE, Cs=Cs, J=J, g=g, eta=eta, n_spikes=len(t),
         versions=f"NEST {nest.__version__} · Elephant {__import__('elephant').__version__}")
print(f"spikes={len(t)} rE={rE:.2f} rI={rI:.2f} cv={np.mean(cvs):.2f} cc={ccEE.mean():.4f}±{ccEE.std():.4f} pairs={len(ccEE)}")
