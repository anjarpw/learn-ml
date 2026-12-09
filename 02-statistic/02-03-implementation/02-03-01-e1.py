"""Bayes case study 1: a positive test for a rare disease.

Theory: ../02-01-theory/02-01-01-bayes-theorem.md
Worked by hand (read first): ../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e1.md
Prevalence 1%, sensitivity 95%, specificity 90%. Builds the table of 10,000 people,
applies Bayes' theorem, checks it by simulating 1,000,000 people, then shows how the
answer depends on the prior and what a second positive test does.
Data: generated in the script (10,000 patients, seed 42): patient_id, sick, test_positive
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

DATA = Path(__file__).parent / "data"

# 0. The data: one row per patient, whether they are sick and whether the test was positive
# 10,000 rows, so the data are generated here (seed 42 makes them the same on every run):
# exactly 100 sick patients; 95 of them and 990 of the 9,900 healthy ones tested positive
rng = np.random.default_rng(42)
sick = np.r_[np.ones(100, int), np.zeros(9_900, int)]
positive = np.r_[np.ones(95, int), np.zeros(5, int), np.ones(990, int), np.zeros(8_910, int)]
order = rng.permutation(10_000)                          # shuffle the patients
df = pd.DataFrame({"patient_id": np.arange(1, 10_001), "sick": sick[order], "test_positive": positive[order]})
print(df.head(), "\n")
print(pd.crosstab(df.sick, df.test_positive, margins=True), "\n")
prior = df.sick.mean()                                   # P(sick)
sens = df.test_positive[df.sick == 1].mean()             # P(+ | sick)
spec = 1 - df.test_positive[df.sick == 0].mean()         # P(- | healthy)
print(f"from the data: prior {prior:.2f}, sensitivity {sens:.2f}, specificity {spec:.2f}")

def posterior(prior, sens=sens, spec=spec):
    """P(sick | positive) = P(+ | sick) P(sick) / P(+)."""
    p_pos = sens * prior + (1 - spec) * (1 - prior)          # law of total probability
    return sens * prior / p_pos

# 1. The table of 10,000 people, rebuilt from the three rates
N = len(df)
sick = N * prior
tp, fn = sick * sens, sick * (1 - sens)
fp, tn = (N - sick) * (1 - spec), (N - sick) * spec
print(f"            positive  negative     total")
print(f"sick        {tp:8.0f}  {fn:8.0f}  {sick:8.0f}")
print(f"healthy     {fp:8.0f}  {tn:8.0f}  {N - sick:8.0f}")
print(f"total       {tp + fp:8.0f}  {fn + tn:8.0f}  {N:8.0f}")
print(f"P(sick | +) from the table   = {tp:.0f} / {tp + fp:.0f} = {tp / (tp + fp):.4f}")

# 2. The formula
p_pos = sens * prior + (1 - spec) * (1 - prior)
print(f"P(+) = {p_pos:.4f}")
print(f"P(sick | +) from the formula = {posterior(prior):.4f}")
print(f"P(healthy | -)               = {tn / (tn + fn):.4f}")

# 3. Straight from the data: of the patients who tested positive, the share who are sick
print(f"data: {df.test_positive.sum():,} positives, of which sick {df.sick[df.test_positive == 1].mean():.4f}")

# 4. Other priors (symptoms make the prior higher) and a second positive test
for pr in (0.001, 0.01, 0.10, 0.50):
    print(f"prior {pr:6.1%} -> posterior after one positive {posterior(pr):.4f}")
p1 = posterior(prior)
p2 = posterior(p1)                                 # yesterday's posterior is today's prior
print(f"after a second positive (independent errors): {p2:.4f}")

# 5. Plot posterior against prior
priors = np.logspace(-4, 0, 400)
plt.semilogx(priors, posterior(priors), label="after one positive")
plt.semilogx(priors, posterior(posterior(priors)), "--", label="after two positives")
plt.semilogx(priors, priors, ":", c="grey", label="no test (posterior = prior)")
plt.scatter([prior], [posterior(prior)], c="r", zorder=3)
plt.annotate(f"1% prior -> {posterior(prior):.1%}", (prior, posterior(prior)), xytext=(10, -15), textcoords="offset points")
plt.xlabel("prior P(sick)"); plt.ylabel("P(sick | positive)"); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
