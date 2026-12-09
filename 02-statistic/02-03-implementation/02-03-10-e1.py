"""Chi-square case study 1: goodness of fit (is the die fair?).

Theory: ../02-01-theory/02-01-10-chi-square-test.md
Worked by hand (read first): ../02-01-theory/02-01-10-chi-square-test-examples/02-01-10-e1.md
A die is rolled 120 times. If it is fair, each face is expected 20 times.
chi2 = sum (observed - expected)^2 / expected, with 6 - 1 = 5 degrees of freedom.
Data: data/02-03-10-e1-die-rolls.csv (roll_no, face)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-10-e1-die-rolls.csv")
print(df.head(), "\n")
obs = df.face.value_counts().sort_index()
n = obs.sum()
exp = np.full(6, n / 6)

# 1. By hand
print("face  observed  expected  (O-E)^2/E")
terms = (obs.to_numpy() - exp) ** 2 / exp
for f, o, e, c in zip(obs.index, obs, exp, terms):
    print(f"  {f}      {o:3d}      {e:5.1f}     {c:.3f}")
chi2 = terms.sum()
dfree = len(obs) - 1
print(f"chi2 = {chi2:.3f}, df = {dfree}, p = P(chi2_{dfree} > {chi2:.2f}) = {stats.chi2.sf(chi2, dfree):.4f}")
print(f"critical value at alpha = 0.05: {stats.chi2.ppf(0.95, dfree):.3f}")

# 2. scipy
res = stats.chisquare(obs)
print(f"\nstats.chisquare: chi2 = {res.statistic:.3f}, p = {res.pvalue:.4f} -> no evidence the die is unfair")

# 3. A loaded die (six comes up 1/3 of the time): would 120 rolls catch it?
rng = np.random.default_rng(42)
p_loaded = np.array([2, 2, 2, 2, 2, 5]) / 15
caught = np.mean([stats.chisquare(np.bincount(rng.choice(6, n, p=p_loaded), minlength=6)).pvalue < 0.05
                  for _ in range(5_000)])
print(f"loaded die (P(six) = 1/3): chi-square test rejects in {caught:.3f} of 5,000 simulated runs of 120 rolls")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].bar(obs.index, obs, color="#9ecae1", label="observed"); ax[0].axhline(20, c="tab:red", ls="--", label="expected 20")
ax[0].set_xlabel("face"); ax[0].legend(); ax[0].set_title("120 rolls")
g = np.linspace(0, 20, 400)
ax[1].plot(g, stats.chi2.pdf(g, dfree), "k", label="chi-square, df = 5")
ax[1].fill_between(g, stats.chi2.pdf(g, dfree), where=g > chi2, color="#d6604d", alpha=0.5, label=f"p = {res.pvalue:.3f}")
ax[1].axvline(chi2, c="tab:blue", ls="--", label=f"observed {chi2:.2f}"); ax[1].legend()
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
