# Probability and Statistics Theory

How to update a belief with evidence (Bayes), how to average over every possible outcome (expectation and variance), the three distributions that show up everywhere in ML (Gaussian, binomial, Poisson),
how to describe a distribution's shape (skewness and kurtosis), how to say how sure you are about an estimate (confidence level),
how to decide whether an effect is real (hypothesis tests: t-tests, chi-square, ANOVA), how two variables move together (correlation, linear regression),
and how to put it all together on a real dataset (exploratory data analysis).
This part is **theory only**, worked by hand with small numbers. The Python versions live in
[02-03 Implementation](../02-03-implementation/), numbered the same way (page 02-01-**NN** goes with scripts 02-03-**NN**-e1/e2/e3).

## Pages

Read them in order. Each page ends with a **Next** link.

| # | Page | What you learn |
|---|------|----------------|
| 1 | [Bayes' theorem and a medical-test case study](02-01-01-bayes-theorem.md) | prior, likelihood, sensitivity, specificity, false positives, posterior, a table of 10,000 people |
| 2 | [Expectation and variance](02-01-02-expectation.md) | `E[X] = Σ x p(x)` (discrete) and `∫ x f(x) dx` (continuous), `Var(X) = E[(X-μ)²] = E[X²] - μ²`, rules for sums |
| 3 | [Gaussian distribution](02-01-03-gaussian-distribution.md) | the bell curve `N(μ, σ²)`, mean `μ` and variance `σ²` from the integrals, the 68-95-99.7 rule, z-scores |
| 4 | [Binomial distribution](02-01-04-binomial-distribution.md) | counting successes in `n` yes/no trials, `C(n, k)`, mean `np` and variance `np(1-p)` with derivations |
| 5 | [Poisson distribution](02-01-05-poisson-distribution.md) | counting events in a window, rate `λ`, mean = variance = `λ`, the limit of the binomial for large `n`, small `p` |
| 6 | [Skewness and kurtosis](02-01-06-skewness-kurtosis.md) | the 3rd and 4th moments: lopsided shapes and heavy tails, in pictures; mean vs median; excess kurtosis |
| 7 | [Confidence level](02-01-07-confidence-level.md) | confidence intervals, z-values 1.645 / 1.96 / 2.576, what "95%" really means |
| 8 | [Hypothesis testing](02-01-08-hypothesis-testing.md) | null and alternative hypothesis, p-value, significance level α, comparing p to α, type I and type II errors, power |
| 9 | [T-tests](02-01-09-t-tests.md) | one-sample, two-sample (Student and Welch) and paired t-tests, when to use which |
| 10 | [Chi-square test](02-01-10-chi-square-test.md) | goodness of fit and independence of categories, `Σ (O-E)²/E`, degrees of freedom, expected counts ≥ 5 |
| 11 | [ANOVA](02-01-11-anova.md) | comparing 3+ group means with one F-test, between vs within sums of squares, multiple comparisons, Tukey's HSD |
| 12 | [Correlation](02-01-12-correlation.md) | Pearson's `r` and Spearman's `ρ`, always between -1 and 1, testing `r`, correlation matrices and heatmaps, what correlation does not tell you |
| 13 | [Linear regression](02-01-13-linear-regression.md) | least squares, slope `Sxy/Sxx` and intercept, `R²`, the slope's standard error and test, prediction intervals, multiple regression |
| 14 | [Exploratory data analysis (EDA)](02-01-14-eda.md) | a workflow for a new dataset: look, clean, describe, visualise, then test hypotheses and fit a regression |

Every page ends with three **case studies** (e1, e2, e3). Every case study has two parts:

1. a **by-hand walkthrough** in the topic's `-examples` folder here in 02-01, e.g. [02-01-03-gaussian-distribution-examples/02-01-03-e1.md](02-01-03-gaussian-distribution-examples/02-01-03-e1.md): the problem, the computation step by step, a picture, exercises. No code. Read this first.
2. a **script** in [02-03 Implementation](../02-03-implementation/README.md) with the same numbers, e.g. `02-03-03-e1.py`, which repeats the computation and checks it in Python.

| Page | e1 | e2 | e3 |
|------|----|----|----|
| 1 Bayes | [rare-disease test](02-01-01-bayes-theorem-examples/02-01-01-e1.md) | [spam filter](02-01-01-bayes-theorem-examples/02-01-01-e2.md) | [defective parts](02-01-01-bayes-theorem-examples/02-01-01-e3.md) |
| 2 Expectation | [insurance policy](02-01-02-expectation-examples/02-01-02-e1.md) | [waiting times](02-01-02-expectation-examples/02-01-02-e2.md) | [sums, scaling, averages](02-01-02-expectation-examples/02-01-02-e3.md) |
| 3 Gaussian | [heights](02-01-03-gaussian-distribution-examples/02-01-03-e1.md) | [bolt tolerances](02-01-03-gaussian-distribution-examples/02-01-03-e2.md) | [averaging sensor readings](02-01-03-gaussian-distribution-examples/02-01-03-e3.md) |
| 4 Binomial | [spam count](02-01-04-binomial-distribution-examples/02-01-04-e1.md) | [classifier test score](02-01-04-binomial-distribution-examples/02-01-04-e2.md) | [airline overbooking](02-01-04-binomial-distribution-examples/02-01-04-e3.md) |
| 5 Poisson | [help desk](02-01-05-poisson-distribution-examples/02-01-05-e1.md) | [error alerts](02-01-05-poisson-distribution-examples/02-01-05-e2.md) | [arrivals and over-dispersion](02-01-05-poisson-distribution-examples/02-01-05-e3.md) |
| 6 Skewness and kurtosis | [delivery times](02-01-06-skewness-kurtosis-examples/02-01-06-e1.md) | [log transform](02-01-06-skewness-kurtosis-examples/02-01-06-e2.md) | [heavy tails](02-01-06-skewness-kurtosis-examples/02-01-06-e3.md) |
| 7 Confidence level | [average height](02-01-07-confidence-level-examples/02-01-07-e1.md) | [model A vs B](02-01-07-confidence-level-examples/02-01-07-e2.md) | [small sample, t interval](02-01-07-confidence-level-examples/02-01-07-e3.md) |
| 8 Hypothesis testing | [is the coin fair?](02-01-08-hypothesis-testing-examples/02-01-08-e1.md) | [type I errors in A/A tests](02-01-08-hypothesis-testing-examples/02-01-08-e2.md) | [type II errors and power](02-01-08-hypothesis-testing-examples/02-01-08-e3.md) |
| 9 T-tests | [one-sample: cereal boxes](02-01-09-t-tests-examples/02-01-09-e1.md) | [two-sample: teaching methods](02-01-09-t-tests-examples/02-01-09-e2.md) | [paired: blood pressure](02-01-09-t-tests-examples/02-01-09-e3.md) |
| 10 Chi-square | [is the die fair?](02-01-10-chi-square-test-examples/02-01-10-e1.md) | [ad version vs clicks](02-01-10-chi-square-test-examples/02-01-10-e2.md) | [do calls follow a Poisson?](02-01-10-chi-square-test-examples/02-01-10-e3.md) |
| 11 ANOVA | [three fertilisers by hand](02-01-11-anova-examples/02-01-11-e1.md) | [why not three t-tests](02-01-11-anova-examples/02-01-11-e2.md) | [four couriers + Tukey](02-01-11-anova-examples/02-01-11-e3.md) |
| 12 Correlation | [Pearson by hand](02-01-12-correlation-examples/02-01-12-e1.md) | [Spearman vs Pearson](02-01-12-correlation-examples/02-01-12-e2.md) | [correlation heatmap](02-01-12-correlation-examples/02-01-12-e3.md) |
| 13 Linear regression | [least squares by hand](02-01-13-linear-regression-examples/02-01-13-e1.md) | [fitting with linregress](02-01-13-linear-regression-examples/02-01-13-e2.md) | [multiple regression](02-01-13-linear-regression-examples/02-01-13-e3.md) |
| 14 EDA | [perform EDA](02-01-14-eda-examples/02-01-14-e1.md) | [conduct hypothesis tests](02-01-14-eda-examples/02-01-14-e2.md) | [apply linear regression](02-01-14-eda-examples/02-01-14-e3.md) |

## How the pages connect

| # | Page | Builds on | Used by |
|---|------|-----------|---------|
| 1 | Bayes' theorem | basic probability | 4, 5 (likelihoods); Naive Bayes in ML |
| 2 | Expectation and variance | sums and integrals | every later page: each distribution is summarised by its mean and variance |
| 3 | Gaussian | 2 | 4 and 5 (large-sample limit), 7 (z-values), 8–13 (test statistics) |
| 4 | Binomial | 2 | 5 (limit for large n, small p), 3 (limit for large n), 8 (coin test) |
| 5 | Poisson | 2, 4 | 3 (limit for large λ), 10 (goodness of fit) |
| 6 | Skewness and kurtosis | 2, 3 | 13 and 14 (checking residuals and distributions) |
| 7 | Confidence level | 3 | 8 (an interval and a test are two views of the same calculation), 9, 13 |
| 8 | Hypothesis testing | 3, 4, 7 | 9, 10, 11, 12, 13, 14: every test follows its five steps |
| 9 | T-tests | 7, 8 | 11 (ANOVA generalises the two-sample t-test), 13 (t-test of the slope), 14 |
| 10 | Chi-square test | 5, 8 | 14 (categorical columns) |
| 11 | ANOVA | 8, 9 | 14 (comparing several groups) |
| 12 | Correlation | 2, 8 | 13 ($R^2 = r^2$ for one feature), 14 (heatmap) |
| 13 | Linear regression | 2, 9, 12 | 14 |
| 14 | Exploratory data analysis | all of the above | the ML chapters: always look at the data first |

| From | Under this condition | You get |
|------|----------------------|---------|
| Binomial($n$, $p$) | $n$ large, $p$ small, $\lambda = np$ | Poisson($\lambda$) |
| Binomial($n$, $p$) | $n$ large ($np$ and $n(1-p)$ ≳ 10) | Gaussian $\mathcal{N}(np, np(1-p))$ |
| Poisson($\lambda$) | $\lambda$ large (≳ 20) | Gaussian $\mathcal{N}(\lambda, \lambda)$ |
| Gaussian, $\sigma$ known | an estimate and its standard error | confidence interval estimate ± $z \cdot SE$ (page 7), z-test (page 8) |
| Gaussian, $\sigma$ estimated by $s$ | small samples | Student's t: t interval (page 7), t-tests (page 9) |
| sums of squared standard normals | counts compared with expected counts | chi-square distribution (page 10) |
| ratio of two chi-squares | variation between groups vs within groups | F distribution (page 11) |

Further reading (published concept docs with figures and code):
[Probability, Bayes' theorem and linear regression](https://claude.ai/artifact/GMtWTfVukjgWpTgVLbZSgd) ·
[Probability distributions: binomial, Poisson, Gaussian](https://claude.ai/artifact/8VcYaUx577aua4A2MPjsHM)

---

**Next:** [Bayes' theorem and a medical-test case study →](02-01-01-bayes-theorem.md)
