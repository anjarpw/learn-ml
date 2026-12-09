"""Skewness and kurtosis case study 3: heavy tails and "impossible" 3-sigma days.

Theory: ../02-01-theory/02-01-06-skewness-kurtosis.md
Worked by hand (read first): ../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e3.md
Daily changes of a price (or sensor glitches, model errors) often have the same mean and standard
deviation as a Gaussian but heavier tails: high kurtosis. Then big moves happen far more often
than a Gaussian model predicts.
Data: generated in the script (2,520 trading days, seed 42): day, change_pct
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


sd = 1.0                                     # daily change, in %
df = 5                                       # Student t with 5 degrees of freedom: excess kurtosis 6 / (df - 4) = 6
gauss = stats.norm(0, sd)
heavy = stats.t(df, scale=sd * np.sqrt((df - 2) / df))      # rescaled so its sd is also 1%

# 1. Same mean and variance, different kurtosis
for name, d in (("Gaussian", gauss), ("Student t(5)", heavy)):
    m, v, s, k = (float(x) for x in d.stats(moments="mvsk"))
    print(f"{name:12s} mean {m:.2f}  sd {np.sqrt(v):.2f}  skew {s:.2f}  excess kurtosis {k:.2f}")

# 2. Tail probabilities: P(|X| > k sd), and how many such days in a 252-day trading year
print("\n move     P Gaussian     P t(5)    ratio   days/yr Gaussian  days/yr t(5)")
for k in (2, 3, 4, 5):
    pg, ph = 2 * gauss.sf(k * sd), 2 * heavy.sf(k * sd)
    print(f"> {k} sd  {pg:11.2e}  {ph:10.2e}  {ph / pg:7.1f}   {252 * pg:15.3f}  {252 * ph:12.3f}")

# 3. The data: 10 years (2,520 trading days) of daily changes, against 10 simulated Gaussian years with the same sd
# 2,520 rows, so the data are generated here (seed 42 makes them the same on every run):
# heavy-tailed daily changes: Student t with 5 degrees of freedom, scaled to sd 1%
rng = np.random.default_rng(42)
df = pd.DataFrame({"day": np.arange(1, 2_521), "change_pct": np.round(rng.standard_t(5, 2_520) * np.sqrt(3 / 5), 3)})
print("\n", df.head(), "\n")
h = df.change_pct.to_numpy()
rng = np.random.default_rng(11)
g = rng.normal(0, sd, 2520)
for name, x in (("Gaussian sim", g), ("data", h)):
    print(f"{name:12s} sample sd {x.std(ddof=1):.3f}, excess kurtosis {stats.kurtosis(x):5.2f}, "
          f"days beyond 3 sd: {np.sum(np.abs(x) > 3 * sd)}, largest move {np.abs(x).max():.2f} sd")
print("(sample kurtosis of heavy-tailed data is itself noisy: a few extreme days decide it)")

# 4. Plot: densities and the tails on a log scale
x = np.linspace(-6, 6, 1000)
fig, axes = plt.subplots(1, 2, figsize=(12, 3.8))
for name, d, c in (("Gaussian (excess 0)", gauss, "k"), ("Student t(5) (excess 6)", heavy, "tab:red")):
    axes[0].plot(x, d.pdf(x), c=c, label=name)
    axes[1].semilogy(x, d.pdf(x), c=c, label=name)
axes[0].hist(h, bins=100, density=True, alpha=0.3, color="tab:red", label="10 years of data")
axes[0].set_xlim(-6, 6); axes[0].set_title("same mean 0 and sd 1"); axes[0].legend(fontsize=8)
axes[1].set_xlim(0, 6); axes[1].set_ylim(1e-7, 1); axes[1].set_title("right tail, log scale"); axes[1].legend(fontsize=8)
for ax in axes: ax.set_xlabel("daily change (sd units)")
out = Path(__file__).with_suffix(".png")
fig.tight_layout(); fig.savefig(out, dpi=120)
print("plot saved to", out.name)
