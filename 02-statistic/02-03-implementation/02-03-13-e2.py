"""Linear regression case study 2: fitting with scipy.stats.linregress (flat size vs price).

Theory: ../02-01-theory/02-01-13-linear-regression.md
Worked by hand (read first): ../02-01-theory/02-01-13-linear-regression-examples/02-01-13-e2.md
200 flats. Fit price = b0 + b1 * size, then ask: how sure are we about the slope (SE, t-test,
95% CI), how good is the fit (R^2, residual sd), and what price do we predict for 100 m^2?
Data: data/02-03-13-e2-flats.csv (flat_id, size_m2, price_k)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-13-e2-flats.csv")
print(df.head(), "\n")
print(df[["size_m2", "price_k"]].describe().round(2), "\n")
x, y = df.size_m2.to_numpy(), df.price_k.to_numpy()
n = len(x)

lr = stats.linregress(x, y)
print(f"slope b1     = {lr.slope:.4f} k per m^2   (SE {lr.stderr:.4f})")
print(f"intercept b0 = {lr.intercept:.3f} k        (SE {lr.intercept_stderr:.3f})")
print(f"r = {lr.rvalue:.4f}, R^2 = {lr.rvalue ** 2:.4f}")
print(f"test H0 slope = 0: t = b1 / SE = {lr.slope / lr.stderr:.2f}, p = {lr.pvalue:.1e}")
tc = stats.t.ppf(0.975, n - 2)
print(f"95% CI for the slope: {lr.slope:.4f} +/- {tc:.3f} * {lr.stderr:.4f} = [{lr.slope - tc * lr.stderr:.3f}, {lr.slope + tc * lr.stderr:.3f}]")

yhat = lr.intercept + lr.slope * x
res = y - yhat
s = np.sqrt((res ** 2).sum() / (n - 2))
print(f"residual sd s = sqrt(SSE / (n - 2)) = {s:.3f} k")

# Prediction at 100 m^2: interval for the AVERAGE price, and for ONE new flat
x0 = 100
y0 = lr.intercept + lr.slope * x0
sxx = ((x - x.mean()) ** 2).sum()
se_mean = s * np.sqrt(1 / n + (x0 - x.mean()) ** 2 / sxx)
se_pred = s * np.sqrt(1 + 1 / n + (x0 - x.mean()) ** 2 / sxx)
print(f"\nprediction at {x0} m^2: {y0:.2f} k")
print(f"  95% CI for the mean price of all {x0} m^2 flats: [{y0 - tc * se_mean:.2f}, {y0 + tc * se_mean:.2f}]")
print(f"  95% prediction interval for one flat         : [{y0 - tc * se_pred:.2f}, {y0 + tc * se_pred:.2f}]")
print(f"\nresidual checks: mean {res.mean():.1e}, skewness {stats.skew(res):.3f}, Shapiro-Wilk p = {stats.shapiro(res).pvalue:.3f}")

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
ax[0].scatter(x, y, s=10, alpha=0.6)
g = np.linspace(x.min(), x.max(), 100)
band = tc * s * np.sqrt(1 + 1 / n + (g - x.mean()) ** 2 / sxx)
ax[0].plot(g, lr.intercept + lr.slope * g, "tab:red", label=f"price = {lr.intercept:.1f} + {lr.slope:.2f} size")
ax[0].fill_between(g, lr.intercept + lr.slope * g - band, lr.intercept + lr.slope * g + band, color="tab:red", alpha=0.15,
                   label="95% prediction band")
ax[0].set_xlabel("size (m^2)"); ax[0].set_ylabel("price (k)"); ax[0].legend()
ax[1].scatter(yhat, res, s=10); ax[1].axhline(0, c="k")
ax[1].set_xlabel("fitted price"); ax[1].set_ylabel("residual"); ax[1].set_title("residuals: no pattern, even spread")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
