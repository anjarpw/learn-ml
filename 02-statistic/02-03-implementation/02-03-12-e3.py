"""Correlation case study 3: a correlation matrix and a seaborn heatmap (house prices).

Theory: ../02-01-theory/02-01-12-correlation.md
Worked by hand (read first): ../02-01-theory/02-01-12-correlation-examples/02-01-12-e3.md
Five numeric columns of 500 houses. df.corr() gives every pairwise Pearson r at once, and
seaborn.heatmap shows the matrix as colours. Also: r = 0 does not mean 'no relation'.
Data: data/02-03-12-e3-houses.csv (house_id, size_m2, rooms, age_years, distance_km, price_k)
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

df = pd.read_csv(DATA / "02-03-12-e3-houses.csv")
print(df.head(), "\n")
num = df.drop(columns="house_id")
pear = num.corr()                       # Pearson by default
spear = num.corr(method="spearman")
print("Pearson correlation matrix:\n", pear.round(3), "\n")
print("correlation of each column with price (sorted):")
print(pear.price_k.drop("price_k").sort_values(key=abs, ascending=False).round(3).to_string(), "\n")
print("largest |Pearson - Spearman| difference:", (pear - spear).abs().max().max().round(3))

# p-values for each pair
print("\npair                     r        p")
cols = num.columns
for i in range(len(cols)):
    for j in range(i + 1, len(cols)):
        r, p = stats.pearsonr(num[cols[i]], num[cols[j]])
        print(f"{cols[i]:>11} - {cols[j]:<11} {r:7.3f}   {p:.1e}")

# r = 0 but a perfect relation: y = x^2 on a symmetric range
rng = np.random.default_rng(42)
u = rng.uniform(-3, 3, 500)
v = u ** 2 + rng.normal(0, 0.3, 500)
print(f"\nU-shape y = x^2: Pearson r = {stats.pearsonr(u, v).statistic:.3f}, Spearman = {stats.spearmanr(u, v).statistic:.3f}"
      " -> both near 0 although y depends completely on x")

fig, ax = plt.subplots(1, 2, figsize=(13, 5))
sns.heatmap(pear, annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1, center=0, square=True, ax=ax[0])
ax[0].set_title("Pearson correlation matrix (sns.heatmap)")
ax[1].scatter(u, v, s=6); ax[1].set_xlabel("x"); ax[1].set_ylabel("y")
ax[1].set_title(f"r = {stats.pearsonr(u, v).statistic:.2f}, yet y = x^2: correlation sees only straight lines")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
