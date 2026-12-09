"""Binomial case study 2: how much does a classifier's test score bounce around?

Theory: ../02-01-theory/02-01-04-binomial-distribution.md
Worked by hand (read first): ../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e2.md
A model with true accuracy 0.85 is scored on 200 test cases. The number correct is Binomial(200, 0.85).
How lucky can it look, and can two equally good models look different?
Data: data/02-03-04-e2-test-results.csv (case_id, correct)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

# 0. The data: the model's result on each of the 200 test cases (1 = correct)
df = pd.read_csv(DATA / "02-03-04-e2-test-results.csv")
print(df.head(), "\n")
n, p = len(df), df.correct.mean()
print(f"{df.correct.sum()} of {n} correct -> accuracy {p:.2f}; assume this is the model's true accuracy")
correct = stats.binom(n, p)

# 1. Mean and variance of the count and of the accuracy (count / n)
print(f"E[correct] = n p = {n * p:.1f},  Var = n p (1-p) = {n * p * (1 - p):.2f},  sd = {np.sqrt(n * p * (1 - p)):.2f}")
print(f"accuracy: mean {p},  sd = sqrt(p (1-p) / n) = {np.sqrt(p * (1 - p) / n):.4f}")

# 2. The middle 95% of test scores for this model
lo, hi = correct.ppf(0.025), correct.ppf(0.975)
print(f"95% of test runs score between {lo:.0f} and {hi:.0f} correct ({lo / n:.1%} to {hi / n:.1%})")

# 3. Chance it looks like a 90% model (180 or more correct): exact vs Gaussian approximation
exact = correct.sf(179)                                    # P(X >= 180) = P(X > 179)
mu, sd = n * p, np.sqrt(n * p * (1 - p))
approx = stats.norm.sf((179.5 - mu) / sd)                  # continuity correction
print(f"P(at least 180 correct): exact {exact:.4f}, Gaussian approx {approx:.4f}")

# 4. Two models, both truly 85% accurate, each scored on its own 200 cases
rng = np.random.default_rng(4)
a = rng.binomial(n, p, size=100_000) / n
b = rng.binomial(n, p, size=100_000) / n
gap = np.abs(a - b)
print(f"simulated accuracy: mean {a.mean():.4f}, var {a.var(ddof=1):.6f} (formula {p * (1 - p) / n:.6f})")
print(f"two equal models differ by 3 points or more in {np.mean(gap >= 0.03 - 1e-9):.1%} of runs")

# 5. Plot the distribution of the test accuracy
k = np.arange(150, 191)
plt.bar(k / n, correct.pmf(k), width=0.8 / n, label="P(accuracy) for a true 85% model")
plt.axvspan(lo / n, hi / n, alpha=0.15, color="g", label="middle 95%")
plt.xlabel("test-set accuracy (200 cases)"); plt.ylabel("probability"); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
