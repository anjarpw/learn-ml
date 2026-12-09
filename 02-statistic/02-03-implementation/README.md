# Probability and Statistics Implementation in Python

Code for the case studies of [02-01 Probability and statistics theory](../02-01-theory/README.md).
The functions used here are explained briefly in [02-02 Libraries](../02-02-lib/README.md).

**Read the by-hand walkthrough first, then run the script.** Every case study has two files with matching numbers:
`02-01-theory/<topic page>-examples/02-01-0N-eK.md` explains the problem and the computation step by step (no code), and
`02-03-implementation/02-03-0N-eK.py` (this folder) does the same computation in Python and checks it by simulation.
**N** is the theory page (1 Bayes, 2 expectation, 3 Gaussian, 4 binomial, 5 Poisson, 6 skewness and kurtosis, 7 confidence level), **K** is the case study (e1, e2, e3).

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

## How to run

### 1. Check Python and install the libraries

Open a terminal and run:

```bash
python --version
```

On Windows, if `python` is not found or opens the Microsoft Store, use `py` instead (`py --version`) and type `py` wherever this guide says `python`.

These examples need NumPy, SciPy, Matplotlib and pandas (for reading the CSV files). Install them once:

```bash
python -m pip install numpy scipy matplotlib pandas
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

**Back:** [← 02-01 Probability and statistics theory](../02-01-theory/README.md) · **Libraries:** [02-02 Libraries](../02-02-lib/README.md)
