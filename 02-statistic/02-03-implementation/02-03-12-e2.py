"""Correlation case study 2: Spearman's rho vs Pearson's r (app downloads that go viral).

Theory: ../02-01-theory/02-01-12-correlation.md
Worked by hand (read first): ../02-01-theory/02-01-12-correlation-examples/02-01-12-e2.md
Downloads rise every day, but not in a straight line, and day 8 explodes. Pearson measures a
LINEAR relation and is pulled around by the extreme value; Spearman is Pearson on the RANKS,
so it measures any monotonic relation and ignores how extreme the extreme value is.
Data: data/02-03-12-e2-app-downloads.csv (day, downloads)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-12-e2-app-downloads.csv")
df["rank_day"] = df.day.rank()
df["rank_downloads"] = df.downloads.rank()
df["d"] = df.rank_day - df.rank_downloads
print(df.to_string(index=False), "\n")
n = len(df)

# 1. Spearman by hand: no ties, so rho = 1 - 6 sum d^2 / (n (n^2 - 1))
rho = 1 - 6 * (df.d ** 2).sum() / (n * (n ** 2 - 1))
print(f"Spearman by hand: rho = 1 - 6 * {(df.d ** 2).sum():.0f} / ({n} * {n ** 2 - 1}) = {rho:.4f}")
print(f"stats.spearmanr: rho = {stats.spearmanr(df.day, df.downloads).statistic:.4f}")
pr = stats.pearsonr(df.day, df.downloads)
print(f"stats.pearsonr : r   = {pr.statistic:.4f}, p = {pr.pvalue:.4f}")

# 2. Without day 8, and on a log scale
d7 = df[df.day <= 7]
print(f"\ndays 1-7 only: Pearson r = {stats.pearsonr(d7.day, d7.downloads).statistic:.4f}, "
      f"Spearman rho = {stats.spearmanr(d7.day, d7.downloads).statistic:.4f}")
print(f"Pearson on log(downloads), all 8 days: r = {stats.pearsonr(df.day, np.log(df.downloads)).statistic:.4f}")

# 3. One outlier against the trend: Pearson flips sign, Spearman barely moves
x = np.arange(1, 11, dtype=float)
y = x + np.array([0.3, -0.2, 0.1, -0.4, 0.2, 0.0, -0.1, 0.4, -0.3, 0.0])
y_out = y.copy(); y_out[-1] = -40
print(f"\n10 points on a line: Pearson {stats.pearsonr(x, y).statistic:.3f}, Spearman {stats.spearmanr(x, y).statistic:.3f}")
print(f"last point typed as -40: Pearson {stats.pearsonr(x, y_out).statistic:.3f}, Spearman {stats.spearmanr(x, y_out).statistic:.3f}")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].plot(df.day, df.downloads, "o-"); ax[0].set_xlabel("day"); ax[0].set_ylabel("downloads")
ax[0].set_title(f"raw: Pearson r = {pr.statistic:.2f}, Spearman rho = {rho:.2f}")
ax[1].plot(df.rank_day, df.rank_downloads, "o-", c="tab:green"); ax[1].set_xlabel("rank of day")
ax[1].set_ylabel("rank of downloads"); ax[1].set_title("ranks: a perfect straight line, rho = 1")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
