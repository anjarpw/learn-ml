# Gaussian (Normal) Distribution

**Back:** [← Bayes' theorem and a medical-test case study](02-01-01-bayes-theorem.md) · Deep dive: [Probability distributions](https://claude.ai/artifact/8VcYaUx577aua4A2MPjsHM)

## 1. The idea

Many measurements are the result of **many small, independent nudges added together**: height (many genes plus nutrition),
measurement error (many tiny disturbances), the average of a sample. Sums like that pile up into the same shape every time:
a symmetric **bell curve**, most values near the middle, fewer and fewer far away. That shape is the Gaussian.

It is a **continuous** distribution: the variable can take any real value, not just whole numbers.

## 2. Two numbers describe it completely

```math
X \sim \mathcal{N}(\mu, \sigma^2)
```

| Parameter | Name | What it does |
|-----------|------|--------------|
| $\mu$ | mean | where the peak is (also the median and the mode) |
| $\sigma$ | standard deviation | how wide the bell is; $\sigma^2$ is the variance |

## 3. The density function

```math
f(x) = \frac{1}{\sigma\sqrt{2\pi}}\; e^{-\frac{(x-\mu)^2}{2\sigma^2}}
```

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

## 4. Worked example: adult heights

Say heights are $\mathcal{N}(170, 10^2)$ cm: mean 170 cm, standard deviation 10 cm.

![Gaussian N(170, 10²) with the 68-95-99.7 bands](images/gaussian.png)

### The 68-95-99.7 rule

| Range | Heights | Share of people |
|-------|---------|-----------------|
| $\mu \pm 1\sigma$ | 160 to 180 cm | about **68%** |
| $\mu \pm 2\sigma$ | 150 to 190 cm | about **95%** (exactly ±1.96σ) |
| $\mu \pm 3\sigma$ | 140 to 200 cm | about **99.7%** |

So someone 200 cm tall is a 3-sigma event: fewer than 0.15% of people are that tall or taller.

## 5. Standardising: the z-score

Every Gaussian is the **standard normal** $\mathcal{N}(0, 1)$ shifted and stretched. Convert any value to "how many standard deviations from the mean":

```math
z = \frac{x - \mu}{\sigma}
```

Then one table (or one function, written $\Phi(z)$ = area to the left of $z$) answers questions about every Gaussian.

| $z$ | 1.0 | 1.5 | 1.645 | 1.96 | 2.0 | 2.576 | 3.0 |
|---|---|---|---|---|---|---|---|
| $\Phi(z)$ | 0.8413 | 0.9332 | 0.9500 | 0.9750 | 0.9772 | 0.9950 | 0.9987 |

**Example.** What share of people are taller than 185 cm?

```math
z = \frac{185 - 170}{10} = 1.5 \qquad P(X > 185) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668
```

About **6.7%**.

**Example.** Between 160 and 180 cm? That is $z$ from −1 to +1:

```math
\Phi(1) - \Phi(-1) = 0.8413 - (1 - 0.8413) = 0.6826
```

That is where the "68%" comes from. The values 1.645, 1.96 and 2.576 come back on the [Confidence level](02-01-05-confidence-level.md) page.

## 6. Handy properties

- **Symmetric:** $\Phi(-z) = 1 - \Phi(z)$, so tables only need positive $z$.
- **Linear changes stay Gaussian:** if $X \sim \mathcal{N}(\mu, \sigma^2)$ then $aX + b \sim \mathcal{N}(a\mu + b,\; a^2\sigma^2)$.
- **Sums of independent Gaussians stay Gaussian:** means add, variances add.
- **The average of $n$ samples** has the same mean but a smaller spread: $\bar X \sim \mathcal{N}(\mu,\; \sigma^2/n)$, so its standard deviation is $\sigma/\sqrt{n}$ (the **standard error**).

## 7. Why it is everywhere: the Central Limit Theorem

Add up (or average) many independent random values, **whatever their own shape**, and the result is approximately Gaussian.
That is why the next two pages end the same way: a binomial with many trials and a Poisson with a large rate both look like bell curves.
It is also why confidence intervals can use Gaussian z-values even when the data are not Gaussian.

## 8. Where it shows up in ML

- **Linear regression** assumes $y = \text{line} + \text{Gaussian noise}$; minimising squared error is exactly maximising a Gaussian likelihood.
- **Feature scaling** (standardisation) is the z-score: $(x - \text{mean}) / \text{std}$.
- **Weight initialisation** in neural networks draws weights from a Gaussian.
- **Gaussian Naive Bayes, Gaussian mixture models, VAEs** all use it as their building block.

## Summary

| Idea | Takeaway |
|------|----------|
| $\mathcal{N}(\mu, \sigma^2)$ | bell curve, fully set by mean and standard deviation |
| Density vs probability | probability = area under the curve, never the height |
| 68-95-99.7 | share within 1, 2, 3 standard deviations |
| z-score | $z = (x-\mu)/\sigma$ turns any Gaussian into $\mathcal{N}(0,1)$ |
| CLT | sums and averages of many things become Gaussian |

---

**Back:** [← Bayes' theorem and a medical-test case study](02-01-01-bayes-theorem.md) · **Next:** [Binomial distribution →](02-01-03-binomial-distribution.md)
