# Probability and Statistics Implementation in Python

Code for the case studies of [02-01 Probability and statistics theory](../02-01-theory/README.md).
The functions used here are explained briefly in [02-02 Libraries](../02-02-lib/README.md).

**Read the by-hand walkthrough first, then run the script.** Every case study has two files with matching numbers:
`02-01-theory/<topic page>-examples/02-01-NN-eK.md` explains the problem and the computation step by step (no code), and
`02-03-implementation/02-03-NN-eK.py` (this folder) does the same computation in Python and checks it by simulation.
**NN** is the theory page (01 Bayes, 02 expectation, 03 Gaussian, 04 binomial, 05 Poisson, 06 skewness and kurtosis, 07 confidence level, 08 hypothesis testing, 09 t-tests, 10 chi-square, 11 ANOVA, 12 correlation, 13 linear regression, 14 EDA), **K** is the case study (e1, e2, e3).

Every script:

1. **gets its data**: small datasets (1,000 rows or fewer) are CSV files in [data/](data/README.md); larger ones are generated at the top of the script with `np.random.default_rng(42)`, so every run gives the same rows (the pure-theory cases 2-e2 and 2-e3 have no data),
2. answers its question with NumPy / SciPy and **checks the formula against the data** (and, where a thought experiment is needed, against a simulation),
3. saves a plot as a `.png` with the same name as the script, in this folder (no window opens; the same picture is in the walkthrough).

## Summary

