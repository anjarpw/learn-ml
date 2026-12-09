# Confidence Level and Confidence Intervals

**Back:** [← Skewness and kurtosis](02-01-06-skewness-kurtosis.md) · Deep dive: [Probability, Bayes' theorem and linear regression](https://claude.ai/artifact/GMtWTfVukjgWpTgVLbZSgd)

## 1. The idea

We almost never know the true value we care about (the average height of **all** adults, the **true** accuracy of a model).
We measure a **sample** and get an estimate. A different sample would give a slightly different estimate.
A **confidence interval** puts an honest error bar around the estimate:

```text
estimate ± margin of error          e.g.   171.2 cm ± 1.96 cm
```

The **confidence level** (90%, 95%, 99%) says how reliable the **method** that builds the interval is.

## 2. Why the Gaussian appears

From the [Gaussian page](02-01-03-gaussian-distribution.md): the average of $n$ samples is (by the Central Limit Theorem) approximately

```math
\bar{X} \sim \mathcal{N}\!\left(\mu,\; \frac{\sigma^2}{n}\right) \qquad \text{standard error } SE = \frac{\sigma}{\sqrt{n}}
```

So 95% of the time, the sample mean lands within $1.96\,SE$ of the true mean $\mu$.
Flip that around: 95% of the time, **$\mu$ lies within $1.96\,SE$ of the sample mean**. That flipped statement is the interval:

*Where:*
- $\bar X$: sample mean viewed as a random variable (it changes from sample to sample) (this page).
- $\mathcal N(\mu, \sigma^2)$: the Gaussian (normal) distribution with mean $\mu$ and variance $\sigma^2$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)).
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\sigma^2$: population variance ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the square of $\sigma$, in squared units.
- $n$: sample size: the number of observations (this page). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $SE$: standard error: the standard deviation of an estimate, e.g. $\sigma/\sqrt n$ for a mean (this page). *Reading:* small means a precise estimate; it shrinks like $1/\sqrt n$ as the sample grows.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

```math
\bar{x} \;\pm\; z \cdot \frac{\sigma}{\sqrt{n}}
```

*Where:*
- $\bar x$: sample mean: the average of the observed values (this page). *Reading:* an estimate of $\mu$; it varies from sample to sample by about one standard error.
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).

## 3. The z-value for each confidence level

$z$ is chosen so that the middle area of the standard normal equals the confidence level, leaving $\alpha/2$ in each tail:

*Where:*
- $\alpha$: one minus the confidence level (0.05 for 95%) (this page).

| Confidence level | $\alpha$ (total miss rate) | Area left of $z$ | $z$ |
|---|---|---|---|
| 90% | 0.10 | 0.950 | **1.645** |
| 95% | 0.05 | 0.975 | **1.960** |
| 99% | 0.01 | 0.995 | **2.576** |

*Where:*
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).

| Region of the standard normal | $z$ range | Area |
|-------------------------------|-----------|------|
| left tail | below −1.96 | 2.5% |
| middle | −1.96 to +1.96 | **95%** |
| right tail | above +1.96 | 2.5% |

Higher confidence → bigger $z$ → **wider** interval. You buy certainty with precision.

## 4. Worked example: average height

We measure $n = 100$ adults. Sample mean $\bar{x} = 171.2$ cm. Assume $\sigma = 10$ cm is known.

*Where:*
- $n$: sample size: the number of observations (this page). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $\bar x$: sample mean: the average of the observed values (this page). *Reading:* an estimate of $\mu$; it varies from sample to sample by about one standard error.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

```math
SE = \frac{10}{\sqrt{100}} = 1.0 \text{ cm}
```

*Where:*
- $SE$: standard error: the standard deviation of an estimate, e.g. $\sigma/\sqrt n$ for a mean (this page). *Reading:* small means a precise estimate; it shrinks like $1/\sqrt n$ as the sample grows.

| Level | Margin $z \cdot SE$ | Interval |
|---|---|---|
| 90% | 1.645 × 1.0 = 1.645 | [169.56, 172.85] cm |
| 95% | 1.960 × 1.0 = 1.960 | **[169.24, 173.16] cm** |
| 99% | 2.576 × 1.0 = 2.576 | [168.62, 173.78] cm |

*Where:*
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).

