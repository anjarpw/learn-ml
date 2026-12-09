"""Expectation case study 1: pricing an insurance policy (discrete expectation, a sum).

Theory: ../02-01-theory/02-01-02-expectation.md
Worked by hand (read first): ../02-01-theory/02-01-02-expectation-examples/02-01-02-e1.md
A policy pays 10,000 with probability 0.02 (big claim), 2,000 with probability 0.10 (small claim),
otherwise 0. What is the expected payout, how much does it vary, and what happens to an insurer
that sells 1,000 such policies?
Data: generated in the script (5,000 policies, seed 42): policy_id, payout
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


# 0. The data: last year's payout on each of 5,000 policies
# 5,000 rows, so the data are generated here (seed 42 makes them the same on every run):
# 4,400 policies paid nothing, 500 paid 2,000 and 100 paid 10,000
rng = np.random.default_rng(42)
payouts = np.r_[np.zeros(4_400, int), np.full(500, 2_000), np.full(100, 10_000)]
df = pd.DataFrame({"policy_id": np.arange(1, 5_001), "payout": rng.permutation(payouts)})
print(df.head(), "\n")
freq = df.payout.value_counts(normalize=True).sort_index()   # share of policies with each payout
x = freq.index.to_numpy()                   # possible payouts
p = freq.to_numpy()                         # their probabilities (sum to 1)

# 1. E[X] = sum x p(x), E[X^2], Var(X) both ways
mean = np.sum(x * p)
ex2 = np.sum(x**2 * p)
var_def = np.sum((x - mean) ** 2 * p)
var_short = ex2 - mean**2
print(" payout   p(x)   x p(x)")
for xi, pi in zip(x, p):
    print(f"{xi:7,d}  {pi:5.2f}  {xi * pi:7.1f}")
print(f"E[X]   = {mean:,.1f}   (the plain average of the data: {df.payout.mean():,.1f})")
print(f"E[X^2] = {ex2:,.0f}")
print(f"Var(X) = E[(X-mu)^2] = {var_def:,.0f} = E[X^2] - mu^2 = {var_short:,.0f}, sd = {np.sqrt(var_short):,.1f}")

# 2. A premium with a 20% loading on top of the expected payout
premium = 1.2 * mean
print(f"premium = 1.2 x E[X] = {premium:,.0f}")

# 3. A book of 1,000 independent policies: means add, variances add
n = 1_000
tot_mean, tot_sd = n * mean, np.sqrt(n * var_short)
income = n * premium
print(f"total payout: mean {tot_mean:,.0f}, sd {tot_sd:,.0f}; premium income {income:,.0f}")
z = (income - tot_mean) / tot_sd
print(f"P(payout > income) ~ 1 - Phi({z:.2f}) = {stats.norm.sf(z):.4f}  (Gaussian approximation, CLT)")

# 4. Simulate 20,000 years of the book
rng = np.random.default_rng(15)
claims = rng.choice(x, size=(20_000, n), p=p)
one = claims.ravel()                        # all 20,000,000 simulated policies
print(f"per policy, simulated: mean {one.mean():,.1f}, var {one.var(ddof=1):,.0f}")
totals = claims.sum(axis=1)
print(f"book, simulated: mean {totals.mean():,.0f}, sd {totals.std(ddof=1):,.0f}, P(loss) {np.mean(totals > income):.4f}")

# 5. Plot the total payout of the book
plt.hist(totals / 1000, bins=60, density=True, alpha=0.6, label="20,000 simulated years")
g = np.linspace(totals.min(), totals.max(), 300)
plt.plot(g / 1000, stats.norm.pdf(g, tot_mean, tot_sd) * 1000, label="Gaussian with mean n·E[X], sd √n·σ")
plt.axvline(income / 1000, c="r", ls="--", label="premium income")
plt.xlabel("total payout of 1,000 policies (thousands)"); plt.ylabel("density"); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
