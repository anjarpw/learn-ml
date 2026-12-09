"""Poisson case study 1: tickets at a help desk, Poisson(4) per hour.

Theory: ../02-01-theory/02-01-05-poisson-distribution.md
Worked by hand (read first): ../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e1.md
The pmf table, busy and quiet hours, changing the window, how many tickets to staff for,
and a check that mean = variance = lambda.
Data: generated in the script (2,000 hours, seed 42): hour, tickets
"""
from math import exp, factorial
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


# 0. The data: tickets received in each of 2,000 working hours
# 2,000 rows, so the data are generated here (seed 42 makes them the same on every run):
# tickets per hour drawn from a Poisson with rate 4
rng = np.random.default_rng(42)
df = pd.DataFrame({"hour": np.arange(1, 2_001), "tickets": rng.poisson(4, 2_000)})
print(df.head(), "\n")
print(f"average tickets per hour: {df.tickets.mean():.2f}, variance {df.tickets.var():.2f} (Poisson: both equal)")
lam = float(round(df.tickets.mean()))        # the estimated rate, rounded: 4
k = np.arange(0, 60)                         # 60 is far enough out: P(X >= 60) is about 1e-40
pmf = stats.poisson.pmf(k, lam)

# 1. The table from the theory page, by hand and with SciPy
print(" k   by hand   scipy")
for i in range(7):
    print(f"{i:2d}   {lam**i * exp(-lam) / factorial(i):.4f}   {pmf[i]:.4f}")
print(f"P(X = 0)  = {pmf[0]:.4f}  (a quiet hour)")
print(f"P(X >= 7) = {stats.poisson.sf(6, lam):.4f}  (a busy hour)")

# 2. Mean and variance from the sums: E[X] = sum k p(k), Var via E[X(X-1)] = lambda^2
mean = np.sum(k * pmf)
e_fact = np.sum(k * (k - 1) * pmf)           # E[X(X-1)]
var = e_fact + mean - mean**2                # E[X^2] = E[X(X-1)] + E[X]
print(f"E[X] = {mean:.4f}, E[X(X-1)] = {e_fact:.4f} (lambda^2 = {lam**2}), Var = {var:.4f}")

# 3. Changing the window scales lambda
for hours in (0.5, 8):
    l = lam * hours
    print(f"{hours} h window: lambda = {l:g}, mean {l:g}, sd {np.sqrt(l):.2f}, P(X = 0) = {stats.poisson.pmf(0, l):.4f}")

# 4. Staffing: the smallest capacity c that covers the hour 95% / 99% of the time
for level in (0.95, 0.99):
    c = int(stats.poisson.ppf(level, lam))
    print(f"capacity {c} tickets/hour covers {stats.poisson.cdf(c, lam):.1%} of hours (target {level:.0%})")

# 5. The data again: shares of quiet and busy hours
x = df.tickets.to_numpy()
print(f"data: quiet hours {np.mean(x == 0):.4f} (model {pmf[0]:.4f}), 7+ tickets {np.mean(x >= 7):.4f} (model {stats.poisson.sf(6, lam):.4f})")

# 6. Plot
kk = np.arange(0, 15)
plt.bar(kk - 0.2, stats.poisson.pmf(kk, lam), width=0.4, label="Poisson(4) pmf")
plt.bar(kk + 0.2, np.bincount(x, minlength=15)[:15] / len(x), width=0.4, label="share of the 2,000 hours in the data")
plt.xlabel("tickets in an hour"); plt.ylabel("probability"); plt.xticks(kk); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
