"""Chi-square case study 2: test of independence (does the ad version change the click rate?).

Theory: ../02-01-theory/02-01-10-chi-square-test.md
Worked by hand (read first): ../02-01-theory/02-01-10-chi-square-test-examples/02-01-10-e2.md
600 visitors each saw ad A, B or C (200 each). The contingency table ad x clicked is tested with
expected = row total * column total / grand total and (rows - 1) * (columns - 1) degrees of freedom.
Data: data/02-03-10-e2-ad-clicks.csv (visitor_id, ad, clicked)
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

df = pd.read_csv(DATA / "02-03-10-e2-ad-clicks.csv")
print(df.head(), "\n")
table = pd.crosstab(df.ad, df.clicked.map({1: "click", 0: "no click"}))
print(table, "\n")

# 1. By hand: expected counts if ad and clicking were independent
O = table.to_numpy()
E = O.sum(axis=1, keepdims=True) * O.sum(axis=0, keepdims=True) / O.sum()
print("expected counts:\n", pd.DataFrame(E, index=table.index, columns=table.columns).round(2))
chi2 = ((O - E) ** 2 / E).sum()
dfree = (O.shape[0] - 1) * (O.shape[1] - 1)
print(f"chi2 = {chi2:.3f}, df = {dfree}, p = {stats.chi2.sf(chi2, dfree):.4f}")

# 2. scipy
chi2_s, p, dof, expected = stats.chi2_contingency(table)
print(f"\nstats.chi2_contingency: chi2 = {chi2_s:.3f}, p = {p:.4f}, dof = {dof}")
print(f"click rates: {(table['click'] / table.sum(axis=1)).round(3).to_dict()}")
v = np.sqrt(chi2_s / (O.sum() * (min(O.shape) - 1)))
print(f"Cramer's V (strength, 0 to 1) = {v:.3f}  -> a real but small association")

# 3. Follow-up: B against C (2 x 2 table; scipy applies Yates' correction by default)
bc = table.loc[["B", "C"]]
print(f"B vs C: p = {stats.chi2_contingency(bc).pvalue:.4f}  (Yates-corrected),"
      f" p = {stats.chi2_contingency(bc, correction=False).pvalue:.4f} (uncorrected)")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
sns.heatmap(table, annot=True, fmt="d", cmap="Blues", ax=ax[0]); ax[0].set_title("observed counts")
sns.heatmap((O - E) / np.sqrt(E), annot=True, fmt=".2f", cmap="RdBu_r", center=0,
            xticklabels=table.columns, yticklabels=table.index, ax=ax[1])
ax[1].set_title("(O - E) / sqrt(E): where the chi-square comes from")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
