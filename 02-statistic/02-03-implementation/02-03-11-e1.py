"""ANOVA case study 1: one-way ANOVA by hand (three fertilisers).

Theory: ../02-01-theory/02-01-11-anova.md
Worked by hand (read first): ../02-01-theory/02-01-11-anova-examples/02-01-11-e1.md
Five plants per fertiliser. Is at least one mean growth different?
Split the total variation into between-group and within-group sums of squares, F = MSB / MSW.
Data: data/02-03-11-e1-plant-growth.csv (plant_id, fertiliser, growth_cm)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-11-e1-plant-growth.csv")
print(df.groupby("fertiliser").growth_cm.apply(list), "\n")
groups = [g.to_numpy() for _, g in df.groupby("fertiliser").growth_cm]
k, N = len(groups), len(df)
grand = df.growth_cm.mean()
print(df.groupby("fertiliser").growth_cm.agg(["count", "mean", "var"]), "\n")
print(f"grand mean = {grand:.4f}")

# 1. Sums of squares
ssb = sum(len(g) * (g.mean() - grand) ** 2 for g in groups)       # between: group means around the grand mean
ssw = sum(((g - g.mean()) ** 2).sum() for g in groups)              # within: values around their own group mean
sst = ((df.growth_cm - grand) ** 2).sum()
print(f"SSB = {ssb:.4f}, SSW = {ssw:.4f}, SST = {sst:.4f} (= SSB + SSW: {ssb + ssw:.4f})")
dfb, dfw = k - 1, N - k
msb, msw = ssb / dfb, ssw / dfw
F = msb / msw
p = stats.f.sf(F, dfb, dfw)
print("\nANOVA table")
print(f"source    SS        df   MS        F       p")
print(f"between   {ssb:7.3f}   {dfb:2d}   {msb:7.3f}   {F:6.3f}  {p:.5f}")
print(f"within    {ssw:7.3f}   {dfw:2d}   {msw:7.3f}")
print(f"total     {sst:7.3f}   {N - 1:2d}")
print(f"critical F(2, 12) at alpha = 0.05: {stats.f.ppf(0.95, dfb, dfw):.3f}")
print(f"eta squared (share of variation explained by fertiliser) = SSB / SST = {ssb / sst:.3f}")

# 2. scipy
res = stats.f_oneway(*groups)
print(f"\nstats.f_oneway: F = {res.statistic:.3f}, p = {res.pvalue:.5f}")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
sns.stripplot(data=df, x="fertiliser", y="growth_cm", size=8, ax=ax[0])
for i, g in enumerate(groups):
    ax[0].hlines(g.mean(), i - 0.3, i + 0.3, colors="k")
ax[0].axhline(grand, c="gray", ls=":", label=f"grand mean {grand:.2f}"); ax[0].legend()
ax[0].set_title("group means (black) vs the grand mean")
g = np.linspace(0, 15, 400)
ax[1].plot(g, stats.f.pdf(g, dfb, dfw), "k", label="F(2, 12)")
ax[1].fill_between(g, stats.f.pdf(g, dfb, dfw), where=g > F, color="#d6604d", alpha=0.6)
ax[1].axvline(F, c="tab:blue", ls="--", label=f"F = {F:.2f}, p = {p:.4f}"); ax[1].legend()
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
