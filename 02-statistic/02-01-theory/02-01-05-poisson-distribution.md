# Poisson Distribution

**Back:** [← Binomial distribution](02-01-04-binomial-distribution.md) · Deep dive: [Probability distributions](https://claude.ai/artifact/8VcYaUx577aua4A2MPjsHM)

## 1. The idea

Count how many times something happens in a **fixed window** of time or space, when events happen
**independently** and at a **steady average rate**, and there is no fixed upper limit on the count.

- support tickets per hour
- visitors to a web page per minute
- typos per page, defects per metre of cable
- server errors per day

There is no "$n$ trials" here, just a **rate** $\lambda$ (lambda) = the average number of events per window.

```math
X \sim \text{Poisson}(\lambda), \qquad X \in \{0, 1, 2, \dots\}
```

*Where:*
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $\lambda$: average number of events per interval (the Poisson rate) (this page). *Reading:* both the mean and the variance of the counts; larger means more events and a more symmetric shape.

## 2. The formula

```math
P(X = k) = \frac{\lambda^k\, e^{-\lambda}}{k!}
```

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $k$: number of events counted in one interval (this page).
- $\lambda$: average number of events per interval (the Poisson rate) (this page). *Reading:* both the mean and the variance of the counts; larger means more events and a more symmetric shape.
- $e$: Euler's number, 2.71828…, the base of the natural logarithm (this page).

- $\lambda^k$: more events need more "rate", so bigger $k$ needs bigger $\lambda$
- $k!$: the order the $k$ events happen in does not matter
- $e^{-\lambda}$: the chance of **zero** events, and the constant that makes all probabilities add up to 1

## 3. Mean equals variance

```math
E[X] = \lambda \qquad \text{Var}(X) = \lambda \qquad \sigma = \sqrt{\lambda}
```

*Where:*
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ ([Expectation and variance](02-01-02-expectation.md)).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $\lambda$: average number of events per interval (the Poisson rate) (this page). *Reading:* both the mean and the variance of the counts; larger means more events and a more symmetric shape.
- $\text{Var}(\cdot)$: variance: the expected squared distance from the mean, $E[(X-\mu)^2]$ ([Expectation and variance](02-01-02-expectation.md)).
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

**Intuition.** $\lambda$ is defined as the average count per window, so of course the mean is $\lambda$.
The variance being **also** $\lambda$ comes from the binomial limit (section 5): $\text{Var} = np(1-p)$ with $p \to 0$ becomes $np = \lambda$.
Each tiny time slice is almost certainly empty, so the factor $(1-p)$ is practically 1.
So a window that averages 4 tickets typically varies by $\sqrt 4 = 2$; one that averages 100 varies by about 10.
The **relative** spread $\sigma/\lambda = 1/\sqrt\lambda$ shrinks as the rate grows: busy systems are more predictable in proportion.

*Where:*
- $n$: number of trials ([Binomial distribution](02-01-04-binomial-distribution.md)).
- $p$: probability of success in one trial ([Binomial distribution](02-01-04-binomial-distribution.md)).

**Derivation of the mean** from the sum $E[X] = \sum_k k\,P(X=k)$. The $k = 0$ term is 0, and $k/k! = 1/(k-1)!$:

```math
E[X] = \sum_{k=1}^{\infty} k\,\frac{\lambda^k e^{-\lambda}}{k!}
     = \lambda \sum_{k=1}^{\infty} \frac{\lambda^{k-1} e^{-\lambda}}{(k-1)!}
     = \lambda \underbrace{\sum_{j=0}^{\infty} \frac{\lambda^{j} e^{-\lambda}}{j!}}_{=\,1 \text{ (all Poisson probabilities)}}
     = \lambda
```

*Where:*
- $k$: number of events counted in one interval (this page).
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).
- $e$: Euler's number, 2.71828…, the base of the natural logarithm (this page).
- $j$: index after the shift $j = k-1$ (this page).

**Derivation of the variance.** Same trick one step further, with $k(k-1)/k! = 1/(k-2)!$:

```math
E[X(X-1)] = \sum_{k=2}^{\infty} k(k-1)\,\frac{\lambda^k e^{-\lambda}}{k!} = \lambda^2 \sum_{j=0}^{\infty} \frac{\lambda^{j} e^{-\lambda}}{j!} = \lambda^2
```

```math
E[X^2] = E[X(X-1)] + E[X] = \lambda^2 + \lambda \qquad \text{Var}(X) = E[X^2] - \lambda^2 = \lambda
```

(Why $E[X(X-1)]$ instead of $E[X^2]$ directly? $k(k-1)$ cancels neatly against $k!$, while $k^2$ does not. See the [expectation page](02-01-02-expectation.md) for $\text{Var} = E[X^2] - \mu^2$.)

*Where:*
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.

That is the Poisson fingerprint: if your count data have a variance much bigger than the mean ("over-dispersion"),
a plain Poisson model is the wrong fit.

## 4. Worked example: a help desk

A help desk gets on average **4 tickets per hour** ($\lambda = 4$).

