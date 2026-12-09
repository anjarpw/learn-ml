# Gaussian (Normal) Distribution

**Back:** [← Expectation and variance](02-01-02-expectation.md) · Deep dive: [Probability distributions](https://claude.ai/artifact/8VcYaUx577aua4A2MPjsHM)

## 1. The idea

Many measurements are the result of **many small, independent nudges added together**: height (many genes plus nutrition),
measurement error (many tiny disturbances), the average of a sample. Sums like that pile up into the same shape every time:
a symmetric **bell curve**, most values near the middle, fewer and fewer far away. That shape is the Gaussian.

It is a **continuous** distribution: the variable can take any real value, not just whole numbers.

## 2. Two numbers describe it completely

```math
X \sim \mathcal{N}(\mu, \sigma^2)
```

*Where:*
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $\mathcal N(\mu, \sigma^2)$: the Gaussian (normal) distribution with mean $\mu$ and variance $\sigma^2$ (this page).
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\sigma^2$: population variance ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the square of $\sigma$, in squared units.

| Parameter | Name | What it does |
|-----------|------|--------------|
| $\mu$ | mean | where the peak is (also the median and the mode) |
| $\sigma$ | standard deviation | how wide the bell is; $\sigma^2$ is the variance |

## 3. The density function

```math
f(x) = \frac{1}{\sigma\sqrt{2\pi}}\; e^{-\frac{(x-\mu)^2}{2\sigma^2}}
```

*Where:*
- $f(x)$: probability density function: the height of the distribution curve at $x$ ([Expectation and variance](02-01-02-expectation.md)).
- $x$: one possible value of $X$, or one observed value ([Expectation and variance](02-01-02-expectation.md)).
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.
- $\pi$: the number π = 3.14159… (this page).
- $e$: Euler's number, 2.71828…, the base of the natural logarithm ([Poisson distribution](02-01-05-poisson-distribution.md)).
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\sigma^2$: population variance ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the square of $\sigma$, in squared units.

Read it from the inside out:

- $(x-\mu)^2$: squared distance from the centre. Zero at the peak, grows on both sides equally (that's the symmetry).
- dividing by $2\sigma^2$: measure that distance in units of the spread. A wider bell (bigger $\sigma$) lets values stray further.
- $e^{-(\dots)}$: turns "far away" into "very small", fast.
- $\frac{1}{\sigma\sqrt{2\pi}}$: a scaling constant so the **total area under the curve is 1**.

**Important:** $f(x)$ is a **density**, not a probability. For a continuous variable, $P(X = 170.000\ldots) = 0$.
Probability is the **area** under the curve between two points:

```math
P(a \le X \le b) = \int_a^b f(x)\,dx
```

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $a$: lower limit of an interval (this page).
- $b$: upper limit of an interval (this page).

## 4. Mean and variance, from the definitions

The two parameters are not just "location" and "width" labels: they are exactly the
[expectation and variance](02-01-02-expectation.md) of $X$.

```math
E[X] = \mu \qquad \text{Var}(X) = \sigma^2 \qquad \text{standard deviation} = \sigma
```

*Where:*
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ ([Expectation and variance](02-01-02-expectation.md)).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\text{Var}(\cdot)$: variance: the expected squared distance from the mean, $E[(X-\mu)^2]$ ([Expectation and variance](02-01-02-expectation.md)).
- $\sigma^2$: population variance ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the square of $\sigma$, in squared units.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

**Intuition.** The bell is symmetric around $\mu$, so every value $\mu + d$ is balanced by an equally likely $\mu - d$: the balance point (the mean) is $\mu$.
$\sigma$ sets how far the typical value strays, and the variance is its square.

*Where:*
- $d$: a distance from the mean (this page).

**Short derivation.** Use the continuous definition $E[X] = \int x\,f(x)\,dx$ and substitute $x = \mu + \sigma z$ (so $dx = \sigma\,dz$).
The density turns into the standard normal $\varphi(z) = \frac{1}{\sqrt{2\pi}}e^{-z^2/2}$:

```math
E[X] = \int_{-\infty}^{\infty} (\mu + \sigma z)\,\varphi(z)\,dz
     = \mu \underbrace{\int \varphi(z)\,dz}_{=\,1 \text{ (total area)}} + \sigma \underbrace{\int z\,\varphi(z)\,dz}_{=\,0 \text{ (odd function)}}
     = \mu
```

$z\,\varphi(z)$ is odd (the area on the left of 0 cancels the area on the right), so the second integral vanishes.

*Where:*
- $x$: one possible value of $X$, or one observed value ([Expectation and variance](02-01-02-expectation.md)).
- $f(x)$: probability density function: the height of the distribution curve at $x$ ([Expectation and variance](02-01-02-expectation.md)).
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ (this page). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $\varphi$: density of the standard normal distribution (this page).
- $\pi$: the number π = 3.14159… (this page).
- $e$: Euler's number, 2.71828…, the base of the natural logarithm ([Poisson distribution](02-01-05-poisson-distribution.md)).

For the variance, $E[(X-\mu)^2] = \int (x-\mu)^2 f(x)\,dx = \sigma^2 \int z^2 \varphi(z)\,dz$. Since $\varphi'(z) = -z\,\varphi(z)$,
integrate by parts with $u = z$, $dv = z\,\varphi(z)\,dz$ (so $v = -\varphi(z)$):

```math
\int_{-\infty}^{\infty} z^2 \varphi(z)\,dz = \Big[-z\,\varphi(z)\Big]_{-\infty}^{\infty} + \int_{-\infty}^{\infty} \varphi(z)\,dz = 0 + 1 = 1
\qquad\Rightarrow\qquad \text{Var}(X) = \sigma^2
```

The boundary term is 0 because $e^{-z^2/2}$ shrinks much faster than $z$ grows.

*Where:*
- $u$: part of integration by parts ([Expectation and variance](02-01-02-expectation.md)).
- $v$: part of integration by parts ([Expectation and variance](02-01-02-expectation.md)).

**Heights example.** For $\mathcal{N}(170, 10^2)$: $E[X] = 170$ cm, $\text{Var}(X) = 100$ cm², $\sigma = 10$ cm.
By the shortcut, $E[X^2] = \text{Var}(X) + \mu^2 = 100 + 28{,}900 = 29{,}000$.

*Where:*
- $\mathcal N(\mu, \sigma^2)$: the Gaussian (normal) distribution with mean $\mu$ and variance $\sigma^2$ (this page).

## 5. Worked example: adult heights

Say heights are $\mathcal{N}(170, 10^2)$ cm: mean 170 cm, standard deviation 10 cm.

*Where:*
- $\mathcal N(\mu, \sigma^2)$: the Gaussian (normal) distribution with mean $\mu$ and variance $\sigma^2$ (this page).

![Gaussian N(170, 10²) with the 68-95-99.7 bands](images/gaussian.png)

### The 68-95-99.7 rule

| Range | Heights | Share of people |
|-------|---------|-----------------|
| $\mu \pm 1\sigma$ | 160 to 180 cm | about **68%** |
| $\mu \pm 2\sigma$ | 150 to 190 cm | about **95%** (exactly ±1.96σ) |
| $\mu \pm 3\sigma$ | 140 to 200 cm | about **99.7%** |

*Where:*
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

So someone 200 cm tall is a 3-sigma event: fewer than 0.15% of people are that tall or taller.

## 6. Standardising: the z-score

Every Gaussian is the **standard normal** $\mathcal{N}(0, 1)$ shifted and stretched. Convert any value to "how many standard deviations from the mean":

```math
z = \frac{x - \mu}{\sigma}
```

Then one table (or one function, written $\Phi(z)$ = area to the left of $z$) answers questions about every Gaussian.

*Where:*
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ (this page). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $x$: one possible value of $X$, or one observed value ([Expectation and variance](02-01-02-expectation.md)).
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

| $z$ | 1.0 | 1.5 | 1.645 | 1.96 | 2.0 | 2.576 | 3.0 |
|---|---|---|---|---|---|---|---|
| $\Phi(z)$ | 0.8413 | 0.9332 | 0.9500 | 0.9750 | 0.9772 | 0.9950 | 0.9987 |

*Where:*
- $\Phi$: cumulative distribution function of the standard normal: $\Phi(z) = P(Z \le z)$ (this page).

**Example.** What share of people are taller than 185 cm?

```math
z = \frac{185 - 170}{10} = 1.5 \qquad P(X > 185) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668
```

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).

About **6.7%**.

**Example.** Between 160 and 180 cm? That is $z$ from −1 to +1:

```math
\Phi(1) - \Phi(-1) = 0.8413 - (1 - 0.8413) = 0.6826
```

That is where the "68%" comes from. The values 1.645, 1.96 and 2.576 come back on the [Confidence level](02-01-07-confidence-level.md) page.

## 7. Handy properties

- **Symmetric:** $\Phi(-z) = 1 - \Phi(z)$, so tables only need positive $z$.
- **Linear changes stay Gaussian:** if $X \sim \mathcal{N}(\mu, \sigma^2)$ then $aX + b \sim \mathcal{N}(a\mu + b,\; a^2\sigma^2)$.
- **Sums of independent Gaussians stay Gaussian:** means add, variances add.
- **The average of $n$ samples** has the same mean but a smaller spread: $\bar X \sim \mathcal{N}(\mu,\; \sigma^2/n)$, so its standard deviation is $\sigma/\sqrt{n}$ (the **standard error**).

*Where:*
- $\Phi$: cumulative distribution function of the standard normal: $\Phi(z) = P(Z \le z)$ (this page).
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ (this page). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $\mathcal N(\mu, \sigma^2)$: the Gaussian (normal) distribution with mean $\mu$ and variance $\sigma^2$ (this page).
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\sigma^2$: population variance ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the square of $\sigma$, in squared units.
- $a$: lower limit of an interval (this page).
- $b$: upper limit of an interval (this page).
- $\bar X$: sample mean viewed as a random variable (it changes from sample to sample) ([Confidence level](02-01-07-confidence-level.md)).
- $n$: number of values averaged (or trials) ([Confidence level](02-01-07-confidence-level.md)).
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

## 8. Why it is everywhere: the Central Limit Theorem

Add up (or average) many independent random values, **whatever their own shape**, and the result is approximately Gaussian.
That is why the next two pages end the same way: a binomial with many trials and a Poisson with a large rate both look like bell curves.
It is also why confidence intervals can use Gaussian z-values even when the data are not Gaussian.

## 9. Where it shows up in ML

- **Linear regression** assumes $y = \text{line} + \text{Gaussian noise}$; minimising squared error is exactly maximising a Gaussian likelihood.
- **Feature scaling** (standardisation) is the z-score: $(x - \text{mean}) / \text{std}$.
- **Weight initialisation** in neural networks draws weights from a Gaussian.
- **Gaussian Naive Bayes, Gaussian mixture models, VAEs** all use it as their building block.

*Where:*
- $y$: a measured value (this page).
- $x$: one possible value of $X$, or one observed value ([Expectation and variance](02-01-02-expectation.md)).

## 10. Case studies

Each case study has a **by-hand walkthrough** (the link: problem, computation step by step, picture; no code). Read it first,
then run the matching script in [02-03 Implementation](../02-03-implementation/README.md) to check the numbers.

| # | Case study | Question | Key result |
|---|------------|----------|------------|
| e1 | [Adult heights](02-01-03-gaussian-distribution-examples/02-01-03-e1.md) ([code](../02-03-implementation/02-03-03-e1.py)) | Mean and variance by numerical integration; share taller than 185 cm; which height leaves 99% below it? | integrals give exactly 170 and 100; $P(X>185) = 0.067$; 99th percentile 193.3 cm |
| e2 | [Bolt diameters in a factory](02-01-03-gaussian-distribution-examples/02-01-03-e2.md) ([code](../02-03-implementation/02-03-03-e2.py)) | Bolts are $\mathcal{N}(10.00, 0.02^2)$ mm, spec 10.00 ± 0.05 mm. How many are scrapped? What if the mean drifts to 10.02? How small must $\sigma$ be for 0.1% scrap? | 1.24% scrapped; 6.7% after the drift; $\sigma \le 0.0152$ mm |
| e3 | [Averaging noisy sensor readings](02-01-03-gaussian-distribution-examples/02-01-03-e3.md) ([code](../02-03-implementation/02-03-03-e3.py)) | A thermometer has noise $\sigma = 0.5$ °C. How does averaging $n$ readings shrink the spread, and how many readings give ±0.1 °C at 95%? | variance of the average $= \sigma^2/n$; 97 readings; averages of uniform noise also turn Gaussian (CLT) |

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $\mathcal N(\mu, \sigma^2)$: the Gaussian (normal) distribution with mean $\mu$ and variance $\sigma^2$ (this page).
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.
- $n$: number of values averaged (or trials) ([Confidence level](02-01-07-confidence-level.md)).
- $\sigma^2$: population variance ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the square of $\sigma$, in squared units.

## Reading the key numbers

What each number on this page is for, and how to read its size.

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| mean $\mu$ | the centre and the peak of the bell | | | the median and the mode, which are equal to it for a Gaussian |
| standard deviation $\sigma$ | the width of the bell | narrow, tall curve | wide, flat curve | the 68-95-99.7 rule: $\mu \pm \sigma$, $\pm 2\sigma$, $\pm 3\sigma$ |
| z-score $z = (x - \mu)/\sigma$ | puts any Gaussian value on one common scale | close to the mean (typical) | far from the mean (unusual) | $\lvert z \rvert > 2$ happens 5% of the time, $\lvert z \rvert > 3$ only 0.3% |
| $\Phi(z)$ | the share of values below $z$ (a percentile) | the value is low in the distribution | the value is high in the distribution | 0.5 at the mean; 0.975 at $z = 1.96$ |
| density $f(x)$ | the height of the curve; areas under it are probabilities | values near $x$ are rare | values near $x$ are common | it is not a probability by itself: only the area over an interval is |

## Summary

| Idea | Takeaway |
|------|----------|
| $\mathcal{N}(\mu, \sigma^2)$ | bell curve, fully set by mean and standard deviation |
| Mean, variance | $E[X] = \mu$, $\text{Var}(X) = \sigma^2$, from the integral definitions |
| Density vs probability | probability = area under the curve, never the height |
| 68-95-99.7 | share within 1, 2, 3 standard deviations |
| z-score | $z = (x-\mu)/\sigma$ turns any Gaussian into $\mathcal{N}(0,1)$ |
| CLT | sums and averages of many things become Gaussian |

*Where:*
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ ([Expectation and variance](02-01-02-expectation.md)).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $\text{Var}(\cdot)$: variance: the expected squared distance from the mean, $E[(X-\mu)^2]$ ([Expectation and variance](02-01-02-expectation.md)).
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ (this page). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $x$: one possible value of $X$, or one observed value ([Expectation and variance](02-01-02-expectation.md)).
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

---

**Back:** [← Expectation and variance](02-01-02-expectation.md) · **Next:** [Binomial distribution →](02-01-04-binomial-distribution.md)
