# Binomial Distribution

**Back:** [← Gaussian distribution](02-01-03-gaussian-distribution.md) · Deep dive: [Probability distributions](https://claude.ai/artifact/8VcYaUx577aua4A2MPjsHM)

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

**Intuition.** Each trial contributes $p$ successes "on average", and there are $n$ trials, so you expect $np$
(10 emails × 20% spam = 2 spam). The spread depends on how unpredictable each trial is: $p(1-p)$ is largest at $p = 0.5$
(a fair coin, most uncertain) and shrinks to 0 as $p$ goes to 0 or 1 (the outcome is almost certain).
More trials make the count spread more ($\sigma$ grows like $\sqrt n$), but the **share** of successes $X/n$ spreads less: $\text{Var}(X/n) = p(1-p)/n$.

### Derivation 1: a sum of Bernoulli trials (the quick way)

Write $X = B_1 + B_2 + \dots + B_n$, where $B_i$ is 1 if trial $i$ succeeds and 0 if not. For one trial, with the
[discrete definitions](02-01-02-expectation.md):

```math
E[B] = 0 \cdot (1-p) + 1 \cdot p = p \qquad E[B^2] = 0^2 (1-p) + 1^2 p = p \qquad \text{Var}(B) = E[B^2] - E[B]^2 = p - p^2 = p(1-p)
```

Means always add, and variances add because the trials are independent:

```math
E[X] = \underbrace{p + p + \dots + p}_{n} = np \qquad \text{Var}(X) = \underbrace{p(1-p) + \dots + p(1-p)}_{n} = np(1-p)
```

### Derivation 2: straight from the sum over every k

The key identity is $k\binom{n}{k} = n\binom{n-1}{k-1}$ (pick a team of $k$ and a captain = pick the captain first, then $k-1$ others).
The $k = 0$ term is 0, so start at $k = 1$ and put $j = k - 1$:

```math
E[X] = \sum_{k=1}^{n} k\binom{n}{k}p^k(1-p)^{n-k}
     = np\sum_{j=0}^{n-1}\binom{n-1}{j}p^{j}(1-p)^{(n-1)-j}
     = np \cdot 1
```

The last sum is the total probability of a $\text{Binomial}(n-1, p)$, which is 1.
For the variance compute $E[X(X-1)]$ the same way, using $k(k-1)\binom{n}{k} = n(n-1)\binom{n-2}{k-2}$:

```math
E[X(X-1)] = n(n-1)p^2 \;\Rightarrow\; E[X^2] = E[X(X-1)] + E[X] = n(n-1)p^2 + np
```

```math
\text{Var}(X) = E[X^2] - (np)^2 = n^2p^2 - np^2 + np - n^2p^2 = np - np^2 = np(1-p)
```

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

- **Accuracy on a test set**: the number of correct predictions out of $n$ is binomial, which is why a test-set accuracy has an error bar (see [Confidence level](02-01-07-confidence-level.md)).
- **A/B tests** compare two binomial click rates.
- **Logistic regression** models $p$ for each example; its loss (binary cross-entropy) is the negative log of the Bernoulli likelihood $p^y(1-p)^{1-y}$.
- **Dropout** keeps each neuron with a Bernoulli coin flip, so the number kept in a layer is binomial.

## 7. Case studies

Each case study has a **by-hand walkthrough** (the link: problem, computation step by step, picture; no code). Read it first,
then run the matching script in [02-03 Implementation](../02-03-implementation/README.md) to check the numbers.

| # | Case study | Question | Key result |
|---|------------|----------|------------|
| e1 | [Spam in the next 10 emails](02-01-04-binomial-distribution-examples/02-01-04-e1.md) ([code](../02-03-implementation/02-03-04-e1.py)) | The worked example above, by hand and with SciPy; mean and variance from the sums | $E[X] = 2$, $\text{Var}(X) = 1.6$, $P(X \le 2) = 0.678$ |
| e2 | [A classifier's test score](02-01-04-binomial-distribution-examples/02-01-04-e2.md) ([code](../02-03-implementation/02-03-04-e2.py)) | A model that is truly 85% accurate is scored on 200 cases. How far can its score wander? Do two equally good models look different? | 95% of runs land between 80% and 90%; two equal models differ by 3+ points in about 44% of runs |
| e3 | [Airline overbooking](02-01-04-binomial-distribution-examples/02-01-04-e3.md) ([code](../02-03-implementation/02-03-04-e3.py)) | 100 seats, each passenger shows up with $p = 0.92$. How many tickets to sell? Uses $E[\max(X - 100, 0)]$ for the expected number bumped | 104 tickets keeps $P(\text{overbooked}) < 5\%$; 107 maximises expected profit |

## Summary

| Idea | Takeaway |
|------|----------|
| Setting | count successes in $n$ independent yes/no trials with the same $p$ |
| Formula | $P(X=k) = \binom{n}{k}p^k(1-p)^{n-k}$ |
| Mean, variance | $np$ and $np(1-p)$ |
| Large $n$ | ≈ Gaussian $\mathcal{N}(np, np(1-p))$ |
| Large $n$, small $p$ | ≈ Poisson($\lambda = np$) |

---

**Back:** [← Gaussian distribution](02-01-03-gaussian-distribution.md) · **Next:** [Poisson distribution →](02-01-05-poisson-distribution.md)
