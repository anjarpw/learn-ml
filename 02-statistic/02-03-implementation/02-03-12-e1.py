"""Correlation case study 1: Pearson's r by hand (hours studied vs exam score).

Theory: ../02-01-theory/02-01-12-correlation.md
Worked by hand (read first): ../02-01-theory/02-01-12-correlation-examples/02-01-12-e1.md
r = sum (x - xbar)(y - ybar) / sqrt( sum (x - xbar)^2 * sum (y - ybar)^2 ), always between -1 and 1.
Its test (H0: no correlation) uses t = r sqrt(n - 2) / sqrt(1 - r^2) with n - 2 degrees of freedom.
Data: data/02-03-12-e1-study-hours.csv (student_id, hours, score)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-12-e1-study-hours.csv")
x, y = df.hours.to_numpy(float), df.score.to_numpy(float)
n = len(x)
dx, dy = x - x.mean(), y - y.mean()
table = df.assign(dx=dx, dy=dy, dxdy=dx * dy, dx2=dx ** 2, dy2=dy ** 2)
print(table.to_string(index=False), "\n")
print(f"means: x = {x.mean():.3f}, y = {y.mean():.3f}")
sxy, sxx, syy = (dx * dy).sum(), (dx ** 2).sum(), (dy ** 2).sum()
r = sxy / np.sqrt(sxx * syy)
print(f"Sxy = {sxy:.3f}, Sxx = {sxx:.3f}, Syy = {syy:.3f}")
print(f"r = {sxy:.3f} / sqrt({sxx:.3f} * {syy:.3f}) = {r:.4f}")
print(f"covariance = Sxy / (n - 1) = {sxy / (n - 1):.4f};  r = cov / (sx * sy) = {sxy / (n - 1) / (x.std(ddof=1) * y.std(ddof=1)):.4f}")
print(f"r^2 = {r ** 2:.4f}: {r ** 2:.0%} of the variation in score goes with the variation in hours")

t = r * np.sqrt(n - 2) / np.sqrt(1 - r ** 2)
print(f"\ntest of H0 rho = 0: t = {t:.3f}, df = {n - 2}, p = {2 * stats.t.sf(abs(t), n - 2):.6f}")
res = stats.pearsonr(x, y)
print(f"stats.pearsonr: r = {res.statistic:.4f}, p = {res.pvalue:.6f}")
ci = res.confidence_interval(0.95)
print(f"95% CI for rho: [{ci.low:.3f}, {ci.high:.3f}]")
print(f"np.corrcoef:\n{np.corrcoef(x, y).round(4)}")

fig, ax = plt.subplots(figsize=(6, 4.5))
c = np.where(dx * dy > 0, "tab:blue", "tab:red")
ax.scatter(x, y, c=c, s=60)
ax.axvline(x.mean(), c="gray", ls=":"); ax.axhline(y.mean(), c="gray", ls=":")
ax.set_xlabel("hours studied"); ax.set_ylabel("exam score")
ax.set_title(f"r = {r:.3f}: every point is in a (+,+) or (-,-) quadrant (blue)")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
