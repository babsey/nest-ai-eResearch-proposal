"""Functional connectivity of the down-scaled HuMAM runs, computed with HuMAM's own
methods (area-averaged synaptic input currents, Analysis.synapticInputCurrent) and
compared with the resting-state fMRI data shipped with HuMAM (7T, DK parcellation).

Run from inside the HuMAM repository after humam_run.py:
    python /path/to/humam_fc.py /path/to/humam_fc.npz
"""
import glob
import os
import sys

import numpy as np
import pandas as pd

sys.path.append('./src/')
from network import networkDictFromDump                          # noqa: E402
from simulation import simulationDictFromDump                    # noqa: E402
from analysis import Analysis                                    # noqa: E402
from default_ana_params import params as ana_params              # noqa: E402
from helpers.resting_state_networks import left_ordering         # noqa: E402

out = sys.argv[1]
ordering = list(left_ordering.keys())
clusters = [left_ordering[a] for a in ordering]

# Experimental FC, as in Analysis.plot_functional_connectivity (left hemisphere)
data_dir = 'experimental_data/senden/rsData_7T_DKparcel/'
roi = pd.read_csv(os.path.join(data_dir, 'ROIs.txt'), header=None, names=['roi'], dtype=str).squeeze()
roi = roi.apply(lambda x: x.split('-')[-1]).drop(range(0, 14)).drop(range(82, 85))
BOLD = np.load(os.path.join(data_dir, 'rsDATA_7T_DKparcel.npy'))[:, 14:82, :]
areas_exp = roi.values[:34]
exp_fc = sum(pd.DataFrame(BOLD[:, 0:34, p], columns=areas_exp).corr() for p in range(BOLD.shape[2])) / BOLD.shape[2]
exp_fc = exp_fc.loc[ordering, ordering].values

iu = np.triu_indices(34, 1)
res = dict(ordering=np.array(ordering), clusters=np.array(clusters), exp_fc=exp_fc, n_subjects=BOLD.shape[2])
for cc in ('1.0', '2.5'):
    sim_folder = os.path.dirname(glob.glob(f'out/downscaled0.004_cc{cc}/*/*/spikes.pkl')[0])
    net_folder = os.path.dirname(sim_folder)
    net_dict = networkDictFromDump(net_folder)
    sim_dict = simulationDictFromDump(sim_folder)
    ana = Analysis(ana_params, net_dict, sim_dict, sim_folder, os.getcwd())
    curr = ana.synapticInputCurrent().T
    curr = curr[(curr.index >= 500.) & (curr.index <= sim_dict['t_sim'])]
    sim_fc = curr.corr().loc[ordering, ordering].values
    r = np.corrcoef(sim_fc[iu], exp_fc[iu])[0, 1]
    res[f'sim_fc_{cc}'] = sim_fc
    res[f'r_{cc}'] = r
    print(f'cc={cc}: similarity to fMRI FC r={r:.3f}, mean sim FC={np.nanmean(sim_fc[iu]):.3f}')
np.savez(out, **res)
