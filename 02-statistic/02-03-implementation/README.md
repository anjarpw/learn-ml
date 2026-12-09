# Probability and Statistics Implementation in Python

Code for the case studies of [02-01 Probability and statistics theory](../02-01-theory/README.md).

**Read the by-hand walkthrough first, then run the script.** Every case study has two files with matching numbers:
`02-01-theory/<topic page>-examples/02-01-0N-eK.md` explains the problem and the computation step by step (no code), and
`02-03-implementation/02-03-0N-eK.py` (this folder) does the same computation in Python and checks it by simulation.
**N** is the theory page (1 Bayes, 3 Gaussian, 4 binomial, 5 Poisson, 6 skewness and kurtosis), **K** is the case study (e1, e2, e3).
Pages 2 (expectation) and 7 (confidence level) have no case studies yet.

Every script:

1. answers its question with NumPy / SciPy,
2. **checks the numbers**: the formula (for example $E[X] = np$, $\text{Var}(X) = np(1-p)$, or $E[X]$ as a sum or an integral) against a simulation of many random values,
3. saves a plot as a `.png` with the same name as the script, in this folder (no window opens; the same picture is in the walkthrough).

## Summary

| # | Topic | Case study | Walkthrough (read first) | Script |
|---|-------|------------|--------------------------|--------|
| 1-e1 | Bayes' theorem | A positive test for a rare disease | [02-01-01-e1.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e1.md) | [02-03-01-e1.py](02-03-01-e1.py) |
| 1-e2 | Bayes' theorem | A tiny Naive Bayes spam filter | [02-01-01-e2.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e2.md) | [02-03-01-e2.py](02-03-01-e2.py) |
| 1-e3 | Bayes' theorem | Which machine made the defective part? | [02-01-01-e3.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e3.md) | [02-03-01-e3.py](02-03-01-e3.py) |
| 3-e1 | Gaussian | Adult heights | [02-01-03-e1.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e1.md) | [02-03-03-e1.py](02-03-03-e1.py) |
| 3-e2 | Gaussian | Bolt diameters in a factory | [02-01-03-e2.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e2.md) | [02-03-03-e2.py](02-03-03-e2.py) |
| 3-e3 | Gaussian | Averaging noisy sensor readings | [02-01-03-e3.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e3.md) | [02-03-03-e3.py](02-03-03-e3.py) |
| 4-e1 | Binomial | Spam in the next 10 emails | [02-01-04-e1.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e1.md) | [02-03-04-e1.py](02-03-04-e1.py) |
| 4-e2 | Binomial | A classifier's test score | [02-01-04-e2.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e2.md) | [02-03-04-e2.py](02-03-04-e2.py) |
| 4-e3 | Binomial | Airline overbooking | [02-01-04-e3.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e3.md) | [02-03-04-e3.py](02-03-04-e3.py) |
| 5-e1 | Poisson | Help desk tickets | [02-01-05-e1.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e1.md) | [02-03-05-e1.py](02-03-05-e1.py) |
| 5-e2 | Poisson | Alerting on server errors | [02-01-05-e2.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e2.md) | [02-03-05-e2.py](02-03-05-e2.py) |
| 5-e3 | Poisson | Random arrivals and over-dispersion | [02-01-05-e3.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e3.md) | [02-03-05-e3.py](02-03-05-e3.py) |
| 6-e1 | Skewness and kurtosis | Eight delivery times | [02-01-06-e1.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e1.md) | [02-03-06-e1.py](02-03-06-e1.py) |
| 6-e2 | Skewness and kurtosis | A right-skewed feature and the log transform | [02-01-06-e2.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e2.md) | [02-03-06-e2.py](02-03-06-e2.py) |
| 6-e3 | Skewness and kurtosis | Heavy tails and 3-sigma days | [02-01-06-e3.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e3.md) | [02-03-06-e3.py](02-03-06-e3.py) |

## How to run

### 1. Check Python and install the libraries

Open a terminal and run:

```bash
python --version
```

On Windows, if `python` is not found or opens the Microsoft Store, use `py` instead (`py --version`) and type `py` wherever this guide says `python`.

These examples need NumPy, SciPy and Matplotlib. Install them once:

