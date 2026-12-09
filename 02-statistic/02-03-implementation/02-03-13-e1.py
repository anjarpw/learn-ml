"""Linear regression case study 1: least squares by hand (advertising spend vs sales).

Theory: ../02-01-theory/02-01-13-linear-regression.md
Worked by hand (read first): ../02-01-theory/02-01-13-linear-regression-examples/02-01-13-e1.md
Six months of data. Fit y = b0 + b1 x by minimising the sum of squared residuals:
b1 = Sxy / Sxx, b0 = ybar - b1 xbar, then R^2 = 1 - SSE / SST.
Data: data/02-03-13-e1-ads-sales.csv (month, ad_spend, sales)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-13-e1-ads-sales.csv")
x, y = df.ad_spend.to_numpy(float), df.sales.to_numpy(float)
dx, dy = x - x.mean(), y - y.mean()
sxy, sxx = (dx * dy).sum(), (dx ** 2).sum()
b1 = sxy / sxx
b0 = y.mean() - b1 * x.mean()
yhat = b0 + b1 * x
res = y - yhat
print(df.assign(dx=dx, dy=dy.round(4), dxdy=(dx * dy).round(4), dx2=dx ** 2).to_string(index=False), "\n")
print(f"xbar = {x.mean():.3f}, ybar = {y.mean():.4f}, Sxy = {sxy:.3f}, Sxx = {sxx:.3f}")
print(f"slope     b1 = Sxy / Sxx = {sxy:.3f} / {sxx:.3f} = {b1:.4f}")
print(f"intercept b0 = ybar - b1 xbar = {y.mean():.4f} - {b1:.4f} * {x.mean():.1f} = {b0:.4f}")
print(f"fitted line: sales = {b0:.3f} + {b1:.3f} * ad_spend\n")

print(df.assign(fitted=yhat.round(4), residual=res.round(4), res2=(res ** 2).round(4)).to_string(index=False))
sse, sst = (res ** 2).sum(), (dy ** 2).sum()
print(f"\nSSE = {sse:.4f}, SST = {sst:.4f}, R^2 = 1 - SSE / SST = {1 - sse / sst:.4f}")
print(f"check: r = {np.corrcoef(x, y)[0, 1]:.4f}, r^2 = {np.corrcoef(x, y)[0, 1] ** 2:.4f}")
print(f"residuals sum to {res.sum():.1e} (always 0 with an intercept)")
print(f"prediction for 7 k$: {b0 + b1 * 7:.3f} k units")

print(f"\nnp.polyfit(x, y, 1)       -> slope, intercept = {np.round(np.polyfit(x, y, 1), 4)}")
lr = stats.linregress(x, y)
print(f"stats.linregress(x, y)    -> slope {lr.slope:.4f}, intercept {lr.intercept:.4f}, r {lr.rvalue:.4f}")

# Any other line has a larger sum of squared residuals
for s in (b1 - 0.3, b1, b1 + 0.3):
    i = y.mean() - s * x.mean()
    print(f"slope {s:.3f}: SSE = {((y - i - s * x) ** 2).sum():.4f}")

plt.scatter(x, y, s=60, zorder=3, label="data")
g = np.linspace(0.5, 6.5, 10)
plt.plot(g, b0 + b1 * g, "tab:red", label=f"sales = {b0:.2f} + {b1:.2f} x")
for xi, yi, fi in zip(x, y, yhat):
    plt.plot([xi, xi], [yi, fi], "k:", lw=1)
plt.xlabel("ad spend (k$)"); plt.ylabel("sales (k units)"); plt.legend()
plt.title(f"least squares: the dotted residuals have the smallest sum of squares, R^2 = {1 - sse / sst:.3f}")
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
