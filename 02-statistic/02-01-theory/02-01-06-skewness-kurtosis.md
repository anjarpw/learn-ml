# Skewness and Kurtosis

**Back:** [← Poisson distribution](02-01-05-poisson-distribution.md) · Related: [Expectation and variance](02-01-02-expectation.md)

## 1. The idea in one sentence

The mean says **where** a distribution sits, the variance says **how wide** it is. **Skewness** says whether it is **lopsided**
(a long tail on one side), and **kurtosis** says how **heavy its tails** are (how often extreme values show up).

| Number | Power of the deviation | Question it answers |
|---|---|---|
| mean $\mu$ | 1st | where is the centre? |
| variance $\sigma^2$ | 2nd | how spread out? |
| **skewness** | 3rd | which side is the long tail on? |
| **kurtosis** | 4th | how often do extreme values happen? |

*Where:*
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\sigma^2$: population variance ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the square of $\sigma$, in squared units.

These are the 1st to 4th **moments**. Skewness and kurtosis use the **standardised** deviation $z = (x - \mu)/\sigma$,
so they have no units and do not change if you shift or rescale the data (cm vs m, °C vs °F).

*Where:*
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $x$: one possible value of $X$, or one observed value ([Expectation and variance](02-01-02-expectation.md)).
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

## 2. Skewness

![Left skew, symmetric, right skew, with mean, median and mode](images/skewness.png)

```math
\text{Skew}(X) = E\!\left[\left(\frac{X-\mu}{\sigma}\right)^{3}\right] = \frac{E[(X-\mu)^3]}{\sigma^3}
```

*Where:*
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ ([Expectation and variance](02-01-02-expectation.md)).
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

As always with [expectation](02-01-02-expectation.md), a sum for discrete and an integral for continuous variables:

```math
\text{Skew} = \sum_x \left(\frac{x-\mu}{\sigma}\right)^{3} p(x) \qquad\qquad \text{Skew} = \int_{-\infty}^{\infty} \left(\frac{x-\mu}{\sigma}\right)^{3} f(x)\,dx
```

*Where:*
- $x$: one possible value of $X$, or one observed value ([Expectation and variance](02-01-02-expectation.md)).
- $p(x)$: probability mass function: $P(X = x)$ for a discrete variable ([Expectation and variance](02-01-02-expectation.md)).
- $f(x)$: probability density function: the height of the distribution curve at $x$ ([Expectation and variance](02-01-02-expectation.md)).

| Skewness | Shape | Order of the centres |
|---|---|---|
| **> 0** (positive, right skew) | long tail to the **right**: a few very large values | mode < median < **mean** |
| **= 0** | symmetric | mode = median = mean |
| **< 0** (negative, left skew) | long tail to the **left**: a few very small values | **mean** < median < mode |

The mean is pulled furthest into the tail because it adds up the actual values; the median only counts how many are on each side.
Rule of thumb: $|\text{skew}| < 0.5$ roughly symmetric, $0.5$ to $1$ moderately skewed, $> 1$ strongly skewed.

### Why the cube?

![z³ keeps the sign and grows fast; z⁴ is always positive and dominated by the tails](images/moments_weights.png)

- The plain deviation $z$ always averages to 0 (left and right cancel exactly), so it cannot detect lopsidedness.
- $z^3$ **keeps the sign** (left values count negative, right values positive) but **grows fast**, so a few far-out values
  on one side outweigh many near ones on the other. Whichever side has the longer tail wins.

*Where:*
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).

## 3. Kurtosis

![Uniform, Gaussian and Laplace, all with variance 1, and their tails on a log scale](images/kurtosis.png)

```math
\text{Kurt}(X) = E\!\left[\left(\frac{X-\mu}{\sigma}\right)^{4}\right] = \frac{E[(X-\mu)^4]}{\sigma^4}
\qquad\qquad \text{excess kurtosis} = \text{Kurt}(X) - 3
```

*Where:*
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ ([Expectation and variance](02-01-02-expectation.md)).
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

Sum and integral forms, as before:

```math
\text{Kurt} = \sum_x \left(\frac{x-\mu}{\sigma}\right)^{4} p(x) \qquad\qquad \text{Kurt} = \int_{-\infty}^{\infty} \left(\frac{x-\mu}{\sigma}\right)^{4} f(x)\,dx
```

*Where:*
- $x$: one possible value of $X$, or one observed value ([Expectation and variance](02-01-02-expectation.md)).
- $p(x)$: probability mass function: $P(X = x)$ for a discrete variable ([Expectation and variance](02-01-02-expectation.md)).
- $f(x)$: probability density function: the height of the distribution curve at $x$ ([Expectation and variance](02-01-02-expectation.md)).