```bash
python -m pip install numpy scipy matplotlib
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

**Read first:** [02-01-01-e1.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e1.md) (the computation by hand). The script:

1. Builds the 2 × 2 table of counts for 10,000 people and reads $P(D \mid +)$ off the *positive* column,
2. Computes the same number with the formula, plus $P(\text{healthy} \mid -)$,
3. Simulates 1,000,000 people with random sickness and random test errors and counts the share of positives who are sick,
4. Repeats the calculation for priors 0.1%, 1%, 10% and 50%, and for a second positive test,
5. Plots the posterior against the prior on a log axis.

**Run it**

```bash
python 02-03-01-e1.py
```

Expected output:

```text
            positive  negative     total
sick              95         5       100
healthy          990      8910      9900
total           1085      8915     10000
P(sick | +) from the table   = 95 / 1085 = 0.0876
P(+) = 0.1085
P(sick | +) from the formula = 0.0876
P(healthy | -)               = 0.9994
simulation: 108,339 positives, of which sick 0.0869
prior   0.1% -> posterior after one positive 0.0094
prior   1.0% -> posterior after one positive 0.0876
prior  10.0% -> posterior after one positive 0.5135
prior  50.0% -> posterior after one positive 0.9048
after a second positive (independent errors): 0.4769
plot saved to 02-03-01-e1.png
```

### 1-e2. A tiny Naive Bayes spam filter

**Read first:** [02-01-01-e2.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e2.md) (the computation by hand). The script:

1. Computes the likelihoods and the posterior for three emails (free + winner, free only, meeting only),
2. Repeats the first email in log-odds, printing how much each word moves the score,
3. Simulates 1,000,000 emails from the same model and checks the share of spam among those with exactly free + winner,
4. Plots the posterior for all 8 combinations of the three words.

**Run it**

```bash
python 02-03-01-e2.py
```

Expected output:

```text
free + winner : P(words|spam) = 0.14250, P(words|ham) = 0.00030, likelihood ratio  475.00 -> P(spam | words) = 0.9969
free only     : P(words|spam) = 0.33250, P(words|ham) = 0.02970, likelihood ratio   11.20 -> P(spam | words) = 0.8818
meeting only  : P(words|spam) = 0.01750, P(words|ham) = 0.37620, likelihood ratio    0.05 -> P(spam | words) = 0.0301

prior log-odds -0.405
  'free' present: +2.303 -> log-odds +1.897
  'winner' present: +3.401 -> log-odds +5.298
  'meeting' absent : +0.460 -> log-odds +5.758
back to a probability: 1 / (1 + e^-5.758) = 0.9969

