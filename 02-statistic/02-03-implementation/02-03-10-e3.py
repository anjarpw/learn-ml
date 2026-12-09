"""Chi-square case study 3: do hotline calls follow a Poisson distribution?

Theory: ../02-01-theory/02-01-10-chi-square-test.md
Worked by hand (read first): ../02-01-theory/02-01-10-chi-square-test-examples/02-01-10-e3.md
Calls per hour over 200 hours. Estimate lambda from the data, compute the expected number of hours
with 0, 1, 2, ... calls, merge the tail so every expected count is at least 5, and test the fit.
One degree of freedom is lost for every parameter estimated from the data.
Data: data/02-03-10-e3-hotline-calls.csv (hour, calls)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-10-e3-hotline-calls.csv")
print(df.head(), "\n")
n = len(df)
lam = df.calls.mean()
print(f"{n} hours, mean = {lam:.3f} calls per hour (lambda estimate), variance = {df.calls.var():.3f}")

# Bins 0, 1, ..., 6 and '7 or more'
k = np.arange(0, 7)
obs = np.r_[[np.sum(df.calls == i) for i in k], np.sum(df.calls >= 7)]
probs = np.r_[stats.poisson.pmf(k, lam), stats.poisson.sf(6, lam)]
exp = n * probs
labels = [str(i) for i in k] + ["7+"]
print("\ncalls  observed  expected  (O-E)^2/E")
for lab, o, e in zip(labels, obs, exp):
    print(f"  {lab:>3}     {o:3d}     {e:6.2f}    {(o - e) ** 2 / e:.3f}")
chi2 = ((obs - exp) ** 2 / exp).sum()
dfree = len(obs) - 1 - 1                       # minus 1 for the total, minus 1 for estimating lambda
print(f"chi2 = {chi2:.3f}, df = {len(obs)} - 1 - 1 = {dfree}, p = {stats.chi2.sf(chi2, dfree):.4f}")
res = stats.chisquare(obs, exp, ddof=1)        # ddof=1: one estimated parameter
print(f"stats.chisquare(obs, exp, ddof=1): chi2 = {res.statistic:.3f}, p = {res.pvalue:.4f} -> Poisson fits")

# The same test against a model that is clearly wrong: a Poisson with lambda = 4
exp4 = n * np.r_[stats.poisson.pmf(k, 4), stats.poisson.sf(6, 4)]
print(f"against Poisson(4) (lambda fixed in advance, ddof=0): p = {stats.chisquare(obs, exp4).pvalue:.1e} -> rejected")

x = np.arange(len(obs))
plt.bar(x - 0.2, obs, 0.4, color="#9ecae1", label="observed hours")
plt.bar(x + 0.2, exp, 0.4, color="#fdae6b", label=f"Poisson({lam:.2f}) expected")
plt.xticks(x, labels); plt.xlabel("calls in the hour"); plt.legend()
plt.title(f"goodness of fit: chi2 = {chi2:.2f}, df = {dfree}, p = {res.pvalue:.2f}")
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
