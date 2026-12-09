"""Poisson case study 3: random arrivals, and how to tell when Poisson does NOT fit.

Theory: ../02-01-theory/02-01-05-poisson-distribution.md
Worked by hand (read first): ../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e3.md
Customers arrive at random moments, 4 per hour on average (gaps between them are exponential).
Counting them per hour gives Poisson(4): mean = variance. When the rate itself changes from hour to
hour the counts are over-dispersed: variance > mean. Finally, a large lambda looks Gaussian.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

rng = np.random.default_rng(8)
lam, hours = 4.0, 5_000

# 1. Build arrivals from random gaps (mean gap 1 / lambda hours), then count per hour
gaps = rng.exponential(1 / lam, size=int(lam * hours * 1.2))
times = np.cumsum(gaps)
times = times[times < hours]
counts = np.bincount(times.astype(int), minlength=hours)
print(f"{len(times)} arrivals in {hours} hours")
print(f"counts per hour: mean {counts.mean():.3f}, var {counts.var(ddof=1):.3f}, var/mean {counts.var(ddof=1) / counts.mean():.3f}")
print(" k   observed share   Poisson(4)")
for k in range(9):
    print(f"{k:2d}   {np.mean(counts == k):14.4f}   {stats.poisson.pmf(k, lam):10.4f}")

# 2. Over-dispersion: each hour has its own rate (busy and quiet hours), average still 4
rates = rng.gamma(shape=2.0, scale=lam / 2.0, size=hours)     # mean 4, varies hour to hour
mixed = rng.poisson(rates)
print(f"varying rate: mean {mixed.mean():.3f}, var {mixed.var(ddof=1):.3f}, var/mean {mixed.var(ddof=1) / mixed.mean():.3f}")
print("-> var/mean near 1 fits Poisson; well above 1 means a plain Poisson model is the wrong fit")

# 3. Large lambda -> Gaussian N(lambda, lambda): 100 sign-ups a day, P(X <= 110)
big = 100
exact = stats.poisson.cdf(110, big)
approx = stats.norm.cdf((110.5 - big) / np.sqrt(big))       # continuity correction
print(f"P(X <= 110), lambda = 100: exact {exact:.4f}, Gaussian approx {approx:.4f}")

# 4. Plot: Poisson counts vs over-dispersed counts
k = np.arange(0, 20)
plt.bar(k - 0.2, np.bincount(counts, minlength=20)[:20] / hours, width=0.4, label="steady rate (var/mean ≈ 1)")
plt.bar(k + 0.2, np.bincount(mixed, minlength=20)[:20] / hours, width=0.4, label="varying rate (var/mean > 1)")
plt.plot(k, stats.poisson.pmf(k, lam), "ko-", ms=3, label="Poisson(4)")
plt.xlabel("arrivals in an hour"); plt.ylabel("share of hours"); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
