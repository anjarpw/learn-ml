"""Gaussian case study 2: quality control of bolt diameters.

Theory: ../02-01-theory/02-01-03-gaussian-distribution.md
Worked by hand (read first): ../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e2.md
A machine makes bolts with diameter N(10.00, 0.02^2) mm. The spec is 10.00 +/- 0.05 mm.
How many bolts are scrapped, what does a drift of the mean do, and how precise must the machine be?
Data: data/02-03-03-e2-bolts.csv (bolt_id, diameter_mm)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

# 0. The data: 500 bolts measured with a micrometer
df = pd.read_csv(DATA / "02-03-03-e2-bolts.csv")
print(df.head(), "\n")
d = df.diameter_mm.to_numpy()
print(f"sample mean {d.mean():.4f} mm, sample sd {d.std(ddof=1):.4f} mm -> model N(10.00, 0.02^2)")
mu, sigma = 10.00, 0.02          # mm, the rounded estimates
low, high = 9.95, 10.05          # spec limits
cost_scrap = 0.40                # cost of one scrapped bolt

def scrap_rate(mean, sd):
    d = stats.norm(mean, sd)
    return d.cdf(low) + d.sf(high)   # area below low + area above high

# 1. Scrap rate with the machine centred. z = 0.05 / 0.02 = 2.5 on each side
p = scrap_rate(mu, sigma)
print(f"z of the limits = {(high - mu) / sigma:.1f}")
print(f"scrap rate (centred)    = {p:.4%}")
# The number scrapped in a batch of 10,000 is Binomial(10000, p): mean n p, variance n p (1 - p)
n = 10_000
print(f"expected scrapped per {n:,}: {n * p:.1f} +/- {np.sqrt(n * p * (1 - p)):.1f}")
print(f"expected scrap cost per {n:,}: {n * p * cost_scrap:.2f}")

# 2. The machine drifts: the mean moves to 10.02 mm, sigma unchanged
p_drift = scrap_rate(10.02, sigma)
print(f"scrap rate (mean 10.02) = {p_drift:.4%}  ({p_drift / p:.1f}x worse)")

# 3. How small must sigma be for at most 0.1% scrap (centred)? Need z = Phi^-1(1 - 0.0005)
z_needed = stats.norm.ppf(1 - 0.001 / 2)
sigma_needed = (high - mu) / z_needed
print(f"for 0.1% scrap: z = {z_needed:.3f}, sigma <= {sigma_needed:.4f} mm")

# 4. Compare with the 500 measured bolts
out_of_spec = (d < low) | (d > high)
print(f"measured bolts out of spec: {out_of_spec.sum()} of {len(d)} = {out_of_spec.mean():.2%} "
      f"(model expects {len(d) * p:.1f} +/- {np.sqrt(len(d) * p * (1 - p)):.1f})")

# 5. Plot both machines against the spec limits
grid = np.linspace(9.90, 10.12, 500)
plt.hist(d, bins=30, density=True, alpha=0.3, color="tab:blue", label="500 measured bolts")
plt.plot(grid, stats.norm.pdf(grid, mu, sigma), label="centred, mean 10.00")
plt.plot(grid, stats.norm.pdf(grid, 10.02, sigma), label="drifted, mean 10.02")
for lim in (low, high):
    plt.axvline(lim, c="r", ls="--", lw=1)
plt.xlabel("diameter (mm)"); plt.ylabel("density"); plt.title("red lines: spec limits"); plt.legend()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
