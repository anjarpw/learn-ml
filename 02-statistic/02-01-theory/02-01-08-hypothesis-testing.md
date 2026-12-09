# Hypothesis Testing

**Back:** [← Confidence level](02-01-07-confidence-level.md) · Related: [Gaussian distribution](02-01-03-gaussian-distribution.md), [Binomial distribution](02-01-04-binomial-distribution.md)

## 1. The idea

A hypothesis test decides whether data give **enough evidence against a default claim**. The default is assumed true until
the data make it look implausible, like "innocent until proven guilty".

The steps are always the same, whatever the test (t-test, chi-square, ANOVA, correlation):

| Step | What you do | Coin example (61 heads in 100 flips) |
|---|---|---|
| 1 | State the **null hypothesis** $H_0$ and the **alternative** $H_1$ | $H_0: \theta = 0.5$, $H_1: \theta \ne 0.5$ (coin with chance $\theta$ of heads) |
| 2 | Choose the **significance level** $\alpha$, before seeing the data | $\alpha = 0.05$ |
| 3 | Compute a **test statistic** from the data | $z = (61 - 50)/5 = 2.2$ |
| 4 | Compute the **p-value**: how surprising the statistic is if $H_0$ is true | $p = 0.035$ |
| 5 | **Compare** $p$ with $\alpha$ and decide | $0.035 < 0.05$: reject $H_0$ |

*Where:*
- $H_0$: null hypothesis: the "no effect" claim being tested (this page).
- $H_1$: alternative hypothesis: what we conclude if $H_0$ is rejected (this page).
- $\theta$: chance of heads in one flip (0.5 for a fair coin) ([Binomial distribution](02-01-04-binomial-distribution.md)).
- $\alpha$: significance level: the accepted chance of a false alarm (type I error), usually 0.05 (this page). *Reading:* smaller $\alpha$ means fewer false alarms but more missed effects.
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $p$: p-value: the chance of a result at least this extreme if $H_0$ is true (this page). *Reading:* small (below $\alpha$) is evidence against $H_0$; a large p-value means the data are consistent with $H_0$, not that $H_0$ is proven.

## 2. Null and alternative hypothesis

| | Null hypothesis $H_0$ | Alternative hypothesis $H_1$ |
|---|---|---|
| Says | "nothing is going on": no effect, no difference, no relation | "something is going on" |
| Contains | an equals sign: $\mu = 500$, $p_A = p_B$, $\rho = 0$ | $\ne$ (two-sided), or $<$ / $>$ (one-sided) |
| Role | assumed true while we compute the p-value | what we conclude if $H_0$ is rejected |
| Examples | the coin is fair; the new drug works like the placebo; ad and click are independent | the coin is biased; the drug lowers blood pressure; the ad changes the click rate |

*Where:*
- $H_0$: null hypothesis: the "no effect" claim being tested (this page).
- $H_1$: alternative hypothesis: what we conclude if $H_0$ is rejected (this page).
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $p_A$: true proportion in group A (this page).
- $p_B$: true proportion in group B (this page).
- $\rho$: correlation in the population (or Spearman's rank correlation, $\rho$) ([Correlation](02-01-12-correlation.md)). *Reading:* near ±1 means a strong relation; near 0 means none of that kind.

**Two-sided or one-sided?** Use two-sided ($\ne$) unless, before collecting data, only one direction matters
(for example "are boxes **under**filled?"). A one-sided p-value is half the two-sided one, so choosing the side after
seeing the data is cheating.

## 3. The p-value and the significance level $\alpha$

![Left: the rejection region set by alpha. Right: the p-value as the area beyond the observed statistic](images/pvalue_alpha.png)

```math
\text{p-value} = P(\text{a test statistic at least as extreme as the one observed} \mid H_0 \text{ true})
```

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).
- $H_0$: null hypothesis: the "no effect" claim being tested (this page).

- A **small** p-value means the data would be rare if $H_0$ were true, which is evidence against $H_0$.
- The **significance level** $\alpha$ is the threshold you fix in advance: usually 0.05, sometimes 0.01 or 0.10.
- **Decision rule:** reject $H_0$ if $p < \alpha$; otherwise do not reject $H_0$.

