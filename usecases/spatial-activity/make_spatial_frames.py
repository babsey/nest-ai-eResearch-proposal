"""Frame strip (PNG) of spatial spike activity at selected times, from spatial_waves.npz.
Usage: python make_spatial_frames.py spatial_waves.npz spatial_frames.png"""
import sys

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

D = np.load(sys.argv[1]); out = sys.argv[2]
t, x, y = D["t"], D["x"], D["y"]; n = int(D["nE"])
gx = np.clip(((x + 0.5) * n).astype(int), 0, n - 1); gy = np.clip(((y + 0.5) * n).astype(int), 0, n - 1)
times = [96, 120, 144, 172, 204, 240]
fig, axs = plt.subplots(2, 3, figsize=(6, 4.1), dpi=110)
for ax, t0 in zip(axs.flat, times):
    g = np.zeros((n, n))
    w = np.exp(-(t0 - t) / 8.0) * ((t <= t0) & (t > t0 - 30))
    np.add.at(g, (gy, gx), w)
    ax.imshow(g, cmap="inferno", vmin=0, vmax=1.2, origin="lower", interpolation="nearest")
    ax.set_xticks([]); ax.set_yticks([]); ax.set_title(f"{t0} ms", fontsize=10)
plt.tight_layout(); plt.savefig(out, facecolor="white"); print("ok")
