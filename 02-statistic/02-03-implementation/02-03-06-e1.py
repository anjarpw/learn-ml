"""Skewness and kurtosis case study 1: eight delivery times, by hand and with SciPy.

Theory: ../02-01-theory/02-01-06-skewness-kurtosis.md
Worked by hand (read first): ../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e1.md
Builds the table of deviations, squares, cubes and fourth powers from the theory page,
compares with scipy.stats.skew / kurtosis, then checks the known values for the standard
distributions (formula vs SciPy vs simulation).
Data: data/02-03-06-e1-deliveries.csv (parcel_id, days)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-06-e1-deliveries.csv")     # delivery times of 8 parcels
print(df, "\n")
days = df.days.to_numpy(dtype=float)

# 1. The table from the theory page (population formulas: divide by n)
mu = days.mean()
d = days - mu
print(" x      x-mu    (x-mu)^2    (x-mu)^3    (x-mu)^4")
for xi, di in zip(days, d):
    print(f"{xi:4.0f}  {di:6.2f}  {di**2:10.4f}  {di**3:10.4f}  {di**4:10.4f}")
print(f"sums        {np.sum(d**2):10.4f}  {np.sum(d**3):10.4f}  {np.sum(d**4):10.4f}")

var = np.mean(d**2)
sigma = np.sqrt(var)
skew = np.mean(d**3) / sigma**3
kurt = np.mean(d**4) / sigma**4
print(f"mean {mu}, median {np.median(days)}, variance {var}, sigma {sigma:.4f}")
print(f"skewness = {np.mean(d**3):.4f} / {sigma**3:.4f} = {skew:.4f}")
print(f"kurtosis = {np.mean(d**4):.4f} / {sigma**4:.4f} = {kurt:.4f}, excess = {kurt - 3:.4f}")

# 2. The same with SciPy. kurtosis() returns EXCESS kurtosis by default (fisher=True)
print(f"scipy skew           = {stats.skew(days):.4f}")
print(f"scipy kurtosis       = {stats.kurtosis(days, fisher=False):.4f} (fisher=False)")
print(f"scipy excess kurtosis= {stats.kurtosis(days):.4f} (default)")
print(f"sample-corrected (bias=False): skew {stats.skew(days, bias=False):.4f}, excess {stats.kurtosis(days, bias=False):.4f}")
print(f"cube of the 10-day parcel: {d[-1]**3:.3f}; the other seven together: {np.sum(d[:-1]**3):.3f}")

# 3. Known values: formula vs SciPy vs 1,000,000 simulated values
rng = np.random.default_rng(9)
n_sim = 1_000_000
cases = [
    ("Gaussian N(0, 1)",   stats.norm(),           0.0,                   0.0,                       rng.normal(size=n_sim)),
    ("Uniform(0, 1)",      stats.uniform(),        0.0,                   -1.2,                      rng.uniform(size=n_sim)),
    ("Exponential(1)",     stats.expon(),          2.0,                   6.0,                       rng.exponential(size=n_sim)),
    ("Laplace(0, 1)",      stats.laplace(),        0.0,                   3.0,                       rng.laplace(size=n_sim)),
    ("Binomial(10, 0.2)",  stats.binom(10, 0.2),   0.6 / np.sqrt(1.6),    (1 - 6 * 0.16) / 1.6,      rng.binomial(10, 0.2, n_sim)),
    ("Poisson(4)",         stats.poisson(4),       1 / np.sqrt(4),        1 / 4,                     rng.poisson(4, n_sim)),
]
print("\ndistribution        skew: formula  scipy   sample | excess: formula  scipy   sample")
for name, dist, s_f, k_f, x in cases:
    s_sp, k_sp = (float(v) for v in dist.stats(moments="sk"))
    print(f"{name:18s}  {s_f:13.3f} {s_sp:6.3f} {stats.skew(x):8.3f} | {k_f:15.3f} {k_sp:6.3f} {stats.kurtosis(x):8.3f}")

# 4. Plot: how much each parcel contributes to the cube and fourth-power sums
z = d / sigma
fig, axes = plt.subplots(1, 2, figsize=(12, 3.8))
labels = [f"{v:.0f}" for v in days]
axes[0].bar(range(8), z**3, color=["tab:red" if v > 0 else "tab:blue" for v in z])
axes[0].set_title(f"z³ per parcel (mean = skewness {skew:.2f})")
axes[1].bar(range(8), z**4, color="tab:orange")
axes[1].axhline(3, c="k", ls="--", lw=1, label="Gaussian average 3")
axes[1].set_title(f"z⁴ per parcel (mean = kurtosis {kurt:.2f})"); axes[1].legend()
for ax in axes:
    ax.set_xticks(range(8), labels); ax.set_xlabel("delivery time (days)")
out = Path(__file__).with_suffix(".png")
fig.tight_layout(); fig.savefig(out, dpi=120)
print("plot saved to", out.name)
