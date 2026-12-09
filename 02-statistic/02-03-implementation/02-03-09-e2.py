"""T-test case study 2: two-sample t-test (teaching method A vs method B).

Theory: ../02-01-theory/02-01-09-t-tests.md
Worked by hand (read first): ../02-01-theory/02-01-09-t-tests-examples/02-01-09-e2.md
Two separate classes of 10 students; one is taught with method A, the other with method B.
Do the mean exam scores differ? Student's t-test (equal variances) and Welch's t-test.
Data: data/02-03-09-e2-exam-scores.csv (student_id, method, score)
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

df = pd.read_csv(DATA / "02-03-09-e2-exam-scores.csv")
print(df.groupby("method").score.agg(["count", "mean", "var", "std"]).round(3), "\n")
a = df.score[df.method == "A"].to_numpy()
b = df.score[df.method == "B"].to_numpy()
na, nb = len(a), len(b)

# 1. By hand, pooled variance (Student's t-test)
sp2 = ((na - 1) * a.var(ddof=1) + (nb - 1) * b.var(ddof=1)) / (na + nb - 2)
se = np.sqrt(sp2 * (1 / na + 1 / nb))
t = (b.mean() - a.mean()) / se
dfree = na + nb - 2
print(f"pooled variance = {sp2:.4f}, SE of the difference = {se:.4f}")
print(f"t = ({b.mean():.1f} - {a.mean():.1f}) / {se:.4f} = {t:.3f}, df = {dfree}, p = {2 * stats.t.sf(abs(t), dfree):.5f}")

# 2. scipy: Student (equal_var=True) and Welch (equal_var=False, the safer default)
st = stats.ttest_ind(b, a, equal_var=True)
we = stats.ttest_ind(b, a, equal_var=False)
print(f"\nstats.ttest_ind, equal_var=True : t = {st.statistic:.3f}, p = {st.pvalue:.5f}")
print(f"stats.ttest_ind, equal_var=False: t = {we.statistic:.3f}, p = {we.pvalue:.5f}, df = {we.df:.2f} (Welch)")
lo, hi = we.confidence_interval(0.95)
print(f"95% CI for mean(B) - mean(A): [{lo:.2f}, {hi:.2f}]")
print(f"effect size (Cohen's d) = difference / pooled sd = {(b.mean() - a.mean()) / np.sqrt(sp2):.2f}")
print(f"Levene test for equal variances: p = {stats.levene(a, b).pvalue:.3f}")

sns.boxplot(data=df, x="method", y="score", color="#c6dbef")
sns.stripplot(data=df, x="method", y="score", color="k", size=5)
plt.title(f"Method B scores {b.mean() - a.mean():.1f} points higher (Welch p = {we.pvalue:.4f})")
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