*Where:*
- $\lambda$: average number of events per interval (the Poisson rate) (this page). *Reading:* both the mean and the variance of the counts; larger means more events and a more symmetric shape.

**Exactly 2 tickets in the next hour:**

```math
P(X = 2) = \frac{4^2 e^{-4}}{2!} = \frac{16 \times 0.0183}{2} \approx 0.147
```

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $e$: Euler's number, 2.71828…, the base of the natural logarithm (this page).

**A quiet hour, no tickets:**

```math
P(X = 0) = e^{-4} \approx 0.018
```

**A busy hour, 7 or more** (complement of 0 to 6):

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $P(X=k)$ | 0.018 | 0.073 | 0.147 | 0.195 | 0.195 | 0.156 | 0.104 |

*Where:*
- $k$: number of events counted in one interval (this page).

```math
P(X \ge 7) = 1 - (0.018 + 0.073 + 0.147 + 0.195 + 0.195 + 0.156 + 0.104) \approx 0.111
```

So about 1 hour in 9 needs extra staff.

**Changing the window scales $\lambda$.** Over a 30-minute window the rate is $\lambda = 2$; over a full 8-hour shift it is $\lambda = 32$.

![Poisson for λ = 1, 4, 10](images/poisson.png)

Small $\lambda$ is piled up near 0 and skewed right; as $\lambda$ grows the shape becomes a symmetric bell.

## 5. Where it comes from: the binomial with many tiny chances

Split the hour into $n$ tiny slices (say, seconds). In each slice a ticket arrives with a small probability $p$, with $np = \lambda$.
Then the count is $\text{Binomial}(n, p)$. Let the slices get finer ($n \to \infty$, $p = \lambda/n \to 0$):

```math
\binom{n}{k}\left(\frac{\lambda}{n}\right)^k\left(1-\frac{\lambda}{n}\right)^{n-k} \;\longrightarrow\; \frac{\lambda^k e^{-\lambda}}{k!}
```

The two key limits: $\binom{n}{k}/n^k \to 1/k!$, and $\left(1 - \lambda/n\right)^n \to e^{-\lambda}$.

*Where:*
- $n$: number of trials ([Binomial distribution](02-01-04-binomial-distribution.md)).
- $p$: probability of success in one trial ([Binomial distribution](02-01-04-binomial-distribution.md)).
- $\lambda$: average number of events per interval (the Poisson rate) (this page). *Reading:* both the mean and the variance of the counts; larger means more events and a more symmetric shape.
- $\binom{n}{k}$: binomial coefficient "$n$ choose $k$": the number of ways to pick $k$ items out of $n$ ([Binomial distribution](02-01-04-binomial-distribution.md)).
- $k$: number of events counted in one interval (this page).
- $e$: Euler's number, 2.71828…, the base of the natural logarithm (this page).

**Check with numbers.** $\text{Binomial}(1000, 0.003)$ against $\text{Poisson}(3)$:

| $k$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Binomial(1000, 0.003) | 0.0496 | 0.1491 | 0.2242 | 0.2244 | 0.1683 |
| Poisson(3) | 0.0498 | 0.1494 | 0.2240 | 0.2240 | 0.1680 |

Practically identical. Rule of thumb: use Poisson for a binomial when $n \ge 20$ and $p \le 0.05$ (better still $n \ge 100$, $np \le 10$).
It is easier, because you only need one number, $\lambda$.

## 6. Large λ → Gaussian

A Poisson count over a long window is the sum of many short-window counts, so by the Central Limit Theorem:

```math
\text{Poisson}(\lambda) \approx \mathcal{N}(\lambda,\; \lambda) \qquad \text{for large } \lambda \;(\gtrsim 20)
```

*Where:*
- $\lambda$: average number of events per interval (the Poisson rate) (this page). *Reading:* both the mean and the variance of the counts; larger means more events and a more symmetric shape.
- $\mathcal N(\mu, \sigma^2)$: the Gaussian (normal) distribution with mean $\mu$ and variance $\sigma^2$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)).

**Example.** A site averages 100 sign-ups a day. Chance of 110 or fewer tomorrow?
$\sigma = \sqrt{100} = 10$, with continuity correction:

```math
z = \frac{110.5 - 100}{10} = 1.05 \qquad P(X \le 110) \approx \Phi(1.05) = 0.853
```

*Where:*
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $\Phi$: cumulative distribution function of the standard normal: $\Phi(z) = P(Z \le z)$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)).

The exact Poisson answer is also 0.853.

## 7. The family picture

| Start from | When | Approximately | Mean, variance |
|------------|------|---------------|----------------|
| Binomial($n$, $p$) | $n$ large, $p$ small | Poisson($\lambda = np$) | $np$, $\approx np$ |
| Poisson($\lambda$) | $\lambda$ large (≳ 20) | Gaussian $\mathcal{N}(\lambda, \lambda)$ | $\lambda$, $\lambda$ |
| Binomial($n$, $p$) | $n$ large, $np$ and $n(1-p)$ both ≥ 10 | Gaussian $\mathcal{N}(np, np(1-p))$ | $np$, $np(1-p)$ |

