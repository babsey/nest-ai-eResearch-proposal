"""Spatial spiking network (NEST spatial module): 2D sheet of excitatory and inhibitory
iaf_psc_delta neurons with Gaussian distance-dependent connectivity and distance-dependent
delays; a local stimulus at the centre triggers a travelling wave.
Usage: python spatial_waves.py spatial_waves.npz
"""
import sys

import nest
import numpy as np

nest.set_verbosity("M_ERROR")
out = sys.argv[1]
nE, nI = 60, 30
T = 400.0
nest.ResetKernel(); nest.set(resolution=0.1, rng_seed=5, local_num_threads=4, print_time=False)
p = {"C_m": 1.0, "tau_m": 20.0, "t_ref": 2.0, "E_L": 0.0, "V_reset": 10.0, "V_th": 20.0}
E = nest.Create("iaf_psc_delta", params=p, positions=nest.spatial.grid(shape=[nE, nE], extent=[1.0, 1.0], edge_wrap=True))
I = nest.Create("iaf_psc_delta", params=p, positions=nest.spatial.grid(shape=[nI, nI], extent=[1.0, 1.0], edge_wrap=True))
E.V_m = nest.random.uniform(0.0, 20.0); I.V_m = nest.random.uniform(0.0, 20.0)
bg = nest.Create("poisson_generator", params={"rate": 13000.0})
nest.Connect(bg, E, syn_spec={"weight": 0.1, "delay": 1.0}); nest.Connect(bg, I, syn_spec={"weight": 0.1, "delay": 1.0})
def conn(src, tgt, std, radius, w, p0):
    nest.Connect(src, tgt,
                 {"rule": "pairwise_bernoulli", "p": p0 * nest.spatial_distributions.gaussian(nest.spatial.distance, std=std),
                  "mask": {"circular": {"radius": radius}}, "allow_autapses": False},
                 {"weight": w, "delay": 1.0 + 40.0 * nest.spatial.distance})
conn(E, E, 0.05, 0.15, float(sys.argv[2]) if len(sys.argv) > 2 else 2.5, 0.5)
conn(E, I, 0.06, 0.18, 1.0, 0.5)
conn(I, E, 0.12, 0.35, -4.0, 0.5)
conn(I, I, 0.12, 0.35, -4.0, 0.3)
stim = nest.Create("poisson_generator", params={"rate": 40000.0, "start": 100.0, "stop": 130.0})
pos = np.array(nest.GetPosition(E))
centre = E[np.where(np.hypot(pos[:, 0], pos[:, 1]) < 0.06)[0].tolist()]
nest.Connect(stim, centre, syn_spec={"weight": 0.2, "delay": 1.0})
rec = nest.Create("spike_recorder"); nest.Connect(E, rec)
nest.Simulate(T)
ev = rec.get("events"); t = np.asarray(ev["times"]); idx = np.asarray(ev["senders"]) - E[0].global_id
xy = pos[idx]
r = np.hypot(xy[:, 0], xy[:, 1])
for t0 in (90, 120, 140, 160, 180, 200, 230, 260):
    m = (t >= t0) & (t < t0 + 10)
    print(f"t={t0:3d}-{t0+10}: spikes={m.sum():5d} mean radius={r[m].mean() if m.any() else 0:.3f}")
print("baseline rate", ((t < 100).sum()) / (nE * nE) / 0.1, "Hz; total spikes", len(t), "n centre", len(centre))
np.savez(out, t=t, x=xy[:, 0], y=xy[:, 1], nE=nE, T=T, n_centre=len(centre), versions=f"NEST {nest.__version__}")
