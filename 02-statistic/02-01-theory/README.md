# Probability and Statistics Theory

How to update a belief with evidence (Bayes), how to average over every possible outcome (expectation and variance), the three distributions that show up everywhere in ML (Gaussian, binomial, Poisson),
how to describe a distribution's shape (skewness and kurtosis),
and how to say how sure you are about an estimate (confidence level).
This part is **theory only**, worked by hand with small numbers. The Python versions live in
[02-03 Implementation](../02-03-implementation/), numbered the same way (page 02-01-0**N** goes with scripts 02-03-0**N**-e1/e2/e3).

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

Every page ends with three **case studies** (e1, e2, e3). Every case study has two parts:

1. a **by-hand walkthrough** in the topic's `-examples` folder here in 02-01, e.g. [02-01-03-gaussian-distribution-examples/02-01-03-e1.md](02-01-03-gaussian-distribution-examples/02-01-03-e1.md): the problem, the computation step by step, a picture, exercises. No code. Read this first.
2. a **script** in [02-03 Implementation](../02-03-implementation/README.md) with the same numbers, e.g. `02-03-03-e1.py`, which repeats the computation and checks it by simulation.

| Page | e1 | e2 | e3 |
|------|----|----|----|
| 1 Bayes | [rare-disease test](02-01-01-bayes-theorem-examples/02-01-01-e1.md) | [spam filter](02-01-01-bayes-theorem-examples/02-01-01-e2.md) | [defective parts](02-01-01-bayes-theorem-examples/02-01-01-e3.md) |
| 2 Expectation | [insurance policy](02-01-02-expectation-examples/02-01-02-e1.md) | [waiting times](02-01-02-expectation-examples/02-01-02-e2.md) | [sums, scaling, averages](02-01-02-expectation-examples/02-01-02-e3.md) |
| 3 Gaussian | [heights](02-01-03-gaussian-distribution-examples/02-01-03-e1.md) | [bolt tolerances](02-01-03-gaussian-distribution-examples/02-01-03-e2.md) | [averaging sensor readings](02-01-03-gaussian-distribution-examples/02-01-03-e3.md) |
| 4 Binomial | [spam count](02-01-04-binomial-distribution-examples/02-01-04-e1.md) | [classifier test score](02-01-04-binomial-distribution-examples/02-01-04-e2.md) | [airline overbooking](02-01-04-binomial-distribution-examples/02-01-04-e3.md) |
| 5 Poisson | [help desk](02-01-05-poisson-distribution-examples/02-01-05-e1.md) | [error alerts](02-01-05-poisson-distribution-examples/02-01-05-e2.md) | [arrivals and over-dispersion](02-01-05-poisson-distribution-examples/02-01-05-e3.md) |
| 6 Skewness and kurtosis | [delivery times](02-01-06-skewness-kurtosis-examples/02-01-06-e1.md) | [log transform](02-01-06-skewness-kurtosis-examples/02-01-06-e2.md) | [heavy tails](02-01-06-skewness-kurtosis-examples/02-01-06-e3.md) |
| 7 Confidence level | [average height](02-01-07-confidence-level-examples/02-01-07-e1.md) | [model A vs B](02-01-07-confidence-level-examples/02-01-07-e2.md) | [small sample, t interval](02-01-07-confidence-level-examples/02-01-07-e3.md) |

## How the pages connect

```text
  Expectation E[X] and variance Var(X): the two numbers that summarise every distribution below
        │
        ▼

                  n large, p small (λ = np)
  Binomial(n, p) ─────────────────────────────►  Poisson(λ)
        │                                             │
        │ n large (np and n(1-p) both ≳ 10)           │ λ large (≳ 20)
        ▼                                             ▼
  Gaussian N(np, np(1-p))                       Gaussian N(λ, λ)
        │      (skewness and kurtosis measure how far a shape is from the Gaussian's 0 and 0)
        │
        │ the Gaussian (via z-values) gives the width of
        ▼
  Confidence intervals:  estimate ± z · standard error

  Bayes' theorem is the rule for turning P(evidence | cause) into P(cause | evidence);
  the distributions above are the "likelihood" pieces you plug into it.
```

Further reading (published concept docs with figures and code):
[Probability, Bayes' theorem and linear regression](https://claude.ai/artifact/GMtWTfVukjgWpTgVLbZSgd) ·
[Probability distributions: binomial, Poisson, Gaussian](https://claude.ai/artifact/8VcYaUx577aua4A2MPjsHM)

---

**Next:** [Bayes' theorem and a medical-test case study →](02-01-01-bayes-theorem.md)
