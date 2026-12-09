"""T-test case study 3: paired t-test (blood pressure before and after a treatment).

Theory: ../02-01-theory/02-01-09-t-tests.md
Worked by hand (read first): ../02-01-theory/02-01-09-t-tests-examples/02-01-09-e3.md
The same 8 patients are measured before and after. A paired t-test works on the differences.
Treating the two columns as independent groups (the wrong test) hides the effect.
Data: data/02-03-09-e3-blood-pressure.csv (patient_id, before, after)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-09-e3-blood-pressure.csv")
df["diff"] = df.before - df.after
print(df, "\n")
d = df["diff"].to_numpy()
n = len(d)

# 1. By hand: a one-sample t-test on the differences, H0: mean difference = 0
dbar, sd = d.mean(), d.std(ddof=1)
se = sd / np.sqrt(n)
t = dbar / se
print(f"mean difference = {dbar:.3f}, sd = {sd:.4f}, SE = {se:.4f}, t = {t:.3f}, df = {n - 1}")
print(f"two-sided p = {2 * stats.t.sf(abs(t), n - 1):.6f}")

# 2. scipy
res = stats.ttest_rel(df.before, df.after)
print(f"\nstats.ttest_rel: t = {res.statistic:.3f}, p = {res.pvalue:.6f}")
lo, hi = res.confidence_interval(0.95)
print(f"95% CI for the mean drop: [{lo:.2f}, {hi:.2f}] mmHg")
print(f"same as stats.ttest_1samp(diff, 0): p = {stats.ttest_1samp(d, 0).pvalue:.6f}")

# 3. The wrong test: ignoring the pairing
wrong = stats.ttest_ind(df.before, df.after)
print(f"\nwrong (independent groups): t = {wrong.statistic:.3f}, p = {wrong.pvalue:.4f} -> not significant!")
print(f"why: sd between patients = {df.before.std(ddof=1):.2f}, sd of the differences = {sd:.2f}")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for _, r in df.iterrows():
    ax[0].plot([0, 1], [r.before, r.after], "o-", c="tab:blue", alpha=0.7)
ax[0].set_xticks([0, 1], ["before", "after"]); ax[0].set_ylabel("systolic BP (mmHg)")
ax[0].set_title("each line is one patient: all go down")
ax[1].bar(df.patient_id, d, color="#9ecae1"); ax[1].axhline(dbar, c="tab:red", ls="--", label=f"mean drop {dbar:.2f}")
ax[1].set_xlabel("patient"); ax[1].set_ylabel("before - after"); ax[1].legend()
ax[1].set_title(f"paired t = {t:.2f}, p = {res.pvalue:.5f}")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
