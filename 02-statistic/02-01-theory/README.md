# Probability and Statistics Theory

How to update a belief with evidence (Bayes), the three distributions that show up everywhere in ML (Gaussian, binomial, Poisson),
and how to say how sure you are about an estimate (confidence level).
This part is **theory only**, worked by hand with small numbers. The Python versions will live in
[02-03 Implementation](../02-03-implementation/), numbered the same way (page 02-01-0**N** goes with script 02-03-0**N**).

## Pages

Read them in order. Each page ends with a **Next** link.

| # | Page | What you learn |
|---|------|----------------|
| 1 | [Bayes' theorem and a medical-test case study](02-01-01-bayes-theorem.md) | prior, likelihood, sensitivity, specificity, false positives, posterior, a table of 10,000 people |
| 2 | [Gaussian distribution](02-01-02-gaussian-distribution.md) | the bell curve `N(μ, σ²)`, area = probability, the 68-95-99.7 rule, z-scores |
| 3 | [Binomial distribution](02-01-03-binomial-distribution.md) | counting successes in `n` yes/no trials, `C(n, k)`, mean `np`, variance `np(1-p)` |
| 4 | [Poisson distribution](02-01-04-poisson-distribution.md) | counting events in a window, rate `λ`, the limit of the binomial for large `n`, small `p` |
| 5 | [Confidence level](02-01-05-confidence-level.md) | confidence intervals, z-values 1.645 / 1.96 / 2.576, what "95%" really means |

## How the pages connect

```text
                  n large, p small (λ = np)
  Binomial(n, p) ─────────────────────────────►  Poisson(λ)
        │                                             │
        │ n large (np and n(1-p) both ≳ 10)           │ λ large (≳ 20)
        ▼                                             ▼
  Gaussian N(np, np(1-p))                       Gaussian N(λ, λ)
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
