"""Supplementary s1: generating random data from different distributions.

Not paired with a theory page. It shows how the datasets in the case studies are made:
one seeded generator, np.random.default_rng(42), draws samples from eight distributions.
For each one the script
  1. checks the sample mean and variance against the formulas (from scipy.stats),
  2. prints a summary table: mean, variance, sd, median, mode, min/max, percentiles, IQR,
     skewness, excess kurtosis (each next to its theoretical value) and 90/95/99% confidence
     intervals for the mean,
  3. draws a histogram on top of the theoretical pdf / pmf,
  4. saves the first 1,000 draws of every distribution to a CSV file.
Theory: ../02-01-theory/README.md   Library reference: ../02-02-lib/README.md (section 2)
Output: 02-03-s1-random-data.png and data/02-03-s1-random-data.csv
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")                       # save the plot to a file, no window
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).parent
N = 100_000                                 # draws per distribution

# 1. ONE generator with a seed: same seed -> same numbers on every run and every computer
rng = np.random.default_rng(42)

# 2. Each entry: column name, the draws, the matching scipy.stats object, discrete or not.
#    Watch the parameter names: NumPy and SciPy do not always use the same ones.
dists = [
    # Gaussian: NumPy (loc = mean, scale = sd)  ->  stats.norm(loc, scale)
    ("normal_170_10",   rng.normal(170, 10, N),       stats.norm(170, 10),            False),
    # Uniform on [0, 10): NumPy (low, high)     ->  stats.uniform(loc=low, scale=high - low)
    ("uniform_0_10",    rng.uniform(0, 10, N),        stats.uniform(0, 10),           False),
    # Exponential with mean 5: NumPy (scale = mean = 1/rate) -> stats.expon(scale=5)
    ("exponential_5",   rng.exponential(5, N),        stats.expon(scale=5),           False),
    # Log-normal: NumPy (mean and sd OF THE LOG)  ->  stats.lognorm(s=sd, scale=e^mean)
    ("lognormal_300",   rng.lognormal(np.log(300), 0.6, N), stats.lognorm(0.6, scale=300), False),
    # Bernoulli = Binomial with n = 1: one yes/no trial with p = 0.3
    ("bernoulli_0.3",   rng.binomial(1, 0.3, N),      stats.bernoulli(0.3),           True),
    # Binomial: NumPy (n, p)                     ->  stats.binom(n, p)
    ("binomial_10_0.2", rng.binomial(10, 0.2, N),     stats.binom(10, 0.2),           True),
    # Poisson: NumPy (lam)                       ->  stats.poisson(mu=lam)
    ("poisson_4",       rng.poisson(4, N),            stats.poisson(4),               True),
    # Student t with 5 degrees of freedom (heavy tails)
    ("student_t_5",     rng.standard_t(5, N),         stats.t(5),                     False),
]

# 3. Quick overview: sample mean and variance against the formulas
print(f"{N:,} draws each, seed 42\n")
print(f"{'distribution':<16} {'mean':>9} {'formula':>9} {'var':>10} {'formula':>10}")
for name, x, d, _ in dists:
    print(f"{name:<16} {x.mean():9.3f} {d.mean():9.3f} {x.var(ddof=1):10.3f} {d.var():10.3f}")

# 4. Full summary per distribution: every statistic next to its theoretical value
Q = [5, 25, 50, 75, 95]


def summary(x, d, discrete):
    """Rows of (statistic, sample value, theoretical value or None)."""
    n = len(x)
    p = np.percentile(x, Q)
    skew_th, kurt_th = (float(v) for v in d.stats(moments="sk"))
    rows = [
        ("mean", x.mean(), d.mean()),
        ("variance", x.var(ddof=1), d.var()),
        ("standard deviation", x.std(ddof=1), d.std()),
        ("median", np.median(x), d.median()),
    ]
    if discrete:
        values, counts = np.unique(x, return_counts=True)
        k = np.arange(d.support()[0], min(d.support()[1], 200) + 1)   # possible values (cut the infinite tail)
        rows.append(("mode (most common value)", values[counts.argmax()], k[d.pmf(k).argmax()]))
    lo, hi = d.support()
    rows += [("minimum", x.min(), lo), ("maximum", x.max(), hi)]
    rows += [(f"percentile {q}", v, d.ppf(q / 100)) for q, v in zip(Q, p)]
    rows.append(("IQR (P75 - P25)", p[3] - p[1], d.ppf(0.75) - d.ppf(0.25)))
    rows.append(("skewness", stats.skew(x), skew_th))
    rows.append(("excess kurtosis", stats.kurtosis(x), kurt_th))
    return rows


def mean_cis(x, levels=(0.90, 0.95, 0.99)):
    """Confidence intervals for the mean: x-bar +/- t * s / sqrt(n)."""
    n, m, se = len(x), x.mean(), x.std(ddof=1) / np.sqrt(len(x))
    return [(lv, stats.t.ppf((1 + lv) / 2, n - 1), m - stats.t.ppf((1 + lv) / 2, n - 1) * se,
             m + stats.t.ppf((1 + lv) / 2, n - 1) * se) for lv in levels], se


def fmt(v):
    if v is None:
        return "-"
    if np.isinf(v):
        return "inf" if v > 0 else "-inf"
    return f"{v:,.4f}" if abs(v) < 1e5 else f"{v:,.1f}"


for name, x, d, discrete in dists:
    print(f"\n=== {name} ({'discrete' if discrete else 'continuous'}, n = {len(x):,}) ===")
    print(f"{'statistic':<26} {'sample':>14} {'theory':>14}")
    for stat, s, t in summary(x, d, discrete):
        print(f"{stat:<26} {fmt(s):>14} {fmt(t):>14}")
    cis, se = mean_cis(x)
    print(f"confidence intervals for the mean (SE = s / sqrt(n) = {se:.4f}, true mean {d.mean():.4f}):")
    for lv, t, lo, hi in cis:
        inside = "contains" if lo <= d.mean() <= hi else "MISSES"
        print(f"  {lv:.0%}: t = {t:.3f}, [{fmt(lo)}, {fmt(hi)}], width {hi - lo:.4f}, {inside} the true mean")

# 5. The CI width depends on n: the same 95% interval from only the first 100 draws of the normal column
small = dists[0][1][:100]
(_, _, lo95, hi95), = [c for c in mean_cis(small)[0] if c[0] == 0.95]
(_, _, lo_all, hi_all), = [c for c in mean_cis(dists[0][1])[0] if c[0] == 0.95]
print(f"\nnormal_170_10, first 100 draws only: 95% CI [{lo95:.2f}, {hi95:.2f}], width {hi95 - lo95:.2f}, "
      f"{(hi95 - lo95) / (hi_all - lo_all):.1f}x wider than with all 100,000 draws "
      f"(expected about sqrt(1000) = 31.6x; the small sample's own sd moves it)")

# 6. Repeatability: a new generator with the same seed gives the same first draws
again = np.random.default_rng(42).normal(170, 10, 3)
print("\nfirst 3 normal draws:", np.round(dists[0][1][:3], 3), " again with seed 42:", np.round(again, 3))
print("different seed (7)  :", np.round(np.random.default_rng(7).normal(170, 10, 3), 3))

# 7. Histograms over the theoretical curves
fig, axes = plt.subplots(2, 4, figsize=(16, 7))
for ax, (name, x, d, discrete) in zip(axes.flat, dists):
    if discrete:
        k = np.arange(x.min(), x.max() + 1)
        ax.bar(k, np.bincount(x, minlength=k.max() + 1)[k] / N, color="#9ecae1", label="sample share")
        ax.plot(k, d.pmf(k), "o", c="#d6604d", label="pmf")
    else:
        lo, hi = np.percentile(x, [0.5, 99.5])
        ax.hist(x, bins=60, range=(lo, hi), density=True, color="#9ecae1", label="sample")
        g = np.linspace(lo, hi, 300)
        ax.plot(g, d.pdf(g), c="#d6604d", lw=2, label="pdf")
    ax.set_title(name)
    ax.legend(fontsize=8)
fig.suptitle("Seeded random draws (default_rng(42)) against the theoretical pdf / pmf")
fig.tight_layout()
fig.savefig(HERE / "02-03-s1-random-data.png", dpi=110)

# 8. Save to CSV: one column per distribution, first 1,000 draws (bigger files: keep the seed instead)
out = pd.DataFrame({name: x[:1000] for name, x, _, _ in dists})
out.insert(0, "row", np.arange(1, 1001))
out = out.round(4)
out.to_csv(HERE / "data" / "02-03-s1-random-data.csv", index=False)
print("\nsaved data/02-03-s1-random-data.csv:", out.shape[0], "rows x", out.shape[1], "columns")
print(out.head(3).to_string(index=False))

# 9. Read it back: what a case-study script does with a CSV
back = pd.read_csv(HERE / "data" / "02-03-s1-random-data.csv")
print("read back, mean of poisson_4 over 1,000 rows:", round(back.poisson_4.mean(), 3))
print("plot saved to 02-03-s1-random-data.png")