*Where:*
- $p$: p-value: the chance of a result at least this extreme if $H_0$ is true (this page). *Reading:* small (below $\alpha$) is evidence against $H_0$; a large p-value means the data are consistent with $H_0$, not that $H_0$ is proven.
- $\alpha$: significance level: the accepted chance of a false alarm (type I error), usually 0.05 (this page). *Reading:* smaller $\alpha$ means fewer false alarms but more missed effects.

Equivalently, reject when the statistic falls in the **rejection region**: for a two-sided z-test at $\alpha = 0.05$,
when $|z| > 1.96$. The p-value is more informative because it tells you *how far* inside or outside you are.

*Where:*
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).

| p-value | Usual wording |
|---|---|
| $p < 0.01$ | strong evidence against $H_0$ |
| $0.01 \le p < 0.05$ | evidence against $H_0$ (significant at 5%) |
| $0.05 \le p < 0.10$ | weak evidence |
| $p \ge 0.10$ | little or no evidence against $H_0$ |

**What a p-value is not:**

| Misreading | Correct version |
|---|---|
| "p = 0.035 means a 3.5% chance that $H_0$ is true" | It is $P(\text{data} \mid H_0)$, not $P(H_0 \mid \text{data})$; getting the second one needs Bayes' theorem and a prior. |
| "p > 0.05 proves there is no effect" | It means the data could not tell. With a small sample a real effect often gives $p > 0.05$ (low power, section 5). |
| "a smaller p means a bigger effect" | p mixes effect size and sample size; with a million rows a tiny, useless effect gets $p < 0.001$. Report the effect and its confidence interval too. |

**Link to confidence intervals.** A two-sided test at level $\alpha$ rejects $H_0: \mu = \mu_0$ exactly when $\mu_0$ lies
outside the $(1-\alpha)$ confidence interval. The [confidence level page](02-01-07-confidence-level.md) and this page are two
views of the same calculation.

*Where:*
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $\mu_0$: the value of the mean claimed by $H_0$ (this page).

## 4. Calculating the test p-value

Most tests have the same shape: **(estimate − value under $H_0$) / standard error**. The result is compared with a known
distribution.

| Test | Statistic | Distribution under $H_0$ | Page |
|---|---|---|---|
| proportion (large $n$) | $z = \dfrac{\hat p - p_0}{\sqrt{p_0(1-p_0)/n}}$ | $\mathcal{N}(0,1)$ | this page, e1 |
| mean, $\sigma$ known | $z = \dfrac{\bar x - \mu_0}{\sigma/\sqrt n}$ | $\mathcal{N}(0,1)$ | this page, e3 |
| mean, $\sigma$ unknown | $t = \dfrac{\bar x - \mu_0}{s/\sqrt n}$ | $t_{n-1}$ | [T-tests](02-01-09-t-tests.md) |
| counts vs expected counts | $\chi^2 = \sum \dfrac{(O-E)^2}{E}$ | $\chi^2_{df}$ | [Chi-square](02-01-10-chi-square-test.md) |
| several group means | $F = \dfrac{\text{variance between groups}}{\text{variance within groups}}$ | $F_{k-1,\,N-k}$ | [ANOVA](02-01-11-anova.md) |
| correlation | $t = \dfrac{r\sqrt{n-2}}{\sqrt{1-r^2}}$ | $t_{n-2}$ | [Correlation](02-01-12-correlation.md) |

