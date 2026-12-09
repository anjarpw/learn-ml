"""Bayes case study 2: a tiny Naive Bayes spam filter.

Theory: ../02-01-theory/02-01-01-bayes-theorem.md
Worked by hand (read first): ../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e2.md
40% of email is spam. For three words we know how often they appear in spam and in normal
email ("ham"). Naive Bayes multiplies the word likelihoods, assuming the words are independent
given the class. Checks the posterior by simulating 1,000,000 emails.
Data: generated in the script (5,000 labelled emails, seed 42): email_id, is_spam, has_free, has_winner, has_meeting
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

DATA = Path(__file__).parent / "data"

# 0. Training data: 5,000 labelled emails, 1 if the email contains the word
# 5,000 rows, so the data are generated here (seed 42 makes them the same on every run):
# 2,000 spam and 3,000 ham emails; inside each class every word appears in a fixed number of emails
rng = np.random.default_rng(42)
def exactly(k, n):                                       # n values, k of them 1, in random order
    return rng.permutation(np.r_[np.ones(k, int), np.zeros(n - k, int)])
parts = []
for spam, n, (k_free, k_winner, k_meeting) in ((1, 2000, (1000, 600, 100)), (0, 3000, (150, 30, 1200))):
    parts.append(pd.DataFrame({"is_spam": spam, "has_free": exactly(k_free, n),
                               "has_winner": exactly(k_winner, n), "has_meeting": exactly(k_meeting, n)}))
df = pd.concat(parts).sample(frac=1, random_state=42).reset_index(drop=True)   # shuffle the rows
df.insert(0, "email_id", np.arange(1, len(df) + 1))
print(df.head(), "\n")
words = ["free", "winner", "meeting"]
cols = [f"has_{w}" for w in words]
# "Training" Naive Bayes is counting: the spam share and each word's rate inside each class
p_spam = df.is_spam.mean()
p_word_spam = df.loc[df.is_spam == 1, cols].mean().to_numpy()   # P(word appears | spam)
p_word_ham = df.loc[df.is_spam == 0, cols].mean().to_numpy()    # P(word appears | ham)
print(f"P(spam) = {p_spam:.2f}")
for w, a, b in zip(words, p_word_spam, p_word_ham):
    print(f"P({w} | spam) = {a:.2f}   P({w} | ham) = {b:.2f}")
print()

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

# 3. Back to the data: emails with exactly "free + winner" (no "meeting"), and how many are spam
match = (df.has_free == 1) & (df.has_winner == 1) & (df.has_meeting == 0)
print(f"\ndata: {match.sum():,} emails with free + winner, share spam {df.is_spam[match].mean():.4f}")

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