The Gaussian has kurtosis exactly **3**, so we usually report **excess kurtosis** (kurtosis − 3) to compare against it.
Careful: `scipy.stats.kurtosis` returns the **excess** by default.

| Excess kurtosis | Name | Tails | Example |
|---|---|---|---|
| **> 0** | leptokurtic | **heavier** than Gaussian: extreme values more often | Laplace (+3), Student t, stock returns |
| **= 0** | mesokurtic | Gaussian-like | Gaussian |
| **< 0** | platykurtic | **lighter**: values are bounded, no extremes | uniform (−1.2) |

### Why the fourth power?

$z^4$ is always positive, and it **explodes** in the tails: a value 1σ away counts 1, 2σ counts 16, 3σ counts 81.
So kurtosis is almost entirely decided by the rare extreme values. In the right panel of the kurtosis figure (log scale) the
Laplace tail lies far above the Gaussian one beyond 3σ, even though the two curves look similar in the middle.

*Where:*
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).

**Common misreading:** "high kurtosis = a sharper peak". The peak often is sharper, but kurtosis measures the **tails**.
Two distributions with the same peak can have very different kurtosis.

## 4. Worked example: eight delivery times

Eight parcels took $1, 2, 2, 3, 3, 3, 4, 10$ days. Mean $\mu = 28/8 = 3.5$, median $= 3$.

*Where:*
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.

| $x$ | $x - \mu$ | $(x-\mu)^2$ | $(x-\mu)^3$ | $(x-\mu)^4$ |
|---:|---:|---:|---:|---:|
| 1 | −2.5 | 6.25 | −15.625 | 39.0625 |
| 2 | −1.5 | 2.25 | −3.375 | 5.0625 |
| 2 | −1.5 | 2.25 | −3.375 | 5.0625 |
| 3 | −0.5 | 0.25 | −0.125 | 0.0625 |
| 3 | −0.5 | 0.25 | −0.125 | 0.0625 |
| 3 | −0.5 | 0.25 | −0.125 | 0.0625 |
| 4 | 0.5 | 0.25 | 0.125 | 0.0625 |
| 10 | 6.5 | 42.25 | **274.625** | **1785.0625** |
| **sum** | 0 | **54** | **252** | **1834.5** |

*Where:*
- $x$: one possible value of $X$, or one observed value ([Expectation and variance](02-01-02-expectation.md)).

Divide each sum by $n = 8$ (each value has probability 1/8):

```math
\sigma^2 = \frac{54}{8} = 6.75,\quad \sigma = 2.598 \qquad
\text{Skew} = \frac{252/8}{\sigma^3} = \frac{31.5}{17.54} = 1.80 \qquad
\text{Kurt} = \frac{1834.5/8}{\sigma^4} = \frac{229.3}{45.56} = 5.03
```

*Where:*
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $\sigma^2$: population variance ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the square of $\sigma$, in squared units.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

- **Skewness 1.80**: strongly right-skewed. The single 10-day parcel contributes 274.6 to the cube sum; the other seven together contribute −22.6.
  As the table above predicts, mean (3.5) > median (3).
- **Excess kurtosis 5.03 − 3 = 2.03**: heavier tail than a Gaussian, again almost entirely because of that one parcel.

Software often reports a **sample-corrected** version (`bias=False` in SciPy) that adjusts for small $n$; here it gives skew 2.24 and excess 5.67.
For large samples the two versions agree.

## 5. The distributions you know

| Distribution | Skewness | Excess kurtosis |
|---|---|---|
| Gaussian $\mathcal{N}(\mu, \sigma^2)$ | 0 | 0 |
| Uniform | 0 | −1.2 |
| Laplace | 0 | 3 |
| Exponential | 2 | 6 |
| Binomial$(n, p)$ | $\dfrac{1-2p}{\sqrt{np(1-p)}}$ | $\dfrac{1-6p(1-p)}{np(1-p)}$ |
| Poisson$(\lambda)$ | $\dfrac{1}{\sqrt{\lambda}}$ | $\dfrac{1}{\lambda}$ |

*Where:*
- $\mathcal N(\mu, \sigma^2)$: the Gaussian (normal) distribution with mean $\mu$ and variance $\sigma^2$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)).
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\sigma^2$: population variance ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the square of $\sigma$, in squared units.
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $p$: probability of success in one trial ([Binomial distribution](02-01-04-binomial-distribution.md)).
- $\lambda$: rate of the distribution ([Poisson distribution](02-01-05-poisson-distribution.md)).

![Poisson and binomial skewness shrink toward 0 as λ or n grow](images/skew_family.png)

This is the [binomial](02-01-04-binomial-distribution.md) and [Poisson](02-01-05-poisson-distribution.md) "→ Gaussian" story in numbers:

