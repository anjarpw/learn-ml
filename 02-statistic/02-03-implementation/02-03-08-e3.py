"""Hypothesis testing case study 3: type II errors and power (a filling machine).

Theory: ../02-01-theory/02-01-08-hypothesis-testing.md
Worked by hand (read first): ../02-01-theory/02-01-08-hypothesis-testing-examples/02-01-08-e3.md
Bags should hold 500 g; the machine's sd is known to be 10 g. We weigh 25 bags.
H0: mu = 500, H1: mu != 500, alpha = 0.05. The sample mean is 497.0 g, and we do not reject H0.
If the machine really fills 495 g on average, how often does a test like this miss it (type II error)?
Data: data/02-03-08-e3-bags.csv (bag_id, weight_g)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).parent / "data"

df = pd.read_csv(DATA / "02-03-08-e3-bags.csv")
print(df.head(), "\n")
w = df.weight_g.to_numpy()
mu0, sigma, n, alpha = 500, 10, len(w), 0.05
se = sigma / np.sqrt(n)

# 1. The test on this sample (z-test: sigma known)
z = (w.mean() - mu0) / se
p = 2 * stats.norm.sf(abs(z))
print(f"n = {n}, mean = {w.mean():.1f} g, SE = 10 / sqrt(25) = {se:.1f}, z = {z:.2f}, p = {p:.4f}")
print("p > 0.05 -> do not reject H0. That is NOT proof that mu = 500.\n")

# 2. Power if the true mean is 495 g
zc = stats.norm.ppf(1 - alpha / 2)
lo, hi = mu0 - zc * se, mu0 + zc * se
mu1 = 495
power = stats.norm.cdf(lo, mu1, se) + stats.norm.sf(hi, mu1, se)
print(f"reject H0 when the mean is below {lo:.2f} or above {hi:.2f}")
print(f"if mu = {mu1}: power = P(mean < {lo:.2f}) + P(mean > {hi:.2f}) = {power:.4f}")
print(f"type II error beta = 1 - power = {1 - power:.4f}")

# 3. Check by simulation: 10,000 samples of 25 bags from N(495, 10^2)
rng = np.random.default_rng(42)
means = rng.normal(mu1, sigma, size=(10_000, n)).mean(axis=1)
rej = np.abs((means - mu0) / se) > zc
print(f"simulated: rejected in {rej.mean():.4f} of samples, missed (type II) in {1 - rej.mean():.4f}")

# 4. Sample size for 90% power against a 5 g shift
zb = stats.norm.ppf(0.90)
n_need = ((zc + zb) * sigma / (mu0 - mu1)) ** 2
print(f"bags needed for 90% power: ((1.960 + {zb:.3f}) * 10 / 5)^2 = {n_need:.1f} -> {int(np.ceil(n_need))}")

# 5. Power for other true means and sample sizes
print("\ntrue mean    power n=25   power n=50   power n=100")
for m in (490, 495, 497, 499, 500):
    row = []
    for nn in (25, 50, 100):
        s = sigma / np.sqrt(nn)
        row.append(stats.norm.cdf(mu0 - zc * s, m, s) + stats.norm.sf(mu0 + zc * s, m, s))
    print(f"  {m}      " + "     ".join(f"{v:8.4f}" for v in row))

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
x = np.linspace(490, 508, 400)
ax[0].plot(x, stats.norm.pdf(x, mu0, se), "k", label="H0: mean of 25 bags if mu = 500")
ax[0].plot(x, stats.norm.pdf(x, mu1, se), "tab:red", label="truth: mu = 495")
ax[0].fill_between(x, stats.norm.pdf(x, mu1, se), where=(x > lo) & (x < hi), color="tab:red", alpha=0.3,
                   label=f"beta = {1 - power:.2f} (missed)")
for c in (lo, hi):
    ax[0].axvline(c, c="k", ls=":")
ax[0].set_xlabel("sample mean (g)"); ax[0].legend(fontsize=8); ax[0].set_title("type II error: the shaded area")
mm = np.linspace(488, 512, 200)
for nn in (25, 50, 100):
    s = sigma / np.sqrt(nn)
    ax[1].plot(mm, stats.norm.cdf(mu0 - zc * s, mm, s) + stats.norm.sf(mu0 + zc * s, mm, s), label=f"n = {nn}")
ax[1].axhline(0.05, c="gray", ls=":"); ax[1].set_xlabel("true mean (g)"); ax[1].set_ylabel("power")
ax[1].set_title("power curve: bigger n catches smaller shifts"); ax[1].legend()
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
