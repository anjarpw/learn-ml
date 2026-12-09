"""Gaussian case study 1: adult heights N(170, 10^2).

Theory: ../02-01-theory/02-01-03-gaussian-distribution.md
Worked by hand (read first): ../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e1.md
Mean and variance from the integral definitions, probabilities as areas,
percentiles, and a simulation that checks E[X] = mu and Var(X) = sigma^2.
Data: data/02-03-03-e1-heights.csv (person_id, height_cm)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")                       # save the plot to a file, no window
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import integrate, stats

DATA = Path(__file__).parent / "data"

# 0. The data: 1,000 measured adult heights. Estimate the two Gaussian parameters from it
df = pd.read_csv(DATA / "02-03-03-e1-heights.csv")
print(df.head(), "\n")
x = df.height_cm.to_numpy()
print(f"sample mean {x.mean():.2f} cm, sample sd {x.std(ddof=1):.2f} cm -> model N(170, 10^2)")
mu, sigma = round(x.mean()), round(x.std(ddof=1))
heights = stats.norm(loc=mu, scale=sigma)

# 1. Mean and variance from the definitions: E[X] = int x f(x) dx, Var = int (x - mu)^2 f(x) dx
# Integrate over mu +/- 12 sigma: the area outside is ~1e-33, and quad over (-inf, inf)
# can miss a narrow peak far from 0 and wrongly return 0.
a, b = mu - 12 * sigma, mu + 12 * sigma
mean_int, _ = integrate.quad(lambda x: x * heights.pdf(x), a, b)
ex2_int, _ = integrate.quad(lambda x: x**2 * heights.pdf(x), a, b)
var_int, _ = integrate.quad(lambda x: (x - mu) ** 2 * heights.pdf(x), a, b)
print(f"E[X]   by integral = {mean_int:.4f}   (formula mu = {mu})")
print(f"Var(X) by integral = {var_int:.4f}   (formula sigma^2 = {sigma**2})")
print(f"E[X^2] - mu^2      = {ex2_int - mean_int**2:.4f}   (same thing, shortcut form)")

# 2. Probabilities are areas: P(a <= X <= b) = cdf(b) - cdf(a)
print(f"P(X > 185)        = {heights.sf(185):.4f}")              # sf = 1 - cdf
print(f"P(160 < X < 180)  = {heights.cdf(180) - heights.cdf(160):.4f}")
print(f"P(X > 200)        = {heights.sf(200):.5f}")

# 3. Percentiles (the inverse question): which height leaves 95% / 99% below it?
print(f"95th percentile   = {heights.ppf(0.95):.1f} cm")
print(f"a doorway 99% of people fit under: {heights.ppf(0.99):.1f} cm")

# 4. Does the model fit the data? Compare shares in the data with the model's areas
print(f"data: share taller than 185 cm {np.mean(x > 185):.4f} (model {heights.sf(185):.4f})")
print(f"sample mean = {x.mean():.3f} vs mu = {mu}")
print(f"sample var  = {x.var(ddof=1):.3f} vs sigma^2 = {sigma**2}")
for k in (1, 2, 3):
    share = np.mean(np.abs(x - mu) < k * sigma)
    print(f"share within {k} sigma: {share:.4f} (theory {heights.cdf(mu + k*sigma) - heights.cdf(mu - k*sigma):.4f})")

# 5. Plot: histogram of the simulation against the density
grid = np.linspace(130, 210, 400)
plt.hist(x, bins=40, density=True, alpha=0.5, label="1,000 measured heights")
plt.plot(grid, heights.pdf(grid), lw=2, label="N(170, 10²) density")
plt.axvline(mu, ls="--", c="k", lw=1, label="mean 170")
plt.xlabel("height (cm)"); plt.ylabel("density"); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
