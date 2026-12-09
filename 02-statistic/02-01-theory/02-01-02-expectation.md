# Expectation and Variance

**Back:** [← Bayes' theorem and a medical-test case study](02-01-01-bayes-theorem.md) · Deep dive: [Probability distributions](https://claude.ai/artifact/8VcYaUx577aua4A2MPjsHM)

## 1. The idea in one sentence

The **expectation** (expected value, mean) of a random variable is the **average of every possible value, each weighted by how likely it is**.
It is the long-run average you would get if you repeated the experiment forever.

The **variance** measures how far the values typically land from that average.

Every distribution on the next pages (Gaussian, binomial, Poisson) is summarised first by these two numbers, so this page comes first.

## 2. Discrete case: a weighted sum (Σ)

If $X$ can only take separate values $x_1, x_2, \dots$ with probabilities $p(x_1), p(x_2), \dots$ (a **probability mass function**, the probabilities add up to 1):

```math
E[X] \;=\; \mu \;=\; \sum_{x} x \, p(x)
```

*Where:*
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ (this page).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) (this page).
- $\mu$: population mean: the true average, $E[X]$ (this page). *Reading:* the centre of the distribution.
- $x$: one possible value of $X$, or one observed value (this page).
- $p(x)$: probability mass function: $P(X = x)$ for a discrete variable (this page).

Read it as: for each possible value, multiply value × probability, then add everything up.

### Example: one fair die

| $x$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $p(x)$ | 1/6 | 1/6 | 1/6 | 1/6 | 1/6 | 1/6 |
| $x \, p(x)$ | 1/6 | 2/6 | 3/6 | 4/6 | 5/6 | 6/6 |

```math
E[X] = \frac{1 + 2 + 3 + 4 + 5 + 6}{6} = \frac{21}{6} = 3.5
```

The expected value **does not have to be a possible outcome**: you never roll a 3.5. It is the balance point of the distribution, the
average of many rolls.

### Example: is a bet worth it?

You pay 2 to play. Roll a die: a 6 pays 10, anything else pays 0. Let $W$ be the payout.

```math
E[W] = 10 \cdot \tfrac{1}{6} + 0 \cdot \tfrac{5}{6} \approx 1.67
```

Expected profit $= 1.67 - 2 = -0.33$ per game. One game can win, but over many games you lose about 0.33 each time.
This "value × probability, summed" reasoning is exactly how a model's **expected loss** is computed.

*Where:*
- $W$: winnings of one game (a random variable) (this page).

## 3. Continuous case: a weighted integral (∫)

If $X$ can take any real value, it has a **probability density** $f(x)$ (area under it = 1). The sum becomes an integral:

```math
E[X] \;=\; \mu \;=\; \int_{-\infty}^{\infty} x \, f(x)\, dx
```

Same idea: $f(x)\,dx$ is the probability of a tiny slice around $x$, so we still add up "value × probability", just over infinitely many thin slices.

*Where:*
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ (this page).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) (this page).
- $\mu$: population mean: the true average, $E[X]$ (this page). *Reading:* the centre of the distribution.
- $x$: one possible value of $X$, or one observed value (this page).
- $f(x)$: probability density function: the height of the distribution curve at $x$ (this page).

| | Discrete | Continuous |
|---|---|---|
| probabilities | $p(x)$, a real probability | $f(x)$, a density (probability = area) |
| total | $\sum_x p(x) = 1$ | $\int f(x)\,dx = 1$ |
| mean | $\sum_x x\,p(x)$ | $\int x\,f(x)\,dx$ |

*Where:*
- $p(x)$: probability mass function: $P(X = x)$ for a discrete variable (this page).

### Example: waiting for a bus (uniform)

A bus comes every 10 minutes and you arrive at a random moment. Your wait $X$ is uniform on $[0, 10]$, so $f(x) = \frac{1}{10}$ there and 0 elsewhere.

```math
E[X] = \int_0^{10} x \cdot \frac{1}{10}\, dx = \frac{1}{10}\left[\frac{x^2}{2}\right]_0^{10} = \frac{1}{10}\cdot\frac{100}{2} = 5 \text{ minutes}
```

The middle of the interval, as you would guess for a flat density.

### Example: a lopsided density

Let $f(x) = 2x$ on $[0, 1]$ (more weight near 1; check the area: $\int_0^1 2x\,dx = 1$).

