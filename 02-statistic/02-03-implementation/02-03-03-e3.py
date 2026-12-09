"""Gaussian case study 3: averaging noisy sensor readings (standard error and the CLT).

Theory: ../02-01-theory/02-01-03-gaussian-distribution.md
Worked by hand (read first): ../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e3.md
A thermometer reads the true 25.0 degC plus noise with sigma = 0.5 degC.
The average of n readings has mean 25.0 and variance sigma^2 / n. Even averages of non-Gaussian
noise become Gaussian (Central Limit Theorem).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

true_temp, sigma = 25.0, 0.5
rng = np.random.default_rng(2)
trials = 20_000                       # how many times we repeat "take n readings and average"

# 1. Var(mean of n) = sigma^2 / n: check by simulation
print(" n   mean of averages   var of averages   sigma^2/n")
fig, axes = plt.subplots(1, 4, figsize=(14, 3), sharex=True)
for ax, n in zip(axes, (1, 4, 16, 64)):
    readings = rng.normal(true_temp, sigma, size=(trials, n))
    avg = readings.mean(axis=1)
    print(f"{n:2d}   {avg.mean():16.4f}   {avg.var(ddof=1):15.5f}   {sigma**2 / n:9.5f}")
    ax.hist(avg, bins=60, density=True, alpha=0.6)
    ax.set_title(f"average of {n} readings")
    ax.set_xlabel("degC")

# 2. How many readings for a 95% margin of +/- 0.1 degC?  1.96 * sigma / sqrt(n) <= 0.1
z = stats.norm.ppf(0.975)
n_needed = int(np.ceil((z * sigma / 0.1) ** 2))
print(f"readings needed for +/-0.1 degC at 95%: {n_needed}")

# 3. CLT: noise that is NOT Gaussian (uniform on [-0.866, 0.866], same sigma 0.5)
half = sigma * np.sqrt(3)             # uniform on [-a, a] has variance a^2 / 3
for n in (1, 30):
    noise = rng.uniform(-half, half, size=(trials, n)).mean(axis=1)
    within = np.mean(np.abs(noise) < 1.96 * sigma / np.sqrt(n))
    print(f"uniform noise, n = {n:2d}: var {noise.var(ddof=1):.5f} (sigma^2/n {sigma**2 / n:.5f}), "
          f"share within 1.96 SE = {within:.3f} (Gaussian: 0.950)")

out = Path(__file__).with_suffix(".png")
fig.tight_layout()
fig.savefig(out, dpi=120)
print("plot saved to", out.name)
