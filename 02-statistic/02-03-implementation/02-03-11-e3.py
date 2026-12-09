"""ANOVA case study 3: four couriers, then which pairs differ? (Tukey's HSD)

Theory: ../02-01-theory/02-01-11-anova.md
Worked by hand (read first): ../02-01-theory/02-01-11-anova-examples/02-01-11-e3.md
30 delivery times per courier. One-way ANOVA says whether any mean differs; Tukey's HSD then
compares every pair while keeping the overall false-alarm rate at 5%.
Data: data/02-03-11-e3-couriers.csv (parcel_id, courier, hours)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-11-e3-couriers.csv")
print(df.head(), "\n")
order = ["North", "East", "South", "West"]
summary = df.groupby("courier").hours.agg(["count", "mean", "std"]).loc[order]
print(summary.round(3), "\n")
groups = [df.hours[df.courier == c].to_numpy() for c in order]

# 1. ANOVA
grand = df.hours.mean()
ssb = sum(len(g) * (g.mean() - grand) ** 2 for g in groups)
ssw = sum(((g - g.mean()) ** 2).sum() for g in groups)
dfb, dfw = len(groups) - 1, len(df) - len(groups)
F = (ssb / dfb) / (ssw / dfw)
print(f"SSB = {ssb:.2f} (df {dfb}), SSW = {ssw:.2f} (df {dfw}), F = {F:.3f}")
res = stats.f_oneway(*groups)
print(f"stats.f_oneway: F = {res.statistic:.3f}, p = {res.pvalue:.2e}")
print(f"equal variances? Levene p = {stats.levene(*groups).pvalue:.3f}")

# 2. Post-hoc: Tukey's honestly significant difference
tk = stats.tukey_hsd(*groups)
ci = tk.confidence_interval(0.95)
print("\nTukey HSD (difference = row - column)")
print("pair             diff     95% CI              p")
for i in range(4):
    for j in range(i + 1, 4):
        flag = "*" if tk.pvalue[i, j] < 0.05 else " "
        print(f"{order[i]:>5} - {order[j]:<5}  {tk.statistic[i, j]:6.2f}   [{ci.low[i, j]:6.2f}, {ci.high[i, j]:6.2f}]   {tk.pvalue[i, j]:.4f} {flag}")

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
sns.boxplot(data=df, x="courier", y="hours", order=order, color="#c6dbef", ax=ax[0])
sns.stripplot(data=df, x="courier", y="hours", order=order, color="k", size=3, ax=ax[0])
ax[0].set_title(f"ANOVA F = {res.statistic:.1f}, p = {res.pvalue:.1e}")
lab, d, lo, hi = [], [], [], []
for i in range(4):
    for j in range(i + 1, 4):
        lab.append(f"{order[i]}-{order[j]}"); d.append(tk.statistic[i, j]); lo.append(ci.low[i, j]); hi.append(ci.high[i, j])
y = np.arange(len(lab))
ax[1].errorbar(d, y, xerr=[np.array(d) - lo, np.array(hi) - d], fmt="o", capsize=4)
ax[1].axvline(0, c="k", ls=":"); ax[1].set_yticks(y, lab); ax[1].set_xlabel("difference in mean hours")
ax[1].set_title("Tukey 95% intervals: those not crossing 0 differ")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
