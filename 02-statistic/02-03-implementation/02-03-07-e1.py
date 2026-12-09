"""Confidence level case study 1: the average height, and what "95%" means.

Theory: ../02-01-theory/02-01-07-confidence-level.md
Worked by hand (read first): ../02-01-theory/02-01-07-confidence-level-examples/02-01-07-e1.md
n = 100 adults, sample mean 171.2 cm, sigma = 10 cm known. Intervals at 90/95/99%, the sample size
for a +/-1 cm margin, and a simulation that repeats the whole study 10,000 times to count how often
the 95% interval catches the true mean.
Data: data/02-03-07-e1-sample.csv (person_id, height_cm)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

# The data: heights of 100 randomly chosen adults
df = pd.read_csv(DATA / "02-03-07-e1-sample.csv")
print(df.head(), "\n")
n, xbar = len(df), df.height_cm.mean()
sigma = 10.0                                 # known from large earlier surveys
print(f"n = {n}, sample mean = {xbar:.1f} cm (sample sd {df.height_cm.std(ddof=1):.2f}; we use the known sigma = 10)")
se = sigma / np.sqrt(n)
print(f"standard error = {sigma} / sqrt({n}) = {se}")

# 1. Intervals at three levels
for level in (0.90, 0.95, 0.99):
    z = stats.norm.ppf(1 - (1 - level) / 2)
    print(f"{level:.0%}: z = {z:.3f}, margin {z * se:.3f}, interval [{xbar - z * se:.2f}, {xbar + z * se:.2f}]")

# 2. More data: margin at n = 400, and n for a +/-1 cm margin
z95 = stats.norm.ppf(0.975)
print(f"n = 400: 95% margin = {z95 * sigma / np.sqrt(400):.3f}")
need = (z95 * sigma / 1.0) ** 2
print(f"for +/-1 cm at 95%: n = (z sigma / E)^2 = {need:.1f} -> {int(np.ceil(need))} people")

# 3. Repeat the study 10,000 times with true mean 170: how often does the interval contain 170?
rng = np.random.default_rng(18)
mu_true = 170.0
samples = rng.normal(mu_true, sigma, size=(10_000, n))
means = samples.mean(axis=1)
lo, hi = means - z95 * se, means + z95 * se
hit = (lo <= mu_true) & (mu_true <= hi)
print(f"sample means: mean {means.mean():.3f}, sd {means.std(ddof=1):.3f} (SE {se})")
print(f"95% intervals that contain the true mean: {hit.mean():.4f}")

# 4. Plot the first 50 intervals
k = 50
fig, ax = plt.subplots(figsize=(10, 4))
for i in range(k):
    ax.plot([i, i], [lo[i], hi[i]], c="tab:blue" if hit[i] else "tab:red", lw=2)
    ax.plot(i, means[i], "o", ms=3, c="k")
ax.axhline(mu_true, c="k", ls="--", lw=1, label="true mean 170")
ax.set_xlabel("study number"); ax.set_ylabel("95% interval (cm)")
ax.set_title(f"{np.sum(~hit[:k])} of the first {k} intervals miss (red)"); ax.legend()
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