```math
E[X] = \int_0^1 x \cdot 2x\, dx = \left[\frac{2x^3}{3}\right]_0^1 = \frac{2}{3} \approx 0.667
```

The mean is pulled toward 1, where most of the probability sits.

## 4. Expectation of a function of X

To average some function $g(X)$ (a squared error, a cost, $X^2$), weight $g(x)$ by the same probabilities.
You do not need the distribution of $g(X)$ itself:

```math
E[g(X)] = \sum_x g(x)\, p(x) \qquad\qquad E[g(X)] = \int g(x)\, f(x)\, dx
```

*Where:*
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) (this page).
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ (this page).
- $g$: a function applied to $X$ (this page).
- $x$: one possible value of $X$, or one observed value (this page).
- $p(x)$: probability mass function: $P(X = x)$ for a discrete variable (this page).
- $f(x)$: probability density function: the height of the distribution curve at $x$ (this page).

**Die:** $E[X^2] = \frac{1 + 4 + 9 + 16 + 25 + 36}{6} = \frac{91}{6} \approx 15.17$. Note that $E[X^2] \neq (E[X])^2 = 12.25$.

## 5. Variance: the expected squared distance from the mean

```math
\text{Var}(X) \;=\; \sigma^2 \;=\; E\big[(X - \mu)^2\big]
```

It is just the expectation of $g(X) = (X-\mu)^2$, so it also has a sum form and an integral form:

*Where:*
- $\text{Var}(\cdot)$: variance: the expected squared distance from the mean, $E[(X-\mu)^2]$ (this page).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) (this page).
- $\sigma^2$: population variance (this page). *Reading:* the square of $\sigma$, in squared units.
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ (this page).
- $\mu$: population mean: the true average, $E[X]$ (this page). *Reading:* the centre of the distribution.
- $g$: a function applied to $X$ (this page).

```math
\text{Var}(X) = \sum_x (x - \mu)^2 \, p(x) \qquad\qquad \text{Var}(X) = \int_{-\infty}^{\infty} (x - \mu)^2 \, f(x)\, dx
```

*Where:*
- $x$: one possible value of $X$, or one observed value (this page).
- $p(x)$: probability mass function: $P(X = x)$ for a discrete variable (this page).
- $f(x)$: probability density function: the height of the distribution curve at $x$ (this page).

- **Why squared?** Plain distances $x - \mu$ cancel out (their average is always 0). Squaring makes every distance count positively and punishes far values more.
- **Standard deviation** $\sigma = \sqrt{\text{Var}(X)}$ brings the units back (cm instead of cm²).

*Where:*
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ (this page). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

**Die, from the definition** ($\mu = 3.5$):

```math
\text{Var}(X) = \frac{(-2.5)^2 + (-1.5)^2 + (-0.5)^2 + 0.5^2 + 1.5^2 + 2.5^2}{6} = \frac{17.5}{6} \approx 2.917, \qquad \sigma \approx 1.708
```

## 6. The shortcut: E[X²] − μ²

Expand the square and use the fact that an expectation of a sum is the sum of expectations ($\mu$ is a constant):

```math
E\big[(X-\mu)^2\big] = E\big[X^2 - 2\mu X + \mu^2\big] = E[X^2] - 2\mu\,E[X] + \mu^2 = E[X^2] - 2\mu^2 + \mu^2
```

```math
\boxed{\;\text{Var}(X) = E[X^2] - \big(E[X]\big)^2\;}
```

"Mean of the square minus square of the mean." Usually quicker by hand, because you avoid subtracting $\mu$ inside every term.

*Where:*
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ (this page).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) (this page).
- $\mu$: population mean: the true average, $E[X]$ (this page). *Reading:* the centre of the distribution.
- $\text{Var}(\cdot)$: variance: the expected squared distance from the mean, $E[(X-\mu)^2]$ (this page).

| Example | $E[X]$ | $E[X^2]$ | $\text{Var}(X) = E[X^2] - \mu^2$ |
|---|---|---|---|
| die | 3.5 | 91/6 ≈ 15.167 | 15.167 − 12.25 = **2.917** (matches section 5) |
| bus wait, uniform [0, 10] | 5 | $\int_0^{10} \frac{x^2}{10}dx = \frac{100}{3} \approx 33.33$ | 33.33 − 25 = **8.33** (= 10²/12), $\sigma \approx 2.89$ min |
| $f(x) = 2x$ on [0, 1] | 2/3 | $\int_0^1 2x^3 dx = \frac{1}{2}$ | 1/2 − 4/9 = **1/18 ≈ 0.056** |

