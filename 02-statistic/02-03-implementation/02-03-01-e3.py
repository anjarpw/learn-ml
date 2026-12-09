"""Bayes case study 3: which machine made the defective part? (and learning from repeated evidence)

Theory: ../02-01-theory/02-01-01-bayes-theorem.md
Worked by hand (read first): ../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e3.md
Three machines make 50%, 30% and 20% of the parts, with defect rates 1%, 2% and 5%.
Part 1: a part is defective. Which machine most likely made it?
Part 2: a box from ONE unknown machine. We inspect parts one by one and update after each,
the posterior after every part becoming the prior for the next.
Data: generated in the script (20,000-part production log, seed 42), and data/02-03-01-e3-box.csv (part_no, defective)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

# 0. The data: last month's production log (which machine, defective or not)
# 20,000 rows, so the data are generated here (seed 42 makes them the same on every run):
# A made 10,000 parts (100 defective), B 6,000 (120), C 4,000 (200)
rng = np.random.default_rng(42)
parts = []
for m, n, bad in (("A", 10_000, 100), ("B", 6_000, 120), ("C", 4_000, 200)):
    parts.append(pd.DataFrame({"machine": m, "defective": rng.permutation(np.r_[np.ones(bad, int), np.zeros(n - bad, int)])}))
log = pd.concat(parts).sample(frac=1, random_state=42).reset_index(drop=True)
log.insert(0, "part_id", np.arange(1, len(log) + 1))
print(log.head(), "\n")
print(pd.crosstab(log.machine, log.defective, margins=True), "\n")
machines = ["A", "B", "C"]
prior = log.machine.value_counts(normalize=True)[machines].to_numpy()   # share of production
defect = log.groupby("machine").defective.mean()[machines].to_numpy()   # P(defective | machine)
print("share of production:", prior, " defect rates:", defect)

# Part 1: one defective part
joint = prior * defect                          # P(machine and defective)
p_def = joint.sum()                             # law of total probability
post = joint / p_def
print(f"P(defective) = {' + '.join(f'{j:.3f}' for j in joint)} = {p_def:.3f}")
for m, pr, j, po in zip(machines, prior, joint, post):
    print(f"machine {m}: prior {pr:.2f}, P(def and {m}) {j:.3f}, P({m} | defective) = {po:.4f}")

bad = log[log.defective == 1]
print("data, share of defective parts per machine:", ", ".join(f"{m} {np.mean(bad.machine == m):.4f}" for m in machines))

# Part 2: a box of 40 parts from one unknown machine, inspected in order
parts = pd.read_csv(DATA / "02-03-01-e3-box.csv").defective.to_numpy().astype(bool)
print("\ndefective parts in the box:", (np.flatnonzero(parts) + 1).tolist())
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