- **Poisson(1)** has skew 1.0, **Poisson(4)** 0.5, **Poisson(100)** only 0.1. The larger $\lambda$, the closer to the Gaussian's (0, 0).
- **Binomial(10, 0.2)** (the spam example): skew $0.6/\sqrt{1.6} = 0.47$, right-skewed because $p < 0.5$. At $p = 0.5$ it is symmetric; at $p > 0.5$ it is left-skewed.
- Both shrink like $1/\sqrt{n}$ or $1/\sqrt{\lambda}$, which is the Central Limit Theorem at work: small skewness is why the Gaussian approximation works.

## 6. Where it shows up in ML

- **Skewed features** (income, prices, counts, response times): many models (linear regression, k-NN, anything using distances or squared error)
  work better after a **log transform** or Box-Cox transform that brings skewness near 0.
- **Heavy-tailed errors** (high kurtosis): squared error lets a few huge residuals dominate the fit; **MAE** or the **Huber loss** are more robust.
- **Risk and anomaly detection**: a Gaussian model with high-kurtosis data badly underestimates how often "3-sigma" events happen.
- **Checking normality** of residuals or features before using Gaussian-based tools (z-scores, confidence intervals). The Jarque-Bera test is built from sample skewness and kurtosis.

## 7. Case studies

Each case study has a **by-hand walkthrough** (the link: problem, computation step by step, picture; no code). Read it first,
then run the matching script in [02-03 Implementation](../02-03-implementation/README.md) to check the numbers.

| # | Case study | Question | Key result |
|---|------------|----------|------------|
| e1 | [Eight delivery times](02-01-06-skewness-kurtosis-examples/02-01-06-e1.md) ([code](../02-03-implementation/02-03-06-e1.py)) | The table above, and the known values of section 5 | skew 1.80, excess kurtosis 2.03 |
| e2 | [A right-skewed feature and the log transform](02-01-06-skewness-kurtosis-examples/02-01-06-e2.md) ([code](../02-03-implementation/02-03-06-e2.py)) | House prices are log-normal. How skewed, and what does taking the log do? | skew 2.26 in theory (2.19 in the data), about 0 after the log; only 38% of houses are above the mean price |
| e3 | [Heavy tails and 3-sigma days](02-01-06-skewness-kurtosis-examples/02-01-06-e3.md) ([code](../02-03-implementation/02-03-06-e3.py)) | Daily changes with the same sd as a Gaussian but excess kurtosis 6. How often are big moves? | beyond 3 sd: 4.3× as often; beyond 5 sd: about 2,300× |

## Reading the key numbers

What each number on this page is for, and how to read its size.

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| skewness | direction and strength of asymmetry | near 0: symmetric | positive: long right tail; negative: long left tail | about ±0.5 is mild, beyond ±1 is strong |
| excess kurtosis | weight of the tails compared with a Gaussian | near 0: Gaussian-like tails; negative: light tails | positive: heavy tails, more extreme values | 0, the Gaussian value |
| mean vs median | a quick skewness check | | | mean > median suggests right skew; mean < median left skew |
| $z^3$, $z^4$ terms | the building blocks: each value's distance in standard deviations, cubed or to the 4th power | | | values with $\lvert z \rvert > 2$ dominate these sums |

## Summary

| Idea | Takeaway |
|------|----------|
| Skewness | $E[z^3]$: sign tells which side the long tail is on; mean is pulled into the tail |
| Kurtosis | $E[z^4]$: how heavy the tails are; Gaussian = 3, so report excess = kurtosis − 3 |
| Sum / integral | same recipe as every expectation: $\sum z^k p(x)$ or $\int z^k f(x)\,dx$ |
| Scale-free | standardised by $\sigma$, so units and shifts do not change them |
| Family | Poisson skew $1/\sqrt\lambda$, binomial $(1-2p)/\sqrt{np(1-p)}$: both → 0, i.e. → Gaussian |
| ML | log-transform skewed features; use robust losses for heavy-tailed errors |

*Where:*
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ ([Expectation and variance](02-01-02-expectation.md)).
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $k$: the power the standardized value is raised to (3 for skewness, 4 for kurtosis) (this page).
- $p(x)$: probability mass function: $P(X = x)$ for a discrete variable ([Expectation and variance](02-01-02-expectation.md)).
- $x$: one possible value of $X$, or one observed value ([Expectation and variance](02-01-02-expectation.md)).
- $f(x)$: probability density function: the height of the distribution curve at $x$ ([Expectation and variance](02-01-02-expectation.md)).
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.
- $\lambda$: rate of the distribution ([Poisson distribution](02-01-05-poisson-distribution.md)).
- $p$: probability of success in one trial ([Binomial distribution](02-01-04-binomial-distribution.md)).
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.

---

**Back:** [← Poisson distribution](02-01-05-poisson-distribution.md) · **Next:** [Confidence level →](02-01-07-confidence-level.md)
