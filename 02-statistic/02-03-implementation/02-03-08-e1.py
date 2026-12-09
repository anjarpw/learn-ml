"""Hypothesis testing case study 1: is this coin fair? (null, alternative, p-value, alpha)

Theory: ../02-01-theory/02-01-08-hypothesis-testing.md
Worked by hand (read first): ../02-01-theory/02-01-08-hypothesis-testing-examples/02-01-08-e1.md
A coin is flipped 100 times and lands heads 61 times. H0: p = 0.5 (fair), H1: p != 0.5.
We compute the p-value three ways (Gaussian approximation, exact binomial, simulation)
and compare it with the significance level alpha.
Data: data/02-03-08-e1-coin-flips.csv (flip_no, heads)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-08-e1-coin-flips.csv")
print(df.head(), "\n")
n, k = len(df), int(df.heads.sum())
p0, alpha = 0.5, 0.05
print(f"n = {n} flips, k = {k} heads, share {k / n:.2f}")
print("H0: p = 0.5 (fair coin)    H1: p != 0.5 (two-sided)    alpha = 0.05\n")

# 1. Test statistic: how many standard errors is 61 away from the 50 expected under H0?
mean0, sd0 = n * p0, np.sqrt(n * p0 * (1 - p0))
z = (k - mean0) / sd0
p_z = 2 * stats.norm.sf(abs(z))                      # both tails: as extreme in either direction
print(f"under H0: E[X] = {mean0:.0f}, sd = {sd0:.0f};  z = ({k} - {mean0:.0f}) / {sd0:.0f} = {z:.2f}")
print(f"p-value, Gaussian approximation: 2 * P(Z > {z:.2f}) = {p_z:.4f}")

# 2. Exact p-value from the binomial distribution
res = stats.binomtest(k, n, p0, alternative="two-sided")
print(f"p-value, exact binomial (stats.binomtest): {res.pvalue:.4f}")
print(f"  = P(X >= {k}) + P(X <= {n - k}) = {stats.binom.sf(k - 1, n, p0):.4f} + {stats.binom.cdf(n - k, n, p0):.4f}")

# 3. Compare with alpha
for a in (0.10, 0.05, 0.01):
    verdict = "reject H0" if res.pvalue < a else "do not reject H0"
    print(f"alpha = {a:.2f}: p = {res.pvalue:.4f} -> {verdict}")

# 4. One-sided test (H1: p > 0.5): only the upper tail counts, so p is about half
p_one = stats.binomtest(k, n, p0, alternative="greater").pvalue
print(f"one-sided p-value (H1: p > 0.5): {p_one:.4f}")

# 5. What the p-value means: simulate 100,000 experiments with a FAIR coin
rng = np.random.default_rng(42)
sims = rng.binomial(n, p0, 100_000)
share = np.mean(np.abs(sims - 50) >= abs(k - 50))
print(f"simulation: share of fair-coin experiments at least as extreme as {k}: {share:.4f}")

# 6. Critical values: the counts that would make us reject at alpha = 0.05
lo, hi = stats.binom.ppf(alpha / 2, n, p0), stats.binom.isf(alpha / 2, n, p0)
print(f"rejection region at alpha = 0.05: X <= {int(lo) - 1} or X >= {int(hi) + 1}")

x = np.arange(25, 76)
pmf = stats.binom.pmf(x, n, p0)
extreme = np.abs(x - 50) >= abs(k - 50)
plt.bar(x[~extreme], pmf[~extreme], color="#9ecae1", label="H0: Binomial(100, 0.5)")
plt.bar(x[extreme], pmf[extreme], color="#d6604d", label=f"as extreme as {k}: p = {res.pvalue:.3f}")
plt.axvline(k, c="k", ls="--", label=f"observed {k}")
plt.xlabel("heads in 100 flips"); plt.ylabel("probability under H0"); plt.legend()
plt.title("p-value = red area: how surprising 61 heads is for a fair coin")
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