**More data → narrower interval.** The margin shrinks like $1/\sqrt{n}$: **4×** the sample halves the margin.
With 400 people, the 95% margin is $1.96 \times 10/20 = 0.98$ cm.

**How many people for a ±1 cm margin at 95%?** Solve $1.96 \cdot 10/\sqrt{n} = 1$:

```math
n = \left(\frac{z\,\sigma}{E}\right)^2 = \left(\frac{1.96 \times 10}{1}\right)^2 = 384.2 \;\Rightarrow\; 385 \text{ people}
```

*Where:*
- $E$: margin of error: the half-width of the interval (this page).

## 5. Worked example: a classifier's accuracy (a binomial proportion)

A model gets 850 of 1,000 test cases right. Accuracy $\hat{p} = 0.85$. The count of correct answers is
[binomial](02-01-04-binomial-distribution.md), so the proportion has standard error $\sqrt{p(1-p)/n}$:

```math
SE = \sqrt{\frac{0.85 \times 0.15}{1000}} \approx 0.0113 \qquad 95\%:\; 0.85 \pm 1.96 \times 0.0113 = 0.85 \pm 0.022
```

*Where:*
- $\hat p$: observed proportion: successes divided by $n$ (this page). *Reading:* an estimate of the true proportion, with standard error $\sqrt{\hat p(1-\hat p)/n}$.
- $p$: true proportion (accuracy) (this page).
- $n$: sample size: the number of observations (this page). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $SE$: standard error: the standard deviation of an estimate, e.g. $\sigma/\sqrt n$ for a mean (this page). *Reading:* small means a precise estimate; it shrinks like $1/\sqrt n$ as the sample grows.

The true accuracy is somewhere around **[82.8%, 87.2%]**. So if a second model scores 86% on the same test set,
that alone does **not** prove it is better: the difference is inside the error bar.

## 6. What "95% confidence" really means

![40 samples, 40 different 95% intervals: 38 contain the true mean, 2 miss](images/confidence_intervals.png)

Each vertical line above is the 95% interval from a different sample of 25 people. The true mean (dashed line) is **fixed**;
it is the **intervals** that move around. About 95% of them (here 38 of 40) catch the true mean, about 5% miss.

**Right:** "If I repeated this whole procedure many times, about 95% of the intervals it produces would contain the true value."

**Common misreadings:**

| Misreading | Why it is wrong |
|------------|-----------------|
| "There is a 95% probability that $\mu$ is in [169.24, 173.16]." | In this (frequentist) view $\mu$ is a fixed number, not random. This particular interval either contains it or not; we just don't know which. The 95% belongs to the **method**. |
| "95% of people are between 169.24 and 173.16 cm." | The interval is about the **mean**, not individuals. 95% of individuals fall in $\mu \pm 1.96\sigma$ = about 150 to 190 cm, a far wider range. |
| "95% of future sample means will fall in this interval." | Future means scatter around $\mu$, not around this sample's $\bar{x}$; fewer than 95% of them will land here. |
| "A 99% interval is better than a 95% one." | It is more likely to contain $\mu$, but it is wider, so it says less. The choice is a trade-off. |
| "If two intervals overlap, there is no difference." | Overlap is not a formal test; a proper test of the difference can still be significant. |

*Where:*
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.
- $\bar x$: sample mean: the average of the observed values (this page). *Reading:* an estimate of $\mu$; it varies from sample to sample by about one standard error.

