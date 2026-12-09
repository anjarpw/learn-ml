"""EDA case study 1: perform exploratory data analysis on a student dataset.

Theory: ../02-01-theory/02-01-14-eda.md
Worked by hand (read first): ../02-01-theory/02-01-14-eda-examples/02-01-14-e1.md
Look before you test: size and types, summary statistics, missing values, outliers (IQR rule),
distributions and skewness, group comparisons and a correlation heatmap. Then clean the data.
e2 runs hypothesis tests and e3 fits a regression on the cleaned data.
Data: data/02-03-14-students.csv (student_id, school, method, study_hours, sleep_hours,
attendance_pct, score, passed)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy import stats

DATA = Path(__file__).parent / "data"
pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)

df = pd.read_csv(DATA / "02-03-14-students.csv")

# 1. First look: size, column types, first rows
print(f"shape: {df.shape[0]} rows x {df.shape[1]} columns")
print(df.dtypes.to_string(), "\n")
print(df.head(), "\n")

# 2. Summary statistics for numbers, counts for categories
num = ["study_hours", "sleep_hours", "attendance_pct", "score"]
print(df[num].describe().round(2), "\n")
print(df.school.value_counts().sort_index().to_string(), "\n")
print(df.method.value_counts().sort_index().to_string(), "\n")
print(f"pass rate: {df.passed.mean():.3f}\n")

# 3. Missing values
print("missing values per column:")
print(df.isna().sum()[df.isna().sum() > 0].to_string(), "\n")

# 4. Outliers with the IQR rule: below Q1 - 1.5 IQR or above Q3 + 1.5 IQR
for col in num:
    q1, q3 = df[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    out = df[(df[col] < lo) | (df[col] > hi)]
    print(f"{col:<15} Q1 {q1:6.2f}  Q3 {q3:6.2f}  IQR {iqr:5.2f}  fences [{lo:6.2f}, {hi:6.2f}]  outliers: {len(out)}"
          + (f" -> values {sorted(out[col].tolist())}" if len(out) else ""))
print("study_hours = 99 is impossible (more than 14 hours a day): a typing error, not a real outlier\n")

# 5. Clean: the impossible value becomes missing, then fill missing numbers with the column median
clean = df.copy()
clean.loc[clean.study_hours > 24, "study_hours"] = float("nan")
for col in ["study_hours", "sleep_hours", "attendance_pct"]:
    med = clean[col].median()
    print(f"fill {clean[col].isna().sum()} missing {col} with the median {med}")
    clean[col] = clean[col].fillna(med)
print(f"missing after cleaning: {int(clean.isna().sum().sum())}\n")

# 6. Shape of each distribution
for col in num:
    print(f"{col:<15} mean {clean[col].mean():6.2f}  median {clean[col].median():6.2f}  sd {clean[col].std():5.2f}"
          f"  skew {stats.skew(clean[col]):6.3f}  excess kurtosis {stats.kurtosis(clean[col]):6.3f}")

# 7. Groups: does the score differ by method or school? (e2 tests whether these differences are real)
print("\nscore by method:\n", clean.groupby("method").score.agg(["count", "mean", "std"]).round(2))
print("\nscore by school:\n", clean.groupby("school").score.agg(["count", "mean", "std"]).round(2))
print("\npass rate by method:\n", clean.groupby("method").passed.mean().round(3).to_string())

# 8. Correlations (e3 uses them to choose regression features)
corr = clean[num].corr()
print("\ncorrelation matrix:\n", corr.round(3))

fig, ax = plt.subplots(2, 2, figsize=(12, 9))
sns.histplot(clean.score, kde=True, ax=ax[0, 0]); ax[0, 0].set_title("score distribution")
sns.boxplot(data=df, y="study_hours", ax=ax[0, 1]); ax[0, 1].set_title("raw study_hours: the 99 typo sticks out")
sns.boxplot(data=clean, x="school", y="score", hue="method", order=["X", "Y", "Z"], ax=ax[1, 0])
ax[1, 0].set_title("score by school and method")
sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1, center=0, ax=ax[1, 1])
ax[1, 1].set_title("correlation heatmap")
fig.tight_layout()
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=110, bbox_inches="tight")
print("plot saved to", out.name)