| # | Topic | Case study | Walkthrough (read first) | Script | Data |
|---|-------|------------|--------------------------|--------|------|
| 1-e1 | Bayes' theorem | A positive test for a rare disease | [02-01-01-e1.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e1.md) | [02-03-01-e1.py](02-03-01-e1.py) | generated in the script (10,000 rows, seed 42) |
| 1-e2 | Bayes' theorem | A tiny Naive Bayes spam filter | [02-01-01-e2.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e2.md) | [02-03-01-e2.py](02-03-01-e2.py) | generated in the script (5,000 rows, seed 42) |
| 1-e3 | Bayes' theorem | Which machine made the defective part? | [02-01-01-e3.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e3.md) | [02-03-01-e3.py](02-03-01-e3.py) | [02-03-01-e3-box.csv](data/02-03-01-e3-box.csv), generated in the script (20,000 rows, seed 42) |
| 2-e1 | Expectation and variance | Pricing an insurance policy | [02-01-02-e1.md](../02-01-theory/02-01-02-expectation-examples/02-01-02-e1.md) | [02-03-02-e1.py](02-03-02-e1.py) | generated in the script (5,000 rows, seed 42) |
| 2-e2 | Expectation and variance | Waiting times: integrals for E[X] and Var(X) | [02-01-02-e2.md](../02-01-theory/02-01-02-expectation-examples/02-01-02-e2.md) | [02-03-02-e2.py](02-03-02-e2.py) | none (theory only) |
| 2-e3 | Expectation and variance | Rules for sums, scaling and averages | [02-01-02-e3.md](../02-01-theory/02-01-02-expectation-examples/02-01-02-e3.md) | [02-03-02-e3.py](02-03-02-e3.py) | none (theory only) |
| 3-e1 | Gaussian | Adult heights | [02-01-03-e1.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e1.md) | [02-03-03-e1.py](02-03-03-e1.py) | [02-03-03-e1-heights.csv](data/02-03-03-e1-heights.csv) |
| 3-e2 | Gaussian | Bolt diameters in a factory | [02-01-03-e2.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e2.md) | [02-03-03-e2.py](02-03-03-e2.py) | [02-03-03-e2-bolts.csv](data/02-03-03-e2-bolts.csv) |
| 3-e3 | Gaussian | Averaging noisy sensor readings | [02-01-03-e3.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e3.md) | [02-03-03-e3.py](02-03-03-e3.py) | generated in the script (6,400 rows, seed 42) |
| 4-e1 | Binomial | Spam in the next 10 emails | [02-01-04-e1.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e1.md) | [02-03-04-e1.py](02-03-04-e1.py) | [02-03-04-e1-inbox.csv](data/02-03-04-e1-inbox.csv) |
| 4-e2 | Binomial | A classifier's test score | [02-01-04-e2.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e2.md) | [02-03-04-e2.py](02-03-04-e2.py) | [02-03-04-e2-test-results.csv](data/02-03-04-e2-test-results.csv) |
| 4-e3 | Binomial | Airline overbooking | [02-01-04-e3.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e3.md) | [02-03-04-e3.py](02-03-04-e3.py) | [02-03-04-e3-flights.csv](data/02-03-04-e3-flights.csv) |
| 5-e1 | Poisson | Help desk tickets | [02-01-05-e1.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e1.md) | [02-03-05-e1.py](02-03-05-e1.py) | generated in the script (2,000 rows, seed 42) |
| 5-e2 | Poisson | Alerting on server errors | [02-01-05-e2.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e2.md) | [02-03-05-e2.py](02-03-05-e2.py) | [02-03-05-e2-errors.csv](data/02-03-05-e2-errors.csv) |
| 5-e3 | Poisson | Random arrivals and over-dispersion | [02-01-05-e3.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e3.md) | [02-03-05-e3.py](02-03-05-e3.py) | generated in the script (20,052 rows, seed 42), generated in the script (5,000 rows, seed 42) |
| 6-e1 | Skewness and kurtosis | Eight delivery times | [02-01-06-e1.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e1.md) | [02-03-06-e1.py](02-03-06-e1.py) | [02-03-06-e1-deliveries.csv](data/02-03-06-e1-deliveries.csv) |
| 6-e2 | Skewness and kurtosis | A right-skewed feature and the log transform | [02-01-06-e2.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e2.md) | [02-03-06-e2.py](02-03-06-e2.py) | generated in the script (20,000 rows, seed 42) |
| 6-e3 | Skewness and kurtosis | Heavy tails and 3-sigma days | [02-01-06-e3.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e3.md) | [02-03-06-e3.py](02-03-06-e3.py) | generated in the script (2,520 rows, seed 42) |
| 7-e1 | Confidence level | Average height, and what 95% means | [02-01-07-e1.md](../02-01-theory/02-01-07-confidence-level-examples/02-01-07-e1.md) | [02-03-07-e1.py](02-03-07-e1.py) | [02-03-07-e1-sample.csv](data/02-03-07-e1-sample.csv) |
| 7-e2 | Confidence level | Is model B really better than model A? | [02-01-07-e2.md](../02-01-theory/02-01-07-confidence-level-examples/02-01-07-e2.md) | [02-03-07-e2.py](02-03-07-e2.py) | generated in the script (2,000 rows, seed 42) |
| 7-e3 | Confidence level | A small sample with unknown sigma (the t interval) | [02-01-07-e3.md](../02-01-theory/02-01-07-confidence-level-examples/02-01-07-e3.md) | [02-03-07-e3.py](02-03-07-e3.py) | [02-03-07-e3-batteries.csv](data/02-03-07-e3-batteries.csv) |
| 8-e1 | Hypothesis testing | Is this coin fair? | [02-01-08-e1.md](../02-01-theory/02-01-08-hypothesis-testing-examples/02-01-08-e1.md) | [02-03-08-e1.py](02-03-08-e1.py) | [02-03-08-e1-coin-flips.csv](data/02-03-08-e1-coin-flips.csv) |
| 8-e2 | Hypothesis testing | Type I errors: false alarms in A/A tests | [02-01-08-e2.md](../02-01-theory/02-01-08-hypothesis-testing-examples/02-01-08-e2.md) | [02-03-08-e2.py](02-03-08-e2.py) | generated in the script (10,000 experiments × 2 groups × 1,000 visitors, seed 42) |
| 8-e3 | Hypothesis testing | Type II errors and power: a filling machine | [02-01-08-e3.md](../02-01-theory/02-01-08-hypothesis-testing-examples/02-01-08-e3.md) | [02-03-08-e3.py](02-03-08-e3.py) | [02-03-08-e3-bags.csv](data/02-03-08-e3-bags.csv) |
| 9-e1 | T-tests | One-sample t-test: are the cereal boxes underfilled? | [02-01-09-e1.md](../02-01-theory/02-01-09-t-tests-examples/02-01-09-e1.md) | [02-03-09-e1.py](02-03-09-e1.py) | [02-03-09-e1-cereal-boxes.csv](data/02-03-09-e1-cereal-boxes.csv) |
| 9-e2 | T-tests | Two-sample t-test: teaching method A vs B | [02-01-09-e2.md](../02-01-theory/02-01-09-t-tests-examples/02-01-09-e2.md) | [02-03-09-e2.py](02-03-09-e2.py) | [02-03-09-e2-exam-scores.csv](data/02-03-09-e2-exam-scores.csv) |
| 9-e3 | T-tests | Paired t-test: blood pressure before and after | [02-01-09-e3.md](../02-01-theory/02-01-09-t-tests-examples/02-01-09-e3.md) | [02-03-09-e3.py](02-03-09-e3.py) | [02-03-09-e3-blood-pressure.csv](data/02-03-09-e3-blood-pressure.csv) |
| 10-e1 | Chi-square test | Goodness of fit: is the die fair? | [02-01-10-e1.md](../02-01-theory/02-01-10-chi-square-test-examples/02-01-10-e1.md) | [02-03-10-e1.py](02-03-10-e1.py) | [02-03-10-e1-die-rolls.csv](data/02-03-10-e1-die-rolls.csv) |
| 10-e2 | Chi-square test | Test of independence: does the ad version change the click rate? | [02-01-10-e2.md](../02-01-theory/02-01-10-chi-square-test-examples/02-01-10-e2.md) | [02-03-10-e2.py](02-03-10-e2.py) | [02-03-10-e2-ad-clicks.csv](data/02-03-10-e2-ad-clicks.csv) |
| 10-e3 | Chi-square test | Goodness of fit to a distribution: do hotline calls follow a Poisson? | [02-01-10-e3.md](../02-01-theory/02-01-10-chi-square-test-examples/02-01-10-e3.md) | [02-03-10-e3.py](02-03-10-e3.py) | [02-03-10-e3-hotline-calls.csv](data/02-03-10-e3-hotline-calls.csv) |
| 11-e1 | ANOVA | One-way ANOVA by hand: three fertilisers | [02-01-11-e1.md](../02-01-theory/02-01-11-anova-examples/02-01-11-e1.md) | [02-03-11-e1.py](02-03-11-e1.py) | [02-03-11-e1-plant-growth.csv](data/02-03-11-e1-plant-growth.csv) |
| 11-e2 | ANOVA | Why not three t-tests? The multiple-comparisons problem | [02-01-11-e2.md](../02-01-theory/02-01-11-anova-examples/02-01-11-e2.md) | [02-03-11-e2.py](02-03-11-e2.py) | generated in the script (10,000 experiments × 3 groups × 10 values, seed 42) |
| 11-e3 | ANOVA | Four couriers, then which pairs differ? (Tukey's HSD) | [02-01-11-e3.md](../02-01-theory/02-01-11-anova-examples/02-01-11-e3.md) | [02-03-11-e3.py](02-03-11-e3.py) | [02-03-11-e3-couriers.csv](data/02-03-11-e3-couriers.csv) |
| 12-e1 | Correlation | Pearson r by hand: study hours and exam score | [02-01-12-e1.md](../02-01-theory/02-01-12-correlation-examples/02-01-12-e1.md) | [02-03-12-e1.py](02-03-12-e1.py) | [02-03-12-e1-study-hours.csv](data/02-03-12-e1-study-hours.csv) |
| 12-e2 | Correlation | Spearman rho: when the relation is curved or has outliers | [02-01-12-e2.md](../02-01-theory/02-01-12-correlation-examples/02-01-12-e2.md) | [02-03-12-e2.py](02-03-12-e2.py) | [02-03-12-e2-app-downloads.csv](data/02-03-12-e2-app-downloads.csv) |
| 12-e3 | Correlation | A correlation matrix and a seaborn heatmap: house prices | [02-01-12-e3.md](../02-01-theory/02-01-12-correlation-examples/02-01-12-e3.md) | [02-03-12-e3.py](02-03-12-e3.py) | [02-03-12-e3-houses.csv](data/02-03-12-e3-houses.csv) |
| 13-e1 | Linear regression | Least squares by hand: advertising spend and sales | [02-01-13-e1.md](../02-01-theory/02-01-13-linear-regression-examples/02-01-13-e1.md) | [02-03-13-e1.py](02-03-13-e1.py) | [02-03-13-e1-ads-sales.csv](data/02-03-13-e1-ads-sales.csv) |
| 13-e2 | Linear regression | Fitting with linregress: how sure is the slope? (flat prices) | [02-01-13-e2.md](../02-01-theory/02-01-13-linear-regression-examples/02-01-13-e2.md) | [02-03-13-e2.py](02-03-13-e2.py) | [02-03-13-e2-flats.csv](data/02-03-13-e2-flats.csv) |
| 13-e3 | Linear regression | Multiple regression: several features at once (house prices) | [02-01-13-e3.md](../02-01-theory/02-01-13-linear-regression-examples/02-01-13-e3.md) | [02-03-13-e3.py](02-03-13-e3.py) | [02-03-12-e3-houses.csv](data/02-03-12-e3-houses.csv) |
| 14-e1 | Exploratory data analysis | Perform exploratory data analysis: a student data set | [02-01-14-e1.md](../02-01-theory/02-01-14-eda-examples/02-01-14-e1.md) | [02-03-14-e1.py](02-03-14-e1.py) | [02-03-14-students.csv](data/02-03-14-students.csv) |
| 14-e2 | Exploratory data analysis | Conduct hypothesis tests on what the EDA suggested | [02-01-14-e2.md](../02-01-theory/02-01-14-eda-examples/02-01-14-e2.md) | [02-03-14-e2.py](02-03-14-e2.py) | [02-03-14-students.csv](data/02-03-14-students.csv) |
| 14-e3 | Exploratory data analysis | Apply linear regression: predict the score from all features | [02-01-14-e3.md](../02-01-theory/02-01-14-eda-examples/02-01-14-e3.md) | [02-03-14-e3.py](02-03-14-e3.py) | [02-03-14-students.csv](data/02-03-14-students.csv) |

**Supplementary** (not paired with a theory page): [s1. Generating random data for different distributions](#supplementary-s1-generating-random-data-for-different-distributions), script [02-03-s1-random-data.py](02-03-s1-random-data.py).

## How to run

### 1. Check Python and install the libraries

Open a terminal and run:

```bash
python --version
```

On Windows, if `python` is not found or opens the Microsoft Store, use `py` instead (`py --version`) and type `py` wherever this guide says `python`.

These examples need NumPy, SciPy, Matplotlib, pandas (for reading the CSV files) and seaborn (statistical plots, topics 09–14). Install them once:

```bash
python -m pip install numpy scipy matplotlib pandas seaborn
```

### 2. Open a terminal in this folder

- **Windows, File Explorer:** open `learn-ml\02-statistic\02-03-implementation`, click the address bar, type `cmd` and press Enter. (Or right-click empty space in the folder and choose **Open in Terminal**.)
- **Windows, any terminal:** `cd C:\Users\anjar\works\projects\learn-ml\02-statistic\02-03-implementation`
- **VS Code:** open the `learn-ml` folder, then **Terminal > New Terminal** and run `cd 02-statistic\02-03-implementation`.
- **macOS / Linux:** `cd path/to/learn-ml/02-statistic/02-03-implementation`

### 3. Run an example

```bash
python 02-03-01-e1.py
python 02-03-01-e2.py
python 02-03-01-e3.py
python 02-03-02-e1.py
python 02-03-02-e2.py
python 02-03-02-e3.py
python 02-03-03-e1.py
python 02-03-03-e2.py
python 02-03-03-e3.py
python 02-03-04-e1.py
python 02-03-04-e2.py
python 02-03-04-e3.py
python 02-03-05-e1.py
python 02-03-05-e2.py
python 02-03-05-e3.py
python 02-03-06-e1.py
python 02-03-06-e2.py
python 02-03-06-e3.py
python 02-03-07-e1.py
python 02-03-07-e2.py
python 02-03-07-e3.py
python 02-03-08-e1.py
python 02-03-08-e2.py
python 02-03-08-e3.py
python 02-03-09-e1.py
python 02-03-09-e2.py
python 02-03-09-e3.py
python 02-03-10-e1.py
python 02-03-10-e2.py
python 02-03-10-e3.py
python 02-03-11-e1.py
python 02-03-11-e2.py
python 02-03-11-e3.py
python 02-03-12-e1.py
python 02-03-12-e2.py
python 02-03-12-e3.py
python 02-03-13-e1.py
python 02-03-13-e2.py
python 02-03-13-e3.py
python 02-03-14-e1.py
python 02-03-14-e2.py
python 02-03-14-e3.py
python 02-03-s1-random-data.py     # supplementary
```

The simulations use a fixed random seed, so you get the same numbers as below every time.

### SciPy distributions in one minute

| Maths | SciPy | Note |
|-------|-------|------|
| $X \sim \mathcal{N}(\mu, \sigma^2)$ | `stats.norm(loc=mu, scale=sigma)` | `scale` is the standard deviation, **not** the variance |
| $X \sim \text{Binomial}(n, p)$ | `stats.binom(n, p)` | |
| $X \sim \text{Poisson}(\lambda)$ | `stats.poisson(lam)` | |
| $P(X = k)$ / density $f(x)$ | `.pmf(k)` / `.pdf(x)` | pmf for counts, pdf for continuous |
| $P(X \le x)$ | `.cdf(x)` | |
| $P(X > x)$ | `.sf(x)` | for counts, $P(X \ge k)$ is `.sf(k - 1)` |
| the $x$ with $P(X \le x) = q$ | `.ppf(q)` | percentile, the inverse of `cdf` |
| $E[X]$, $\text{Var}(X)$ | `.mean()`, `.var()` | `.stats(moments='mvsk')` also gives skewness and excess kurtosis |
| $\int_a^b g(x)\,dx$ | `integrate.quad(g, a, b)` | returns `(value, error estimate)` |
| skewness, excess kurtosis of data | `stats.skew(x)`, `stats.kurtosis(x)` | `kurtosis` is **excess** (−3) unless `fisher=False` |
| simulate | `np.random.default_rng(0).normal / binomial / poisson(...)` | sample variance: `x.var(ddof=1)` (divides by $n-1$) |

---

## Bayes' theorem

Theory: [Bayes' theorem](../02-01-theory/02-01-01-bayes-theorem.md)

### 1-e1. A positive test for a rare disease

**Read first:** [02-01-01-e1.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e1.md) (the data and the computation by hand). **Data:** generated in the script (10,000 rows, seed 42). The script:

1. Generates the data (10,000 rows, `np.random.default_rng(42)`) and estimates the prior, sensitivity and specificity by counting (`pd.crosstab`),
2. Builds the 2 × 2 table for 10,000 people and reads $P(D \mid +)$ off the positive column,
3. Computes the same with the formula, and directly from the data (share sick among the positives),
4. Repeats the calculation for other priors and a second positive test,
5. Plots the posterior against the prior.

**Run it**

```bash
python 02-03-01-e1.py
```

Expected output:

```text
   patient_id  sick  test_positive
0           1     0              0
1           2     0              0
2           3     0              1
3           4     0              0
4           5     0              0 

test_positive     0     1    All
sick                            
0              8910   990   9900
1                 5    95    100
All            8915  1085  10000 

from the data: prior 0.01, sensitivity 0.95, specificity 0.90
            positive  negative     total
sick              95         5       100
healthy          990      8910      9900
total           1085      8915     10000
P(sick | +) from the table   = 95 / 1085 = 0.0876
P(+) = 0.1085
P(sick | +) from the formula = 0.0876
P(healthy | -)               = 0.9994
data: 1,085 positives, of which sick 0.0876
prior   0.1% -> posterior after one positive 0.0094
prior   1.0% -> posterior after one positive 0.0876
prior  10.0% -> posterior after one positive 0.5135
prior  50.0% -> posterior after one positive 0.9048
after a second positive (independent errors): 0.4769
plot saved to 02-03-01-e1.png
```

### 1-e2. A tiny Naive Bayes spam filter

**Read first:** [02-01-01-e2.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e2.md) (the data and the computation by hand). **Data:** generated in the script (5,000 rows, seed 42). The script:

1. Generates the data (5,000 rows, `np.random.default_rng(42)`) and **trains** Naive Bayes by counting $P(\text{spam})$ and each $P(\text{word} \mid \text{class})$,
2. Computes the posterior for three emails, and the log-odds step by step,
3. Checks the share of spam among the emails in the data with exactly free + winner,
4. Plots the posterior for all 8 word combinations.

**Run it**

```bash
python 02-03-01-e2.py
```

Expected output:

```text
   email_id  is_spam  has_free  has_winner  has_meeting
0         1        1         0           1            0
1         2        0         0           0            1
2         3        0         0           0            1
3         4        1         0           0            0
4         5        1         1           1            0 

P(spam) = 0.40
P(free | spam) = 0.50   P(free | ham) = 0.05
P(winner | spam) = 0.30   P(winner | ham) = 0.01
P(meeting | spam) = 0.05   P(meeting | ham) = 0.40

free + winner : P(words|spam) = 0.14250, P(words|ham) = 0.00030, likelihood ratio  475.00 -> P(spam | words) = 0.9969
free only     : P(words|spam) = 0.33250, P(words|ham) = 0.02970, likelihood ratio   11.20 -> P(spam | words) = 0.8818
meeting only  : P(words|spam) = 0.01750, P(words|ham) = 0.37620, likelihood ratio    0.05 -> P(spam | words) = 0.0301

prior log-odds -0.405
  'free' present: +2.303 -> log-odds +1.897
  'winner' present: +3.401 -> log-odds +5.298
  'meeting' absent : +0.460 -> log-odds +5.758
back to a probability: 1 / (1 + e^-5.758) = 0.9969

data: 291 emails with free + winner, share spam 0.9966
plot saved to 02-03-01-e2.png
```

### 1-e3. Which machine made the defective part?

**Read first:** [02-01-01-e3.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e3.md) (the data and the computation by hand). **Data:** [02-03-01-e3-box.csv](data/02-03-01-e3-box.csv), generated in the script (20,000 rows, seed 42). The script:

1. Generates the data (20,000 rows, `np.random.default_rng(42)`), gets each machine's share and defect rate, and computes $P(\text{machine} \mid \text{defective})$ with Bayes and straight from the data,
2. Reads `data/02-03-01-e3-box.csv` and updates the belief part by part,
3. Recomputes the final belief in one step with the binomial likelihood,
4. Plots the belief after every part.

**Run it**

```bash
python 02-03-01-e3.py
```

Expected output:

```text
   part_id machine  defective
0        1       B          0
1        2       A          0
2        3       A          0
3        4       A          0
4        5       B          0 

defective      0    1    All
machine                     
A           9900  100  10000
B           5880  120   6000
C           3800  200   4000
All        19580  420  20000 

share of production: [0.5 0.3 0.2]  defect rates: [0.01 0.02 0.05]
P(defective) = 0.005 + 0.006 + 0.010 = 0.021
machine A: prior 0.50, P(def and A) 0.005, P(A | defective) = 0.2381
machine B: prior 0.30, P(def and B) 0.006, P(B | defective) = 0.2857
machine C: prior 0.20, P(def and C) 0.010, P(C | defective) = 0.4762
data, share of defective parts per machine: A 0.2381, B 0.2857, C 0.4762

defective parts in the box: [7, 18, 22]
after part  7 (DEFECTIVE): A 0.271, B 0.306, C 0.423
after part 18 (DEFECTIVE): A 0.122, B 0.249, C 0.630
after part 22 (DEFECTIVE): A 0.036, B 0.142, C 0.822
after part 40 (ok): A 0.066, B 0.217, C 0.717
3 defects in 40 parts, all at once: A 0.066, B 0.217, C 0.717
step-by-step equals all-at-once: True
plot saved to 02-03-01-e3.png
```

---

## Expectation and variance

Theory: [Expectation and variance](../02-01-theory/02-01-02-expectation.md)

### 2-e1. Pricing an insurance policy

**Read first:** [02-01-02-e1.md](../02-01-theory/02-01-02-expectation-examples/02-01-02-e1.md) (the data and the computation by hand). **Data:** generated in the script (5,000 rows, seed 42). The script:

1. Generates the data (5,000 rows, `np.random.default_rng(42)`) and turns the payouts into a probability table with `value_counts(normalize=True)`,
2. Computes $E[X]$, $E[X^2]$ and $\text{Var}(X)$ from the sums,
3. Sets the premium, and the mean and sd of a book of 1,000 policies,
4. Approximates the chance of a loss with the Gaussian and checks it by simulating 20,000 years,
5. Plots the simulated total payout.

**Run it**

```bash
python 02-03-02-e1.py
```

Expected output:

```text
   policy_id  payout
0          1       0
1          2       0
2          3       0
3          4       0
4          5       0 

 payout   p(x)   x p(x)
      0   0.88      0.0
  2,000   0.10    200.0
 10,000   0.02    200.0
E[X]   = 400.0   (the plain average of the data: 400.0)
E[X^2] = 2,400,000
Var(X) = E[(X-mu)^2] = 2,240,000 = E[X^2] - mu^2 = 2,240,000, sd = 1,496.7
premium = 1.2 x E[X] = 480
total payout: mean 400,000, sd 47,329; premium income 480,000
P(payout > income) ~ 1 - Phi(1.69) = 0.0455  (Gaussian approximation, CLT)
per policy, simulated: mean 399.6, var 2,236,708
book, simulated: mean 399,554, sd 47,239, P(loss) 0.0479
plot saved to 02-03-02-e1.png
```

### 2-e2. Waiting times: integrals for E[X] and Var(X)

**Read first:** [02-01-02-e2.md](../02-01-theory/02-01-02-expectation-examples/02-01-02-e2.md) (the data and the computation by hand). **Data:** none (theory only). The script:

1. Checks with `integrate.quad` that each density has area 1,
2. Integrates $x f(x)$, $x^2 f(x)$ and $(x-\mu)^2 f(x)$ for all three and compares with the formulas,
3. Simulates 200,000 waits from each model and compares sample mean and variance,
4. Prints the taxi's tail probability and median,
5. Plots the three densities with their mean and a ±σ band.

**Run it**

```bash
python 02-03-02-e2.py
```

Expected output:

```text
bus, uniform [0, 10]
  area 1.0000 | E[X] 5.0000 (formula 5.0000) | E[X^2] 33.3333 | Var 8.3333 = E[X^2]-mu^2 8.3333 (formula 8.3333)
  simulated: mean 5.0068, var 8.3313
f(x) = 2x on [0, 1]
  area 1.0000 | E[X] 0.6667 (formula 0.6667) | E[X^2] 0.5000 | Var 0.0556 = E[X^2]-mu^2 0.0556 (formula 0.0556)
  simulated: mean 0.6674, var 0.0553
taxi, exponential(1/5)
  area 1.0000 | E[X] 5.0000 (formula 5.0000) | E[X^2] 50.0000 | Var 25.0000 = E[X^2]-mu^2 25.0000 (formula 25.0000)
  simulated: mean 4.9918, var 24.8827
taxi: P(wait > 10) = e^-2 = 0.1353, median = 5 ln 2 = 3.466 min (mean 5)
plot saved to 02-03-02-e2.png
```

### 2-e3. Rules for sums, scaling and averages

**Read first:** [02-01-02-e3.md](../02-01-theory/02-01-02-expectation-examples/02-01-02-e3.md) (the data and the computation by hand). **Data:** none (theory only). The script:

1. Lists all 36 outcomes of two dice and computes the mean and variance of the sum, the difference and the product,
2. Shows that $X + X$ has 4 times the variance, not 2 times,
3. Converts 200,000 simulated temperatures and checks the mean and sd of °F,
4. Simulates averages of 1, 2, 10 and 50 dice and compares the variance with $2.917/n$,
5. Plots the four distributions of the average.

**Run it**

```bash
python 02-03-02-e3.py
```

Expected output:

```text
one die: E = 3.5, Var = 2.9167 (35/12 = 2.9167)
sum of two dice: E = 7.0000 (= 3.5 + 3.5), Var = 5.8333 (= 2 x 2.9167 = 5.8333)
P(sum = k): 2:1/36 3:2/36 4:3/36 5:4/36 6:5/36 7:6/36 8:5/36 9:4/36 10:3/36 11:2/36 12:1/36
E[X1 X2] = 12.2500 = E[X1] E[X2] = 12.2500  (independent)
difference X1 - X2: E = 0.0000, Var = 5.8333 (variances ADD, also for a difference)
X + X = 2X: Var = 4 x 2.9167 = 11.6667, not 2 x Var
F = 1.8 C + 32: formula mean 68.0, sd 9.0; simulated mean 68.02, sd 9.00
 n   E[avg]   Var(avg) simulated   35/12/n
 1   3.4961              2.92175   2.91667
 2   3.5016              1.46197   1.45833
10   3.4979              0.28961   0.29167
50   3.4983              0.05842   0.05833
plot saved to 02-03-02-e3.png
```

---

## Gaussian

Theory: [Gaussian distribution](../02-01-theory/02-01-03-gaussian-distribution.md)

### 3-e1. Adult heights

**Read first:** [02-01-03-e1.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e1.md) (the data and the computation by hand). **Data:** [02-03-03-e1-heights.csv](data/02-03-03-e1-heights.csv). The script:

1. Reads `data/02-03-03-e1-heights.csv` and estimates $\mu$ and $\sigma$,
2. Integrates $x f(x)$ and $(x-\mu)^2 f(x)$ with `integrate.quad`,
3. Computes areas with `.cdf` / `.sf` and percentiles with `.ppf`, and compares them with the shares in the data,
4. Plots the histogram of the data over the model density.

**Run it**

```bash
python 02-03-03-e1.py
```

Expected output:

```text
   person_id  height_cm
0          1      162.1
1          2      172.1
2          3      151.4
3          4      183.3
4          5      176.0 

sample mean 170.00 cm, sample sd 10.00 cm -> model N(170, 10^2)
E[X]   by integral = 170.0000   (formula mu = 170)
Var(X) by integral = 100.0000   (formula sigma^2 = 100)
E[X^2] - mu^2      = 100.0000   (same thing, shortcut form)
P(X > 185)        = 0.0668
P(160 < X < 180)  = 0.6827
P(X > 200)        = 0.00135
95th percentile   = 186.4 cm
a doorway 99% of people fit under: 193.3 cm
data: share taller than 185 cm 0.0570 (model 0.0668)
sample mean = 170.000 vs mu = 170
sample var  = 100.007 vs sigma^2 = 100
share within 1 sigma: 0.6840 (theory 0.6827)
share within 2 sigma: 0.9510 (theory 0.9545)
share within 3 sigma: 0.9960 (theory 0.9973)
plot saved to 02-03-03-e1.png
```

### 3-e2. Bolt diameters in a factory

**Read first:** [02-01-03-e2.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e2.md) (the data and the computation by hand). **Data:** [02-03-03-e2-bolts.csv](data/02-03-03-e2-bolts.csv). The script:

1. Reads `data/02-03-03-e2-bolts.csv` and estimates mean and sd,
2. Computes the scrap rate for the centred and the drifted machine, and the $\sigma$ needed for 0.1%,
3. Compares the model with the number of measured bolts out of spec,
4. Plots the data with both machines and the spec limits.

**Run it**

```bash
python 02-03-03-e2.py
```

Expected output:

```text
   bolt_id  diameter_mm
0        1       10.010
1        2       10.019
2        3       10.011
3        4       10.016
4        5        9.978 

sample mean 10.0000 mm, sample sd 0.0200 mm -> model N(10.00, 0.02^2)
z of the limits = 2.5
scrap rate (centred)    = 1.2419%
expected scrapped per 10,000: 124.2 +/- 11.1
expected scrap cost per 10,000: 49.68
scrap rate (mean 10.02) = 6.7040%  (5.4x worse)
for 0.1% scrap: z = 3.291, sigma <= 0.0152 mm
measured bolts out of spec: 12 of 500 = 2.40% (model expects 6.2 +/- 2.5)
plot saved to 02-03-03-e2.png
```

### 3-e3. Averaging noisy sensor readings

**Read first:** [02-01-03-e3.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e3.md) (the data and the computation by hand). **Data:** generated in the script (6,400 rows, seed 42). The script:

1. Generates the data (6,400 rows, `np.random.default_rng(42)`) and estimates the noise $\sigma$,
2. Averages blocks of 1, 4, 16 and 64 consecutive readings and compares the variance of the averages with $\sigma^2/n$,
3. Computes the number of readings for a ±0.1 °C margin,
4. Simulates uniform noise to show the Central Limit Theorem,
5. Plots the four histograms of block averages.

**Run it**

```bash
python 02-03-03-e3.py
```

Expected output:

```text
   reading_no  temp_c
0           1   25.15
1           2   24.48
2           3   25.38
3           4   25.47
4           5   24.02 

readings: mean 24.997, sd 0.503 -> noise sigma about 0.5 degC
 n   blocks   mean of averages   var of averages   sigma^2/n
 1     6400            24.9970           0.25296     0.25000
 4     1600            24.9970           0.06439     0.06250
16      400            24.9970           0.01668     0.01562
64      100            24.9969           0.00416     0.00391
readings needed for +/-0.1 degC at 95%: 97
uniform noise, n =  1: var 0.25184 (sigma^2/n 0.25000), share within 1.96 SE = 1.000 (Gaussian: 0.950)
uniform noise, n = 30: var 0.00822 (sigma^2/n 0.00833), share within 1.96 SE = 0.952 (Gaussian: 0.950)
plot saved to 02-03-03-e3.png
```

---

## Binomial

Theory: [Binomial distribution](../02-01-theory/02-01-04-binomial-distribution.md)

### 4-e1. Spam in the next 10 emails

**Read first:** [02-01-04-e1.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e1.md) (the data and the computation by hand). **Data:** [02-03-04-e1-inbox.csv](data/02-03-04-e1-inbox.csv). The script:

1. Reads `data/02-03-04-e1-inbox.csv` and estimates $p$,
2. Computes the pmf by hand and with SciPy, and the four probabilities,
3. Computes $E[X]$ and $\text{Var}(X)$ from the sums,
4. Cuts the inbox into 100 batches of 10 and compares the batch counts with the model,
5. Plots the pmf next to the batch shares.

**Run it**

```bash
python 02-03-04-e1.py
```

Expected output:

```text
   email_no  is_spam
0         1        1
1         2        0
2         3        1
3         4        0
4         5        0 

spam rate in the data: 0.20
 k   P(X=k)
 0   0.1074
 1   0.2684
 2   0.3020
 3   0.2013
 4   0.0881
 5   0.0264
hand formula matches scipy: True
P(X = 2)  = 0.3020
P(X = 0)  = 0.1074
P(X >= 1) = 0.8926
P(X <= 2) = 0.6778
E[X]   = 2.0000   formula n p       = 2.0
Var(X) = 1.6000 = 1.6000   formula n p (1-p) = 1.6000
100 batches: mean 2.00, var 1.212  (model: 2.0, 1.60)
batches with at most 2 spam: 0.62  (model 0.678)
plot saved to 02-03-04-e1.png
```

### 4-e2. A classifier's test score

**Read first:** [02-01-04-e2.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e2.md) (the data and the computation by hand). **Data:** [02-03-04-e2-test-results.csv](data/02-03-04-e2-test-results.csv). The script:

1. Reads `data/02-03-04-e2-test-results.csv` and computes the accuracy,
2. Computes mean, variance and the middle 95% of possible scores,
3. Compares the exact tail with the Gaussian approximation,
4. Simulates two equally good models to see how often they look 3 points apart,
5. Plots the distribution of the test accuracy.

**Run it**

```bash
python 02-03-04-e2.py
```

Expected output:

```text
   case_id  correct
0        1        1
1        2        1
2        3        1
3        4        1
4        5        1 

170 of 200 correct -> accuracy 0.85; assume this is the model's true accuracy
E[correct] = n p = 170.0,  Var = n p (1-p) = 25.50,  sd = 5.05
accuracy: mean 0.85,  sd = sqrt(p (1-p) / n) = 0.0252
95% of test runs score between 160 and 180 correct (80.0% to 90.0%)
P(at least 180 correct): exact 0.0255, Gaussian approx 0.0300
simulated accuracy: mean 0.8500, var 0.000640 (formula 0.000638)
two equal models differ by 3 points or more in 44.3% of runs
plot saved to 02-03-04-e2.png
```

### 4-e3. Airline overbooking

**Read first:** [02-01-04-e3.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e3.md) (the data and the computation by hand). **Data:** [02-03-04-e3-flights.csv](data/02-03-04-e3-flights.csv). The script:

1. Reads `data/02-03-04-e3-flights.csv` and estimates the show-up probability,
2. Computes $P(\text{overbooked})$, $E[\text{bumped}]$ and expected profit for 105 tickets, and compares with the 400 past flights,
3. Tries every ticket count from 100 to 115,
4. Plots expected profit and overbooking risk.

**Run it**

```bash
python 02-03-04-e3.py
```

Expected output:

```text
   flight_id  tickets_sold  showed_up
0          1           105         96
1          2           105         92
2          3           105         98
3          4           105         95
4          5           105         99 

show-up rate in the data: 0.92
t = 105: E[show] = t p = 96.6, Var = t p (1-p) = 7.728
P(overbooked) = 0.0706, E[bumped] = 0.1080, E[profit] = 20,935
data: mean 96.600, var 6.982, overbooked on 22 of 400 flights (0.0550), mean bumped 0.0850

tickets  P(overbooked)  E[bumped]  E[profit]
    100         0.0000      0.000     20,000
    101         0.0002      0.000     20,200
    102         0.0020      0.002     20,399
    103         0.0093      0.011     20,593
    104         0.0292      0.040     20,776
    105         0.0706      0.108     20,935
    106         0.1403      0.243     21,054
    107         0.2387      0.470     21,118
    108         0.3590      0.810     21,114
    109         0.4890      1.270     21,038
    110         0.6149      1.846     20,892
    111         0.7258      2.523     20,686
    112         0.8152      3.280     20,432
    113         0.8820      4.097     20,142
    114         0.9285      4.955     19,827
    115         0.9587      5.839     19,497
most tickets with P(overbooked) < 5%: 104
tickets with the highest expected profit: 107
plot saved to 02-03-04-e3.png
```

---

## Poisson

Theory: [Poisson distribution](../02-01-theory/02-01-05-poisson-distribution.md)

### 5-e1. Help desk tickets

**Read first:** [02-01-05-e1.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e1.md) (the data and the computation by hand). **Data:** generated in the script (2,000 rows, seed 42). The script:

1. Generates the data (2,000 rows, `np.random.default_rng(42)`) and estimates $\lambda$ (and checks mean ≈ variance),
2. Prints the pmf table and the quiet / busy probabilities,
3. Computes $E[X]$ and $\text{Var}(X)$ from the sums,
4. Finds the capacity for 95% / 99% of hours,
5. Compares the model with the shares in the data and plots both.

**Run it**

```bash
python 02-03-05-e1.py
```

Expected output:

```text
   hour  tickets
0     1        6
1     2        3
2     3        6
3     4        8
4     5        1 

average tickets per hour: 3.96, variance 4.12 (Poisson: both equal)
 k   by hand   scipy
 0   0.0183   0.0183
 1   0.0733   0.0733
 2   0.1465   0.1465
 3   0.1954   0.1954
 4   0.1954   0.1954
 5   0.1563   0.1563
 6   0.1042   0.1042
P(X = 0)  = 0.0183  (a quiet hour)
P(X >= 7) = 0.1107  (a busy hour)
E[X] = 4.0000, E[X(X-1)] = 16.0000 (lambda^2 = 16.0), Var = 4.0000
0.5 h window: lambda = 2, mean 2, sd 1.41, P(X = 0) = 0.1353
8 h window: lambda = 32, mean 32, sd 5.66, P(X = 0) = 0.0000
capacity 8 tickets/hour covers 97.9% of hours (target 95%)
capacity 9 tickets/hour covers 99.2% of hours (target 99%)
data: quiet hours 0.0175 (model 0.0183), 7+ tickets 0.1150 (model 0.1107)
plot saved to 02-03-05-e1.png
```

### 5-e2. Alerting on server errors

**Read first:** [02-01-05-e2.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e2.md) (the data and the computation by hand). **Data:** [02-03-05-e2-errors.csv](data/02-03-05-e2-errors.csv). The script:

1. Computes the p-value of 9 errors and the alert threshold from $\text{Poisson}(3)$,
2. Reads `data/02-03-05-e2-errors.csv` (last year) and counts incidents caught and false alarms,
3. Prints the binomial-vs-Poisson table,
4. Plots the year with the threshold.

**Run it**

```bash
python 02-03-05-e2.py
```

Expected output:

```text
P(X >= 9 | lambda = 3) = 0.0038
alert when errors >= 9: false-alarm rate 0.0038 per day, expected 1.4 false alarms a year
   day  errors  incident
0    1       6         0
1    2       4         0
2    3       4         0
3    4       5         0
4    5       2         0 

normal days: mean 2.950, var 3.229 (both should be about 3)
alerts on 5 days: 4 of 5 incidents caught, 1 false alarm(s)
chance an incident day (lambda = 12) crosses the threshold: 0.845
k  Binomial(1000, 0.003)  Poisson(3)
0                 0.0496      0.0498
1                 0.1491      0.1494
2                 0.2242      0.2240
3                 0.2244      0.2240
4                 0.1683      0.1680
binomial mean 3.0, var 2.991; Poisson mean = var = 3.0
plot saved to 02-03-05-e2.png
```

### 5-e3. Random arrivals and over-dispersion

**Read first:** [02-01-05-e3.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e3.md) (the data and the computation by hand). **Data:** generated in the script (20,052 rows, seed 42), generated in the script (5,000 rows, seed 42). The script:

1. Generates the data (20,052 rows, `np.random.default_rng(42)`), checks the gaps between customers, and counts customers per hour,
2. Compares the counts with Poisson(4),
3. Generates the data (5,000 rows, `np.random.default_rng(42)`) and measures var/mean (over-dispersion),
4. Compares the exact and Gaussian $P(X \le 110)$ for $\lambda = 100$,
5. Plots both shops' counts against Poisson(4).

**Run it**

```bash
python 02-03-05-e3.py
```

Expected output:

```text
   arrival_no  time_h
0           1  0.6011
1           2  1.1851
2           3  1.7813
3           4  1.8512
4           5  1.8728 

gaps between customers: mean 0.2493 h, sd 0.2501 h (exponential: sd = mean = 1/lambda = 0.25)
20052 arrivals in 5000 hours
counts per hour: mean 4.010, var 4.023, var/mean 1.003
 k   observed share   Poisson(4)
 0           0.0174       0.0183
 1           0.0776       0.0733
 2           0.1416       0.1465
 3           0.1954       0.1954
 4           0.1948       0.1954
 5           0.1528       0.1563
 6           0.1078       0.1042
 7           0.0594       0.0595
 8           0.0316       0.0298
varying rate: mean 4.039, var 12.369, var/mean 3.063
-> var/mean near 1 fits Poisson; well above 1 means a plain Poisson model is the wrong fit
P(X <= 110), lambda = 100: exact 0.8529, Gaussian approx 0.8531
plot saved to 02-03-05-e3.png
```

---

## Skewness and kurtosis

Theory: [Skewness and kurtosis](../02-01-theory/02-01-06-skewness-kurtosis.md)

### 6-e1. Eight delivery times

**Read first:** [02-01-06-e1.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e1.md) (the data and the computation by hand). **Data:** [02-03-06-e1-deliveries.csv](data/02-03-06-e1-deliveries.csv). The script:

1. Reads `data/02-03-06-e1-deliveries.csv` and prints the table of deviations and powers,
2. Computes skewness and kurtosis by hand and with `stats.skew` / `stats.kurtosis`,
3. Checks six known distributions: formula vs SciPy vs 1,000,000 simulated values,
4. Plots each parcel's $z^3$ and $z^4$.

**Run it**

```bash
python 02-03-06-e1.py
```

Expected output:

```text
   parcel_id  days
0          1     1
1          2     2
2          3     2
3          4     3
4          5     3
5          6     3
6          7     4
7          8    10 

 x      x-mu    (x-mu)^2    (x-mu)^3    (x-mu)^4
   1   -2.50      6.2500    -15.6250     39.0625
   2   -1.50      2.2500     -3.3750      5.0625
   2   -1.50      2.2500     -3.3750      5.0625
   3   -0.50      0.2500     -0.1250      0.0625
   3   -0.50      0.2500     -0.1250      0.0625
   3   -0.50      0.2500     -0.1250      0.0625
   4    0.50      0.2500      0.1250      0.0625
  10    6.50     42.2500    274.6250   1785.0625
sums           54.0000    252.0000   1834.5000
mean 3.5, median 3.0, variance 6.75, sigma 2.5981
skewness = 31.5000 / 17.5370 = 1.7962
kurtosis = 229.3125 / 45.5625 = 5.0329, excess = 2.0329
scipy skew           = 1.7962
scipy kurtosis       = 5.0329 (fisher=False)
scipy excess kurtosis= 2.0329 (default)
sample-corrected (bias=False): skew 2.2403, excess 5.6691
cube of the 10-day parcel: 274.625; the other seven together: -22.625

distribution        skew: formula  scipy   sample | excess: formula  scipy   sample
Gaussian N(0, 1)            0.000  0.000   -0.001 |           0.000  0.000   -0.005
Uniform(0, 1)               0.000  0.000   -0.001 |          -1.200 -1.200   -1.199
Exponential(1)              2.000  2.000    2.003 |           6.000  6.000    6.030
Laplace(0, 1)               0.000  0.000   -0.015 |           3.000  3.000    2.999
Binomial(10, 0.2)           0.474  0.474    0.474 |           0.025  0.025    0.026
Poisson(4)                  0.500  0.500    0.505 |           0.250  0.250    0.266
plot saved to 02-03-06-e1.png
```

### 6-e2. A right-skewed feature and the log transform

**Read first:** [02-01-06-e2.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e2.md) (the data and the computation by hand). **Data:** generated in the script (20,000 rows, seed 42). The script:

1. Generates the data (20,000 rows, `np.random.default_rng(42)`) and checks that log(price) looks Gaussian,
2. Prints mean, median, skewness and kurtosis of the prices next to the log-normal formulas,
3. Takes the log and prints them again,
4. Plots the histograms before and after.

**Run it**

```bash
python 02-03-06-e2.py
```

Expected output:

```text
   house_id  price_k
0         1    360.2
1         2    160.7
2         3    470.6
3         4    527.5
4         5     93.1 

log(price): mean 5.707 (log 300 = 5.704), sd 0.603
price        mean    360.89  median    299.70  skew  2.190  excess kurtosis  9.274
formula      mean    359.17  median    300.00  skew  2.260  excess kurtosis 10.273
houses priced above the mean: 38.0% (a symmetric shape would give 50%)
log(price)   mean      5.71  median      5.70  skew  0.004  excess kurtosis -0.004
price: |skew| = 2.19 -> strongly skewed
log(price): |skew| = 0.00 -> roughly symmetric
plot saved to 02-03-06-e2.png
```

### 6-e3. Heavy tails and 3-sigma days

**Read first:** [02-01-06-e3.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e3.md) (the data and the computation by hand). **Data:** generated in the script (2,520 rows, seed 42). The script:

1. Prints mean, sd, skewness and kurtosis of the Gaussian and t(5) models, and their tail probabilities,
2. Generates the data (2,520 rows, `np.random.default_rng(42)`) and compares its kurtosis and big days with 10 simulated Gaussian years,
3. Plots the densities with the data, and the tails on a log scale.

**Run it**

```bash
python 02-03-06-e3.py
```

Expected output:

```text
Gaussian     mean 0.00  sd 1.00  skew 0.00  excess kurtosis 0.00
Student t(5) mean 0.00  sd 1.00  skew 0.00  excess kurtosis 6.00

 move     P Gaussian     P t(5)    ratio   days/yr Gaussian  days/yr t(5)
> 2 sd     4.55e-02    4.93e-02      1.1            11.466        12.427
> 3 sd     2.70e-03    1.17e-02      4.3             0.680         2.955
> 4 sd     6.33e-05    3.57e-03     56.4             0.016         0.900
> 5 sd     5.73e-07    1.33e-03   2316.3             0.000         0.335

    day  change_pct
0    1       0.379
1    2       0.750
2    3      -0.019
3    4       0.633
4    5       0.538 

Gaussian sim sample sd 1.004, excess kurtosis  0.05, days beyond 3 sd: 8, largest move 3.62 sd
data         sample sd 1.000, excess kurtosis  4.28, days beyond 3 sd: 31, largest move 8.44 sd
(sample kurtosis of heavy-tailed data is itself noisy: a few extreme days decide it)
plot saved to 02-03-06-e3.png
```

---

## Confidence level

Theory: [Confidence level](../02-01-theory/02-01-07-confidence-level.md)

### 7-e1. Average height, and what 95% means

**Read first:** [02-01-07-e1.md](../02-01-theory/02-01-07-confidence-level-examples/02-01-07-e1.md) (the data and the computation by hand). **Data:** [02-03-07-e1-sample.csv](data/02-03-07-e1-sample.csv). The script:

1. Reads `data/02-03-07-e1-sample.csv` and computes the sample mean,
2. Builds the 90 / 95 / 99% intervals and the sample size for ±1 cm,
3. Repeats the study 10,000 times (simulation) to check the 95% promise,
4. Plots 50 of those intervals.

**Run it**

```bash
python 02-03-07-e1.py
```

Expected output:

```text
   person_id  height_cm
0          1      147.1
1          2      156.5
2          3      160.0
3          4      168.4
4          5      176.9 

n = 100, sample mean = 171.2 cm (sample sd 9.95; we use the known sigma = 10)
standard error = 10.0 / sqrt(100) = 1.0
90%: z = 1.645, margin 1.645, interval [169.56, 172.84]
95%: z = 1.960, margin 1.960, interval [169.24, 173.16]
99%: z = 2.576, margin 2.576, interval [168.62, 173.78]
n = 400: 95% margin = 0.980
for +/-1 cm at 95%: n = (z sigma / E)^2 = 384.1 -> 385 people
sample means: mean 169.995, sd 0.998 (SE 1.0)
95% intervals that contain the true mean: 0.9508
plot saved to 02-03-07-e1.png
```

### 7-e2. Is model B really better than model A?

**Read first:** [02-01-07-e2.md](../02-01-theory/02-01-07-confidence-level-examples/02-01-07-e2.md) (the data and the computation by hand). **Data:** generated in the script (2,000 rows, seed 42). The script:

1. Generates the data (2,000 rows, `np.random.default_rng(42)`) and counts each model's correct answers,
2. Computes each interval and the interval for the difference, with z and p-value,
3. Solves for the number of test cases needed,
4. Checks the coverage of the interval by simulation and plots the intervals.

**Run it**

```bash
python 02-03-07-e2.py
```

Expected output:

```text
  model  case_id  correct
0     A        1        0
1     A        2        0
2     A        3        0
3     A        4        0
4     A        5        1 

       sum  count  mean
model                  
A      850   1000  0.85
B      870   1000  0.87 

model A: accuracy 0.850, SE 0.0113, 95% CI [0.828, 0.872]
model B: accuracy 0.870, SE 0.0106, 95% CI [0.849, 0.891]
difference B - A = 0.020, SE 0.0155, 95% CI [-0.010, 0.050]
contains 0 -> not significant at the 5% level
z = 1.29, two-sided p-value = 0.197
test cases needed per model: 2,311
simulated: mean accuracy 0.8501, var 0.000127 (p(1-p)/n 0.000128), coverage 0.9486
plot saved to 02-03-07-e2.png
```

### 7-e3. A small sample with unknown sigma (the t interval)

**Read first:** [02-01-07-e3.md](../02-01-theory/02-01-07-confidence-level-examples/02-01-07-e3.md) (the data and the computation by hand). **Data:** [02-03-07-e3-batteries.csv](data/02-03-07-e3-batteries.csv). The script:

1. Reads `data/02-03-07-e3-batteries.csv` and computes mean, $s$ and SE,
2. Builds the t interval by hand and with `stats.t.interval`, and the too-narrow z interval,
3. Checks the coverage of both by simulation,
4. Plots the t density against the normal.

**Run it**

```bash
python 02-03-07-e3.py
```

Expected output:

```text
   battery_id  hours
0           1    9.8
1           2   10.4
2           3   11.1
3           4    9.5
4           5   10.9
5           6   10.2
6           7    9.9
7           8   10.7
8           9   10.0
9          10   10.5 

n = 10, mean = 10.300, s = 0.5121, SE = s / sqrt(n) = 0.1619
t value (df = 9) = 2.262  vs  z = 1.960
95% t interval: 10.300 +/- 0.366 = [9.934, 10.666]
95% z interval (too narrow): [9.983, 10.617]
scipy stats.t.interval: [9.934, 10.666]
  df =   4: t = 2.776
  df =   9: t = 2.262
  df =  29: t = 2.045
  df =  99: t = 1.984
coverage using z with s: 0.9198
coverage using t with s: 0.9512
plot saved to 02-03-07-e3.png
```

---

## Hypothesis testing

Theory: [Hypothesis testing](../02-01-theory/02-01-08-hypothesis-testing.md)

### 8-e1. Is this coin fair?

**Read first:** [02-01-08-e1.md](../02-01-theory/02-01-08-hypothesis-testing-examples/02-01-08-e1.md) (the data and the computation by hand). **Data:** [02-03-08-e1-coin-flips.csv](data/02-03-08-e1-coin-flips.csv). The script:

1. Reads the 100 flips and counts the heads (61),
2. Computes the two-sided p-value three ways: Gaussian approximation, exact `stats.binomtest`, and 100,000 simulated fair coins,
3. Compares the p-value with α = 0.01, 0.05 and 0.10, and does the one-sided test,
4. Plots the null distribution with the observed count and the rejection region.

**Run it**

```bash
python 02-03-08-e1.py
```

Expected output:

```text
   flip_no  heads
0        1      0
1        2      1
2        3      1
3        4      1
4        5      1 

n = 100 flips, k = 61 heads, share 0.61
H0: p = 0.5 (fair coin)    H1: p != 0.5 (two-sided)    alpha = 0.05

under H0: E[X] = 50, sd = 5;  z = (61 - 50) / 5 = 2.20
p-value, Gaussian approximation: 2 * P(Z > 2.20) = 0.0278
p-value, exact binomial (stats.binomtest): 0.0352
  = P(X >= 61) + P(X <= 39) = 0.0176 + 0.0176
alpha = 0.10: p = 0.0352 -> reject H0
alpha = 0.05: p = 0.0352 -> reject H0
alpha = 0.01: p = 0.0352 -> do not reject H0
one-sided p-value (H1: p > 0.5): 0.0176
simulation: share of fair-coin experiments at least as extreme as 61: 0.0357
rejection region at alpha = 0.05: X <= 39 or X >= 61
plot saved to 02-03-08-e1.png
```

### 8-e2. Type I errors: false alarms in A/A tests

**Read first:** [02-01-08-e2.md](../02-01-theory/02-01-08-hypothesis-testing-examples/02-01-08-e2.md) (the data and the computation by hand). **Data:** generated in the script (10,000 experiments × 2 groups × 1,000 visitors, seed 42). The script:

1. Generates 10,000 A/A experiments in which both groups have the same 10% conversion rate,
2. Runs a two-proportion z-test on each and counts how often p < 0.05 (the type I error rate),
3. Shows that p-values are uniform under H0, and what testing 20 metrics at once does (with and without Bonferroni),
4. Plots the histogram of p-values.

**Run it**

```bash
python 02-03-08-e2.py
```

Expected output:

```text
   experiment  conversions_a  conversions_b
0           1            106            109
1           2             87            100
2           3             96             93
3           4             96             96
4           5            110            107 

experiment 1: A 106/1000 = 0.106, B 109/1000 = 0.109, pooled 0.1075, SE 0.0139, z = 0.22, p = 0.829
alpha = 0.10: false alarms in 0.1040 of the A/A tests (expected 0.1)
alpha = 0.05: false alarms in 0.0532 of the A/A tests (expected 0.05)
alpha = 0.01: false alarms in 0.0113 of the A/A tests (expected 0.01)
smallest p-value seen: 0.00004  (rare events do happen if you run enough tests)
share of p-values per tenth: [0.104 0.1   0.096 0.094 0.103 0.1   0.089 0.105 0.12  0.089]

20 metrics, alpha = 0.05: P(at least one false alarm) = 1 - 0.95^20 = 0.642
simulated: 0.638
Bonferroni (alpha / 20 = 0.0025 per metric): 0.049
plot saved to 02-03-08-e2.png
```

### 8-e3. Type II errors and power: a filling machine

**Read first:** [02-01-08-e3.md](../02-01-theory/02-01-08-hypothesis-testing-examples/02-01-08-e3.md) (the data and the computation by hand). **Data:** [02-03-08-e3-bags.csv](data/02-03-08-e3-bags.csv). The script:

1. Reads the 25 bag weights and runs the z-test of H0: μ = 500 (not rejected),
2. Computes β and power by hand if the true mean is 495 g, and checks them by simulation,
3. Shows how power grows with the sample size and the size of the shift,
4. Plots the two sampling distributions with α and β shaded, and the power curve.

**Run it**

```bash
python 02-03-08-e3.py
```

Expected output:

```text
   bag_id  weight_g
0       1     497.3
1       2     498.8
2       3     497.5
3       4     492.8
4       5     502.6 

n = 25, mean = 497.0 g, SE = 10 / sqrt(25) = 2.0, z = -1.50, p = 0.1336
p > 0.05 -> do not reject H0. That is NOT proof that mu = 500.

reject H0 when the mean is below 496.08 or above 503.92
if mu = 495: power = P(mean < 496.08) + P(mean > 503.92) = 0.7054
type II error beta = 1 - power = 0.2946
simulated: rejected in 0.7063 of samples, missed (type II) in 0.2937
bags needed for 90% power: ((1.960 + 1.282) * 10 / 5)^2 = 42.0 -> 43

true mean    power n=25   power n=50   power n=100
  490        0.9988       1.0000       1.0000
  495        0.7054       0.9424       0.9988
  497        0.3230       0.5641       0.8508
  499        0.0791       0.1090       0.1701
  500        0.0500       0.0500       0.0500
plot saved to 02-03-08-e3.png
```

---

## T-tests

Theory: [T-tests](../02-01-theory/02-01-09-t-tests.md)

### 9-e1. One-sample t-test: are the cereal boxes underfilled?

**Read first:** [02-01-09-e1.md](../02-01-theory/02-01-09-t-tests-examples/02-01-09-e1.md) (the data and the computation by hand). **Data:** [02-03-09-e1-cereal-boxes.csv](data/02-03-09-e1-cereal-boxes.csv). The script:

1. Reads the 12 box weights, computes mean, sd and SE,
2. Computes t, the critical value and the two-sided and one-sided p-values by hand, then with `stats.ttest_1samp`,
3. Builds the 95% t interval and checks normality with Shapiro–Wilk,
4. Plots the data and the t distribution with the observed t.

**Run it**

```bash
python 02-03-09-e1.py
```

Expected output:

```text
    box_id  weight_g
0        1     498.2
1        2     501.1
2        3     495.6
3        4     497.9
4        5     499.3
5        6     494.8
6        7     500.2
7        8     496.5
8        9     498.7
9       10     495.9
10      11     497.4
11      12     499.0 

n = 12, mean = 497.883, s = 1.9197, SE = s / sqrt(n) = 0.5542
t = (497.883 - 500) / 0.5542 = -3.820, df = 11
two-sided p = 2 * P(T > |t|) = 0.00285
critical t (alpha = 0.05, two-sided, df = 11) = 2.201

stats.ttest_1samp: t = -3.820, p = 0.00285
one-sided (H1: mu < 500): p = 0.00142
95% CI for the mean: [496.66, 499.10]  (500 is outside -> same conclusion as the test)
effect size (Cohen's d) = (mean - 500) / s = -1.10
Shapiro-Wilk normality test: p = 0.983
plot saved to 02-03-09-e1.png
```

### 9-e2. Two-sample t-test: teaching method A vs B

**Read first:** [02-01-09-e2.md](../02-01-theory/02-01-09-t-tests-examples/02-01-09-e2.md) (the data and the computation by hand). **Data:** [02-03-09-e2-exam-scores.csv](data/02-03-09-e2-exam-scores.csv). The script:

1. Reads the 20 scores and summarises each method,
2. Runs Student's (pooled) and Welch's t-tests by hand and with `stats.ttest_ind`, and checks equal variances with Levene,
3. Gives the 95% CI for the difference and the effect size,
4. Plots the two groups with seaborn (boxplot + stripplot).

**Run it**

```bash
python 02-03-09-e2.py
```

Expected output:

```text
        count  mean     var    std
method                            
A          10  74.4  14.489  3.806
B          10  80.4  10.267  3.204 

pooled variance = 12.3778, SE of the difference = 1.5734
t = (80.4 - 74.4) / 1.5734 = 3.813, df = 18, p = 0.00127

stats.ttest_ind, equal_var=True : t = 3.813, p = 0.00127
stats.ttest_ind, equal_var=False: t = 3.813, p = 0.00133, df = 17.49 (Welch)
95% CI for mean(B) - mean(A): [2.69, 9.31]
effect size (Cohen's d) = difference / pooled sd = 1.71
Levene test for equal variances: p = 0.645
plot saved to 02-03-09-e2.png
```

### 9-e3. Paired t-test: blood pressure before and after

**Read first:** [02-01-09-e3.md](../02-01-theory/02-01-09-t-tests-examples/02-01-09-e3.md) (the data and the computation by hand). **Data:** [02-03-09-e3-blood-pressure.csv](data/02-03-09-e3-blood-pressure.csv). The script:

1. Reads the 8 before/after pairs and computes the differences,
2. Runs the paired t-test by hand, with `stats.ttest_rel` and as a one-sample test on the differences,
3. Runs the wrong (independent) test on the same data to show how it hides the effect,
4. Plots each patient's before and after values.

**Run it**

```bash
python 02-03-09-e3.py
```

Expected output:

```text
   patient_id  before  after  diff
0           1     142    136     6
1           2     138    135     3
2           3     150    144     6
3           4     145    141     4
4           5     160    151     9
5           6     135    133     2
6           7     148    142     6
7           8     152    147     5 

mean difference = 5.125, sd = 2.1671, SE = 0.7662, t = 6.689, df = 7
two-sided p = 0.000280

stats.ttest_rel: t = 6.689, p = 0.000280
95% CI for the mean drop: [3.31, 6.94] mmHg
same as stats.ttest_1samp(diff, 0): p = 0.000280

wrong (independent groups): t = 1.425, p = 0.1761 -> not significant!
why: sd between patients = 8.05, sd of the differences = 2.17
plot saved to 02-03-09-e3.png
```

---

## Chi-square test

Theory: [Chi-square test](../02-01-theory/02-01-10-chi-square-test.md)

### 10-e1. Goodness of fit: is the die fair?

**Read first:** [02-01-10-e1.md](../02-01-theory/02-01-10-chi-square-test-examples/02-01-10-e1.md) (the data and the computation by hand). **Data:** [02-03-10-e1-die-rolls.csv](data/02-03-10-e1-die-rolls.csv). The script:

1. Reads the 120 rolls and counts each face,
2. Computes χ² by hand and with `stats.chisquare` (df = 5),
3. Simulates how often the test catches a loaded die,
4. Plots observed against expected counts.

**Run it**

```bash
python 02-03-10-e1.py
```

Expected output:

```text
   roll_no  face
0        1     6
1        2     2
2        3     6
3        4     5
4        5     5 

face  observed  expected  (O-E)^2/E
  1       14       20.0     1.800
  2       22       20.0     0.200
  3       18       20.0     0.200
  4       25       20.0     1.250
  5       16       20.0     0.800
  6       25       20.0     1.250
chi2 = 5.500, df = 5, p = P(chi2_5 > 5.50) = 0.3579
critical value at alpha = 0.05: 11.070

stats.chisquare: chi2 = 5.500, p = 0.3579 -> no evidence the die is unfair
loaded die (P(six) = 1/3): chi-square test rejects in 0.952 of 5,000 simulated runs of 120 rolls
plot saved to 02-03-10-e1.png
```

### 10-e2. Test of independence: does the ad version change the click rate?

**Read first:** [02-01-10-e2.md](../02-01-theory/02-01-10-chi-square-test-examples/02-01-10-e2.md) (the data and the computation by hand). **Data:** [02-03-10-e2-ad-clicks.csv](data/02-03-10-e2-ad-clicks.csv). The script:

1. Reads the 600 visitors and builds the ad × clicked table with `pd.crosstab`,
2. Computes the expected counts, χ², df = 2 and p by hand and with `stats.chi2_contingency`,
3. Computes Cramér's V and the standardised residuals per cell,
4. Plots the observed table and the residuals as seaborn heatmaps.

**Run it**

```bash
python 02-03-10-e2.py
```

Expected output:

```text
   visitor_id ad  clicked
0           1  C        0
1           2  A        0
2           3  C        0
3           4  B        0
4           5  B        0 

clicked  click  no click
ad                      
A           30       170
B           46       154
C           24       176 

expected counts:
 clicked  click  no click
ad                      
A        33.33    166.67
B        33.33    166.67
C        33.33    166.67
chi2 = 9.312, df = 2, p = 0.0095

stats.chi2_contingency: chi2 = 9.312, p = 0.0095, dof = 2
click rates: {'A': 0.15, 'B': 0.23, 'C': 0.12}
Cramer's V (strength, 0 to 1) = 0.125  -> a real but small association
B vs C: p = 0.0057  (Yates-corrected), p = 0.0038 (uncorrected)
plot saved to 02-03-10-e2.png
```

### 10-e3. Goodness of fit to a distribution: do hotline calls follow a Poisson?

**Read first:** [02-01-10-e3.md](../02-01-theory/02-01-10-chi-square-test-examples/02-01-10-e3.md) (the data and the computation by hand). **Data:** [02-03-10-e3-hotline-calls.csv](data/02-03-10-e3-hotline-calls.csv). The script:

1. Reads 200 hourly call counts and estimates λ,
2. Computes the expected number of hours for each count under Poisson(λ) and merges the tail so every expected count is at least 5,
3. Tests the fit with `stats.chisquare(..., ddof=1)`,
4. Plots observed against expected hours.

**Run it**

```bash
python 02-03-10-e3.py
```

Expected output:

```text
   hour  calls
0     1      1
1     2      5
2     3      3
3     4      3
4     5      3 

200 hours, mean = 2.980 calls per hour (lambda estimate), variance = 2.743

calls  observed  expected  (O-E)^2/E
    0      11      10.16    0.070
    1      24      30.27    1.300
    2      47      45.11    0.080
    3      53      44.81    1.499
    4      28      33.38    0.867
    5      23      19.89    0.485
    6       7       9.88    0.840
   7+       7       6.50    0.038
chi2 = 5.178, df = 8 - 1 - 1 = 6, p = 0.5212
stats.chisquare(obs, exp, ddof=1): chi2 = 5.178, p = 0.5212 -> Poisson fits
against Poisson(4) (lambda fixed in advance, ddof=0): p = 8.8e-11 -> rejected
plot saved to 02-03-10-e3.png
```

---

## ANOVA

Theory: [ANOVA](../02-01-theory/02-01-11-anova.md)

### 11-e1. One-way ANOVA by hand: three fertilisers

**Read first:** [02-01-11-e1.md](../02-01-theory/02-01-11-anova-examples/02-01-11-e1.md) (the data and the computation by hand). **Data:** [02-03-11-e1-plant-growth.csv](data/02-03-11-e1-plant-growth.csv). The script:

1. Reads the 15 plants and computes group means and the grand mean,
2. Builds the ANOVA table by hand (SSB, SSW, df, MS, F) and checks it with `stats.f_oneway`,
3. Computes the critical F and η²,
4. Plots the groups (seaborn stripplot) and the F distribution.

**Run it**

```bash
python 02-03-11-e1.py
```

Expected output:

```text
fertiliser
A    [20, 22, 19, 24, 20]
B    [25, 27, 24, 28, 26]
C    [22, 23, 21, 25, 24]
Name: growth_cm, dtype: object 

            count  mean  var
fertiliser                  
A               5  21.0  4.0
B               5  26.0  2.5
C               5  23.0  2.5 

grand mean = 23.3333
SSB = 63.3333, SSW = 36.0000, SST = 99.3333 (= SSB + SSW: 99.3333)

ANOVA table
source    SS        df   MS        F       p
between    63.333    2    31.667   10.556  0.00227
within     36.000   12     3.000
total      99.333   14
critical F(2, 12) at alpha = 0.05: 3.885
eta squared (share of variation explained by fertiliser) = SSB / SST = 0.638

stats.f_oneway: F = 10.556, p = 0.00227
plot saved to 02-03-11-e1.png
```

### 11-e2. Why not three t-tests? The multiple-comparisons problem

**Read first:** [02-01-11-e2.md](../02-01-theory/02-01-11-anova-examples/02-01-11-e2.md) (the data and the computation by hand). **Data:** generated in the script (10,000 experiments × 3 groups × 10 values, seed 42). The script:

1. Generates 10,000 experiments with three groups from the same distribution,
2. Counts false alarms for three pairwise t-tests, Bonferroni, and one ANOVA,
3. Repeats for 2 to 6 groups,
4. Plots the false-alarm rates.

**Run it**

```bash
python 02-03-11-e2.py
```

Expected output:

```text
first experiment, group means: [46.64 52.7  51.16]

any of the 3 t-tests p < 0.05      : 0.1233
  formula if the tests were independent: 1 - 0.95^3 = 0.1426 (they share groups, so a bit less)
Bonferroni: any t-test p < 0.05 / 3 : 0.0456
one ANOVA F-test p < 0.05           : 0.0509

groups  pairs  P(false alarm) with pairwise t-tests   with ANOVA
  2       1     0.052                                 0.052
  3       3     0.130                                 0.058
  4       6     0.191                                 0.048
  5      10     0.288                                 0.048
  6      15     0.352                                 0.051
plot saved to 02-03-11-e2.png
```

### 11-e3. Four couriers, then which pairs differ? (Tukey's HSD)

**Read first:** [02-01-11-e3.md](../02-01-theory/02-01-11-anova-examples/02-01-11-e3.md) (the data and the computation by hand). **Data:** [02-03-11-e3-couriers.csv](data/02-03-11-e3-couriers.csv). The script:

1. Reads 120 parcels and summarises each courier,
2. Runs the ANOVA by hand and with `stats.f_oneway`, and checks equal variances with Levene,
3. Runs Tukey's HSD (`stats.tukey_hsd`) for all six pairs,
4. Plots box plots and the Tukey intervals.

**Run it**

```bash
python 02-03-11-e3.py
```

Expected output:

```text
   parcel_id courier  hours
0          1   North   30.6
1          2   North   20.8
2          3   North   19.6
3          4   North   22.7
4          5   North   31.3 

         count    mean    std
courier                      
North       30  24.757  3.187
East        30  24.363  4.714
South       30  28.380  4.672
West        30  24.593  4.233 

SSB = 328.76 (df 3), SSW = 2091.69 (df 116), F = 6.077
stats.f_oneway: F = 6.077, p = 7.05e-04
equal variances? Levene p = 0.394

Tukey HSD (difference = row - column)
pair             diff     95% CI              p
North - East     0.39   [ -2.46,   3.25]   0.9841  
North - South   -3.62   [ -6.48,  -0.77]   0.0068 *
North - West     0.16   [ -2.69,   3.02]   0.9988  
 East - South   -4.02   [ -6.87,  -1.16]   0.0021 *
 East - West    -0.23   [ -3.09,   2.63]   0.9967  
South - West     3.79   [  0.93,   6.64]   0.0042 *
plot saved to 02-03-11-e3.png
```

---

## Correlation

Theory: [Correlation](../02-01-theory/02-01-12-correlation.md)

### 12-e1. Pearson r by hand: study hours and exam score

**Read first:** [02-01-12-e1.md](../02-01-theory/02-01-12-correlation-examples/02-01-12-e1.md) (the data and the computation by hand). **Data:** [02-03-12-e1-study-hours.csv](data/02-03-12-e1-study-hours.csv). The script:

1. Reads 8 students and builds the deviation table,
2. Computes Sxy, Sxx, Syy, r, the covariance and r²,
3. Tests ρ = 0 by hand and with `stats.pearsonr`, and builds Fisher's z interval,
4. Plots the points coloured by quadrant.

**Run it**

```bash
python 02-03-12-e1.py
```

Expected output:

```text
 student_id  hours  score   dx      dy    dxdy   dx2        dy2
          1      2     55 -2.5 -11.375 28.4375  6.25 129.390625
          2      3     60 -1.5  -6.375  9.5625  2.25  40.640625
          3      5     68  0.5   1.625  0.8125  0.25   2.640625
          4      1     50 -3.5 -16.375 57.3125 12.25 268.140625
          5      4     65 -0.5  -1.375  0.6875  0.25   1.890625
          6      6     70  1.5   3.625  5.4375  2.25  13.140625
          7      8     85  3.5  18.625 65.1875 12.25 346.890625
          8      7     78  2.5  11.625 29.0625  6.25 135.140625 

means: x = 4.500, y = 66.375
Sxy = 196.500, Sxx = 42.000, Syy = 937.875
r = 196.500 / sqrt(42.000 * 937.875) = 0.9901
covariance = Sxy / (n - 1) = 28.0714;  r = cov / (sx * sy) = 0.9901
r^2 = 0.9802: 98% of the variation in score goes with the variation in hours

test of H0 rho = 0: t = 17.251, df = 6, p = 0.000002
stats.pearsonr: r = 0.9901, p = 0.000002
95% CI for rho: [0.944, 0.998]
np.corrcoef:
[[1.     0.9901]
 [0.9901 1.    ]]
plot saved to 02-03-12-e1.png
```

### 12-e2. Spearman rho: when the relation is curved or has outliers

**Read first:** [02-01-12-e2.md](../02-01-theory/02-01-12-correlation-examples/02-01-12-e2.md) (the data and the computation by hand). **Data:** [02-03-12-e2-app-downloads.csv](data/02-03-12-e2-app-downloads.csv). The script:

1. Reads 8 days of downloads and ranks both columns,
2. Computes Spearman's ρ by hand and with `stats.spearmanr`, and compares with Pearson (all days, without day 8, on the log),
3. Shows the effect of one typing error on both coefficients,
4. Plots the raw data and the ranks.

**Run it**

```bash
python 02-03-12-e2.py
```

Expected output:

```text
 day  downloads  rank_day  rank_downloads   d
   1         10       1.0             1.0 0.0
   2         14       2.0             2.0 0.0
   3         20       3.0             3.0 0.0
   4         30       4.0             4.0 0.0
   5         45       5.0             5.0 0.0
   6         70       6.0             6.0 0.0
   7        110       7.0             7.0 0.0
   8        400       8.0             8.0 0.0 

Spearman by hand: rho = 1 - 6 * 0 / (8 * 63) = 1.0000
stats.spearmanr: rho = 1.0000
stats.pearsonr : r   = 0.7531, p = 0.0310

days 1-7 only: Pearson r = 0.9321, Spearman rho = 1.0000
Pearson on log(downloads), all 8 days: r = 0.9735

10 points on a line: Pearson 0.996, Spearman 1.000
last point typed as -40: Pearson -0.363, Spearman 0.455
plot saved to 02-03-12-e2.png
```

### 12-e3. A correlation matrix and a seaborn heatmap: house prices

**Read first:** [02-01-12-e3.md](../02-01-theory/02-01-12-correlation-examples/02-01-12-e3.md) (the data and the computation by hand). **Data:** [02-03-12-e3-houses.csv](data/02-03-12-e3-houses.csv). The script:

1. Reads 500 houses and computes the correlation matrix with `df.corr()`,
2. Sorts the correlations with price, compares Pearson with Spearman, and tests every pair,
3. Shows a U-shaped relation whose correlation is about 0,
4. Draws the matrix as a seaborn heatmap.

**Run it**

```bash
python 02-03-12-e3.py
```

Expected output:

```text
   house_id  size_m2  rooms  age_years  distance_km  price_k
0         1     75.2      2       23.1          2.6    246.8
1         2     87.8      3        6.0         16.8    158.6
2         3    106.2      3        6.8          0.8    313.6
3         4    138.4      4       17.0         13.3    319.7
4         5     86.9      3       34.0          9.5    220.0 

Pearson correlation matrix:
              size_m2  rooms  age_years  distance_km  price_k
size_m2        1.000  0.797      0.035       -0.057    0.859
rooms          0.797  1.000      0.033       -0.059    0.705
age_years      0.035  0.033      1.000       -0.026   -0.144
distance_km   -0.057 -0.059     -0.026        1.000   -0.418
price_k        0.859  0.705     -0.144       -0.418    1.000 

correlation of each column with price (sorted):
size_m2        0.859
rooms          0.705
distance_km   -0.418
age_years     -0.144 

largest |Pearson - Spearman| difference: 0.116

pair                     r        p
    size_m2 - rooms         0.797   5.1e-111
    size_m2 - age_years     0.035   4.3e-01
    size_m2 - distance_km  -0.057   2.0e-01
    size_m2 - price_k       0.859   8.8e-147
      rooms - age_years     0.033   4.6e-01
      rooms - distance_km  -0.059   1.9e-01
      rooms - price_k       0.705   2.6e-76
  age_years - distance_km  -0.026   5.6e-01
  age_years - price_k      -0.144   1.2e-03
distance_km - price_k      -0.418   1.6e-22

U-shape y = x^2: Pearson r = -0.057, Spearman = -0.045 -> both near 0 although y depends completely on x
plot saved to 02-03-12-e3.png
```

---

## Linear regression

Theory: [Linear regression](../02-01-theory/02-01-13-linear-regression.md)

### 13-e1. Least squares by hand: advertising spend and sales

**Read first:** [02-01-13-e1.md](../02-01-theory/02-01-13-linear-regression-examples/02-01-13-e1.md) (the data and the computation by hand). **Data:** [02-03-13-e1-ads-sales.csv](data/02-03-13-e1-ads-sales.csv). The script:

1. Reads 6 months and builds the deviation table,
2. Computes slope and intercept by hand, the residuals, SSE, SST and R²,
3. Checks with `np.polyfit` and `stats.linregress`, and shows other slopes give a larger SSE,
4. Plots the line and the residuals.

**Run it**

```bash
python 02-03-13-e1.py
```

Expected output:

```text
 month  ad_spend  sales   dx      dy    dxdy  dx2
     1         1      3 -2.5 -4.6667 11.6667 6.25
     2         2      5 -1.5 -2.6667  4.0000 2.25
     3         3      6 -0.5 -1.6667  0.8333 0.25
     4         4      9  0.5  1.3333  0.6667 0.25
     5         5     10  1.5  2.3333  3.5000 2.25
     6         6     13  2.5  5.3333 13.3333 6.25 

xbar = 3.500, ybar = 7.6667, Sxy = 34.000, Sxx = 17.500
slope     b1 = Sxy / Sxx = 34.000 / 17.500 = 1.9429
intercept b0 = ybar - b1 xbar = 7.6667 - 1.9429 * 3.5 = 0.8667
fitted line: sales = 0.867 + 1.943 * ad_spend

 month  ad_spend  sales  fitted  residual   res2
     1         1      3  2.8095    0.1905 0.0363
     2         2      5  4.7524    0.2476 0.0613
     3         3      6  6.6952   -0.6952 0.4834
     4         4      9  8.6381    0.3619 0.1310
     5         5     10 10.5810   -0.5810 0.3375
     6         6     13 12.5238    0.4762 0.2268

SSE = 1.2762, SST = 67.3333, R^2 = 1 - SSE / SST = 0.9810
check: r = 0.9905, r^2 = 0.9810
residuals sum to -2.7e-15 (always 0 with an intercept)
prediction for 7 k$: 14.467 k units

np.polyfit(x, y, 1)       -> slope, intercept = [1.9429 0.8667]
stats.linregress(x, y)    -> slope 1.9429, intercept 0.8667, r 0.9905
slope 1.643: SSE = 2.8512
slope 1.943: SSE = 1.2762
slope 2.243: SSE = 2.8512
plot saved to 02-03-13-e1.png
```

### 13-e2. Fitting with linregress: how sure is the slope? (flat prices)

**Read first:** [02-01-13-e2.md](../02-01-theory/02-01-13-linear-regression-examples/02-01-13-e2.md) (the data and the computation by hand). **Data:** [02-03-13-e2-flats.csv](data/02-03-13-e2-flats.csv). The script:

1. Reads 200 flats and describes them,
2. Fits with `stats.linregress`: slope, SE, t-test and 95% CI, R² and residual sd,
3. Predicts at 100 m² with a confidence interval and a prediction interval, and checks the residuals,
4. Plots the line with the prediction band, and the residuals.

**Run it**

```bash
python 02-03-13-e2.py
```

Expected output:

```text
   flat_id  size_m2  price_k
0        1     91.1    252.7
1        2    111.6    318.1
2        3     58.1    156.7
3        4     98.2    282.6
4        5    118.7    328.3 

       size_m2  price_k
count   200.00   200.00
mean     88.96   263.49
std      33.75    89.13
min      31.00    86.20
25%      59.03   194.20
50%      87.60   259.45
75%     117.50   335.45
max     148.80   450.10 

slope b1     = 2.5308 k per m^2   (SE 0.0537)
intercept b0 = 38.356 k        (SE 5.106)
r = 0.9582, R^2 = 0.9182
test H0 slope = 0: t = b1 / SE = 47.14, p = 1.4e-109
95% CI for the slope: 2.5308 +/- 1.972 * 0.0537 = [2.425, 2.637]
residual sd s = sqrt(SSE / (n - 2)) = 25.558 k

prediction at 100 m^2: 291.44 k
  95% CI for the mean price of all 100 m^2 flats: [287.69, 295.19]
  95% prediction interval for one flat         : [240.90, 341.98]

residual checks: mean -9.7e-15, skewness 0.219, Shapiro-Wilk p = 0.050
plot saved to 02-03-13-e2.png
```

### 13-e3. Multiple regression: several features at once (house prices)

**Read first:** [02-01-13-e3.md](../02-01-theory/02-01-13-linear-regression-examples/02-01-13-e3.md) (the data and the computation by hand). **Data:** [02-03-12-e3-houses.csv](data/02-03-12-e3-houses.csv). The script:

1. Reads the 500 houses and builds the design matrix with a column of 1s,
2. Solves with `np.linalg.lstsq`, computes SEs, t and p from s²(XᵀX)⁻¹, R² and adjusted R²,
3. Compares with size-only regression, predicts one house, and computes standardised coefficients,
4. Plots predicted against actual price and the standardised coefficients.

**Run it**

```bash
python 02-03-13-e3.py
```

Expected output:

```text
   house_id  size_m2  rooms  age_years  distance_km  price_k
0         1     75.2      2       23.1          2.6    246.8
1         2     87.8      3        6.0         16.8    158.6
2         3    106.2      3        6.8          0.8    313.6
3         4    138.4      4       17.0         13.3    319.7
4         5     86.9      3       34.0          9.5    220.0 

coefficient        estimate      SE        t        p
intercept          46.003     5.530     8.32   8.7e-16
size_m2             2.578     0.072    35.88   8.5e-140
rooms               3.487     1.744     2.00   4.6e-02
age_years          -0.998     0.074   -13.52   1.1e-35
distance_km        -4.341     0.158   -27.39   3.1e-101

R^2 = 0.9083, adjusted R^2 = 0.9076, residual sd = 28.59 k
the data were generated with 50 + 2.4 size + 8 rooms - 1.1 age - 4 distance + noise (sd 30)

size only: price = -24.43 + 2.739 size, R^2 = 0.7376
in the multiple model the size coefficient is smaller: part of 'size' was really 'rooms' (r = 0.80 between them)

predicted price for 120 m^2, 4 rooms, 10 years, 5 km: 337.6 k
standardised coefficients (effect of +1 sd, in sd of price): size_m2 0.809, rooms 0.045, age_years -0.184, distance_km -0.374
plot saved to 02-03-13-e3.png
```

---

## Exploratory data analysis

Theory: [Exploratory data analysis](../02-01-theory/02-01-14-eda.md)

### 14-e1. Perform exploratory data analysis: a student data set

**Read first:** [02-01-14-e1.md](../02-01-theory/02-01-14-eda-examples/02-01-14-e1.md) (the data and the computation by hand). **Data:** [02-03-14-students.csv](data/02-03-14-students.csv). The script:

1. Reads 300 students: size, types, `describe()`, category counts, missing values,
2. Finds outliers with the IQR rule and spots the impossible 99,
3. Cleans the data (99 to missing, fill with medians) and describes shapes, groups and correlations,
4. Plots a histogram, box plots and a correlation heatmap with seaborn.

**Run it**

```bash
python 02-03-14-e1.py
```

Expected output:

```text
shape: 300 rows x 8 columns
student_id          int64
school                str
method                str
study_hours       float64
sleep_hours       float64
attendance_pct    float64
score               int64
passed              int64 

   student_id school method  study_hours  sleep_hours  attendance_pct  score  passed
0           1      Y      A          5.2          7.6            88.0     65       1
1           2      Y      A         12.2          8.5            89.0    100       1
2           3      X      B          6.2          8.3            74.0     78       1
3           4      Y      A          3.4          6.5            87.0     59       0
4           5      Y      B          5.6          7.1            79.0     71       1 

       study_hours  sleep_hours  attendance_pct   score
count       300.00       294.00          296.00  300.00
mean          6.32         6.98           84.75   71.51
std           5.91         1.00            9.14   11.99
min           0.80         4.00           60.00   43.00
25%           4.20         6.30           79.00   62.00
50%           5.80         6.95           85.00   71.00
75%           7.82         7.70           91.00   79.25
max          99.00        10.00          100.00  100.00 

school
X     94
Y    112
Z     94 

method
A    169
B    131 

pass rate: 0.700

missing values per column:
sleep_hours       6
attendance_pct    4 

study_hours     Q1   4.20  Q3   7.83  IQR  3.62  fences [ -1.24,  13.26]  outliers: 1 -> values [99.0]
sleep_hours     Q1   6.30  Q3   7.70  IQR  1.40  fences [  4.20,   9.80]  outliers: 3 -> values [4.0, 10.0, 10.0]
attendance_pct  Q1  79.00  Q3  91.00  IQR 12.00  fences [ 61.00, 109.00]  outliers: 1 -> values [60.0]
score           Q1  62.00  Q3  79.25  IQR 17.25  fences [ 36.12, 105.12]  outliers: 0
study_hours = 99 is impossible (more than 14 hours a day): a typing error, not a real outlier

fill 1 missing study_hours with the median 5.8
fill 6 missing sleep_hours with the median 6.95
fill 4 missing attendance_pct with the median 85.0
missing after cleaning: 0

study_hours     mean   6.01  median   5.80  sd  2.47  skew  0.190  excess kurtosis -0.660
sleep_hours     mean   6.97  median   6.95  sd  0.99  skew -0.060  excess kurtosis  0.059
attendance_pct  mean  84.75  median  85.00  sd  9.08  skew -0.162  excess kurtosis -0.452
score           mean  71.51  median  71.00  sd 11.99  skew  0.094  excess kurtosis -0.577

score by method:
         count   mean    std
method                     
A         169  70.82  12.79
B         131  72.40  10.87

score by school:
         count   mean    std
school                     
X          94  71.55  11.67
Y         112  74.38  11.71
Z          94  68.05  11.86

pass rate by method:
 method
A    0.651
B    0.763

correlation matrix:
                 study_hours  sleep_hours  attendance_pct  score
study_hours           1.000        0.036          -0.061  0.810
sleep_hours           0.036        1.000           0.015  0.158
attendance_pct       -0.061        0.015           1.000  0.057
score                 0.810        0.158           0.057  1.000
plot saved to 02-03-14-e1.png
```

### 14-e2. Conduct hypothesis tests on what the EDA suggested

**Read first:** [02-01-14-e2.md](../02-01-theory/02-01-14-eda-examples/02-01-14-e2.md) (the data and the computation by hand). **Data:** [02-03-14-students.csv](data/02-03-14-students.csv). The script:

1. Reads and cleans the data as in e1,
2. Runs a Welch t-test, ANOVA + Tukey, a chi-square test and two correlation tests,
3. Prints a summary table and applies Bonferroni,
4. Plots a boxplot, a pointplot of school means and a regplot with seaborn.

**Run it**

```bash
python 02-03-14-e2.py
```

Expected output:

```text
300 students after cleaning

1. score: method A mean 70.82 (n 169), B mean 72.40 (n 131)
   Welch t = 1.152, df = 295.4, p = 0.2504, 95% CI for B - A [-1.12, 4.27]

2. score by school: means X 71.55, Y 74.38, Z 68.05
   ANOVA F = 7.404, p = 0.0007
   Tukey X - Y: diff  -2.82, p = 0.2003
   Tukey X - Z: diff   3.50, p = 0.1039
   Tukey Y - Z: diff   6.32, p = 0.0004

3. passed by method:
passed   0    1
method         
A       59  110
B       31  100
   pass rates {'A': 0.651, 'B': 0.763}
   chi-square = 3.926, dof = 1, p = 0.0475

4. study_hours vs score: Pearson r = 0.810 (p = 4.8e-71), Spearman rho = 0.800

5. sleep_hours vs score: Pearson r = 0.158 (p = 6.1e-03), Spearman rho = 0.128

summary (alpha = 0.05)
question                   test                        p-value  decision
score: method B vs A       Welch t-test               2.50e-01  do not reject H0
score: school X / Y / Z    one-way ANOVA              7.28e-04  reject H0
passed vs method           chi-square independence    4.75e-02  reject H0
study_hours vs score       Pearson correlation        4.78e-71  reject H0
sleep_hours vs score       Pearson correlation        6.08e-03  reject H0

5 tests: Bonferroni threshold 0.010; decisions that change: ['passed vs method']
plot saved to 02-03-14-e2.png
```

### 14-e3. Apply linear regression: predict the score from all features

**Read first:** [02-01-14-e3.md](../02-01-theory/02-01-14-eda-examples/02-01-14-e3.md) (the data and the computation by hand). **Data:** [02-03-14-students.csv](data/02-03-14-students.csv). The script:

1. Reads and cleans the data, turns school and method into dummies with `pd.get_dummies`,
2. Fits the multiple regression with `np.linalg.lstsq`, with SE, t and p for every coefficient,
3. Compares with study hours alone, checks on a 240/60 train/test split, and predicts one student,
4. Plots predicted against actual, residuals against fitted, and a Q–Q plot.

**Run it**

```bash
python 02-03-14-e3.py
```

Expected output:

```text
features: ['study_hours', 'sleep_hours', 'attendance_pct', 'method_B', 'school_Y', 'school_Z']
   study_hours  sleep_hours  attendance_pct  method_B  school_Y  school_Z
0          5.2          7.6            88.0       0.0       1.0       0.0
1         12.2          8.5            89.0       0.0       1.0       0.0
2          6.2          8.3            74.0       1.0       0.0       0.0
3          3.4          6.5            87.0       0.0       1.0       0.0
4          5.6          7.1            79.0       1.0       1.0       0.0 

coefficient         estimate     SE       t       p
intercept             23.468   4.480    5.24   3.1e-07
study_hours            3.905   0.149   26.23   7.1e-79
sleep_hours            1.589   0.373    4.26   2.7e-05
attendance_pct         0.148   0.041    3.65   3.1e-04
method_B               2.471   0.740    3.34   9.5e-04
school_Y               2.196   0.890    2.47   1.4e-02
school_Z              -3.126   0.926   -3.38   8.3e-04

R^2 = 0.7261, residual sd = 6.34 points
the data were generated with 15 + 4 study + 2 sleep + 0.2 attendance + 3 [B] + 2 [Y] - 3 [Z] + noise (sd 6)

study_hours only: score = 47.89 + 3.927 study_hours, R^2 = 0.6561
train on 240, test on 60: test R^2 = 0.7770, test RMSE = 5.42 points
predicted score: 8 h study, 7.5 h sleep, 90% attendance, method B, school Z -> 79.3

residuals: mean 2.7e-13, sd 6.34, skew -0.083, Shapiro-Wilk p = 0.732
plot saved to 02-03-14-e3.png
```

---

## Supplementary s1. Generating random data for different distributions

> **Supplementary.** This is not a case study and has no by-hand walkthrough. It shows how the generated datasets in the
> case studies are made, so you can make your own practice data, and how to describe a dataset with summary statistics.
> Read [02-02 Libraries, section 2](../02-02-lib/README.md#2-numpy-random-numbers) first.

**Script:** [02-03-s1-random-data.py](02-03-s1-random-data.py). It:

1. Makes **one** generator, `rng = np.random.default_rng(42)`, and draws 100,000 values from each of eight distributions:
   normal, uniform, exponential, log-normal, Bernoulli, binomial, Poisson and Student t,
2. Prints a **summary table for each distribution**, every statistic next to its theoretical value from `scipy.stats`
   (`d.mean()`, `d.var()`, `d.median()`, `d.ppf(q)`, `d.support()`, `d.stats(moments="sk")`):

   | Statistic | What it tells you | Code |
   |-----------|-------------------|------|
   | mean, variance, standard deviation | centre and spread | `x.mean()`, `x.var(ddof=1)`, `x.std(ddof=1)` |
   | median, mode | the middle value; the most common value (discrete only) | `np.median(x)`, `np.unique(x, return_counts=True)` |
   | minimum, maximum | the range seen (theory: the support, often infinite) | `x.min()`, `x.max()` |
   | percentiles 5, 25, 50, 75, 95 | where 5%, 25%, ... of the data lie below | `np.percentile(x, [5, 25, 50, 75, 95])` |
   | IQR = P75 - P25 | spread of the middle half, robust to outliers | from the percentiles |
   | skewness, excess kurtosis | asymmetry and tail weight (0 and 0 for a Gaussian) | `stats.skew(x)`, `stats.kurtosis(x)` |
   | **90%, 95% and 99% confidence intervals** for the mean | $\bar x \pm t \cdot s/\sqrt n$, side by side so the widening is visible; each says whether it contains the true mean | `stats.t.ppf((1 + level) / 2, n - 1)` |

3. Shows that a CI from only 100 draws is far wider than one from 100,000,
4. Shows that the same seed gives the same draws again, and another seed gives different ones,
5. Plots each histogram on top of the theoretical pdf (continuous) or pmf (discrete),
6. Saves the first 1,000 draws of each distribution to [data/02-03-s1-random-data.csv](data/02-03-s1-random-data.csv) with `DataFrame.to_csv`, and reads it back with `pd.read_csv`.

Other summaries you will meet: the **standard error** $s/\sqrt n$ (printed with the CIs), the **coefficient of variation**
$s/\bar x$ (spread relative to the mean), and `stats.describe(x)`, which returns n, min/max, mean, variance, skewness and kurtosis in one call.

NumPy and SciPy name the parameters differently. These are the pairs the script uses:

| Distribution | NumPy draw | Matching `scipy.stats` object | Mean, variance |
|--------------|------------|-------------------------------|----------------|
| Gaussian | `rng.normal(170, 10, n)` (mean, **sd**) | `stats.norm(170, 10)` | $\mu$, $\sigma^2$ |
| Uniform | `rng.uniform(0, 10, n)` (low, high) | `stats.uniform(loc=0, scale=10)` (scale = high - low) | $(a+b)/2$, $(b-a)^2/12$ |
| Exponential | `rng.exponential(5, n)` (scale = mean) | `stats.expon(scale=5)` | $\beta$, $\beta^2$ |
| Log-normal | `rng.lognormal(np.log(300), 0.6, n)` (mean, sd **of the log**) | `stats.lognorm(0.6, scale=300)` | $e^{m + s^2/2}$, $(e^{s^2} - 1)e^{2m + s^2}$ |
| Bernoulli | `rng.binomial(1, 0.3, n)` | `stats.bernoulli(0.3)` | $p$, $p(1-p)$ |
| Binomial | `rng.binomial(10, 0.2, n)` | `stats.binom(10, 0.2)` | $np$, $np(1-p)$ |
| Poisson | `rng.poisson(4, n)` | `stats.poisson(4)` | $\lambda$, $\lambda$ |
| Student t | `rng.standard_t(5, n)` | `stats.t(5)` | 0, $\nu/(\nu-2)$ |

![Seeded random draws against the theoretical curves](02-03-s1-random-data.png)

**Run it**

```bash
python 02-03-s1-random-data.py
```

Expected output:

```text
100,000 draws each, seed 42

distribution          mean   formula        var    formula
normal_170_10      169.958   170.000    100.743    100.000
uniform_0_10         4.990     5.000      8.339      8.333
exponential_5        4.994     5.000     25.065     25.000
lognormal_300      358.892   359.165  55030.827  55899.342
bernoulli_0.3        0.298     0.300      0.209      0.210
binomial_10_0.2      2.002     2.000      1.592      1.600
poisson_4            4.003     4.000      4.018      4.000
student_t_5         -0.001     0.000      1.648      1.667

=== normal_170_10 (continuous, n = 100,000) ===
statistic                          sample         theory
mean                             169.9577       170.0000
variance                         100.7430       100.0000
standard deviation                10.0371        10.0000
median                           169.9100       170.0000
minimum                          126.1089           -inf
maximum                          220.0724            inf
percentile 5                     153.4165       153.5515
percentile 25                    163.2148       163.2551
percentile 50                    169.9100       170.0000
percentile 75                    176.6967       176.7449
percentile 95                    186.4649       186.4485
IQR (P75 - P25)                   13.4818        13.4898
skewness                           0.0068         0.0000
excess kurtosis                    0.0228         0.0000
confidence intervals for the mean (SE = s / sqrt(n) = 0.0317, true mean 170.0000):
  90%: t = 1.645, [169.9055, 170.0099], width 0.1044, contains the true mean
  95%: t = 1.960, [169.8955, 170.0199], width 0.1244, contains the true mean
  99%: t = 2.576, [169.8759, 170.0394], width 0.1635, contains the true mean

=== uniform_0_10 (continuous, n = 100,000) ===
statistic                          sample         theory
mean                               4.9901         5.0000
variance                           8.3388         8.3333
standard deviation                 2.8877         2.8868
median                             4.9752         5.0000
minimum                            0.0002         0.0000
maximum                           10.0000        10.0000
percentile 5                       0.5092         0.5000
percentile 25                      2.4776         2.5000
percentile 50                      4.9752         5.0000
percentile 75                      7.4927         7.5000
percentile 95                      9.4997         9.5000
IQR (P75 - P25)                    5.0151         5.0000
skewness                           0.0086         0.0000
excess kurtosis                   -1.2020        -1.2000
confidence intervals for the mean (SE = s / sqrt(n) = 0.0091, true mean 5.0000):
  90%: t = 1.645, [4.9751, 5.0051], width 0.0300, contains the true mean
  95%: t = 1.960, [4.9722, 5.0080], width 0.0358, contains the true mean
  99%: t = 2.576, [4.9666, 5.0136], width 0.0470, contains the true mean

=== exponential_5 (continuous, n = 100,000) ===
statistic                          sample         theory
mean                               4.9938         5.0000
variance                          25.0647        25.0000
standard deviation                 5.0065         5.0000
median                             3.4468         3.4657
minimum                            0.0002         0.0000
maximum                           61.3059            inf
percentile 5                       0.2641         0.2565
percentile 25                      1.4486         1.4384
percentile 50                      3.4468         3.4657
percentile 75                      6.9180         6.9315
percentile 95                     14.9317        14.9787
IQR (P75 - P25)                    5.4693         5.4931
skewness                           2.0316         2.0000
excess kurtosis                    6.2136         6.0000
confidence intervals for the mean (SE = s / sqrt(n) = 0.0158, true mean 5.0000):
  90%: t = 1.645, [4.9677, 5.0198], width 0.0521, contains the true mean
  95%: t = 1.960, [4.9627, 5.0248], width 0.0621, contains the true mean
  99%: t = 2.576, [4.9530, 5.0345], width 0.0816, contains the true mean

=== lognormal_300 (continuous, n = 100,000) ===
statistic                          sample         theory
mean                             358.8916       359.1652
variance                      55,030.8273    55,899.3416
standard deviation               234.5865       236.4304
median                           299.9736       300.0000
minimum                           23.6391         0.0000
maximum                        3,605.8841            inf
percentile 5                     111.1878       111.8177
percentile 25                    200.8598       200.1543
percentile 50                    299.9736       300.0000
percentile 75                    449.2948       449.6531
percentile 95                    803.0947       804.8812
IQR (P75 - P25)                  248.4350       249.4988
skewness                           2.1495         2.2601
excess kurtosis                    8.6539        10.2734
confidence intervals for the mean (SE = s / sqrt(n) = 0.7418, true mean 359.1652):
  90%: t = 1.645, [357.6714, 360.1118], width 2.4404, contains the true mean
  95%: t = 1.960, [357.4376, 360.3456], width 2.9079, contains the true mean
  99%: t = 2.576, [356.9807, 360.8025], width 3.8217, contains the true mean

=== bernoulli_0.3 (discrete, n = 100,000) ===
statistic                          sample         theory
mean                               0.2980         0.3000
variance                           0.2092         0.2100
standard deviation                 0.4574         0.4583
median                             0.0000         0.0000
mode (most common value)           0.0000         0.0000
minimum                            0.0000         0.0000
maximum                            1.0000         1.0000
percentile 5                       0.0000         0.0000
percentile 25                      0.0000         0.0000
percentile 50                      0.0000         0.0000
percentile 75                      1.0000         1.0000
percentile 95                      1.0000         1.0000
IQR (P75 - P25)                    1.0000         1.0000
skewness                           0.8834         0.8729
excess kurtosis                   -1.2195        -1.2381
confidence intervals for the mean (SE = s / sqrt(n) = 0.0014, true mean 0.3000):
  90%: t = 1.645, [0.2956, 0.3003], width 0.0048, contains the true mean
  95%: t = 1.960, [0.2951, 0.3008], width 0.0057, contains the true mean
  99%: t = 2.576, [0.2942, 0.3017], width 0.0075, contains the true mean

=== binomial_10_0.2 (discrete, n = 100,000) ===
statistic                          sample         theory
mean                               2.0023         2.0000
variance                           1.5919         1.6000
standard deviation                 1.2617         1.2649
median                             2.0000         2.0000
mode (most common value)           2.0000         2.0000
minimum                            0.0000         0.0000
maximum                            9.0000        10.0000
percentile 5                       0.0000         0.0000
percentile 25                      1.0000         1.0000
percentile 50                      2.0000         2.0000
percentile 75                      3.0000         3.0000
percentile 95                      4.0000         4.0000
IQR (P75 - P25)                    2.0000         2.0000
skewness                           0.4741         0.4743
excess kurtosis                    0.0390         0.0250
confidence intervals for the mean (SE = s / sqrt(n) = 0.0040, true mean 2.0000):
  90%: t = 1.645, [1.9958, 2.0089], width 0.0131, contains the true mean
  95%: t = 1.960, [1.9945, 2.0102], width 0.0156, contains the true mean
  99%: t = 2.576, [1.9921, 2.0126], width 0.0206, contains the true mean

=== poisson_4 (discrete, n = 100,000) ===
statistic                          sample         theory
mean                               4.0034         4.0000
variance                           4.0180         4.0000
standard deviation                 2.0045         2.0000
median                             4.0000         4.0000
mode (most common value)           3.0000         3.0000
minimum                            0.0000         0.0000
maximum                           15.0000            inf
percentile 5                       1.0000         1.0000
percentile 25                      3.0000         3.0000
percentile 50                      4.0000         4.0000
percentile 75                      5.0000         5.0000
percentile 95                      8.0000         8.0000
IQR (P75 - P25)                    2.0000         2.0000
skewness                           0.5076         0.5000
excess kurtosis                    0.2574         0.2500
confidence intervals for the mean (SE = s / sqrt(n) = 0.0063, true mean 4.0000):
  90%: t = 1.645, [3.9930, 4.0138], width 0.0209, contains the true mean
  95%: t = 1.960, [3.9910, 4.0158], width 0.0248, contains the true mean
  99%: t = 2.576, [3.9871, 4.0197], width 0.0327, contains the true mean

=== student_t_5 (continuous, n = 100,000) ===
statistic                          sample         theory
mean                              -0.0008         0.0000
variance                           1.6482         1.6667
standard deviation                 1.2838         1.2910
median                             0.0010         0.0000
minimum                          -20.3539           -inf
maximum                           14.2513            inf
percentile 5                      -2.0136        -2.0150
percentile 25                     -0.7311        -0.7267
percentile 50                      0.0010         0.0000
percentile 75                      0.7243         0.7267
percentile 95                      2.0086         2.0150
IQR (P75 - P25)                    1.4554         1.4534
skewness                          -0.0264         0.0000
excess kurtosis                    4.5014         6.0000
confidence intervals for the mean (SE = s / sqrt(n) = 0.0041, true mean 0.0000):
  90%: t = 1.645, [-0.0075, 0.0059], width 0.0134, contains the true mean
  95%: t = 1.960, [-0.0088, 0.0071], width 0.0159, contains the true mean
  99%: t = 2.576, [-0.0113, 0.0096], width 0.0209, contains the true mean

normal_170_10, first 100 draws only: 95% CI [167.96, 171.04], width 3.08, 24.8x wider than with all 100,000 draws (expected about sqrt(1000) = 31.6x; the small sample's own sd moves it)

first 3 normal draws: [173.047 159.6   177.505]  again with seed 42: [173.047 159.6   177.505]
different seed (7)  : [170.012 172.987 167.259]

saved data/02-03-s1-random-data.csv: 1000 rows x 9 columns
 row  normal_170_10  uniform_0_10  exponential_5  lognormal_300  bernoulli_0.3  binomial_10_0.2  poisson_4  student_t_5
   1       173.0472        4.6538         5.7360      1244.1250              0                0          4      -0.0511
   2       159.6002        9.8208         0.8204       140.4766              0                2          2       0.3567
   3       177.5045        9.9197         1.4741       327.4807              0                1          2       0.8229
read back, mean of poisson_4 over 1,000 rows: 4.028
plot saved to 02-03-s1-random-data.png
```

What to notice:

- With 100,000 draws the sample mean, variance and percentiles land within about 1% of the theory.
- Skewness and kurtosis are the noisiest. For the heavy-tailed log-normal and Student t, the sample kurtosis is clearly
  below the theory (8.7 vs 10.3, 4.5 vs 6.0), because a few extreme draws decide it.
- The 99% interval is always the widest and the 90% the narrowest. All 24 intervals here contain the true mean, but
  over many runs about 1 in 10 of the 90% intervals would miss it.
- Poisson(4) has two modes, 3 and 4 (equal probability); the code reports the first.

---

**Back:** [← 02-01 Probability and statistics theory](../02-01-theory/README.md) · **Libraries:** [02-02 Libraries](../02-02-lib/README.md)
