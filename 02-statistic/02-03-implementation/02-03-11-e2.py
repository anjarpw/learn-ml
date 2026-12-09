"""ANOVA case study 2: why not just run three t-tests? (the multiple-comparisons problem)

Theory: ../02-01-theory/02-01-11-anova.md
Worked by hand (read first): ../02-01-theory/02-01-11-anova-examples/02-01-11-e2.md
10,000 experiments, each with three groups of 10 drawn from the SAME distribution (H0 true).
Pairwise t-tests (A-B, A-C, B-C) at alpha = 0.05 raise a false alarm far more often than 5%;
one ANOVA F-test keeps the rate at 5%; Bonferroni (alpha / 3 per test) also controls it.
Data: 10,000 experiments x 3 groups x 10 values, generated in the script (seed 42)
"""
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

# 300,000 values, so the data are generated here (seed 42 makes them the same on every run):
rng = np.random.default_rng(42)
runs, k, n = 10_000, 3, 10
X = rng.normal(50, 10, size=(runs, k, n))          # every group: N(50, 10^2), so H0 is true
print("first experiment, group means:", X[0].mean(axis=1).round(2))

pairs = list(combinations(range(k), 2))
p_pairs = np.column_stack([stats.ttest_ind(X[:, i], X[:, j], axis=1).pvalue for i, j in pairs])
p_anova = stats.f_oneway(X[:, 0], X[:, 1], X[:, 2], axis=1).pvalue
alpha = 0.05
print(f"\nany of the 3 t-tests p < 0.05      : {np.mean((p_pairs < alpha).any(axis=1)):.4f}")
print(f"  formula if the tests were independent: 1 - 0.95^3 = {1 - 0.95 ** 3:.4f} (they share groups, so a bit less)")
print(f"Bonferroni: any t-test p < 0.05 / 3 : {np.mean((p_pairs < alpha / 3).any(axis=1)):.4f}")
print(f"one ANOVA F-test p < 0.05           : {np.mean(p_anova < alpha):.4f}")

# With more groups the problem grows quickly
print("\ngroups  pairs  P(false alarm) with pairwise t-tests   with ANOVA")
for kk in (2, 3, 4, 5, 6):
    Y = rng.normal(50, 10, size=(4_000, kk, n))
    pp = np.column_stack([stats.ttest_ind(Y[:, i], Y[:, j], axis=1).pvalue for i, j in combinations(range(kk), 2)])
    pa = stats.f_oneway(*[Y[:, i] for i in range(kk)], axis=1).pvalue
    print(f"  {kk}      {pp.shape[1]:2d}     {np.mean((pp < alpha).any(axis=1)):.3f}                                 {np.mean(pa < alpha):.3f}")

labels = ["3 t-tests", "Bonferroni", "ANOVA"]
vals = [np.mean((p_pairs < alpha).any(axis=1)), np.mean((p_pairs < alpha / 3).any(axis=1)), np.mean(p_anova < alpha)]
plt.bar(labels, vals, color=["#d6604d", "#9ecae1", "#9ecae1"])
plt.axhline(0.05, c="k", ls="--", label="intended 5%")
for i, v in enumerate(vals):
    plt.text(i, v + 0.003, f"{v:.3f}", ha="center")
plt.ylabel("share of experiments with a false alarm"); plt.legend()
plt.title("three groups, no real difference: pairwise t-tests over-report")
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