*Where:*
- $H_0$: null hypothesis: the "no effect" claim being tested (this page).
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $\hat p$: observed proportion: successes divided by $n$ ([Confidence level](02-01-07-confidence-level.md)). *Reading:* an estimate of the true proportion, with standard error $\sqrt{\hat p(1-\hat p)/n}$.
- $p_0$: the proportion claimed by $H_0$ (this page).
- $\mathcal N(\mu, \sigma^2)$: the Gaussian (normal) distribution with mean $\mu$ and variance $\sigma^2$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)).
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.
- $\bar x$: sample mean: the average of the observed values ([Confidence level](02-01-07-confidence-level.md)). *Reading:* an estimate of $\mu$; it varies from sample to sample by about one standard error.
- $\mu_0$: the value of the mean claimed by $H_0$ (this page).
- $t$: t statistic: estimate minus its value under $H_0$, divided by its standard error ([T-tests](02-01-09-t-tests.md)). *Reading:* near 0 means the data agree with $H_0$; a large $\lvert t \rvert$, beyond the critical value, is evidence against $H_0$.
- $s$: sample standard deviation, computed from the data with $n-1$ in the denominator ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means the values are spread out; compare it with the mean, and use it to estimate $\sigma$.
- $t_{n-1}$: critical value of Student's t distribution (degrees of freedom and probability in the subscript) ([T-tests](02-01-09-t-tests.md)). *Reading:* $\lvert t \rvert$ must exceed it to reject $H_0$; it is larger when $df$ is small.
- $\chi^2$: chi-square statistic: $\sum (O-E)^2/E$ over all cells ([Chi-square test](02-01-10-chi-square-test.md)). *Reading:* close to $df$ is a normal fit; much larger than $df$ means the counts disagree with $H_0$.
- $O$: observed count in a category or cell ([Chi-square test](02-01-10-chi-square-test.md)).
- $E$: expected count if $H_0$ is true ([Chi-square test](02-01-10-chi-square-test.md)).
- $df$: degrees of freedom: how many values are still free to vary after the estimated quantities are fixed ([T-tests: degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df)). *Reading:* small $df$ means a shaky estimate and heavier tails (larger critical values); large $df$ (30+) behaves like the normal.
- $F$: F statistic: variation between groups divided by variation within groups ([ANOVA](02-01-11-anova.md)). *Reading:* about 1 means the group means differ no more than noise; much larger than 1 is evidence of real differences.
- $F_{k-1,\,N-k}$: F distribution with the two degrees of freedom in the subscript (between, within) ([ANOVA](02-01-11-anova.md)).
- $r$: Pearson correlation coefficient of the sample, between −1 and 1 ([Correlation](02-01-12-correlation.md)). *Reading:* near ±1 means points close to a straight line; near 0 means no linear relation (there may still be a curved one).
- $r^2$: square of the correlation: share of variation in one variable that goes with the other ([Correlation](02-01-12-correlation.md)). *Reading:* 0 to 1; higher means more shared variation.

**From statistic to p-value** (for $z$; the others work the same with their own tables):

| Alternative | p-value |
|---|---|
| $H_1: \mu \ne \mu_0$ (two-sided) | $2 \cdot P(Z > \lvert z \rvert)$ |
| $H_1: \mu > \mu_0$ | $P(Z > z)$ |
| $H_1: \mu < \mu_0$ | $P(Z < z)$ |

*Where:*
- $H_1$: alternative hypothesis: what we conclude if $H_0$ is rejected (this page).
- $\mu$: population mean: the true average, $E[X]$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the centre of the distribution.
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).
- $Z$: a standard normal random variable, $\mathcal N(0, 1)$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)).

Worked: $z = 2.2$ gives $P(Z > 2.2) = 1 - \Phi(2.2) = 1 - 0.9861 = 0.0139$, so the two-sided p-value is $0.0278$.

*Where:*
- $\Phi$: cumulative distribution function of the standard normal: $\Phi(z) = P(Z \le z)$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)).

## 5. Type I and type II errors

A test can be wrong in two ways:

| | $H_0$ is actually true | $H_0$ is actually false |
|---|---|---|
| **Reject $H_0$** | **Type I error** (false positive), probability $\alpha$ | correct decision, probability = **power** $= 1-\beta$ |
| **Do not reject $H_0$** | correct decision, probability $1-\alpha$ | **Type II error** (false negative), probability $\beta$ |

*Where:*
- $H_0$: null hypothesis: the "no effect" claim being tested (this page).
- $\alpha$: significance level: the accepted chance of a false alarm (type I error), usually 0.05 (this page). *Reading:* smaller $\alpha$ means fewer false alarms but more missed effects.
- $\beta$: chance of a type II error (missing a real effect); power $= 1 - \beta$ (this page). *Reading:* smaller is better; power $1 - \beta$ of 0.8 or more is the usual target.