*Where:*
- $x$: one possible value of $X$, or one observed value (this page).
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ (this page). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.
- $f(x)$: probability density function: the height of the distribution curve at $x$ (this page).

The same trick ($E[X^2]$ via an easier $E[X(X-1)]$) gives the binomial and Poisson variances on the next pages.

## 7. Rules you will use all the time

| Rule | Formula | Note |
|------|---------|------|
| shift and scale (mean) | $E[aX + b] = a\,E[X] + b$ | always |
| shift and scale (variance) | $\text{Var}(aX + b) = a^2\,\text{Var}(X)$ | adding $b$ moves the data but does not spread it |
| sum (mean) | $E[X + Y] = E[X] + E[Y]$ | **always**, even if $X$ and $Y$ are dependent |
| sum (variance) | $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$ | only if $X$ and $Y$ are **independent** |
| average of $n$ independent copies | $E[\bar X] = \mu, \quad \text{Var}(\bar X) = \sigma^2 / n$ | the reason averages are more stable (standard error $\sigma/\sqrt n$) |

*Where:*
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ (this page).
- $a$: a constant multiplier (this page).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) (this page).
- $b$: a constant that is added (this page).
- $\text{Var}(\cdot)$: variance: the expected squared distance from the mean, $E[(X-\mu)^2]$ (this page).
- $Y$: a second random variable (this page).
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $\bar X$: sample mean viewed as a random variable (it changes from sample to sample) ([Confidence level](02-01-07-confidence-level.md)).
- $\mu$: population mean: the true average, $E[X]$ (this page). *Reading:* the centre of the distribution.
- $\sigma^2$: population variance (this page). *Reading:* the square of $\sigma$, in squared units.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ (this page). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

**Example.** Two dice: $E[X_1 + X_2] = 3.5 + 3.5 = 7$, $\text{Var} = 2.917 + 2.917 = 5.83$.
Temperature in °F from °C: $F = 1.8\,C + 32$, so $E[F] = 1.8\,E[C] + 32$ and $\sigma_F = 1.8\,\sigma_C$.

*Where:*
- $X_1$: the variable (or value) with that index (this page).
- $F$: temperature in degrees Fahrenheit, $1.8\,C + 32$ (this page).
- $C$: temperature in degrees Celsius (a random variable) (this page).
- $\sigma_F$: standard deviation in °F (this page).
- $\sigma_C$: standard deviation in °C (this page).

## 8. Expectation vs the average of your data

The expectation is a property of the **distribution** (the model). The **sample mean** $\bar x = \frac{1}{n}\sum x_i$ is computed from **data**.
The **law of large numbers** says that as $n$ grows, $\bar x \to E[X]$. In the same way the sample variance

*Where:*
- $\bar x$: sample mean: the average of the observed values ([Confidence level](02-01-07-confidence-level.md)). *Reading:* an estimate of $\mu$; it varies from sample to sample by about one standard error.
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $x_i$: the $i$-th observed value (this page).

```math
s^2 = \frac{1}{n-1}\sum_{i=1}^{n} (x_i - \bar x)^2
```

*Where:*
- $s^2$: sample variance (this page). *Reading:* the square of $s$, in squared units.

approaches $\text{Var}(X)$. (Dividing by $n-1$ instead of $n$ corrects for measuring distances from $\bar x$ instead of the true $\mu$: the deviations from $\bar x$ add up to 0, so only $n-1$ of them are free. That number, $n - 1$, is called the [degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df).)
Every case-study script in [02-03 Implementation](../02-03-implementation/README.md) uses this to check the formulas: simulate many values, compare the sample mean and variance with $E[X]$ and $\text{Var}(X)$.

## 9. Where it shows up in ML

- **Loss = expected error.** Training minimises the average loss over the data, an estimate of $E[\text{loss}]$ over all possible data (the "risk").
- **Mean squared error** is $E[(y - \hat y)^2]$, a variance-style quantity; it splits into bias² + variance + noise (the **bias-variance trade-off**).
- **Feature scaling** subtracts the mean and divides by the standard deviation.
- **Reinforcement learning** maximises the **expected** total reward.
- **Batch normalisation** keeps track of the mean and variance of each layer's activations.

*Where:*
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ (this page).
- $y$: the true value ([Linear regression](02-01-13-linear-regression.md)).
- $\hat y$: a model's prediction of $y$ ([Linear regression](02-01-13-linear-regression.md)).

