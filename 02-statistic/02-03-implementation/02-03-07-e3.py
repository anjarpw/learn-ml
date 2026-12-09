"""Confidence level case study 3: a small sample with unknown sigma (the t interval).

Theory: ../02-01-theory/02-01-07-confidence-level.md
Worked by hand (read first): ../02-01-theory/02-01-07-confidence-level-examples/02-01-07-e3.md
Ten batteries are tested; lifetimes in hours. sigma is unknown, so we estimate it with the sample
sd s and use Student's t value instead of 1.96. A simulation shows why: with n = 10, "1.96 s" covers
the true mean less than 95% of the time.
Data: data/02-03-07-e3-batteries.csv (battery_id, hours)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-07-e3-batteries.csv")
print(df, "\n")
hours = df.hours.to_numpy()
n = len(hours)
xbar = hours.mean()
s = hours.std(ddof=1)                         # sample sd, divide by n - 1
se = s / np.sqrt(n)
t = stats.t.ppf(0.975, df=n - 1)
z = stats.norm.ppf(0.975)
print(f"n = {n}, mean = {xbar:.3f}, s = {s:.4f}, SE = s / sqrt(n) = {se:.4f}")
print(f"t value (df = {n - 1}) = {t:.3f}  vs  z = {z:.3f}")
print(f"95% t interval: {xbar:.3f} +/- {t * se:.3f} = [{xbar - t * se:.3f}, {xbar + t * se:.3f}]")
print(f"95% z interval (too narrow): [{xbar - z * se:.3f}, {xbar + z * se:.3f}]")
lo, hi = stats.t.interval(0.95, df=n - 1, loc=xbar, scale=se)
print(f"scipy stats.t.interval: [{lo:.3f}, {hi:.3f}]")

# t values shrink toward z as n grows
for df in (4, 9, 29, 99):
    print(f"  df = {df:3d}: t = {stats.t.ppf(0.975, df):.3f}")

# Coverage: 20,000 samples of 10 from N(10.3, 0.5^2)
rng = np.random.default_rng(20)
mu_true, sd_true = 10.3, 0.5
X = rng.normal(mu_true, sd_true, size=(20_000, n))
m = X.mean(axis=1); se_s = X.std(axis=1, ddof=1) / np.sqrt(n)
for name, c in (("z with s", z), ("t with s", t)):
    cover = np.mean(np.abs(m - mu_true) <= c * se_s)
    print(f"coverage using {name}: {cover:.4f}")

# Plot the t distribution against the normal
x = np.linspace(-4, 4, 400)
plt.plot(x, stats.norm.pdf(x), "k", label="N(0, 1), z = 1.96")
plt.plot(x, stats.t.pdf(x, n - 1), "tab:red", label=f"t, df = {n - 1}, t = {t:.2f}")
for c, col in ((z, "k"), (t, "tab:red")):
    plt.axvline(c, c=col, ls=":"); plt.axvline(-c, c=col, ls=":")
plt.title("t has heavier tails, so it needs a wider cut-off for 95%"); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