simulation: 56,937 emails with free + winner, share spam 0.9972
plot saved to 02-03-01-e2.png
```

### 1-e3. Which machine made the defective part?

**Read first:** [02-01-01-e3.md](../02-01-theory/02-01-01-bayes-theorem-examples/02-01-01-e3.md) (the computation by hand). The script:

1. Computes $P(\text{def})$ and the three posteriors, and checks them by simulating 2,000,000 parts,
2. Walks through the box part by part, printing the belief after each defective part and at the end,
3. Recomputes the final belief in one step with `stats.binom.pmf` and confirms both ways agree,
4. Plots the belief in each machine after every part.

**Run it**

```bash
python 02-03-01-e3.py
```

Expected output:

```text
P(defective) = 0.005 + 0.006 + 0.010 = 0.021
machine A: prior 0.50, P(def and A) 0.005, P(A | defective) = 0.2381
machine B: prior 0.30, P(def and B) 0.006, P(B | defective) = 0.2857
machine C: prior 0.20, P(def and C) 0.010, P(C | defective) = 0.4762
simulation: A 0.2389, B 0.2859, C 0.4752
after part  7 (DEFECTIVE): A 0.271, B 0.306, C 0.423
after part 18 (DEFECTIVE): A 0.122, B 0.249, C 0.630
after part 22 (DEFECTIVE): A 0.036, B 0.142, C 0.822
after part 40 (ok): A 0.066, B 0.217, C 0.717
3 defects in 40 parts, all at once: A 0.066, B 0.217, C 0.717
step-by-step equals all-at-once: True
plot saved to 02-03-01-e3.png
```

---

## Gaussian

Theory: [Gaussian distribution](../02-01-theory/02-01-03-gaussian-distribution.md)

### 3-e1. Adult heights

**Read first:** [02-01-03-e1.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e1.md) (the computation by hand). The script:

1. Integrates $x f(x)$, $x^2 f(x)$ and $(x-\mu)^2 f(x)$ numerically with `integrate.quad` (over $\mu \pm 12\sigma$, where all the area is),
2. Computes the areas with `.cdf` / `.sf` and the percentiles with `.ppf`,
3. Simulates 100,000 heights, compares the sample mean and variance with 170 and 100, and counts the share within 1, 2 and 3 σ,
4. Plots the histogram of the simulation over the density.

**Run it**

```bash
python 02-03-03-e1.py
```

Expected output:

```text
E[X]   by integral = 170.0000   (formula mu = 170.0)
Var(X) by integral = 100.0000   (formula sigma^2 = 100.0)
E[X^2] - mu^2      = 100.0000   (same thing, shortcut form)
P(X > 185)        = 0.0668
P(160 < X < 180)  = 0.6827
P(X > 200)        = 0.00135
95th percentile   = 186.4 cm
a doorway 99% of people fit under: 193.3 cm
sample mean = 169.991 vs mu = 170.0
sample var  = 100.027 vs sigma^2 = 100.0
share within 1 sigma: 0.6839 (theory 0.6827)
share within 2 sigma: 0.9546 (theory 0.9545)
share within 3 sigma: 0.9971 (theory 0.9973)
plot saved to 02-03-03-e1.png
```

### 3-e2. Bolt diameters in a factory

**Read first:** [02-01-03-e2.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e2.md) (the computation by hand). The script:

1. Defines `scrap_rate(mean, sd)` = area below the low limit + area above the high limit,
2. Computes the centred rate, the expected scrap count and cost per 10,000 bolts,
3. Repeats it for the drifted mean and solves for the required $\sigma$ with `ppf`,
4. Simulates 200,000 bolts to check the mean, variance and scrap rate,
5. Plots both machines with the spec limits.

**Run it**

```bash
python 02-03-03-e2.py
```

Expected output:

```text
z of the limits = 2.5
scrap rate (centred)    = 1.2419%
expected scrapped per 10,000: 124.2 +/- 11.1
expected scrap cost per 10,000: 49.68
scrap rate (mean 10.02) = 6.7040%  (5.4x worse)
for 0.1% scrap: z = 3.291, sigma <= 0.0152 mm
sample mean = 9.99995 vs mu = 10.0
sample var  = 3.990e-04 vs sigma^2 = 4.000e-04
simulated scrap rate = 1.2600%
plot saved to 02-03-03-e2.png
```

### 3-e3. Averaging noisy sensor readings

**Read first:** [02-01-03-e3.md](../02-01-theory/02-01-03-gaussian-distribution-examples/02-01-03-e3.md) (the computation by hand). The script:

1. Repeats "take $n$ readings and average" 20,000 times for $n$ = 1, 4, 16, 64 and compares the variance of the averages with $\sigma^2/n$,
2. Computes the number of readings for a ±0.1 °C margin,
3. Does the same with uniform noise and checks how often the average lands within 1.96 SE (95% for a Gaussian),
4. Plots the four histograms side by side.

**Run it**

```bash
python 02-03-03-e3.py
```

Expected output:

```text
 n   mean of averages   var of averages   sigma^2/n
 1            25.0035           0.24929     0.25000
 4            24.9983           0.06234     0.06250