## 10. Case studies

Each case study has a **by-hand walkthrough** (the link: problem, computation step by step, picture; no code). Read it first,
then run the matching script in [02-03 Implementation](../02-03-implementation/README.md) to check the numbers.

| # | Case study | Question | Key result |
|---|------------|----------|------------|
| e1 | [Pricing an insurance policy](02-01-02-expectation-examples/02-01-02-e1.md) ([code](../02-03-implementation/02-03-02-e1.py)) | Payouts 0 / 2,000 / 10,000 with probabilities 0.88 / 0.10 / 0.02. Expected payout, variance, and the risk of a book of 1,000 policies | E = 400, sd 1,497 per policy; with a 20% loading the book loses money about 4.5% of years |
| e2 | [Waiting times: integrals for E[X] and Var(X)](02-01-02-expectation-examples/02-01-02-e2.md) ([code](../02-03-implementation/02-03-02-e2.py)) | Uniform bus wait, $f(x) = 2x$, and an exponential taxi wait, all by integration | bus 5 and 8.33; $f = 2x$: 2/3 and 1/18; taxi 5 and 25 |
| e3 | [Rules for sums, scaling and averages](02-01-02-expectation-examples/02-01-02-e3.md) ([code](../02-03-implementation/02-03-02-e3.py)) | Two dice (sum, difference, product), °C → °F, averages of $n$ dice | sum: 7 and 5.83; $F$: 68 °F, sd 9 °F; Var of the average = 2.917/n |

*Where:*
- $f(x)$: probability density function: the height of the distribution curve at $x$ (this page).
- $x$: one possible value of $X$, or one observed value (this page).
- $f$: probability density function (this page).
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $F$: temperature in degrees Fahrenheit, $1.8\,C + 32$ (this page).

## Reading the key numbers

What each number on this page is for, and how to read its size.

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| mean $\mu = E[X]$ | the long-run average; the centre of the distribution; the fair price of a game | outcomes are low on average | outcomes are high on average | the median: if they differ a lot, the distribution is skewed |
| variance $\text{Var}(X) = \sigma^2$ | the average squared distance from the mean; it adds up for independent variables | outcomes stay close to the mean (predictable) | outcomes swing widely (risky) | $\mu^2$, and the variance of other options with the same mean |
| standard deviation $\sigma$ | the spread in the original units | values are tightly packed | values are spread out | the mean: $\sigma/\mu$ (coefficient of variation) gives the relative spread |
| sample mean $\bar x$ | estimates $\mu$ from data | | | $\mu$: it misses by about $\sigma/\sqrt n$ |
| sample variance $s^2$ (divide by $n-1$) | estimates $\sigma^2$ from data | | | $\sigma^2$; dividing by $n$ would underestimate it on average |

## Summary

| Idea | Takeaway |
|------|----------|
| Discrete mean | $E[X] = \sum_x x\,p(x)$: value × probability, summed |
| Continuous mean | $E[X] = \int x\,f(x)\,dx$: value × density, integrated |
| Function of $X$ | $E[g(X)] = \sum g(x)p(x)$ or $\int g(x)f(x)dx$ |
| Variance | $\text{Var}(X) = E[(X-\mu)^2] = E[X^2] - \mu^2$, $\sigma = \sqrt{\text{Var}}$ |
| Rules | $E[aX+b] = aE[X]+b$, $\text{Var}(aX+b) = a^2\text{Var}(X)$, variances add for independent sums |
| Data | sample mean and sample variance converge to $E[X]$ and $\text{Var}(X)$ |

*Where:*
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ (this page).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) (this page).
- $x$: one possible value of $X$, or one observed value (this page).
- $p(x)$: probability mass function: $P(X = x)$ for a discrete variable (this page).
- $f(x)$: probability density function: the height of the distribution curve at $x$ (this page).
- $g$: a function applied to $X$ (this page).
- $\text{Var}(\cdot)$: variance: the expected squared distance from the mean, $E[(X-\mu)^2]$ (this page).
- $\mu$: population mean: the true average, $E[X]$ (this page). *Reading:* the centre of the distribution.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ (this page). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.
- $a$: a constant multiplier (this page).
- $b$: a constant that is added (this page).
- $E$: expected value (this page).

---

**Back:** [← Bayes' theorem and a medical-test case study](02-01-01-bayes-theorem.md) · **Next:** [Gaussian distribution →](02-01-03-gaussian-distribution.md)
