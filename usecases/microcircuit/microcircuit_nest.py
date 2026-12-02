"""Cortical microcircuit (Potjans & Diesmann 2014, Cereb Cortex 24:785) re-implemented
from the published parameters and simulated with NEST, down-scaled with DC compensation
(as in the NEST example). Usage: python microcircuit_nest.py out.npz [N_scaling] [K_scaling] [T_ms]
"""
import sys
import time

import nest
import numpy as np

out = sys.argv[1]
N_sc = float(sys.argv[2]) if len(sys.argv) > 2 else 0.1
K_sc = float(sys.argv[3]) if len(sys.argv) > 3 else 0.1
T = float(sys.argv[4]) if len(sys.argv) > 4 else 1500.0
pops = ["L2/3E", "L2/3I", "L4E", "L4I", "L5E", "L5I", "L6E", "L6I"]
N_full = np.array([20683, 5834, 21915, 5479, 4850, 1065, 14395, 2948])
P = np.array([[0.1009, 0.1689, 0.0437, 0.0818, 0.0323, 0.,     0.0076, 0.],
              [0.1346, 0.1371, 0.0316, 0.0515, 0.0755, 0.,     0.0042, 0.],
              [0.0077, 0.0059, 0.0497, 0.135,  0.0067, 0.0003, 0.0453, 0.],
              [0.0691, 0.0029, 0.0794, 0.1597, 0.0033, 0.,     0.1057, 0.],
              [0.1004, 0.0622, 0.0505, 0.0057, 0.0831, 0.3726, 0.0204, 0.],
              [0.0548, 0.0269, 0.0257, 0.0022, 0.06,   0.3158, 0.0086, 0.],
              [0.0156, 0.0066, 0.0211, 0.0166, 0.0572, 0.0197, 0.0396, 0.2252],
              [0.0364, 0.001,  0.0034, 0.0005, 0.0277, 0.008,  0.0658, 0.1443]])   # [target, source]
K_ext = np.array([1600, 1500, 2100, 1900, 2000, 1900, 2900, 2100])
bg_rate, g, PSP_e = 8.0, -4.0, 0.15
# approximate full-scale rates used for DC compensation (from the NEST microcircuit example) [verify]
full_rates = np.array([0.943, 3.026, 4.368, 5.882, 7.733, 8.664, 1.096, 7.851])
neuron = {"C_m": 250.0, "tau_m": 10.0, "tau_syn_ex": 0.5, "tau_syn_in": 0.5, "t_ref": 2.0, "E_L": -65.0, "V_th": -50.0, "V_reset": -65.0}
# PSC amplitude for a 0.15 mV PSP (iaf_psc_exp)
tm, ts, C = neuron["tau_m"], neuron["tau_syn_ex"], neuron["C_m"]
sub = 1 / (ts / tm) ; tmax = np.log(tm / ts) / (1 / ts - 1 / tm)
w_e = PSP_e * C / ((tm * ts / (tm - ts)) * (np.exp(-tmax / tm) - np.exp(-tmax / ts))) * 1.0
W = np.where(np.arange(8)[None, :] % 2 == 0, w_e, g * w_e) * np.ones((8, 8))
W[0, 2] *= 2.0                                             # L4E -> L2/3E doubled
# full-scale indegrees from connection probabilities
K_full = np.log(1 - P) / np.log(1 - 1 / np.outer(N_full, N_full)) / N_full[:, None]
N = np.round(N_full * N_sc).astype(int)
K = K_full * K_sc
# DC compensation for the reduced indegree (Potjans & Diesmann / NEST example)
x1 = (W * K_full * full_rates[None, :]).sum(1)
x1_ext = w_e * K_ext * bg_rate
I_dc = 0.001 * ts * (1 - np.sqrt(K_sc)) * (x1 + x1_ext)
Wsc = W / np.sqrt(K_sc)
nest.ResetKernel()
nest.set(resolution=0.1, rng_seed=55, local_num_threads=4, print_time=False)
nest.set_verbosity("M_ERROR")
P_nodes = []
for i in range(8):
    p = nest.Create("iaf_psc_exp", N[i], params=dict(neuron, I_e=float(I_dc[i])))
    p.V_m = nest.random.normal(-58.0, 10.0)
    P_nodes.append(p)
t0 = time.time()
for i in range(8):            # target
    for j in range(8):        # source
        n_syn = round(K[i, j] * N[i])
        if n_syn == 0: continue
        w = Wsc[i, j]; d = 1.5 if j % 2 == 0 else 0.75
        wspec = nest.math.redraw(nest.random.normal(w, abs(w) * 0.1), min=0.0 if w > 0 else -np.inf, max=np.inf if w > 0 else 0.0)
        dspec = nest.math.redraw(nest.random.normal(d, d * 0.5), min=0.1, max=np.inf)
        nest.Connect(P_nodes[j], P_nodes[i], {"rule": "fixed_total_number", "N": n_syn},
                     {"synapse_model": "static_synapse", "weight": wspec, "delay": dspec})
    pg = nest.Create("poisson_generator", params={"rate": bg_rate * K_ext[i] * K_sc})
    nest.Connect(pg, P_nodes[i], syn_spec={"weight": w_e / np.sqrt(K_sc), "delay": 1.5})
t_build = time.time() - t0
rec = nest.Create("spike_recorder"); [nest.Connect(p, rec) for p in P_nodes]
t0 = time.time(); nest.Simulate(T); t_sim = time.time() - t0
ev = rec.get("events"); tt, ss = np.asarray(ev["times"]), np.asarray(ev["senders"])
starts = np.array([p[0].global_id for p in P_nodes])
pop_of = np.searchsorted(starts, ss, side="right") - 1
t_tr = 500.0
rates = np.array([np.sum((pop_of == i) & (tt >= t_tr)) / N[i] / ((T - t_tr) / 1000) for i in range(8)])
cvs = []
for i in range(8):
    m = (pop_of == i) & (tt >= t_tr); cv_i = []
    for gid in np.unique(ss[m])[:300]:
        x = np.sort(tt[m & (ss == gid)])
        if len(x) > 3: d_ = np.diff(x); cv_i.append(d_.std() / d_.mean())
    cvs.append(np.mean(cv_i) if cv_i else np.nan)
n_conn = nest.num_connections
np.savez(out, pops=np.array(pops), N=N, N_full=N_full, P=P, rates=rates, full_rates=full_rates, cv=np.array(cvs),
         t=tt, pop=pop_of, gid=ss - starts[pop_of], T=T, N_sc=N_sc, K_sc=K_sc, n_conn=n_conn,
         t_build=t_build, t_sim=t_sim, versions=f"NEST {nest.__version__}")
print(f"N={N.sum()} conn={n_conn:.3g} build={t_build:.1f}s sim={t_sim:.1f}s")
for p_, r, rf, c in zip(pops, rates, full_rates, cvs): print(f"{p_:6s} rate={r:5.2f} (full-scale ref {rf:.2f}) CV={c:.2f}")
