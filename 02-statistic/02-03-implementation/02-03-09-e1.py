"""T-test case study 1: one-sample t-test (are the cereal boxes underfilled?).

Theory: ../02-01-theory/02-01-09-t-tests.md
Worked by hand (read first): ../02-01-theory/02-01-09-t-tests-examples/02-01-09-e1.md
Boxes are labelled 500 g. A consumer group weighs 12 boxes. sigma is unknown, so we use
t = (mean - 500) / (s / sqrt(n)) with n - 1 degrees of freedom, two-sided and one-sided.
Data: data/02-03-09-e1-cereal-boxes.csv (box_id, weight_g)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-09-e1-cereal-boxes.csv")
print(df, "\n")
x = df.weight_g.to_numpy()
mu0, n = 500, len(x)

# 1. By hand
xbar, s = x.mean(), x.std(ddof=1)
se = s / np.sqrt(n)
t = (xbar - mu0) / se
print(f"n = {n}, mean = {xbar:.3f}, s = {s:.4f}, SE = s / sqrt(n) = {se:.4f}")
print(f"t = ({xbar:.3f} - {mu0}) / {se:.4f} = {t:.3f}, df = {n - 1}")
print(f"two-sided p = 2 * P(T > |t|) = {2 * stats.t.sf(abs(t), n - 1):.5f}")
print(f"critical t (alpha = 0.05, two-sided, df = {n - 1}) = {stats.t.ppf(0.975, n - 1):.3f}")

# 2. With scipy
res = stats.ttest_1samp(x, mu0)
print(f"\nstats.ttest_1samp: t = {res.statistic:.3f}, p = {res.pvalue:.5f}")
less = stats.ttest_1samp(x, mu0, alternative="less")
print(f"one-sided (H1: mu < 500): p = {less.pvalue:.5f}")
lo, hi = res.confidence_interval(0.95)
print(f"95% CI for the mean: [{lo:.2f}, {hi:.2f}]  (500 is outside -> same conclusion as the test)")
print(f"effect size (Cohen's d) = (mean - 500) / s = {(xbar - mu0) / s:.2f}")

# 3. Assumption check: is the sample roughly normal? (Shapiro-Wilk: small p would mean 'not normal')
print(f"Shapiro-Wilk normality test: p = {stats.shapiro(x).pvalue:.3f}")

g = np.linspace(-6, 6, 400)
plt.plot(g, stats.t.pdf(g, n - 1), "k", label=f"t distribution, df = {n - 1}")
tc = stats.t.ppf(0.975, n - 1)
plt.fill_between(g, stats.t.pdf(g, n - 1), where=np.abs(g) > tc, color="#d6604d", alpha=0.5, label="rejection region, alpha = 0.05")
plt.axvline(t, c="tab:blue", ls="--", label=f"observed t = {t:.2f}")
plt.xlabel("t"); plt.legend(); plt.title("One-sample t-test: the observed t is deep in the left tail")
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
