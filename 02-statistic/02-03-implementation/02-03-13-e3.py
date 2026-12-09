"""Linear regression case study 3: multiple regression with least squares (house prices).

Theory: ../02-01-theory/02-01-13-linear-regression.md
Worked by hand (read first): ../02-01-theory/02-01-13-linear-regression-examples/02-01-13-e3.md
price = b0 + b1 size + b2 rooms + b3 age + b4 distance. Solve with np.linalg.lstsq, get each
coefficient's standard error and t-test from s^2 (X^T X)^-1, and compare with simple regression.
Data: data/02-03-12-e3-houses.csv (the same 500 houses as correlation case study e3)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-12-e3-houses.csv")
print(df.head(), "\n")
features = ["size_m2", "rooms", "age_years", "distance_km"]
X = np.column_stack([np.ones(len(df)), df[features].to_numpy()])     # first column of 1s = intercept
y = df.price_k.to_numpy()
n, p = X.shape

b, *_ = np.linalg.lstsq(X, y, rcond=None)
yhat = X @ b
res = y - yhat
sse, sst = (res ** 2).sum(), ((y - y.mean()) ** 2).sum()
s2 = sse / (n - p)
se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
t = b / se
pv = 2 * stats.t.sf(np.abs(t), n - p)
print("coefficient        estimate      SE        t        p")
for name, bi, sei, ti, pi in zip(["intercept"] + features, b, se, t, pv):
    print(f"{name:<14} {bi:10.3f} {sei:9.3f} {ti:8.2f}   {pi:.1e}")
r2 = 1 - sse / sst
adj = 1 - (1 - r2) * (n - 1) / (n - p)
print(f"\nR^2 = {r2:.4f}, adjusted R^2 = {adj:.4f}, residual sd = {np.sqrt(s2):.2f} k")
print("the data were generated with 50 + 2.4 size + 8 rooms - 1.1 age - 4 distance + noise (sd 30)")

# Simple regression on size alone, for comparison
lr = stats.linregress(df.size_m2, y)
print(f"\nsize only: price = {lr.intercept:.2f} + {lr.slope:.3f} size, R^2 = {lr.rvalue ** 2:.4f}")
print("in the multiple model the size coefficient is smaller: part of 'size' was really 'rooms' (r = 0.80 between them)")

# Prediction for one house
house = np.array([1, 120, 4, 10, 5])
print(f"\npredicted price for 120 m^2, 4 rooms, 10 years, 5 km: {house @ b:.1f} k")

# Standardised coefficients: effect of a 1-sd change, comparable across features
std_b = b[1:] * df[features].std().to_numpy() / y.std()
print("standardised coefficients (effect of +1 sd, in sd of price):", ", ".join(f"{f} {v:.3f}" for f, v in zip(features, std_b)))

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
ax[0].scatter(yhat, y, s=8, alpha=0.6); ax[0].plot([y.min(), y.max()], [y.min(), y.max()], "k:")
ax[0].set_xlabel("predicted price"); ax[0].set_ylabel("actual price"); ax[0].set_title(f"multiple regression, R^2 = {r2:.3f}")
ax[1].barh(features, std_b, color=["tab:blue" if v > 0 else "tab:red" for v in std_b])
ax[1].axvline(0, c="k"); ax[1].set_title("standardised coefficients")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
