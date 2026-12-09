"""Expectation case study 3: the rules for sums, scaling and averages.

Theory: ../02-01-theory/02-01-02-expectation.md
Worked by hand (read first): ../02-01-theory/02-01-02-expectation-examples/02-01-02-e3.md
Two dice (enumerate all 36 outcomes), a temperature conversion F = 1.8 C + 32,
and the average of n dice: E stays, Var shrinks like 1/n.
"""
from itertools import product
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

die = np.arange(1, 7)
m1 = die.mean()
v1 = np.mean((die - m1) ** 2)
print(f"one die: E = {m1}, Var = {v1:.4f} (35/12 = {35 / 12:.4f})")

# 1. Two dice: list all 36 equally likely outcomes
pairs = np.array(list(product(die, die)))
s = pairs.sum(axis=1)
print(f"sum of two dice: E = {s.mean():.4f} (= 3.5 + 3.5), Var = {s.var():.4f} (= 2 x {v1:.4f} = {2 * v1:.4f})")
values, counts = np.unique(s, return_counts=True)
print("P(sum = k):", " ".join(f"{k}:{c}/36" for k, c in zip(values, counts)))
prod = pairs[:, 0] * pairs[:, 1]
print(f"E[X1 X2] = {prod.mean():.4f} = E[X1] E[X2] = {m1 * m1:.4f}  (independent)")
d = pairs[:, 0] - pairs[:, 1]
print(f"difference X1 - X2: E = {d.mean():.4f}, Var = {d.var():.4f} (variances ADD, also for a difference)")

# 2. Not independent: X + X (the same die counted twice)
print(f"X + X = 2X: Var = 4 x {v1:.4f} = {4 * v1:.4f}, not 2 x Var")

# 3. Temperature: C has mean 20, sd 5. F = 1.8 C + 32
rng = np.random.default_rng(17)
C = rng.normal(20, 5, 200_000)
F = 1.8 * C + 32
print(f"F = 1.8 C + 32: formula mean {1.8 * 20 + 32:.1f}, sd {1.8 * 5:.1f}; simulated mean {F.mean():.2f}, sd {F.std(ddof=1):.2f}")

# 4. Averages of n dice
print(" n   E[avg]   Var(avg) simulated   35/12/n")
fig, ax = plt.subplots()
for n in (1, 2, 10, 50):
    avg = rng.integers(1, 7, size=(100_000, n)).mean(axis=1)
    print(f"{n:2d}   {avg.mean():.4f}   {avg.var(ddof=1):18.5f}   {v1 / n:.5f}")
    ax.hist(avg, bins=np.linspace(1, 6, 101), density=True, histtype="step", lw=1.5, label=f"average of {n}")
ax.axvline(3.5, c="k", ls="--", lw=1)
ax.set_xlabel("average of n dice"); ax.set_ylabel("density"); ax.legend()
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