*Where:*
- $n$: number of trials ([Binomial distribution](02-01-04-binomial-distribution.md)).
- $p$: probability of success in one trial ([Binomial distribution](02-01-04-binomial-distribution.md)).
- $\lambda$: average number of events per interval (the Poisson rate) (this page). *Reading:* both the mean and the variance of the counts; larger means more events and a more symmetric shape.
- $\mathcal N(\mu, \sigma^2)$: the Gaussian (normal) distribution with mean $\mu$ and variance $\sigma^2$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)).

## 8. Where it shows up in ML

- **Poisson regression** for count targets (calls, clicks, accidents): models $\log \lambda$ as a linear function of the features.
- **Anomaly detection** on event counts: flag a window whose count is very unlikely under the usual $\lambda$.
- **Queueing and capacity planning** for ML services (requests per second).
- **Text models**: word counts in a document are often modelled as Poisson.

## 9. Case studies

Each case study has a **by-hand walkthrough** (the link: problem, computation step by step, picture; no code). Read it first,
then run the matching script in [02-03 Implementation](../02-03-implementation/README.md) to check the numbers.

| # | Case study | Question | Key result |
|---|------------|----------|------------|
| e1 | [Help desk tickets](02-01-05-poisson-distribution-examples/02-01-05-e1.md) ([code](../02-03-implementation/02-03-05-e1.py)) | The worked example above; mean and variance from the sums via $E[X(X-1)] = \lambda^2$; how much capacity covers 95% / 99% of hours? | $P(X \ge 7) = 0.111$; 8 tickets/hour covers 97.9%, 9 covers 99.2% |
| e2 | [Alerting on server errors](02-01-05-poisson-distribution-examples/02-01-05-e2.md) ([code](../02-03-implementation/02-03-05-e2.py)) | Normally 3 errors a day; today 9. Unusual? Pick a threshold with at most 1% false alarms and test it on a simulated year | $P(X \ge 9) = 0.0038$; alert at 9 or more; Binomial(1000, 0.003) ≈ Poisson(3) |
| e3 | [Random arrivals and over-dispersion](02-01-05-poisson-distribution-examples/02-01-05-e3.md) ([code](../02-03-implementation/02-03-05-e3.py)) | Build arrivals from random gaps and count per hour. What happens when the rate changes from hour to hour? Large $\lambda$ vs Gaussian | var/mean ≈ 1 for steady arrivals, ≈ 3 for a varying rate; $P(X \le 110 \mid \lambda = 100) = 0.853$ |

*Where:*
- $E[\cdot]$: expected value (long-run average) of the random variable in brackets; also written $\mu$ ([Expectation and variance](02-01-02-expectation.md)).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $\lambda$: average number of events per interval (the Poisson rate) (this page). *Reading:* both the mean and the variance of the counts; larger means more events and a more symmetric shape.
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).

## Reading the key numbers

What each number on this page is for, and how to read its size.

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| rate $\lambda$ | the average number of events per interval; also the variance | events are rare; the shape is skewed with many zeros | many events; the shape is close to a bell | the observed variance: much larger means over-dispersion, and the Poisson model is too optimistic |
| $P(X = k)$ | the chance of exactly $k$ events | | | the tail $P(X \ge k)$ for alerts and capacity |
| tail $P(X \ge k)$ | how unusual a high count is | the count is surprising (an alert) | the count is normal | the alert level you can accept, e.g. 1% |
| variance-to-mean ratio | checks the Poisson assumption | below 1: more regular than random | above 1: clustered, over-dispersed | 1, the Poisson value |

## Summary

| Idea | Takeaway |
|------|----------|
| Setting | count independent events in a fixed window at a steady rate $\lambda$ |
| Formula | $P(X=k) = \lambda^k e^{-\lambda}/k!$ |
| Mean, variance | both equal $\lambda$ |
| From binomial | Binomial($n$, $p$) with $n$ large, $p$ small ≈ Poisson($np$) |
| To Gaussian | large $\lambda$ ≈ $\mathcal{N}(\lambda, \lambda)$ |

*Where:*
- $\lambda$: average number of events per interval (the Poisson rate) (this page). *Reading:* both the mean and the variance of the counts; larger means more events and a more symmetric shape.
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).
- $X$: the random variable: the quantity whose value is uncertain (count, measurement) ([Expectation and variance](02-01-02-expectation.md)).
- $k$: number of events counted in one interval (this page).
- $e$: Euler's number, 2.71828…, the base of the natural logarithm (this page).
- $n$: number of trials ([Binomial distribution](02-01-04-binomial-distribution.md)).
- $p$: probability of success in one trial ([Binomial distribution](02-01-04-binomial-distribution.md)).
- $\mathcal N(\mu, \sigma^2)$: the Gaussian (normal) distribution with mean $\mu$ and variance $\sigma^2$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)).

---

**Back:** [← Binomial distribution](02-01-04-binomial-distribution.md) · **Next:** [Skewness and kurtosis →](02-01-06-skewness-kurtosis.md)
