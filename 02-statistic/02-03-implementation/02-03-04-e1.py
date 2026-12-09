"""Binomial case study 1: spam in the next 10 emails, Binomial(10, 0.2).

Theory: ../02-01-theory/02-01-04-binomial-distribution.md
Worked by hand (read first): ../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e1.md
The pmf by hand and with SciPy, mean and variance from the sum definitions,
and a simulation that checks E[X] = n p and Var(X) = n p (1 - p).
Data: data/02-03-04-e1-inbox.csv (email_no, is_spam)
"""
from math import comb
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

# 0. The data: the last 1,000 emails in arrival order, labelled spam (1) or not (0)
df = pd.read_csv(DATA / "02-03-04-e1-inbox.csv")
print(df.head(), "\n")
p = df.is_spam.mean()                        # estimated spam rate
n = 10
print(f"spam rate in the data: {p:.2f}")
k = np.arange(n + 1)

# 1. The pmf by hand, P(X = k) = C(n, k) p^k (1 - p)^(n - k), and with SciPy
pmf_hand = np.array([comb(n, i) * p**i * (1 - p) ** (n - i) for i in k])
pmf = stats.binom.pmf(k, n, p)
print(" k   P(X=k)")
for i in range(6):
    print(f"{i:2d}   {pmf_hand[i]:.4f}")
print("hand formula matches scipy:", np.allclose(pmf_hand, pmf))

# 2. The questions from the theory page
print(f"P(X = 2)  = {pmf[2]:.4f}")
print(f"P(X = 0)  = {pmf[0]:.4f}")
print(f"P(X >= 1) = {1 - pmf[0]:.4f}")
print(f"P(X <= 2) = {stats.binom.cdf(2, n, p):.4f}")

# 3. Mean and variance from the definitions (sums over every possible k)
mean = np.sum(k * pmf)                       # E[X] = sum k p(k)
var_def = np.sum((k - mean) ** 2 * pmf)      # E[(X - mu)^2]
var_short = np.sum(k**2 * pmf) - mean**2     # E[X^2] - mu^2
print(f"E[X]   = {mean:.4f}   formula n p       = {n * p}")
print(f"Var(X) = {var_def:.4f} = {var_short:.4f}   formula n p (1-p) = {n * p * (1 - p):.4f}")

# 4. The data again: cut the inbox into 100 batches of 10 consecutive emails and count the spam in each
x = df.is_spam.to_numpy().reshape(-1, n).sum(axis=1)
print(f"100 batches: mean {x.mean():.2f}, var {x.var(ddof=1):.3f}  (model: {n * p:.1f}, {n * p * (1 - p):.2f})")
print(f"batches with at most 2 spam: {np.mean(x <= 2):.2f}  (model {stats.binom.cdf(2, n, p):.3f})")

# 5. Plot: simulated frequencies vs the pmf
counts = np.bincount(x, minlength=n + 1) / len(x)
plt.bar(k - 0.2, pmf, width=0.4, label="Binomial(10, 0.2) pmf")
plt.bar(k + 0.2, counts, width=0.4, label="share of the 100 batches in the data")
plt.axvline(n * p, c="k", ls="--", lw=1, label="mean n p = 2")
plt.xlabel("spam emails out of 10"); plt.ylabel("probability"); plt.xticks(k); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
