"""Run the down-scaled Human Multi-Area Model (HuMAM v2.0.2, Pronold et al. 2024)
with NEST and export the data for the NEST AI HuMAM figure.

Run from inside the HuMAM repository (https://github.com/INM-6/human-multi-area-model):
    cd human-multi-area-model
    python /path/to/humam_run.py /path/to/humam_data_cc1.0.npz 1.0
Follows humam_tutorial.ipynb: scaling_factor 0.004, t_sim 2000 ms, seed 2903.
"""
import os
import sys
import time

import numpy as np

sys.path.append('./src/')
from default_net_params import params as net_params            # noqa: E402
from data_preprocessing.cytoarchitecture import NeuronNumbers   # noqa: E402
from data_preprocessing.connectivity import SynapseNumbers      # noqa: E402
from network import Network, networkDictFromDump                 # noqa: E402
from default_sim_params import params as sim_params             # noqa: E402
from simulation import Simulation, simulationDictFromDump       # noqa: E402
from analysis import Analysis                                   # noqa: E402
from default_ana_params import params as ana_params             # noqa: E402
import nest                                                     # noqa: E402

out = sys.argv[1]
cc = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
scaling_factor = 0.004

net_params['outpath'] = os.path.join(os.getcwd(), 'out', f'downscaled{scaling_factor}_cc{cc}')
outpath = net_params['outpath']
net_params['N_scaling'] = scaling_factor
net_params['K_scaling'] = scaling_factor
net_params['fullscale_rates'] = './simulated_data/base_theory_rates.pkl'
net_params['scaling_factors_recurrent']['cc_scalingEtoE'] = cc
net_params['scaling_factors_recurrent']['cc_scalingEtoI'] = cc * 2.0
sim_params['t_sim'] = 2000.0
sim_params['master_seed'] = 2903

# Network (same steps as the tutorial)
NN = NeuronNumbers(surface_area=net_params['surface_area'], **net_params['cytoarchitecture_params'])
SN = SynapseNumbers(NN=NN, **net_params['predictive_connectomic_params'])
humam = Network(NN, SN, net_params)
humam.dump(outpath)
net_hash = humam.getHash()
net_folder = os.path.join(outpath, net_hash)
net_dict = networkDictFromDump(net_folder)

# Simulation
sim = Simulation(sim_params, net_dict)
sim.dump(net_folder)
sim_hash = sim.getHash()
sim_folder = os.path.join(outpath, net_hash, sim_hash)
t0 = time.time()
sim.setup(sim_folder, 4)
sim.simulate()
wall = time.time() - t0

# Analysis
ana = Analysis(ana_params, net_dict, simulationDictFromDump(sim_folder), sim_folder, os.getcwd())
spikes = ana.spikes                      # Series indexed (area, layer, pop) -> list of spike trains
areas = list(net_dict['area_list'])
NNs = net_dict['neuron_numbers']
T, t_start, bw = sim_params['t_sim'], 500.0, 10.0
edges = np.arange(t_start, T + bw, bw)

rate_area, area_rate_ts = [], []
for a in areas:
    sts = [np.asarray(st) for key, trains in spikes.items() if key[0] == a for st in trains]
    n = max(len(sts), 1)
    allst = np.concatenate(sts) if sts else np.array([])
    allst = allst[allst >= t_start]
    rate_area.append(len(allst) / n / ((T - t_start) / 1000))
    area_rate_ts.append(np.histogram(allst, edges)[0] / n / (bw / 1000))
area_rate_ts = np.array(area_rate_ts)
with np.errstate(invalid='ignore'):
    FC = np.corrcoef(area_rate_ts)       # correlation of area-averaged rates (10 ms bins, 0.5-2 s)

# Area-level connectivity: synapses from source area (columns) to target area (rows)
syn = net_dict['synapses_internal']
SA = syn.groupby(level=0).sum().T.groupby(level=0).sum().T
SA = SA.loc[areas, areas].values.astype(float)

# Raster: three areas, all populations, 1600-2000 ms
rast_areas = ['caudalanteriorcingulate', 'pericalcarine', 'fusiform']
r_t, r_y, r_e, ticks, y = [], [], [], [], 0
for a in rast_areas:
    y_a = y
    for key, trains in spikes.items():
        if key[0] != a:
            continue
        for st in trains:
            st = np.asarray(st)
            st = st[(st >= 1600) & (st < 2000)]
            r_t.extend(st.tolist())
            r_y.extend([y] * len(st))
            r_e.extend([1 if key[2] == 'E' else 0] * len(st))
            y += 1
    ticks.append(f'{a}|{y_a}|{y}')

np.savez(out, areas=np.array(areas), rate_area=np.array(rate_area), FC=FC, SA=SA,
         r_t=np.array(r_t), r_y=np.array(r_y), r_e=np.array(r_e), ticks=np.array(ticks),
         N_down=float(NNs.sum()), S_down=float(SA.sum()), wall=wall, T=T,
         scaling=scaling_factor, cc=cc, versions=f'HuMAM v2.0.2 · NEST {nest.__version__}')
iu = np.triu_indices(len(areas), 1)
print(f'cc={cc} areas={len(areas)} N={NNs.sum():.0f} S={SA.sum():.3g} wall={wall:.1f}s '
      f'mean_rate={np.mean(rate_area):.2f} FC_mean={np.nanmean(FC[iu]):.3f}')
