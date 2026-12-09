# Libraries for Probability and Statistics

A short reference for **only the functions the [02-03 scripts](../02-03-implementation/README.md) use**: how to call each one,
its key parameters, and which scripts use it. Read the [theory](../02-01-theory/README.md) first; come here when a line of code is unclear.

Install once:

```bash
python -m pip install numpy scipy matplotlib pandas
```

Every script starts with these imports:

```python
import numpy as np                    # arrays, sums, random numbers
import pandas as pd                   # read the CSV data files, tables
from scipy import stats, integrate    # distributions, numerical integrals
import matplotlib
matplotlib.use("Agg")                 # draw into a file, open no window
import matplotlib.pyplot as plt       # plots
```

| Library | What it does here | Section |
|---------|-------------------|---------|
| NumPy | arrays, sums and averages, random simulation | [1](#1-numpy-arrays-and-summaries), [2](#2-numpy-random-numbers) |
| `scipy.stats` | ready-made distributions: pmf/pdf, cdf, tails, percentiles, mean/var/skew/kurtosis | [3](#3-scipystats-distributions), [4](#4-scipystats-describing-data) |
| `scipy.integrate` | numerical integrals, e.g. $E[X] = \int x f(x)\,dx$ | [5](#5-scipyintegratequad-integrals) |
| Matplotlib | histograms, bar charts, lines, saved as `.png` | [6](#6-matplotlib-plots) |
| Python standard library | `math.comb`, `math.factorial`, `itertools.product` | [7](#7-python-standard-library) |
| pandas | read a CSV file, count and group rows | [8](#8-pandas-reading-the-data) |

---

## 1. NumPy: arrays and summaries

```python
x = np.array([1, 2, 2, 3, 3, 3, 4, 10])      # from a list
k = np.arange(11)                             # 0, 1, ..., 10 (stop is excluded)
g = np.linspace(130, 210, 400)                # 400 evenly spaced points, both ends included

x.mean()                 # 3.5            average
np.median(x)             # 3.0
x.var()                  # 6.75           divides by n (population, as in E[(X-mu)^2])
x.var(ddof=1)            # 7.714          divides by n - 1 (sample variance s^2)
x.std(ddof=1)            # sample standard deviation s
np.sum(k * pmf)          # E[X] = sum of x p(x), when pmf holds P(X = k)
```

| Function | Key parameters | Note | Used in |
|----------|----------------|------|---------|
| `x.mean()`, `x.var()`, `x.std()` | `axis=1`: one result per row; `ddof=1`: divide by $n-1$ | `ddof=1` for a **sample**, default 0 for a whole distribution | almost all; `ddof` in [03-e1](../02-03-implementation/02-03-03-e1.py), [04-e1](../02-03-implementation/02-03-04-e1.py), [05-e1](../02-03-implementation/02-03-05-e1.py), [07-e3](../02-03-implementation/02-03-07-e3.py) |
| `np.sum(a)`, `np.prod(a)` | `axis` | sums and products of all entries | [02-e1](../02-03-implementation/02-03-02-e1.py), [04-e1](../02-03-implementation/02-03-04-e1.py), [01-e2](../02-03-implementation/02-03-01-e2.py) |
| `np.median(a)` | | middle value | [06-e1](../02-03-implementation/02-03-06-e1.py), [06-e2](../02-03-implementation/02-03-06-e2.py) |
| `np.sqrt`, `np.exp`, `np.log`, `np.abs` | | elementwise | many |
| `np.where(cond, a, b)` | | pick `a` where `cond` is true, else `b` | [01-e2](../02-03-implementation/02-03-01-e2.py) |
| `np.maximum(a, 0)` | | elementwise max, e.g. passengers bumped $\max(X - 100, 0)$ | [04-e3](../02-03-implementation/02-03-04-e3.py) |
| `np.bincount(counts, minlength=n)` | `minlength`: length of the result | how many times each count 0, 1, 2, ... appears | [04-e1](../02-03-implementation/02-03-04-e1.py), [05-e1](../02-03-implementation/02-03-05-e1.py), [05-e3](../02-03-implementation/02-03-05-e3.py) |
| `np.unique(a, return_counts=True)` | | distinct values and how often each appears | [02-e3](../02-03-implementation/02-03-02-e3.py) |
| `np.cumsum(gaps)` | | running total, e.g. arrival times from gaps | [05-e3](../02-03-implementation/02-03-05-e3.py) |
| `np.allclose(a, b)` | | equal up to rounding? | [04-e1](../02-03-implementation/02-03-04-e1.py), [01-e3](../02-03-implementation/02-03-01-e3.py) |

Boolean arrays count and filter: `np.mean(x > 185)` is the **share** above 185, `x[x > 185]` keeps only those values.

## 2. NumPy: random numbers

Make **one generator with a seed** at the top of the script; the seed makes the run repeatable.

**Where the data come from.** Small datasets (1,000 rows or fewer) are CSV files in
[`02-03-implementation/data/`](../02-03-implementation/data/README.md). Larger ones (2,000 to 20,000 rows) would make big files,
so the script **generates them** with `np.random.default_rng(42)`. Seed 42 means you get exactly the same rows, and the same
printed numbers, every time you run it:

```python
# 10,000 patients, generated instead of read (from 01-e1)
rng = np.random.default_rng(42)
sick = np.r_[np.ones(100, int), np.zeros(9_900, int)]       # np.r_ glues arrays end to end
order = rng.permutation(10_000)                              # shuffle so the sick ones are spread out
df = pd.DataFrame({"patient_id": np.arange(1, 10_001), "sick": sick[order]})
```

Generated in: [01-e1](../02-03-implementation/02-03-01-e1.py), [01-e2](../02-03-implementation/02-03-01-e2.py), [01-e3](../02-03-implementation/02-03-01-e3.py), [02-e1](../02-03-implementation/02-03-02-e1.py), [03-e3](../02-03-implementation/02-03-03-e3.py), [05-e1](../02-03-implementation/02-03-05-e1.py), [05-e3](../02-03-implementation/02-03-05-e3.py), [06-e2](../02-03-implementation/02-03-06-e2.py), [06-e3](../02-03-implementation/02-03-06-e3.py), [07-e2](../02-03-implementation/02-03-07-e2.py).
The simulations that check a result use their own generator, often with another seed.

**Supplementary:** [02-03-s1-random-data.py](../02-03-implementation/02-03-s1-random-data.py) draws from eight distributions with one seeded generator, prints a summary table for each (mean, variance, percentiles, skewness, kurtosis, 90/95/99% confidence intervals, next to the theory), plots them against their pdf / pmf and saves the draws to CSV ([section in the 02-03 README](../02-03-implementation/README.md#supplementary-s1-generating-random-data-for-different-distributions)).

```python
rng = np.random.default_rng(0)                   # same seed -> same numbers every run

rng.normal(170, 10, size=100_000)                # Gaussian: loc = mean, scale = sd (NOT variance)
rng.binomial(10, 0.2, size=100_000)              # n trials, success probability p
rng.poisson(4, size=100_000)                     # rate lambda
rng.uniform(0, 10, size=5)                       # low, high
rng.exponential(5, size=5)                       # scale = mean = 1 / rate
rng.permutation(10)                              # the numbers 0..9 in a random order (shuffles rows)
rng.standard_t(5, size=5)                        # Student t with 5 degrees of freedom (heavy tails)
rng.choice([0, 2000, 10000], size=5, p=[0.88, 0.10, 0.02])   # draw from a list with given probabilities
rng.integers(1, 7, size=(1000, 2))               # whole numbers 1..6 (high is excluded): 1000 rolls of 2 dice
```

| Function | Key parameters | Used in |
|----------|----------------|---------|
| `np.random.default_rng(seed)` | `seed`: any integer | every script |
| `rng.normal(loc, scale, size)` | mean, **standard deviation**, shape | [02-e3](../02-03-implementation/02-03-02-e3.py), [03-e3](../02-03-implementation/02-03-03-e3.py), [06-e1](../02-03-implementation/02-03-06-e1.py), [06-e3](../02-03-implementation/02-03-06-e3.py), [07-e1](../02-03-implementation/02-03-07-e1.py), [07-e3](../02-03-implementation/02-03-07-e3.py) |
| `rng.binomial(n, p, size)` | trials, probability | [04-e2](../02-03-implementation/02-03-04-e2.py), [06-e1](../02-03-implementation/02-03-06-e1.py), [07-e2](../02-03-implementation/02-03-07-e2.py) |
| `rng.poisson(lam, size)` | rate (can be an array, one rate per draw) | [05-e1](../02-03-implementation/02-03-05-e1.py), [05-e3](../02-03-implementation/02-03-05-e3.py), [06-e1](../02-03-implementation/02-03-06-e1.py) |
| `rng.uniform(low, high, size)` | interval | [02-e2](../02-03-implementation/02-03-02-e2.py), [03-e3](../02-03-implementation/02-03-03-e3.py), [06-e1](../02-03-implementation/02-03-06-e1.py) |
| `rng.exponential(scale, size)` | mean waiting time | [02-e2](../02-03-implementation/02-03-02-e2.py), [05-e3](../02-03-implementation/02-03-05-e3.py), [06-e1](../02-03-implementation/02-03-06-e1.py) |
| `rng.permutation(n)` | `n`: how many; returns 0..n-1 shuffled | [01-e1](../02-03-implementation/02-03-01-e1.py), [01-e2](../02-03-implementation/02-03-01-e2.py), [01-e3](../02-03-implementation/02-03-01-e3.py), [02-e1](../02-03-implementation/02-03-02-e1.py), [07-e2](../02-03-implementation/02-03-07-e2.py) |
| `rng.standard_t(df, size)` | degrees of freedom | [06-e3](../02-03-implementation/02-03-06-e3.py) |
| `rng.choice(a, size, p=...)` | values, probabilities, `replace=False` for no repeats | [02-e1](../02-03-implementation/02-03-02-e1.py) |
| `rng.integers(low, high, size)` | `high` excluded | [02-e3](../02-03-implementation/02-03-02-e3.py) |
| `rng.gamma`, `rng.lognormal`, `rng.laplace` | see each script | [05-e3](../02-03-implementation/02-03-05-e3.py) |

`size` can be a tuple: `size=(10_000, 100)` gives 10,000 rows of 100 samples, and `.mean(axis=1)` then gives 10,000 sample means
([03-e3](../02-03-implementation/02-03-03-e3.py), [07-e1](../02-03-implementation/02-03-07-e1.py)).

## 3. scipy.stats: distributions

Create a distribution object once, then ask it questions. The same method names work for every distribution.

```python
heights = stats.norm(loc=170, scale=10)    # Gaussian N(170, 10^2): scale is the sd
spam    = stats.binom(10, 0.2)             # Binomial(n=10, p=0.2)
tickets = stats.poisson(4)                 # Poisson(lambda=4)
t9      = stats.t(df=9)                    # Student t, 9 degrees of freedom

heights.pdf(170)        # density f(x)                 (continuous only)
spam.pmf(2)             # P(X = 2) = 0.302             (discrete only)
heights.cdf(180)        # P(X <= 180)
heights.sf(185)         # P(X > 185) = 1 - cdf = 0.0668   "survival function"
tickets.sf(6)           # P(X > 6) = P(X >= 7) for counts
heights.ppf(0.95)       # 186.4: the x with P(X <= x) = 0.95 (percentile, inverse of cdf)
stats.norm.ppf(0.975)   # 1.96: the z-value for a 95% interval
spam.mean(), spam.var(), spam.std()
spam.stats(moments="mvsk")   # mean, variance, skewness, EXCESS kurtosis
```

| Method | Answers | Used in |
|--------|---------|---------|
| `.pmf(k)` / `.pdf(x)` | $P(X = k)$ / density $f(x)$ | pmf: [04-e1](../02-03-implementation/02-03-04-e1.py), [05-e1](../02-03-implementation/02-03-05-e1.py), [01-e3](../02-03-implementation/02-03-01-e3.py); pdf: [03-e1](../02-03-implementation/02-03-03-e1.py), [07-e3](../02-03-implementation/02-03-07-e3.py) |
| `.cdf(x)` | $P(X \le x)$ | [03-e1](../02-03-implementation/02-03-03-e1.py), [03-e2](../02-03-implementation/02-03-03-e2.py), [04-e1](../02-03-implementation/02-03-04-e1.py), [05-e1](../02-03-implementation/02-03-05-e1.py), [05-e3](../02-03-implementation/02-03-05-e3.py) |
| `.sf(x)` | $P(X > x)$; for counts $P(X \ge k)$ is `.sf(k - 1)` | [03-e1](../02-03-implementation/02-03-03-e1.py), [04-e2](../02-03-implementation/02-03-04-e2.py), [05-e1](../02-03-implementation/02-03-05-e1.py), [05-e2](../02-03-implementation/02-03-05-e2.py), [07-e2](../02-03-implementation/02-03-07-e2.py) |
| `.ppf(q)` | the value at probability `q` (percentiles, z- and t-values) | [03-e1](../02-03-implementation/02-03-03-e1.py), [03-e2](../02-03-implementation/02-03-03-e2.py), [05-e1](../02-03-implementation/02-03-05-e1.py), [07-e1](../02-03-implementation/02-03-07-e1.py), [07-e3](../02-03-implementation/02-03-07-e3.py) |
| `.mean()`, `.var()`, `.median()` | the formulas, e.g. $np$, $np(1-p)$ | [06-e2](../02-03-implementation/02-03-06-e2.py), [02-e1](../02-03-implementation/02-03-02-e1.py) |
| `.stats(moments="mvsk")` | mean, variance, skewness, excess kurtosis | [06-e1](../02-03-implementation/02-03-06-e1.py), [06-e2](../02-03-implementation/02-03-06-e2.py), [06-e3](../02-03-implementation/02-03-06-e3.py) |
| `.interval(0.95, df, loc, scale)` | a central 95% range, e.g. the t interval | [07-e3](../02-03-implementation/02-03-07-e3.py) |

Methods also work without creating an object: `stats.binom.pmf(k, n, p)`, `stats.poisson.sf(6, 4)`. They accept arrays, so
`stats.binom.pmf(np.arange(11), 10, 0.2)` gives the whole table at once.

| Distribution | Call | Parameters |
|--------------|------|------------|
| Gaussian | `stats.norm(loc, scale)` | mean, sd |
| Binomial | `stats.binom(n, p)` | trials, probability |
| Poisson | `stats.poisson(mu)` | rate $\lambda$ |
| Student t | `stats.t(df, loc, scale)` | degrees of freedom; `scale` stretches it |
| Uniform | `stats.uniform(loc, scale)` | from `loc` to `loc + scale` (not low, high!) |
| Exponential | `stats.expon(scale=mean)` | |
| Log-normal | `stats.lognorm(s, scale)` | `s` = sd of log X, `scale` = median $e^{\mu}$ |
| Laplace | `stats.laplace(loc, scale)` | |

## 4. scipy.stats: describing data

```python
data = np.array([1, 2, 2, 3, 3, 3, 4, 10])
stats.skew(data)                       # 1.796   skewness (third standardised moment)
stats.kurtosis(data)                   # 2.033   EXCESS kurtosis (kurtosis - 3) by default
stats.kurtosis(data, fisher=False)     # 5.033   plain kurtosis
stats.skew(data, bias=False)           # 2.240   small-sample corrected
```

| Function | Key parameters | Used in |
|----------|----------------|---------|
| `stats.skew(x)` | `bias=False` for the sample correction | [06-e1](../02-03-implementation/02-03-06-e1.py), [06-e2](../02-03-implementation/02-03-06-e2.py) |
| `stats.kurtosis(x)` | `fisher=True` (default) gives **excess**; `bias=False` | [06-e1](../02-03-implementation/02-03-06-e1.py), [06-e2](../02-03-implementation/02-03-06-e2.py), [06-e3](../02-03-implementation/02-03-06-e3.py) |

## 5. scipy.integrate.quad: integrals

`quad(f, a, b)` returns a pair `(value, error estimate)`; keep the first.

```python
f = stats.norm(170, 10).pdf
mean, _ = integrate.quad(lambda x: x * f(x), 50, 290)           # E[X] = 170
var, _  = integrate.quad(lambda x: (x - mean)**2 * f(x), 50, 290)  # Var(X) = 100
area, _ = integrate.quad(lambda x: 0.2 * np.exp(-0.2 * x), 0, np.inf)  # infinite limits are allowed: 1.0
```

| Parameter | Meaning |
|-----------|---------|
| `f` | a function of one number, often a `lambda` |
| `a`, `b` | limits; `np.inf` allowed |

Pitfall: over $(-\infty, \infty)$, `quad` can miss a narrow peak far from 0 and return 0. Give it finite limits around the mean
(as in [03-e1](../02-03-implementation/02-03-03-e1.py)). Used in [03-e1](../02-03-implementation/02-03-03-e1.py), [02-e2](../02-03-implementation/02-03-02-e2.py).

## 6. Matplotlib: plots

The scripts save the picture instead of opening a window: `matplotlib.use("Agg")` before importing `pyplot`, then `savefig`.

```python
fig, ax = plt.subplots(figsize=(10, 4))              # one panel; plt.subplots(1, 3) gives 3 side by side
ax.hist(x, bins=80, density=True, alpha=0.5, label="simulated")  # histogram scaled to a density
ax.plot(g, heights.pdf(g), lw=2, label="density")    # a line
ax.bar(k, pmf, width=0.4)                            # bars for a pmf
ax.axvline(170, c="k", ls="--")                      # vertical line (axhline: horizontal)
ax.set_xlabel("height (cm)"); ax.legend()
fig.savefig("plot.png", dpi=120, bbox_inches="tight")
```

| Function | Key parameters | Used in |
|----------|----------------|---------|
| `plt.subplots(rows, cols, figsize)` | returns `fig` and one `ax` (or an array of them) | [03-e3](../02-03-implementation/02-03-03-e3.py), [06-e1](../02-03-implementation/02-03-06-e1.py), [07-e1](../02-03-implementation/02-03-07-e1.py) |
| `ax.hist(x, bins, density=True)` | `density=True` makes the area 1, so it matches a pdf; `histtype="step"` draws outlines | [03-e1](../02-03-implementation/02-03-03-e1.py), [02-e3](../02-03-implementation/02-03-02-e3.py), [06-e2](../02-03-implementation/02-03-06-e2.py) |
| `ax.bar(x, height, width)`, `ax.barh` | bars; shift `x` by ±0.2 to put two series side by side | [04-e1](../02-03-implementation/02-03-04-e1.py), [05-e1](../02-03-implementation/02-03-05-e1.py), [01-e2](../02-03-implementation/02-03-01-e2.py) |
| `ax.plot(x, y, c, ls, lw, marker)` | colour, line style (`"--"`, `":"`), width | most |
| `ax.axvline`, `ax.axhline`, `ax.axvspan` | reference lines and shaded bands | [03-e2](../02-03-implementation/02-03-03-e2.py), [07-e2](../02-03-implementation/02-03-07-e2.py), [04-e2](../02-03-implementation/02-03-04-e2.py), [05-e2](../02-03-implementation/02-03-05-e2.py) |
| `ax.fill_between(x, y)` | shade under a curve | [02-e2](../02-03-implementation/02-03-02-e2.py) |
| `ax.errorbar(x, y, xerr, capsize)` | a point with an error bar (confidence intervals) | [07-e2](../02-03-implementation/02-03-07-e2.py) |
| `ax.semilogy`, `plt.semilogx` | log scale on one axis, to see tails | [06-e3](../02-03-implementation/02-03-06-e3.py), [01-e1](../02-03-implementation/02-03-01-e1.py) |
| `fig.savefig(path, dpi, bbox_inches="tight")` | write the `.png` | every script |

## 7. Python standard library

```python
from math import comb, factorial, exp
comb(10, 2)                     # 45 = "10 choose 2", for the binomial formula
4**2 * exp(-4) / factorial(2)   # 0.1465 = Poisson P(X = 2), lambda = 4

from itertools import product
list(product([1, 2], [1, 2]))   # [(1, 1), (1, 2), (2, 1), (2, 2)]: every pair, e.g. all 36 rolls of two dice
```

Used in: `comb` [04-e1](../02-03-implementation/02-03-04-e1.py), `factorial` [05-e1](../02-03-implementation/02-03-05-e1.py), `product` [02-e3](../02-03-implementation/02-03-02-e3.py).

---

## 8. pandas: reading the data

Small datasets are CSV files; pandas reads one into a `DataFrame` (a table with named columns).

```python
import pandas as pd
from pathlib import Path

DATA = Path(__file__).parent / "data"             # the data/ folder next to the script
df = pd.read_csv(DATA / "02-03-03-e1-heights.csv")
print(df.head())                                  # first 5 rows: always look at the data first

heights = df.height_cm.to_numpy()                 # one column as a NumPy array, then use NumPy and SciPy
df.tickets.mean(), df.tickets.var()               # column summaries (var uses ddof=1 by default!)
df.payout.value_counts(normalize=True)            # share of rows for each value: an empirical p(x)
pd.crosstab(df.sick, df.test_positive, margins=True)   # 2 x 2 table of counts with totals
df.groupby("model").correct.agg(["sum", "count", "mean"])   # one summary row per group
```

| Function | Key parameters | Used in |
|----------|----------------|---------|
| `pd.read_csv(path)` | path of the file | [01-e3](../02-03-implementation/02-03-01-e3.py), [03-e1](../02-03-implementation/02-03-03-e1.py), [03-e2](../02-03-implementation/02-03-03-e2.py), [04-e1](../02-03-implementation/02-03-04-e1.py), [04-e2](../02-03-implementation/02-03-04-e2.py), [04-e3](../02-03-implementation/02-03-04-e3.py), [05-e2](../02-03-implementation/02-03-05-e2.py), [06-e1](../02-03-implementation/02-03-06-e1.py), [07-e1](../02-03-implementation/02-03-07-e1.py), [07-e3](../02-03-implementation/02-03-07-e3.py) |
| `pd.DataFrame({"col": array, ...})` | a dict of equal-length columns | every script that generates its data, e.g. [01-e1](../02-03-implementation/02-03-01-e1.py) |
| `df.head(n)` | `n` rows, default 5 | every script |
| `df.col.to_numpy()` | | [03-e1](../02-03-implementation/02-03-03-e1.py), [05-e1](../02-03-implementation/02-03-05-e1.py), [06-e2](../02-03-implementation/02-03-06-e2.py) |
| `.value_counts(normalize=True)` | `normalize=True`: shares, not counts | [02-e1](../02-03-implementation/02-03-02-e1.py), [01-e3](../02-03-implementation/02-03-01-e3.py) |
| `pd.crosstab(a, b, margins=True)` | two columns; `margins` adds totals | [01-e1](../02-03-implementation/02-03-01-e1.py), [01-e3](../02-03-implementation/02-03-01-e3.py) |
| `df.groupby(col).other.agg([...])` | the grouping column, the summaries | [07-e2](../02-03-implementation/02-03-07-e2.py), [01-e3](../02-03-implementation/02-03-01-e3.py) |

Note: pandas `.var()` and `.std()` divide by $n-1$ (sample), NumPy's by $n$ unless you pass `ddof=1`.

---

**Back:** [← 02-01 Probability and statistics theory](../02-01-theory/README.md) · **Next:** [02-03 Implementation →](../02-03-implementation/README.md)