If you **do** want "a 95% probability that $\mu$ is in this range", that is a Bayesian **credible interval**: put a prior on $\mu$
and use [Bayes' theorem](02-01-01-bayes-theorem.md). With lots of data and a flat prior the two intervals end up almost the same numbers,
but they answer different questions.

## 7. Assumptions to keep in mind

- **Random, independent sample.** A biased sample gives a confidently wrong interval; more data does not fix bias.
- **Large enough $n$** for the CLT (often $n \ge 30$; for proportions, at least ~10 successes and ~10 failures).
- **Unknown $\sigma$.** In practice you estimate $\sigma$ from the sample. For small $n$ that adds uncertainty, and the z-value is replaced by a slightly larger **t-value** (Student's t). For large $n$ they are nearly equal (with $n = 100$, $t \approx 1.98$ vs $z = 1.96$). Which t-value to use depends on the [degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df), $n - 1$: the fewer, the larger the t-value and the wider the interval.

*Where:*
- $n$: sample size: the number of observations (this page). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $t$: t statistic: estimate minus its value under $H_0$, divided by its standard error ([T-tests](02-01-09-t-tests.md)). *Reading:* near 0 means the data agree with $H_0$; a large $\lvert t \rvert$, beyond the critical value, is evidence against $H_0$.
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).

## 8. Where it shows up in ML

- **Error bars on metrics** (accuracy, precision, AUC) so you don't over-read small differences between models.
- **A/B tests** and the related p-value: a 95% interval for the difference that excludes 0 ↔ significant at $\alpha = 0.05$.
- **Prediction bands** in regression: $\hat{y} \pm 1.96\,\sigma$ (see the regression figure in the deep-dive doc).
- **Choosing test-set size**: the $n = (z\sigma/E)^2$ formula tells you how many examples you need for a given precision.

*Where:*
- $\alpha$: one minus the confidence level (0.05 for 95%) (this page).
- $\hat y$: a model's prediction ([Linear regression](02-01-13-linear-regression.md)).
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.
- $n$: sample size: the number of observations (this page). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $E$: margin of error: the half-width of the interval (this page).

## 9. Case studies

Each case study has a **by-hand walkthrough** (the link: problem, computation step by step, picture; no code). Read it first,
then run the matching script in [02-03 Implementation](../02-03-implementation/README.md) to check the numbers.

| # | Case study | Question | Key result |
|---|------------|----------|------------|
| e1 | [Average height, and what 95% means](02-01-07-confidence-level-examples/02-01-07-e1.md) ([code](../02-03-implementation/02-03-07-e1.py)) | The intervals of section 4, the sample size for ±1 cm, and 10,000 repeated studies | [169.24, 173.16] at 95%; 385 people for ±1 cm; 95.1% of intervals catch the true mean |
| e2 | [Is model B really better than model A?](02-01-07-confidence-level-examples/02-01-07-e2.md) ([code](../02-03-implementation/02-03-07-e2.py)) | 850/1000 vs 870/1000 on separate test sets | difference 0.020 ± 0.030 contains 0; about 2,300 cases each needed |
| e3 | [A small sample with unknown sigma (the t interval)](02-01-07-confidence-level-examples/02-01-07-e3.md) ([code](../02-03-implementation/02-03-07-e3.py)) | Ten battery lifetimes, $\sigma$ unknown | 10.30 ± 0.37 hours with t = 2.262; using 1.96 would cover only about 92% |

*Where:*
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

## Reading the key numbers

What each number on this page is for, and how to read its size.

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| standard error $SE = \sigma/\sqrt n$ | the spread of the sample mean from sample to sample | the estimate is precise | the estimate is uncertain | it falls by half when $n$ is multiplied by 4 |
| margin $E = z \cdot SE$ | the half-width of the interval | a narrow, informative interval | a wide interval that says little | the size of difference that matters to you |
| confidence level (90 / 95 / 99%) | how often the method captures the true value | a narrower interval, more misses | a wider interval, fewer misses | 95% is the usual choice |
| $z$ or $t$ value | how many standard errors make up the margin | | | t is larger than z when $df$ is small; they agree from about 30 $df$ |
| $n$ | the sample size | wide intervals | narrow intervals | $n = (z\sigma/E)^2$ gives the $n$ needed for a margin $E$ |

## Summary

| Idea | Takeaway |
|------|----------|
| Interval | estimate ± $z \cdot SE$ |
| Standard error | $\sigma/\sqrt{n}$ for a mean, $\sqrt{p(1-p)/n}$ for a proportion |
| z-values | 1.645 (90%), 1.96 (95%), 2.576 (99%) |
| Trade-off | higher confidence → wider; 4× data → half the width |
| Meaning | 95% of intervals made this way contain the true value; not "95% chance for this one" |

*Where:*
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $SE$: standard error: the standard deviation of an estimate, e.g. $\sigma/\sqrt n$ for a mean (this page). *Reading:* small means a precise estimate; it shrinks like $1/\sqrt n$ as the sample grows.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.
- $n$: sample size: the number of observations (this page). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $p$: true proportion (accuracy) (this page).

---

**Back:** [← Skewness and kurtosis](02-01-06-skewness-kurtosis.md) · **Next:** [Hypothesis testing →](02-01-08-hypothesis-testing.md)
