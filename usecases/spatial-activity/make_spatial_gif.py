"""Animated GIF of spatial spike activity from spatial_waves.npz (NEST).
Usage: python make_spatial_gif.py spatial_waves.npz spatial_activity.gif"""
import sys

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

D = np.load(sys.argv[1]); out = sys.argv[2]
t, x, y = D["t"], D["x"], D["y"]
n = int(D["nE"]); dt, tau = 4.0, 8.0
frames = np.arange(60.0, 380.0, dt)
gx = np.clip(((x + 0.5) * n).astype(int), 0, n - 1); gy = np.clip(((y + 0.5) * n).astype(int), 0, n - 1)
fig, ax = plt.subplots(figsize=(4.2, 4.6), dpi=90)
fig.patch.set_facecolor("white")
im = ax.imshow(np.zeros((n, n)), cmap="inferno", vmin=0, vmax=1.2, origin="lower", extent=[-0.5, 0.5, -0.5, 0.5], interpolation="nearest")
ax.set_xticks([]); ax.set_yticks([])
title = ax.set_title("", fontsize=11)
fig.text(0.5, 0.03, f"{D['versions']} · 3600 E neurons · stimulus at centre 100–130 ms", ha="center", fontsize=7.5, color="#555")
grid = np.zeros((n, n))
def update(k):
    global grid
    t0 = frames[k]
    grid *= np.exp(-dt / tau)
    m = (t >= t0) & (t < t0 + dt)
    np.add.at(grid, (gy[m], gx[m]), 1.0)
    im.set_data(grid)
    title.set_text(f"spatial spike activity  t = {t0:.0f} ms" + ("   ● stimulus" if 100 <= t0 < 130 else ""))
    return im, title
anim = FuncAnimation(fig, update, frames=len(frames), blit=False)
anim.save(out, writer=PillowWriter(fps=12))
print("frames", len(frames))