![The H0 and H1 distributions of the test statistic, with alpha and beta shaded](images/type_errors.png)

| Situation | Type I error (false alarm) | Type II error (miss) |
|---|---|---|
| Medical screening | telling a healthy person they are ill | missing a real illness |
| Spam filter ($H_0$: not spam) | an important email goes to spam | spam reaches the inbox |
| Court ($H_0$: innocent) | convicting an innocent person | acquitting a guilty person |
| A/B test ($H_0$: no difference) | shipping a change that does nothing | dropping a change that really helps |
| Factory ($H_0$: machine fills 500 g) | stopping a good machine | not noticing underfilled bags |

**The trade-off.** Lowering $\alpha$ (fewer false alarms) moves the cut-off outwards, which makes $\beta$ (misses) bigger.
The only way to reduce both is **more data** (smaller standard error) or a less noisy measurement.

**Power** $= 1 - \beta$ is the chance of detecting an effect that is really there. It grows with:

| Power goes up when | Why |
|---|---|
| the true effect is larger | the $H_1$ curve moves further from $H_0$ |
| $n$ is larger | the standard error $\sigma/\sqrt n$ shrinks, so both curves get narrower |
| $\sigma$ is smaller | same reason |
| $\alpha$ is larger | the cut-off moves inwards (at the price of more type I errors) |

*Where:*
- $H_1$: alternative hypothesis: what we conclude if $H_0$ is rejected (this page).
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $\sigma$: population standard deviation: the true spread, $\sqrt{\text{Var}(X)}$ ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means a wide spread; about 68% of a Gaussian lies within $\mu \pm \sigma$.

Sample size for a z-test with power $1-\beta$ against a shift $\delta$:
$n = \left(\dfrac{(z_{1-\alpha/2} + z_{1-\beta})\,\sigma}{\delta}\right)^2$. With $\alpha = 0.05$, power 0.9, $\sigma = 10$, $\delta = 5$:
$n = ((1.96 + 1.28) \times 10/5)^2 = 42$.

*Where:*
- $z_{1-\alpha/2}$: critical value of the standard normal for the probability in the subscript (e.g. $z_{0.975} = 1.96$) ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* the statistic must be beyond it to reject $H_0$.
- $\delta$: the true shift (difference) the test should detect (this page).

**Many tests.** Each test at $\alpha = 0.05$ has a 5% false-alarm rate, so among 20 tests of true nulls the chance of at
least one false alarm is $1 - 0.95^{20} = 64\%$. The **Bonferroni** correction tests each at $\alpha/m$.

*Where:*
- $m$: number of tests run (Bonferroni uses $\alpha/m$ for each) (this page).

## 6. Where it shows up in ML

- **A/B tests** of models and product changes: is the new model's click rate really higher?
- **Comparing models** on the same test set (paired tests, page 9) instead of trusting a 0.3% accuracy gain.
- **Feature selection**: tests of correlation or of regression coefficients; watch out for multiple testing.
- **Classification metrics** are the same table as section 5: false positive rate ≈ $\alpha$, recall = power.

## 7. Case studies

Each case study has a by-hand walkthrough (read it first) and a script that repeats it in Python.

| # | Case study | Question | Key result |
|---|------------|----------|------------|
| e1 | [Is this coin fair?](02-01-08-hypothesis-testing-examples/02-01-08-e1.md) ([code](../02-03-implementation/02-03-08-e1.py)) | 61 heads in 100 flips: $H_0$, $H_1$, p-value, compare to $\alpha$ | $z = 2.2$, exact $p = 0.035$: reject at 5%, not at 1% |
| e2 | [Type I errors: false alarms in A/A tests](02-01-08-hypothesis-testing-examples/02-01-08-e2.md) ([code](../02-03-implementation/02-03-08-e2.py)) | 10,000 experiments where $H_0$ is true | 5.3% false alarms at $\alpha = 0.05$; 64% with 20 metrics |
| e3 | [Type II errors and power: a filling machine](02-01-08-hypothesis-testing-examples/02-01-08-e3.md) ([code](../02-03-implementation/02-03-08-e3.py)) | 25 bags, mean 497 g: not significant; how often is a 5 g underfill missed? | power 0.705, $\beta = 0.295$; 43 bags for 90% power |

