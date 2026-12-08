# Binomial Distribution

**Back:** [← Gaussian distribution](02-01-02-gaussian-distribution.md) · Deep dive: [Probability distributions](https://claude.ai/artifact/8VcYaUx577aua4A2MPjsHM)

## 1. The idea

Repeat the same yes/no experiment $n$ times and **count the yeses**. Each try is a **Bernoulli trial**:
success with probability $p$, failure with probability $1-p$. The count $X$ of successes follows a binomial distribution.

Four conditions must hold:

1. a **fixed** number of trials $n$
2. each trial has only **two outcomes** (success / failure)
3. the **same** $p$ on every trial
4. trials are **independent**

Examples: heads in 10 coin flips, spam emails among the next 10, customers who click an ad out of 1,000 who see it,
correct predictions of a classifier on 200 test cases.

```math
X \sim \text{Binomial}(n, p), \qquad X \in \{0, 1, \dots, n\}
```

It is a **discrete** distribution: $X$ is a whole number, and $P(X = k)$ is a real probability (unlike the Gaussian's density).

## 2. Building the formula

Take $n = 3$ trials and ask for exactly $k = 2$ successes. The ways it can happen:

```text
S S F     p · p · (1-p)
S F S     p · (1-p) · p
F S S     (1-p) · p · p
```

Each arrangement has the same probability $p^2(1-p)^1$, and there are 3 of them. In general:

- one specific arrangement of $k$ successes and $n-k$ failures has probability $p^k(1-p)^{n-k}$
- the number of arrangements is "$n$ choose $k$":

```math
\binom{n}{k} = \frac{n!}{k!\,(n-k)!}
```

Multiply them:

```math
P(X = k) = \binom{n}{k}\, p^k\, (1-p)^{n-k}
```

## 3. Mean and variance

```math
E[X] = np \qquad \text{Var}(X) = np(1-p) \qquad \sigma = \sqrt{np(1-p)}
```

Why: $X$ is the sum of $n$ independent Bernoulli trials, each with mean $p$ and variance $p(1-p)$, and means and variances of independent pieces add up.

The variance is largest at $p = 0.5$ (most uncertain) and shrinks toward 0 as $p$ goes to 0 or 1.

## 4. Worked example: spam in the inbox

20% of incoming email is spam ($p = 0.2$). What happens in the next 10 emails ($n = 10$)?

**Exactly 2 spam:**

```math
P(X = 2) = \binom{10}{2}(0.2)^2(0.8)^8 = 45 \times 0.04 \times 0.1678 \approx 0.302
```

**No spam at all:**

```math
P(X = 0) = (0.8)^{10} \approx 0.107
```

**At least one spam** (use the complement, it is one term instead of ten):

```math
P(X \ge 1) = 1 - P(X = 0) = 1 - 0.107 = 0.893
```

**At most 2 spam:** add the first three bars:

```math
P(X \le 2) = 0.107 + 0.268 + 0.302 = 0.678
```

Mean $np = 2$ spam, variance $10 \times 0.2 \times 0.8 = 1.6$, standard deviation $\approx 1.26$.

![Binomial(10, 0.5) symmetric, Binomial(10, 0.2) skewed right](images/binomial.png)

Left: a fair coin ($p = 0.5$) gives a symmetric shape around 5. Right: $p = 0.2$ is pushed toward 0 and skewed right.

## 5. Relations to the other distributions

### Many trials → Gaussian

When $n$ is large (rule of thumb: $np \ge 10$ and $n(1-p) \ge 10$), the binomial is a sum of many independent pieces,
so by the Central Limit Theorem it looks like a bell curve:

```math
\text{Binomial}(n, p) \approx \mathcal{N}\big(np,\; np(1-p)\big)
```

**Example.** 100 fair coin flips: $\mu = 50$, $\sigma = \sqrt{100 \cdot 0.5 \cdot 0.5} = 5$. Chance of 60 or more heads?
Use 59.5 as the cut-off (the **continuity correction**: a whole-number bar at 60 covers 59.5 to 60.5):

```math
z = \frac{59.5 - 50}{5} = 1.9 \qquad P(X \ge 60) \approx 1 - \Phi(1.9) = 0.0287
```

The exact binomial answer is 0.0284, so the approximation is very close.

### Many trials, rare success → Poisson

When $n$ is large and $p$ is small, the bell approximation is poor (the shape is squashed against 0), but the binomial
turns into a **Poisson** with rate $\lambda = np$. That is the next page.

![Binomial ≈ Poisson for large n small p; Binomial ≈ Gaussian for many trials](images/relations.png)

## 6. Where it shows up in ML

- **Accuracy on a test set**: the number of correct predictions out of $n$ is binomial, which is why a test-set accuracy has an error bar (see [Confidence level](02-01-05-confidence-level.md)).
- **A/B tests** compare two binomial click rates.
- **Logistic regression** models $p$ for each example; its loss (binary cross-entropy) is the negative log of the Bernoulli likelihood $p^y(1-p)^{1-y}$.
- **Dropout** keeps each neuron with a Bernoulli coin flip, so the number kept in a layer is binomial.

## Summary

| Idea | Takeaway |
|------|----------|
| Setting | count successes in $n$ independent yes/no trials with the same $p$ |
| Formula | $P(X=k) = \binom{n}{k}p^k(1-p)^{n-k}$ |
| Mean, variance | $np$ and $np(1-p)$ |
| Large $n$ | ≈ Gaussian $\mathcal{N}(np, np(1-p))$ |
| Large $n$, small $p$ | ≈ Poisson($\lambda = np$) |

---

**Back:** [← Gaussian distribution](02-01-02-gaussian-distribution.md) · **Next:** [Poisson distribution →](02-01-04-poisson-distribution.md)
