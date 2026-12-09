"""EDA case study 3: apply linear regression to the student dataset.

Theory: ../02-01-theory/02-01-14-eda.md
Worked by hand (read first): ../02-01-theory/02-01-14-eda-examples/02-01-14-e3.md
score = b0 + b1 study_hours + b2 sleep_hours + b3 attendance_pct + b4 [method B] + school effects.
Categories become 0/1 'dummy' columns (school X is the baseline). Fit with least squares, read the
coefficients and their p-values, check R^2 on held-out students, and look at the residuals.
Data: data/02-03-14-students.csv, cleaned as in e1
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"
def load_clean():
    """The cleaning decided in e1: the impossible study_hours (99) becomes missing,
    then missing numbers are filled with the column median."""
    df = pd.read_csv(DATA / "02-03-14-students.csv")
    df.loc[df.study_hours > 24, "study_hours"] = np.nan
    for col in ["study_hours", "sleep_hours", "attendance_pct"]:
        df[col] = df[col].fillna(df[col].median())
    return df


df = load_clean()

# 1. Design matrix: numbers as they are, categories as 0/1 columns
X_df = pd.get_dummies(df[["study_hours", "sleep_hours", "attendance_pct", "method", "school"]],
                      columns=["method", "school"], drop_first=True, dtype=float)
print("features:", list(X_df.columns))
print(X_df.head(), "\n")
X = np.column_stack([np.ones(len(df)), X_df.to_numpy()])
y = df.score.to_numpy(float)
names = ["intercept"] + list(X_df.columns)


def fit(X, y):
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ b
    n, p = X.shape
    s2 = (res ** 2).sum() / (n - p)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    return b, se, res, s2


# 2. Fit on all students
b, se, res, s2 = fit(X, y)
n, p = X.shape
t = b / se
pv = 2 * stats.t.sf(np.abs(t), n - p)
print("coefficient         estimate     SE       t       p")
for nm, bi, si, ti, pi in zip(names, b, se, t, pv):
    print(f"{nm:<18} {bi:9.3f} {si:7.3f} {ti:7.2f}   {pi:.1e}")
r2 = 1 - (res ** 2).sum() / ((y - y.mean()) ** 2).sum()
print(f"\nR^2 = {r2:.4f}, residual sd = {np.sqrt(s2):.2f} points")
print("the data were generated with 15 + 4 study + 2 sleep + 0.2 attendance + 3 [B] + 2 [Y] - 3 [Z] + noise (sd 6)")

# 3. Simple regression on study hours only
lr = stats.linregress(df.study_hours, y)
print(f"\nstudy_hours only: score = {lr.intercept:.2f} + {lr.slope:.3f} study_hours, R^2 = {lr.rvalue ** 2:.4f}")

# 4. Honest check: fit on 240 students, predict the other 60
rng = np.random.default_rng(42)
idx = rng.permutation(n)
tr, te = idx[:240], idx[240:]
bt, *_ = fit(X[tr], y[tr])
pred = X[te] @ bt
r2_test = 1 - ((y[te] - pred) ** 2).sum() / ((y[te] - y[te].mean()) ** 2).sum()
print(f"train on 240, test on 60: test R^2 = {r2_test:.4f}, test RMSE = {np.sqrt(np.mean((y[te] - pred) ** 2)):.2f} points")

# 5. One prediction
new = pd.DataFrame([{"study_hours": 8, "sleep_hours": 7.5, "attendance_pct": 90, "method_B": 1, "school_Y": 0, "school_Z": 1}])
x0 = np.r_[1, new[X_df.columns].to_numpy()[0]]
print(f"predicted score: 8 h study, 7.5 h sleep, 90% attendance, method B, school Z -> {x0 @ b:.1f}")

# 6. Residual checks
print(f"\nresiduals: mean {res.mean():.1e}, sd {res.std(ddof=p):.2f}, skew {stats.skew(res):.3f},"
      f" Shapiro-Wilk p = {stats.shapiro(res).pvalue:.3f}")

fig, ax = plt.subplots(1, 3, figsize=(15, 4))
fitted = X @ b
ax[0].scatter(fitted, y, s=8); ax[0].plot([30, 100], [30, 100], "k:"); ax[0].set_xlabel("predicted"); ax[0].set_ylabel("actual")
ax[0].set_title(f"R^2 = {r2:.3f} (test {r2_test:.3f})")
ax[1].scatter(fitted, res, s=8); ax[1].axhline(0, c="k"); ax[1].set_xlabel("predicted"); ax[1].set_title("residuals vs fitted")
stats.probplot(res, plot=ax[2]); ax[2].set_title("Q-Q plot of residuals")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=110, bbox_inches="tight")
print("plot saved to", out.name)