*Where:*
- $H_0$: null hypothesis: the "no effect" claim being tested (this page).
- $H_1$: alternative hypothesis: what we conclude if $H_0$ is rejected (this page).
- $\alpha$: significance level: the accepted chance of a false alarm (type I error), usually 0.05 (this page). *Reading:* smaller $\alpha$ means fewer false alarms but more missed effects.
- $z$: z-score: how many standard deviations a value is from the mean, $(x-\mu)/\sigma$ ([Gaussian distribution](02-01-03-gaussian-distribution.md)). *Reading:* 0 is the mean; $\lvert z \rvert > 2$ is unusual (about 5%), $\lvert z \rvert > 3$ is rare (0.3%).
- $p$: p-value: the chance of a result at least this extreme if $H_0$ is true (this page). *Reading:* small (below $\alpha$) is evidence against $H_0$; a large p-value means the data are consistent with $H_0$, not that $H_0$ is proven.
- $\beta$: chance of a type II error (missing a real effect); power $= 1 - \beta$ (this page). *Reading:* smaller is better; power $1 - \beta$ of 0.8 or more is the usual target.

## Reading the key numbers

What each number on this page is for, and how to read its size.

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| test statistic ($z$, $t$, $\chi^2$, $F$) | measures how far the data are from what $H_0$ predicts, in units of noise | data agree with $H_0$ | data disagree with $H_0$ | the critical value for your $\alpha$ |
| p-value | the chance of data at least this extreme if $H_0$ were true | evidence against $H_0$ | data consistent with $H_0$ (not proof of it) | $\alpha$: reject $H_0$ if $p < \alpha$ |
| $\alpha$ | the false-alarm rate you accept, fixed before looking | few false alarms, but more missed effects | more false alarms | 0.05 is common; divide by the number of tests (Bonferroni) |
| $\beta$ and power $1 - \beta$ | the chance of missing / finding a real effect | (low $\beta$) the test rarely misses | (high $\beta$) the test often misses | power of 0.8 or more is the usual target |
| sample size $n$ | drives the standard error and so the power | only big effects are detectable | small effects become detectable (even useless ones) | the smallest effect that matters to you |

## Summary

| Idea | Takeaway |
|------|----------|
| $H_0$ / $H_1$ | $H_0$ = no effect (with "="), $H_1$ = the effect you look for |
| p-value | $P(\text{data at least this extreme} \mid H_0)$ |
| $\alpha$ | the false-alarm rate you accept, fixed in advance; reject if $p < \alpha$ |
| Type I error | reject a true $H_0$; probability $\alpha$ |
| Type II error | keep a false $H_0$; probability $\beta$; power $= 1 - \beta$ |
| More data | smaller SE, so more power at the same $\alpha$ |

*Where:*
- $H_0$: null hypothesis: the "no effect" claim being tested (this page).
- $H_1$: alternative hypothesis: what we conclude if $H_0$ is rejected (this page).
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened ([Bayes' theorem](02-01-01-bayes-theorem.md)).
- $\alpha$: significance level: the accepted chance of a false alarm (type I error), usually 0.05 (this page). *Reading:* smaller $\alpha$ means fewer false alarms but more missed effects.
- $p$: p-value: the chance of a result at least this extreme if $H_0$ is true (this page). *Reading:* small (below $\alpha$) is evidence against $H_0$; a large p-value means the data are consistent with $H_0$, not that $H_0$ is proven.
- $\beta$: chance of a type II error (missing a real effect); power $= 1 - \beta$ (this page). *Reading:* smaller is better; power $1 - \beta$ of 0.8 or more is the usual target.

---

**Back:** [← Confidence level](02-01-07-confidence-level.md) · **Next:** [T-tests →](02-01-09-t-tests.md)