16            25.0014           0.01567     0.01562
64            25.0003           0.00384     0.00391
readings needed for +/-0.1 degC at 95%: 97
uniform noise, n =  1: var 0.25040 (sigma^2/n 0.25000), share within 1.96 SE = 1.000 (Gaussian: 0.950)
uniform noise, n = 30: var 0.00828 (sigma^2/n 0.00833), share within 1.96 SE = 0.951 (Gaussian: 0.950)
plot saved to 02-03-03-e3.png
```

---

## Binomial

Theory: [Binomial distribution](../02-01-theory/02-01-04-binomial-distribution.md)

### 4-e1. Spam in the next 10 emails

**Read first:** [02-01-04-e1.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e1.md) (the computation by hand). The script:

1. Computes the pmf by hand with `math.comb` and checks it against `stats.binom.pmf`,
2. Answers the four questions (using `cdf` for "at most"),
3. Computes $E[X]$ and $\text{Var}(X)$ from the sums, both as $E[(X-\mu)^2]$ and as $E[X^2] - \mu^2$,
4. Simulates 100,000 batches of 10 emails and compares the sample mean and variance,
5. Plots the pmf next to the simulated frequencies.

**Run it**

```bash
python 02-03-04-e1.py
```

Expected output:

```text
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
sample mean = 1.9976, sample var = 1.6049
simulated P(X <= 2) = 0.6774
plot saved to 02-03-04-e1.png
```

### 4-e2. A classifier's test score

**Read first:** [02-01-04-e2.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e2.md) (the computation by hand). The script:

1. Prints the mean, variance and sd of the count and of the accuracy,
2. Finds the middle 95% of scores with `ppf(0.025)` and `ppf(0.975)`,
3. Compares the exact tail `sf(179)` with the Gaussian approximation,
4. Simulates 100,000 pairs of test runs for two equal models and measures how often they differ by 3+ points,
5. Plots the distribution of the test accuracy with the middle 95% shaded.

**Run it**

```bash
python 02-03-04-e2.py
```

Expected output:

```text
E[correct] = n p = 170.0,  Var = n p (1-p) = 25.50,  sd = 5.05
accuracy: mean 0.85,  sd = sqrt(p (1-p) / n) = 0.0252
95% of test runs score between 160 and 180 correct (80.0% to 90.0%)
P(at least 180 correct): exact 0.0255, Gaussian approx 0.0300
simulated accuracy: mean 0.8500, var 0.000640 (formula 0.000638)
two equal models differ by 3 points or more in 44.3% of runs
plot saved to 02-03-04-e2.png
```

### 4-e3. Airline overbooking

**Read first:** [02-01-04-e3.md](../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e3.md) (the computation by hand). The script:

1. Defines `summary(t)`, which sums over every possible show-up count to get $P(\text{overbooked})$, $E[\text{bumped}]$ and expected profit,
2. Prints the mean and variance for $t = 105$ and checks everything by simulating 200,000 flights,
3. Tries every ticket count from 100 to 115 and picks the safest and the most profitable,
4. Plots expected profit and overbooking risk against tickets sold.

**Run it**

```bash
python 02-03-04-e3.py
```

Expected output:

```text
t = 105: E[show] = t p = 96.6, Var = t p (1-p) = 7.728
P(overbooked) = 0.0706, E[bumped] = 0.1080, E[profit] = 20,935
simulated: mean 96.600, var 7.752, P(overbooked) 0.0708, mean bumped 0.1083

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

**Read first:** [02-01-05-e1.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e1.md) (the computation by hand). The script:

1. Prints the table $P(X=k)$ for $k = 0..6$ by hand and with SciPy,
2. Computes the quiet and busy probabilities,
3. Computes $E[X]$, $E[X(X-1)]$ and $\text{Var}(X)$ from sums over $k = 0..59$ (the rest is negligible),
4. Scales $\lambda$ for other windows and finds the 95% / 99% capacity with `ppf`,
5. Simulates 100,000 hours and plots the pmf next to the simulated shares.

**Run it**

```bash
python 02-03-05-e1.py
```

Expected output:

```text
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
sample mean = 4.0028, sample var = 3.9985  (both should be 4.0)
simulated P(X >= 7) = 0.1113
plot saved to 02-03-05-e1.png
```

### 5-e2. Alerting on server errors

**Read first:** [02-01-05-e2.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e2.md) (the computation by hand). The script:

1. Computes the p-value of 9 errors,
2. Finds the threshold with `ppf(0.99) + 1` and its false-alarm rate,
3. Simulates a year (360 normal days at $\lambda = 3$, 5 incident days at $\lambda = 12$), applies the alert and counts hits and false alarms,
4. Checks the mean and variance of the normal days and prints the binomial-vs-Poisson table,
5. Plots the year with the incident days in red and the threshold as a dashed line.

**Run it**

```bash
python 02-03-05-e2.py
```

Expected output:

