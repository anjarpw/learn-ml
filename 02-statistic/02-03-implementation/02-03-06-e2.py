"""Skewness and kurtosis case study 2: a right-skewed feature and the log transform.

Theory: ../02-01-theory/02-01-06-skewness-kurtosis.md
Worked by hand (read first): ../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e2.md
House prices (or incomes, page views, response times) are usually right-skewed: most are moderate,
a few are huge. That pulls the mean above the median and lets a few rows dominate a squared-error model.
Taking the log often makes the feature close to symmetric.
Data: generated in the script (20,000 houses, seed 42): house_id, price_k
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


# The data: 20,000 house prices in thousands. Their logs are close to N(log 300, 0.6^2): a log-normal
# 20,000 rows, so the data are generated here (seed 42 makes them the same on every run):
# log(price) ~ N(log 300, 0.6^2), i.e. log-normal prices with median 300 thousand
rng = np.random.default_rng(42)
df = pd.DataFrame({"house_id": np.arange(1, 20_001), "price_k": np.round(rng.lognormal(np.log(300), 0.6, 20_000), 1)})
print(df.head(), "\n")
price = df.price_k.to_numpy()
print(f"log(price): mean {np.log(price).mean():.3f} (log 300 = {np.log(300):.3f}), sd {np.log(price).std(ddof=1):.3f}")

def describe(name, x):
    print(f"{name:12s} mean {x.mean():9.2f}  median {np.median(x):9.2f}  "
          f"skew {stats.skew(x):6.3f}  excess kurtosis {stats.kurtosis(x):6.3f}")

# 1. Raw prices: mean > median, strong right skew, heavy right tail
describe("price", price)
theory = stats.lognorm(s=0.6, scale=300)
s_t, k_t = (float(v) for v in theory.stats(moments="sk"))
print(f"{'formula':12s} mean {theory.mean():9.2f}  median {theory.median():9.2f}  skew {s_t:6.3f}  excess kurtosis {k_t:6.3f}")
print(f"houses priced above the mean: {np.mean(price > price.mean()):.1%} (a symmetric shape would give 50%)")

# 2. After log: close to a Gaussian, skew and excess kurtosis near 0
log_price = np.log(price)
describe("log(price)", log_price)

# 3. Rule of thumb from the theory page
for name, s in (("price", stats.skew(price)), ("log(price)", stats.skew(log_price))):
    verdict = "roughly symmetric" if abs(s) < 0.5 else "moderately skewed" if abs(s) < 1 else "strongly skewed"
    print(f"{name}: |skew| = {abs(s):.2f} -> {verdict}")

# 4. Plot before and after
fig, axes = plt.subplots(1, 2, figsize=(12, 3.8))
axes[0].hist(price, bins=120, density=True, alpha=0.6)
axes[0].axvline(np.median(price), c="tab:green", ls="--", label=f"median {np.median(price):.0f}")
axes[0].axvline(price.mean(), c="tab:red", label=f"mean {price.mean():.0f}")
axes[0].set_xlim(0, 1500); axes[0].set_title(f"price (thousands): skew {stats.skew(price):.2f}")
axes[0].legend()
axes[1].hist(log_price, bins=80, density=True, alpha=0.6)
axes[1].axvline(np.median(log_price), c="tab:green", ls="--", label="median")
axes[1].axvline(log_price.mean(), c="tab:red", label="mean")
axes[1].set_title(f"log(price): skew {stats.skew(log_price):.2f}"); axes[1].legend()
out = Path(__file__).with_suffix(".png")
fig.tight_layout(); fig.savefig(out, dpi=120)
print("plot saved to", out.name)
