"""Homeostatic structural plasticity forms a cell assembly (engram), after the protocol of
Gallinaro & Rotter (2018, Sci Rep 8:3754) and Gallinaro, Gasparovic & Rotter (2022,
PLoS Comput Biol): network grows E-E synapses by firing-rate homeostasis (linear growth
curves on calcium), a subgroup is stimulated, and after stimulation the stimulated
neurons rewire preferentially among themselves.
Simplified re-implementation with NEST structural plasticity (MSP), not the original code.
Usage: python sp_engram.py out.npz [t_grow t_stim t_relax]  (seconds)
"""
import sys
import time

import nest
import numpy as np

out = sys.argv[1]
t_grow, t_stim, t_relax = (float(x) for x in (sys.argv[2:5] if len(sys.argv) > 4 else (150, 50, 150)))
NE, NI, NS = 400, 100, 40                    # excitatory, inhibitory, stimulated subgroup
W_EE = float(sys.argv[5]) if len(sys.argv) > 5 else 1.5   # E-E synaptic weight (mV)
target = 8.0                                 # target rate (spikes/s)
beta_Ca, tau_Ca = 0.0001, 10000.0            # calcium per spike, decay (ms) -> Ca = rate * 1e-3
eps = target * beta_Ca * tau_Ca / 1000.0
nest.ResetKernel()
nest.set(resolution=0.1, rng_seed=7, print_time=False)
nest.set_verbosity("M_ERROR")
nest.structural_plasticity_update_interval = 1000.0
nest.CopyModel("static_synapse", "syn_ee", {"weight": W_EE, "delay": 1.5})
nest.structural_plasticity_synapses = {"syn_ee": {"synapse_model": "syn_ee",
                                       "post_synaptic_element": "Den_ex", "pre_synaptic_element": "Axon_ex"}}
gc = {"growth_curve": "linear", "growth_rate": 0.0005, "eps": eps, "continuous": False}
params = {"C_m": 1.0, "tau_m": 20.0, "t_ref": 2.0, "E_L": 0.0, "V_reset": 10.0, "V_th": 20.0, "V_m": 0.0,
              "beta_Ca": beta_Ca, "tau_Ca": tau_Ca}
E = nest.Create("iaf_psc_delta", NE, params=params)
E.synaptic_elements = {"Den_ex": gc, "Axon_ex": gc}
I = nest.Create("iaf_psc_delta", NI, params={k: v for k, v in params.items() if k not in ("beta_Ca", "tau_Ca")})
bg = nest.Create("poisson_generator", params={"rate": 10500.0})
stim = nest.Create("poisson_generator", params={"rate": 0.0})
nest.Connect(bg, E + I, syn_spec={"weight": 0.1, "delay": 1.5})
nest.Connect(stim, E[:NS], syn_spec={"weight": 0.1, "delay": 1.5})
nest.Connect(E, I, {"rule": "pairwise_bernoulli", "p": 0.1}, {"weight": 0.5, "delay": 1.5})
nest.Connect(I, E + I, {"rule": "pairwise_bernoulli", "p": 0.1}, {"weight": -4.0, "delay": 1.5})
rec = nest.Create("spike_recorder"); nest.Connect(E + I, rec)
nest.EnableStructuralPlasticity()

e0 = E[0].global_id
t_rec, rate_S, rate_N, k_SS, k_SN, k_NN, kin = [], [], [], [], [], [], []
def measure(t):
    c = nest.GetConnections(E, E)
    if len(c):
        src = np.asarray(c.source) - e0; tgt = np.asarray(c.target) - e0
    else:
        src = tgt = np.array([], int)
    sS, tS = src < NS, tgt < NS
    k_SS.append(np.sum(sS & tS) / NS); k_NN.append(np.sum(~sS & ~tS) / (NE - NS)); k_SN.append(np.sum(sS & ~tS) / (NE - NS))
    kin.append(len(src) / NE)
    ev = rec.get("events"); tt, nn = ev["times"], ev["senders"] - e0
    m = tt >= t * 1000 - 1000
    rate_S.append(np.sum(m & (nn < NS)) / NS); rate_N.append(np.sum(m & (nn >= NS) & (nn < NE)) / (NE - NS))
    t_rec.append(t); rec.n_events = 0
phases = [("grow", t_grow, 0.0), ("stimulate", t_stim, 6000.0), ("relax", t_relax, 0.0)]
t, w0 = 0, time.time()
for name, dur, srate in phases:
    stim.rate = srate
    for _ in range(int(dur)):
        nest.Simulate(1000.0); t += 1; measure(t)
    print(f"{name:9s} t={t:4d}s rate S/N={rate_S[-1]:.1f}/{rate_N[-1]:.1f} k_in={kin[-1]:.1f} "
          f"k_SS={k_SS[-1]:.2f} k_NN={k_NN[-1]:.2f} wall={time.time()-w0:.0f}s", flush=True)
c = nest.GetConnections(E, E)
A = np.zeros((NE, NE), np.int16)
if len(c):
    np.add.at(A, (np.asarray(c.target, int) - e0, np.asarray(c.source, int) - e0), 1)
np.savez(out, t=np.array(t_rec), rate_S=np.array(rate_S), rate_N=np.array(rate_N), k_SS=np.array(k_SS),
         k_NN=np.array(k_NN), k_SN=np.array(k_SN), kin=np.array(kin), A=A, NE=NE, NS=NS, target=target,
         phases=np.array([f"{n}|{d:g}" for n, d, _ in phases]),
         versions=f"NEST {nest.__version__}")
