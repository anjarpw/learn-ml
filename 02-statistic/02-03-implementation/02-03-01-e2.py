"""Bayes case study 2: a tiny Naive Bayes spam filter.

Theory: ../02-01-theory/02-01-01-bayes-theorem.md
Worked by hand (read first): ../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e2.md
40% of email is spam. For three words we know how often they appear in spam and in normal
email ("ham"). Naive Bayes multiplies the word likelihoods, assuming the words are independent
given the class. Checks the posterior by simulating 1,000,000 emails.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

p_spam = 0.40
words = ["free", "winner", "meeting"]
p_word_spam = np.array([0.50, 0.30, 0.05])      # P(word appears | spam)
p_word_ham = np.array([0.05, 0.01, 0.40])       # P(word appears | ham)

def posterior_spam(has):
    """has = [True/False per word]. Returns P(spam | these words) and the two likelihoods."""
    has = np.asarray(has)
    like_spam = np.prod(np.where(has, p_word_spam, 1 - p_word_spam))
    like_ham = np.prod(np.where(has, p_word_ham, 1 - p_word_ham))
    num = like_spam * p_spam
    return num / (num + like_ham * (1 - p_spam)), like_spam, like_ham

# 1. Three emails
emails = {
    "free + winner":       [True, True, False],
    "free only":           [True, False, False],
    "meeting only":        [False, False, True],
}
for name, has in emails.items():
    post, ls, lh = posterior_spam(has)
    print(f"{name:14s}: P(words|spam) = {ls:.5f}, P(words|ham) = {lh:.5f}, "
          f"likelihood ratio {ls / lh:7.2f} -> P(spam | words) = {post:.4f}")

# 2. The same in log-odds: each word adds its own evidence
prior_logodds = np.log(p_spam / (1 - p_spam))
print(f"\nprior log-odds {prior_logodds:+.3f}")
has = np.array([True, True, False])
total = prior_logodds
for w, h, ps, ph in zip(words, has, p_word_spam, p_word_ham):
    step = np.log(ps / ph) if h else np.log((1 - ps) / (1 - ph))
    total += step
    print(f"  '{w}' {'present' if h else 'absent '}: {step:+.3f} -> log-odds {total:+.3f}")
print(f"back to a probability: 1 / (1 + e^-{total:.3f}) = {1 / (1 + np.exp(-total)):.4f}")

# 3. Simulate 1,000,000 emails from this model, keep those with "free + winner", no "meeting"
rng = np.random.default_rng(13)
n = 1_000_000
is_spam = rng.random(n) < p_spam
probs = np.where(is_spam[:, None], p_word_spam, p_word_ham)
contains = rng.random((n, 3)) < probs
match = contains[:, 0] & contains[:, 1] & ~contains[:, 2]
print(f"\nsimulation: {match.sum():,} emails with free + winner, share spam {is_spam[match].mean():.4f}")

# 4. Plot: posterior for all 8 word patterns
patterns = [[bool(i & 4), bool(i & 2), bool(i & 1)] for i in range(8)]
labels = ["+".join(w for w, h in zip(words, p) if h) or "(none)" for p in patterns]
posts = [posterior_spam(p)[0] for p in patterns]
order = np.argsort(posts)
plt.barh(np.array(labels)[order], np.array(posts)[order])
plt.axvline(p_spam, c="k", ls="--", lw=1, label="prior 0.40")
plt.xlabel("P(spam | words)"); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
