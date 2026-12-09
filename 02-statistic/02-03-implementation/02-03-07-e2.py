"""Confidence level case study 2: is model B really better than model A?

Theory: ../02-01-theory/02-01-07-confidence-level.md
Worked by hand (read first): ../02-01-theory/02-01-07-confidence-level-examples/02-01-07-e2.md
Model A gets 850 of 1,000 test cases right, model B 870 of 1,000 (a different test set).
Confidence interval for each accuracy (a binomial proportion), for the difference, and how many
test cases would make a 2-point gap convincing.
Data: generated in the script (2 x 1,000 test cases, seed 42): model, case_id, correct
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


z = stats.norm.ppf(0.975)
# The data: each model's result (1 = correct) on its own test set of 1,000 cases
# 2,000 rows, so the data are generated here (seed 42 makes them the same on every run):
# model A got 850 of its 1,000 cases right, model B 870 of its 1,000
rng = np.random.default_rng(42)
df = pd.concat([pd.DataFrame({"model": m, "case_id": np.arange(1, 1_001),
                              "correct": rng.permutation(np.r_[np.ones(k, int), np.zeros(1_000 - k, int)])})
                for m, k in (("A", 850), ("B", 870))])
print(df.head(), "\n")
print(df.groupby("model").correct.agg(["sum", "count", "mean"]), "\n")
models = {m: (int(g.correct.sum()), len(g)) for m, g in df.groupby("model")}

# 1. One interval per model: p_hat +/- z sqrt(p_hat (1 - p_hat) / n)
est = {}
for name, (k, n) in models.items():
    p = k / n
    se = np.sqrt(p * (1 - p) / n)
    est[name] = (p, se)
    print(f"model {name}: accuracy {p:.3f}, SE {se:.4f}, 95% CI [{p - z * se:.3f}, {p + z * se:.3f}]")

# 2. The difference B - A: variances add for independent test sets
d = est["B"][0] - est["A"][0]
se_d = np.sqrt(est["A"][1] ** 2 + est["B"][1] ** 2)
print(f"difference B - A = {d:.3f}, SE {se_d:.4f}, 95% CI [{d - z * se_d:.3f}, {d + z * se_d:.3f}]")
print("contains 0 -> not significant at the 5% level" if d - z * se_d < 0 < d + z * se_d else "excludes 0 -> significant")
print(f"z = {d / se_d:.2f}, two-sided p-value = {2 * stats.norm.sf(abs(d / se_d)):.3f}")

# 3. How many cases per model so that a 2-point gap has a 95% CI that just excludes 0?
pa, pb = 0.85, 0.87
n_need = z**2 * (pa * (1 - pa) + pb * (1 - pb)) / d**2
print(f"test cases needed per model: {n_need:,.0f}")

# 4. Check the coverage of the proportion interval: true accuracy 0.85, 1,000 cases, 20,000 test sets
rng = np.random.default_rng(19)
k_sim = rng.binomial(1000, 0.85, 20_000)
p_hat = k_sim / 1000
se_sim = np.sqrt(p_hat * (1 - p_hat) / 1000)
cover = np.mean((p_hat - z * se_sim <= 0.85) & (0.85 <= p_hat + z * se_sim))
print(f"simulated: mean accuracy {p_hat.mean():.4f}, var {p_hat.var(ddof=1):.6f} (p(1-p)/n {0.85 * 0.15 / 1000:.6f}), coverage {cover:.4f}")

# 5. Plot the two intervals and the difference
fig, ax = plt.subplots(figsize=(7, 3))
rows = [("model A", *est["A"]), ("model B", *est["B"]), ("B − A", d, se_d)]
for i, (lab, m, s) in enumerate(rows):
    ax.errorbar(m, i, xerr=z * s, fmt="o", capsize=6, c="tab:red" if lab == "B − A" else "tab:blue")
ax.axvline(0, c="k", lw=0.8)
ax.set_yticks(range(3), [r[0] for r in rows]); ax.invert_yaxis()
ax.set_xlabel("accuracy (and difference), with 95% confidence intervals")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
