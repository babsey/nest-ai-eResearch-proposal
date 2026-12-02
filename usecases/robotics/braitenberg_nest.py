"""Closed-loop Braitenberg vehicle (type 2b, 'aggression': crossed excitation -> approaches
the light) controlled by a small spiking network in NEST. Each 20 ms step: light at the
two sensors -> Poisson rates -> NEST runs 20 ms -> motor spike counts -> wheel speeds ->
robot moves. Usage: python braitenberg_nest.py braitenberg.npz
"""
import sys

import nest
import numpy as np

nest.set_verbosity("M_ERROR")
out = sys.argv[1]
nest.ResetKernel(); nest.set(resolution=0.1, rng_seed=3, print_time=False)

N = 20                                     # neurons per motor population
sensL = nest.Create("poisson_generator"); sensR = nest.Create("poisson_generator")
motL = nest.Create("iaf_psc_alpha", N); motR = nest.Create("iaf_psc_alpha", N)
bias = nest.Create("poisson_generator", params={"rate": 5000.0})
nest.Connect(bias, motL + motR, syn_spec={"weight": 20.0})
nest.Connect(sensL, motR, syn_spec={"weight": 45.0})       # crossed connections (2b)
nest.Connect(sensR, motL, syn_spec={"weight": 45.0})
recL = nest.Create("spike_recorder"); recR = nest.Create("spike_recorder")
nest.Connect(motL, recL); nest.Connect(motR, recR)

light = np.array([1.6, 1.4])
def intensity(p, heading):
    """directional light sensor: distance falloff x cosine tuning around the sensor axis"""
    d = light - p; dist = np.linalg.norm(d)
    c = max(0.0, np.cos(np.arctan2(d[1], d[0]) - heading))
    return c / (1.0 + dist ** 2 / 0.5)
pos, th = np.array([0.25, 0.3]), np.deg2rad(-75.0)
dt, steps, b, off, ang = 20.0, 450, 0.12, 0.08, np.deg2rad(35)
traj, sL, sR, vL, vR, rin = [], [], [], [], [], []
nL0 = nR0 = 0
for k in range(steps):
    pl = pos + off * np.array([np.cos(th + ang), np.sin(th + ang)])
    pr = pos + off * np.array([np.cos(th - ang), np.sin(th - ang)])
    iL, iR = intensity(pl, th + ang), intensity(pr, th - ang)
    sensL.rate = 25000.0 * iL; sensR.rate = 25000.0 * iR
    nest.Simulate(dt)
    nL, nR = recL.n_events, recR.n_events
    rL = (nL - nL0) / N / (dt / 1000); rR = (nR - nR0) / N / (dt / 1000); nL0, nR0 = nL, nR
    wl, wr = 0.0015 * rL, 0.0015 * rR                         # wheel speed (m/s) from motor rate
    v, w = (wl + wr) / 2, (wr - wl) / b
    th += w * dt / 1000; pos = pos + v * dt / 1000 * np.array([np.cos(th), np.sin(th)])
    traj.append(pos.copy()); sL.append(iL); sR.append(iR); vL.append(rL); vR.append(rR)
    if np.linalg.norm(pos - light) < 0.08:
        break
eL, eR = recL.get("events"), recR.get("events")
np.savez(out, traj=np.array(traj), light=light, iL=np.array(sL), iR=np.array(sR), rL=np.array(vL), rR=np.array(vR),
         spL_t=eL["times"], spL_n=eL["senders"] - motL[0].global_id, spR_t=eR["times"], spR_n=eR["senders"] - motR[0].global_id,
         dt=dt, steps=len(traj), N=N, versions=f"NEST {nest.__version__}")
d = np.linalg.norm(np.array(traj)[-1] - light)
print(f"steps={len(traj)} ({len(traj)*dt/1000:.2f} s) final dist={d:.3f} m start dist={np.linalg.norm(np.array([0.25,0.3])-light):.2f} "
      f"motor rates L/R mean={np.mean(vL):.1f}/{np.mean(vR):.1f}")
