"""Poisson case study 2: alerting on server errors (anomaly detection).

Theory: ../02-01-theory/02-01-05-poisson-distribution.md
Worked by hand (read first): ../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e2.md
A service normally logs 3 errors a day. Today it logged 9. Is that unusual?
Pick an alert threshold, test it on a simulated year, and check the binomial -> Poisson limit.
Data: data/02-03-05-e2-errors.csv (day, errors, incident)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

lam = 3.0

# 1. How surprising is 9 errors? p-value = P(X >= 9) under the normal rate
today = 9
print(f"P(X >= {today} | lambda = {lam:g}) = {stats.poisson.sf(today - 1, lam):.4f}")

# 2. Smallest threshold t with a false-alarm rate P(X >= t) <= 1%
t = int(stats.poisson.ppf(0.99, lam)) + 1
print(f"alert when errors >= {t}: false-alarm rate {stats.poisson.sf(t - 1, lam):.4f} per day, "
      f"expected {365 * stats.poisson.sf(t - 1, lam):.1f} false alarms a year")

# 3. Test the threshold on last year's log; the incident column was filled in afterwards from post-mortems
df = pd.read_csv(DATA / "02-03-05-e2-errors.csv")
print(df.head(), "\n")
days = df.errors.to_numpy()
incident = np.flatnonzero(df.incident.to_numpy() == 1)
alerts = np.flatnonzero(days >= t)
caught = np.intersect1d(alerts, incident)
normal = np.delete(days, incident)
print(f"normal days: mean {normal.mean():.3f}, var {normal.var(ddof=1):.3f} (both should be about {lam:g})")
print(f"alerts on {len(alerts)} days: {len(caught)} of 5 incidents caught, {len(alerts) - len(caught)} false alarm(s)")
print(f"chance an incident day (lambda = 12) crosses the threshold: {stats.poisson.sf(t - 1, 12.0):.3f}")

# 4. Where Poisson comes from: 1,000 requests a day, each fails with p = 0.003 -> Binomial(1000, 0.003)
n, p = 1000, 0.003
k = np.arange(5)
print("k  Binomial(1000, 0.003)  Poisson(3)")
for i in k:
    print(f"{i}  {stats.binom.pmf(i, n, p):21.4f}  {stats.poisson.pmf(i, n * p):10.4f}")
print(f"binomial mean {n * p:.1f}, var {n * p * (1 - p):.3f}; Poisson mean = var = {n * p:.1f}")

# 5. Plot the year with the threshold
plt.figure(figsize=(10, 3))
plt.bar(np.arange(365), days, width=1.0, color="tab:blue")
plt.bar(incident, days[incident], width=3.0, color="tab:red", label="incident days")
plt.axhline(t - 0.5, c="k", ls="--", lw=1, label=f"alert threshold ({t} errors)")
plt.xlabel("day of the year"); plt.ylabel("errors"); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
