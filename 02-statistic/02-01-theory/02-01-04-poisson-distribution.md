# Poisson Distribution

**Back:** [← Binomial distribution](02-01-03-binomial-distribution.md) · Deep dive: [Probability distributions](https://claude.ai/artifact/8VcYaUx577aua4A2MPjsHM)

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

## 2. The formula

```math
P(X = k) = \frac{\lambda^k\, e^{-\lambda}}{k!}
```

- $\lambda^k$: more events need more "rate", so bigger $k$ needs bigger $\lambda$
- $k!$: the order the $k$ events happen in does not matter
- $e^{-\lambda}$: the chance of **zero** events, and the constant that makes all probabilities add up to 1

## 3. Mean equals variance

```math
E[X] = \lambda \qquad \text{Var}(X) = \lambda \qquad \sigma = \sqrt{\lambda}
```

That is the Poisson fingerprint: if your count data have a variance much bigger than the mean ("over-dispersion"),
a plain Poisson model is the wrong fit.

## 4. Worked example: a help desk

A help desk gets on average **4 tickets per hour** ($\lambda = 4$).

**Exactly 2 tickets in the next hour:**

```math
P(X = 2) = \frac{4^2 e^{-4}}{2!} = \frac{16 \times 0.0183}{2} \approx 0.147
```

**A quiet hour, no tickets:**

```math
P(X = 0) = e^{-4} \approx 0.018
```

**A busy hour, 7 or more** (complement of 0 to 6):

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $P(X=k)$ | 0.018 | 0.073 | 0.147 | 0.195 | 0.195 | 0.156 | 0.104 |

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

**Example.** A site averages 100 sign-ups a day. Chance of 110 or fewer tomorrow?
$\sigma = \sqrt{100} = 10$, with continuity correction:

```math
z = \frac{110.5 - 100}{10} = 1.05 \qquad P(X \le 110) \approx \Phi(1.05) = 0.853
```

The exact Poisson answer is also 0.853.

## 7. The family picture

```text
Binomial(n, p) ── n large, p small ──► Poisson(λ = np) ── λ large ──► Gaussian N(λ, λ)
      └───────────── n large (np, n(1-p) ≥ 10) ──────────────────────► Gaussian N(np, np(1-p))
```

## 8. Where it shows up in ML

- **Poisson regression** for count targets (calls, clicks, accidents): models $\log \lambda$ as a linear function of the features.
- **Anomaly detection** on event counts: flag a window whose count is very unlikely under the usual $\lambda$.
- **Queueing and capacity planning** for ML services (requests per second).
- **Text models**: word counts in a document are often modelled as Poisson.

## Summary

| Idea | Takeaway |
|------|----------|
| Setting | count independent events in a fixed window at a steady rate $\lambda$ |
| Formula | $P(X=k) = \lambda^k e^{-\lambda}/k!$ |
| Mean, variance | both equal $\lambda$ |
| From binomial | Binomial($n$, $p$) with $n$ large, $p$ small ≈ Poisson($np$) |
| To Gaussian | large $\lambda$ ≈ $\mathcal{N}(\lambda, \lambda)$ |

---

**Back:** [← Binomial distribution](02-01-03-binomial-distribution.md) · **Next:** [Confidence level →](02-01-05-confidence-level.md)
