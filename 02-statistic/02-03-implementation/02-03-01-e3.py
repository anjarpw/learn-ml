"""Bayes case study 3: which machine made the defective part? (and learning from repeated evidence)

Theory: ../02-01-theory/02-01-01-bayes-theorem.md
Worked by hand (read first): ../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e3.md
Three machines make 50%, 30% and 20% of the parts, with defect rates 1%, 2% and 5%.
Part 1: a part is defective. Which machine most likely made it?
Part 2: a box from ONE unknown machine. We inspect parts one by one and update after each,
the posterior after every part becoming the prior for the next.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

machines = ["A", "B", "C"]
prior = np.array([0.50, 0.30, 0.20])            # share of production
defect = np.array([0.01, 0.02, 0.05])           # P(defective | machine)

# Part 1: one defective part
joint = prior * defect                          # P(machine and defective)
p_def = joint.sum()                             # law of total probability
post = joint / p_def
print(f"P(defective) = {' + '.join(f'{j:.3f}' for j in joint)} = {p_def:.3f}")
for m, pr, j, po in zip(machines, prior, joint, post):
    print(f"machine {m}: prior {pr:.2f}, P(def and {m}) {j:.3f}, P({m} | defective) = {po:.4f}")

rng = np.random.default_rng(14)
n = 2_000_000
which = rng.choice(3, size=n, p=prior)
is_def = rng.random(n) < defect[which]
print("simulation:", ", ".join(f"{m} {np.mean(which[is_def] == i):.4f}" for i, m in enumerate(machines)))

# Part 2: a box of 40 parts from one unknown machine; parts 7, 18 and 22 turn out defective
parts = np.zeros(40, dtype=bool)
parts[[6, 17, 21]] = True
belief = prior.copy()
history = [belief.copy()]
for i, bad in enumerate(parts, start=1):
    like = defect if bad else 1 - defect        # P(this observation | machine)
    belief = like * belief / np.sum(like * belief)
    history.append(belief.copy())
    if bad or i == len(parts):
        print(f"after part {i:2d} ({'DEFECTIVE' if bad else 'ok'}): " + ", ".join(f"{m} {b:.3f}" for m, b in zip(machines, belief)))

# Same answer in one step, using the binomial likelihood of k defects in n parts
k, n_parts = parts.sum(), len(parts)
like = stats.binom.pmf(k, n_parts, defect)
one_step = like * prior / np.sum(like * prior)
print(f"{k} defects in {n_parts} parts, all at once: " + ", ".join(f"{m} {b:.3f}" for m, b in zip(machines, one_step)))
print("step-by-step equals all-at-once:", np.allclose(one_step, history[-1]))

# Plot the belief after each part
h = np.array(history)
for i, m in enumerate(machines):
    plt.plot(range(len(h)), h[:, i], marker=".", label=f"machine {m}")
for i in np.flatnonzero(parts):
    plt.axvline(i + 1, c="r", ls=":", lw=1)
plt.xlabel("parts inspected (red lines: defective)"); plt.ylabel("P(machine | parts so far)"); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
