"""EDA case study 2: conduct hypothesis tests on the student dataset.

Theory: ../02-01-theory/02-01-14-eda.md
Worked by hand (read first): ../02-01-theory/02-01-14-eda-examples/02-01-14-e2.md
The EDA in e1 suggested differences. Now test them, each with the right test and alpha = 0.05:
  1. score, method A vs B          -> Welch two-sample t-test
  2. score across schools X, Y, Z  -> one-way ANOVA, then Tukey HSD
  3. passed vs method              -> chi-square test of independence
  4. study_hours vs score          -> Pearson correlation test (and Spearman)
  5. sleep_hours vs score          -> Pearson correlation test
Data: data/02-03-14-students.csv, cleaned as in e1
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
ALPHA = 0.05
def load_clean():
    """The cleaning decided in e1: the impossible study_hours (99) becomes missing,
    then missing numbers are filled with the column median."""
    df = pd.read_csv(DATA / "02-03-14-students.csv")
    df.loc[df.study_hours > 24, "study_hours"] = np.nan
    for col in ["study_hours", "sleep_hours", "attendance_pct"]:
        df[col] = df[col].fillna(df[col].median())
    return df


df = load_clean()
print(f"{len(df)} students after cleaning\n")
results = []

# 1. Method A vs B
a, b = df.score[df.method == "A"], df.score[df.method == "B"]
t = stats.ttest_ind(b, a, equal_var=False)
print(f"1. score: method A mean {a.mean():.2f} (n {len(a)}), B mean {b.mean():.2f} (n {len(b)})")
lo, hi = t.confidence_interval(0.95)
print(f"   Welch t = {t.statistic:.3f}, df = {t.df:.1f}, p = {t.pvalue:.4f}, 95% CI for B - A [{lo:.2f}, {hi:.2f}]")
results.append(("score: method B vs A", "Welch t-test", t.pvalue))

# 2. Schools
groups = [df.score[df.school == s] for s in ["X", "Y", "Z"]]
f = stats.f_oneway(*groups)
print(f"\n2. score by school: means X {groups[0].mean():.2f}, Y {groups[1].mean():.2f}, Z {groups[2].mean():.2f}")
print(f"   ANOVA F = {f.statistic:.3f}, p = {f.pvalue:.4f}")
tk = stats.tukey_hsd(*groups)
for i, j in [(0, 1), (0, 2), (1, 2)]:
    print(f"   Tukey {'XYZ'[i]} - {'XYZ'[j]}: diff {tk.statistic[i, j]:6.2f}, p = {tk.pvalue[i, j]:.4f}")
results.append(("score: school X / Y / Z", "one-way ANOVA", f.pvalue))

# 3. Passed vs method
table = pd.crosstab(df.method, df.passed)
chi2, p, dof, _ = stats.chi2_contingency(table)
print(f"\n3. passed by method:\n{table}\n   pass rates {df.groupby('method').passed.mean().round(3).to_dict()}")
print(f"   chi-square = {chi2:.3f}, dof = {dof}, p = {p:.4f}")
results.append(("passed vs method", "chi-square independence", p))

# 4 and 5. Correlations
for col in ["study_hours", "sleep_hours"]:
    r = stats.pearsonr(df[col], df.score)
    rho = stats.spearmanr(df[col], df.score)
    print(f"\n{'4' if col == 'study_hours' else '5'}. {col} vs score: Pearson r = {r.statistic:.3f} (p = {r.pvalue:.1e}),"
          f" Spearman rho = {rho.statistic:.3f}")
    results.append((f"{col} vs score", "Pearson correlation", r.pvalue))

print("\nsummary (alpha = 0.05)")
print(f"{'question':<26} {'test':<24} {'p-value':>10}  decision")
for q, test, p in results:
    print(f"{q:<26} {test:<24} {p:10.2e}  {'reject H0' if p < ALPHA else 'do not reject H0'}")
print(f"\n{len(results)} tests: Bonferroni threshold {ALPHA / len(results):.3f}; decisions that change:",
      [q for q, _, p in results if (p < ALPHA) != (p < ALPHA / len(results))] or "none")

fig, ax = plt.subplots(1, 3, figsize=(15, 4))
sns.boxplot(data=df, x="method", y="score", order=["A", "B"], ax=ax[0]); ax[0].set_title(f"t-test p = {t.pvalue:.3f}")
sns.pointplot(data=df, x="school", y="score", order=["X", "Y", "Z"], errorbar=("ci", 95), ax=ax[1])
ax[1].set_title(f"school means with 95% CI, ANOVA p = {f.pvalue:.3f}")
sns.regplot(data=df, x="study_hours", y="score", scatter_kws={"s": 8}, ax=ax[2])
ax[2].set_title(f"r = {stats.pearsonr(df.study_hours, df.score).statistic:.2f}")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=110, bbox_inches="tight")
print("plot saved to", out.name)
