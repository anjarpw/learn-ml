"""Hypothesis testing case study 2: type I errors (false alarms) in A/A tests.

Theory: ../02-01-theory/02-01-08-hypothesis-testing.md
Worked by hand (read first): ../02-01-theory/02-01-08-hypothesis-testing-examples/02-01-08-e2.md
An A/A test shows the SAME page to two groups of 1,000 visitors (true conversion 10% in both),
so H0 "no difference" is true. A two-proportion z-test at alpha = 0.05 should still "find" a
difference in about 5% of experiments: that 5% is the type I error rate. We run 10,000 such
experiments, look at the p-values, and see what happens when 20 metrics are tested at once.
Data: 10,000 experiments x 2 groups x 1,000 visitors, generated in the script (seed 42)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

# 10,000 experiments, so the data are generated here (seed 42 makes them the same on every run):
rng = np.random.default_rng(42)
n, p_true, runs = 1000, 0.10, 10_000
df = pd.DataFrame({"experiment": np.arange(1, runs + 1),
                   "conversions_a": rng.binomial(n, p_true, runs),
                   "conversions_b": rng.binomial(n, p_true, runs)})
print(df.head(), "\n")

# 1. One experiment by hand: the two-proportion z-test
a, b = df.conversions_a[0], df.conversions_b[0]
pa, pb, pool = a / n, b / n, (a + b) / (2 * n)
se = np.sqrt(pool * (1 - pool) * (2 / n))
z = (pb - pa) / se
p = 2 * stats.norm.sf(abs(z))
print(f"experiment 1: A {a}/{n} = {pa:.3f}, B {b}/{n} = {pb:.3f}, pooled {pool:.4f}, SE {se:.4f}, z = {z:.2f}, p = {p:.3f}")

# 2. All 10,000 experiments at once
pa, pb = df.conversions_a / n, df.conversions_b / n
pool = (df.conversions_a + df.conversions_b) / (2 * n)
z = (pb - pa) / np.sqrt(pool * (1 - pool) * (2 / n))
pvals = 2 * stats.norm.sf(np.abs(z))
for alpha in (0.10, 0.05, 0.01):
    print(f"alpha = {alpha:.2f}: false alarms in {np.mean(pvals < alpha):.4f} of the A/A tests (expected {alpha})")
print(f"smallest p-value seen: {pvals.min():.5f}  (rare events do happen if you run enough tests)")

# 3. Under H0 the p-value is uniform on [0, 1]: each tenth holds about 10% of experiments
counts, _ = np.histogram(pvals, bins=10, range=(0, 1))
print("share of p-values per tenth:", np.round(counts / runs, 3))

# 4. Many metrics: test 20 independent metrics, each at alpha = 0.05
k, alpha = 20, 0.05
print(f"\n{k} metrics, alpha = {alpha}: P(at least one false alarm) = 1 - 0.95^{k} = {1 - (1 - alpha) ** k:.3f}")
sim = rng.uniform(size=(runs, k)) < alpha            # under H0 each p-value is uniform, so 'p < alpha' has chance alpha
print(f"simulated: {sim.any(axis=1).mean():.3f}")
print(f"Bonferroni (alpha / {k} = {alpha / k:.4f} per metric): {1 - (1 - alpha / k) ** k:.3f}")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].hist(pvals, bins=20, range=(0, 1), color="#9ecae1", edgecolor="w")
ax[0].axvspan(0, 0.05, color="#d6604d", alpha=0.4, label="p < 0.05: false alarm")
ax[0].set_xlabel("p-value"); ax[0].set_title("A/A tests: p-values are uniform under H0"); ax[0].legend()
m = np.arange(1, 41)
ax[1].plot(m, 1 - 0.95 ** m, "o-", ms=3, label="each at alpha = 0.05")
ax[1].plot(m, 1 - (1 - 0.05 / m) ** m, "s-", ms=3, label="Bonferroni alpha / m")
ax[1].set_xlabel("number of metrics tested"); ax[1].set_ylabel("P(at least one false alarm)"); ax[1].legend()
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
