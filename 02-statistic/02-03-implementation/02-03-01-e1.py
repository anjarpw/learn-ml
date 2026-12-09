"""Bayes case study 1: a positive test for a rare disease.

Theory: ../02-01-theory/02-01-01-bayes-theorem.md
Worked by hand (read first): ../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e1.md
Prevalence 1%, sensitivity 95%, specificity 90%. Builds the table of 10,000 people,
applies Bayes' theorem, checks it by simulating 1,000,000 people, then shows how the
answer depends on the prior and what a second positive test does.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

prior, sens, spec = 0.01, 0.95, 0.90

def posterior(prior, sens=sens, spec=spec):
    """P(sick | positive) = P(+ | sick) P(sick) / P(+)."""
    p_pos = sens * prior + (1 - spec) * (1 - prior)          # law of total probability
    return sens * prior / p_pos

# 1. The table of 10,000 people
N = 10_000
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

# 3. Simulate 1,000,000 people
rng = np.random.default_rng(12)
is_sick = rng.random(1_000_000) < prior
positive = np.where(is_sick, rng.random(is_sick.size) < sens, rng.random(is_sick.size) < 1 - spec)
print(f"simulation: {positive.sum():,} positives, of which sick {is_sick[positive].mean():.4f}")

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