```text
P(X >= 9 | lambda = 3) = 0.0038
alert when errors >= 9: false-alarm rate 0.0038 per day, expected 1.4 false alarms a year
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

**Read first:** [02-01-05-e3.md](../02-01-theory/02-01-05-poisson-distribution-examples/02-01-05-e3.md) (the computation by hand). The script:

1. Draws exponential gaps, adds them up to arrival times over 5,000 hours, and counts arrivals per hour,
2. Compares mean, variance and the share of each count with Poisson(4),
3. Draws a different rate for every hour from a Gamma distribution, then a Poisson count, and measures var/mean,
4. Compares the exact $P(X \le 110)$ for $\lambda = 100$ with the Gaussian approximation,
5. Plots both sets of counts against the Poisson(4) pmf.

**Run it**

```bash
python 02-03-05-e3.py
```

Expected output:

```text
20090 arrivals in 5000 hours
counts per hour: mean 4.018, var 3.878, var/mean 0.965
 k   observed share   Poisson(4)
 0           0.0148       0.0183
 1           0.0722       0.0733
 2           0.1442       0.1465
 3           0.1966       0.1954
 4           0.1966       0.1954
 5           0.1596       0.1563
 6           0.1096       0.1042
 7           0.0574       0.0595
 8           0.0292       0.0298
varying rate: mean 4.037, var 12.256, var/mean 3.036
-> var/mean near 1 fits Poisson; well above 1 means a plain Poisson model is the wrong fit
P(X <= 110), lambda = 100: exact 0.8529, Gaussian approx 0.8531
plot saved to 02-03-05-e3.png
```

---

## Skewness and kurtosis

Theory: [Skewness and kurtosis](../02-01-theory/02-01-06-skewness-kurtosis.md)

### 6-e1. Eight delivery times

**Read first:** [02-01-06-e1.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e1.md) (the computation by hand). The script:

1. Prints the table of deviations and their powers, with column sums,
2. Computes skewness and kurtosis by hand and with `stats.skew` / `stats.kurtosis`,
3. Shows SciPy's two conventions: `kurtosis()` is **excess** by default (`fisher=False` for plain kurtosis), and `bias=False` for the small-sample correction,
4. Checks six distributions: formula vs `dist.stats(moments='sk')` vs 1,000,000 simulated values,
5. Plots each parcel's $z^3$ and $z^4$.

**Run it**

```bash
python 02-03-06-e1.py
```

Expected output:

```text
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

**Read first:** [02-01-06-e2.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e2.md) (the computation by hand). The script:

1. Draws 20,000 log-normal prices and prints mean, median, skewness and excess kurtosis,
2. Prints the same numbers from the formulas (`stats.lognorm(...).stats(moments='sk')`),
3. Counts the share of houses above the mean price,
4. Takes `np.log` and prints the numbers again, then applies the rule of thumb to both,
5. Plots the histograms before and after with the mean and median marked.

**Run it**

```bash
python 02-03-06-e2.py
```

Expected output:

```text
price        mean    357.76  median    300.03  skew  2.142  excess kurtosis  8.263
formula      mean    359.17  median    300.00  skew  2.260  excess kurtosis 10.273
houses priced above the mean: 38.3% (a symmetric shape would give 50%)
log(price)   mean      5.70  median      5.70  skew -0.032  excess kurtosis  0.006
price: |skew| = 2.14 -> strongly skewed
log(price): |skew| = 0.03 -> roughly symmetric
plot saved to 02-03-06-e2.png
```

### 6-e3. Heavy tails and 3-sigma days

**Read first:** [02-01-06-e3.md](../02-01-theory/02-01-06-skewness-kurtosis-examples/02-01-06-e3.md) (the computation by hand). The script:

1. Builds both distributions and prints mean, sd, skewness and excess kurtosis with `.stats(moments='mvsk')`,
2. Prints $P(|X| > k\,\text{sd})$ for $k$ = 2 to 5, the ratio, and the expected number of days per year,
3. Simulates 10 years (2,520 days) of each and counts the days beyond 3 sd and the largest move,
4. Plots both densities with a histogram of the simulated t data, and the right tails on a log scale.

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
Gaussian     sample sd 1.004, excess kurtosis  0.05, days beyond 3 sd: 8, largest move 3.62 sd
Student t(5) sample sd 0.988, excess kurtosis  2.82, days beyond 3 sd: 27, largest move 6.33 sd
(sample kurtosis of heavy-tailed data is itself noisy: a few extreme days decide it)
plot saved to 02-03-06-e3.png
```

---

**Back:** [← 02-01 Probability and statistics theory](../02-01-theory/README.md)
