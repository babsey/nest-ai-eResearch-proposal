import neo
import nest
import numpy as np
import quantities as pq
from elephant.spectral import welch_psd

nest.set_verbosity("M_ERROR")
def run(str_rate=0.0, dbs_f=0.0, dbs_w=0.0, T=3000.0, seed=1, J_SG=1.2, J_GS=-1.5, J_GG=-0.6, Ie_S=0.0, Ie_G=0.0, ret_spikes=False):
    nest.ResetKernel(); nest.set(resolution=0.1, rng_seed=seed, print_time=False)
    p = {"C_m": 1.0, "tau_m": 20.0, "t_ref": 2.0, "E_L": 0.0, "V_reset": 10.0, "V_th": 20.0, "V_m": 0.0}
    STN = nest.Create("iaf_psc_delta", 200, params=p); GPe = nest.Create("iaf_psc_delta", 400, params=p)
    rng = np.random.default_rng(seed)
    nest.SetStatus(STN + GPe, "V_m", rng.uniform(0, 20, 600).tolist())
    ctx = nest.Create("poisson_generator", params={"rate": 6400.0})
    gpe_in = nest.Create("poisson_generator", params={"rate": 6500.0})
    strn = nest.Create("poisson_generator", params={"rate": str_rate})
    nest.Connect(ctx, STN, syn_spec={"weight": 0.2, "delay": 1.0})
    nest.Connect(gpe_in, GPe, syn_spec={"weight": 0.2, "delay": 1.0})
    nest.Connect(strn, GPe, syn_spec={"weight": -0.2, "delay": 1.0})
    nest.Connect(STN, GPe, {"rule": "fixed_indegree", "indegree": 30}, {"weight": J_SG, "delay": 6.0})
    nest.Connect(GPe, STN, {"rule": "fixed_indegree", "indegree": 30}, {"weight": J_GS, "delay": 6.0})
    nest.Connect(GPe, GPe, {"rule": "fixed_indegree", "indegree": 30}, {"weight": J_GG, "delay": 3.0})
    if dbs_f > 0:
        times = np.arange(1500.0, T, 1000.0 / dbs_f).round(1)
        dbs = nest.Create("spike_generator", params={"spike_times": times.tolist()})
        nest.Connect(dbs, STN, syn_spec={"weight": dbs_w, "delay": 0.1})
    rec = nest.Create("spike_recorder"); nest.Connect(STN + GPe, rec)
    nest.Simulate(T)
    ev = rec.get("events"); t = np.asarray(ev["times"]); n = np.asarray(ev["senders"]) - STN[0].global_id
    return t, n
def beta(t, n, t0, t1, pop=(0, 200)):
    m = (n >= pop[0]) & (n < pop[1]) & (t >= t0) & (t < t1)
    rate = np.histogram(t[m], np.arange(t0, t1 + 1, 1.0))[0].astype(float)
    sig = neo.AnalogSignal(rate - rate.mean(), units="dimensionless", sampling_rate=1000 * pq.Hz)
    f, psd = welch_psd(sig, frequency_resolution=2 * pq.Hz)
    f = np.asarray(f); psd = np.asarray(psd).ravel()
    b = (f >= 13) & (f <= 30)
    return f, psd, psd[b].sum() / psd[(f >= 4) & (f <= 100)].sum(), f[b][np.argmax(psd[b])], np.sum(m) / (pop[1]-pop[0]) / ((t1 - t0) / 1000)
if __name__ == "__main__":
    for sr in [0, 1000, 2000, 3000, 4000]:
        t, n = run(str_rate=sr, T=2000)
        _, _, bfrac, bpk, rS = beta(t, n, 500, 2000)
        _, _, _, _, rG = beta(t, n, 500, 2000, (200, 600))
        print(f"striatal={sr} beta_frac={bfrac:.2f} peak={bpk:.0f}Hz rate STN={rS:.1f} GPe={rG:.1f}")
