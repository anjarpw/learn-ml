# Correlation

**Back:** [← ANOVA](02-01-11-anova.md) · Related: [Expectation and variance](02-01-02-expectation.md), [Hypothesis testing](02-01-08-hypothesis-testing.md)

## 1. The idea

Correlation measures how strongly two numeric variables **move together**, on a scale from −1 to 1:

| value | meaning |
|---|---|
| +1 | perfect positive relation: when one goes up, the other goes up |
| 0 | no relation of the kind being measured |
| −1 | perfect negative relation: when one goes up, the other goes down |

![Scatter plots with correlations from strongly negative to strongly positive, and a U-shape with r near 0](images/correlation_examples.png)

The last panel is a warning: a perfect U-shaped relation has a correlation near 0. Correlation only sees one kind of
relation, so always look at the scatter plot too.

## 2. Covariance

The covariance is the average product of the two deviations from the means:

```math
\text{cov}(x, y) = \frac{1}{n - 1}\sum_{i=1}^{n} (x_i - \bar x)(y_i - \bar y)
```

When $x$ and $y$ are both above or both below their means, the product is positive; when one is above and the other
below, it is negative. The sign of the sum shows the direction. But its size depends on the units (hours × points), so it
cannot tell you how **strong** the relation is.

*Where:*
- $\text{Cov}(\cdot)$: covariance: how two variables vary together (this page).
- $x$: first variable (e.g. hours) (this page).
- $y$: second variable (e.g. score) (this page).
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $x_i$: the $i$-th observed value ([Expectation and variance](02-01-02-expectation.md)).
- $\bar x$: sample mean: the average of the observed values ([Confidence level](02-01-07-confidence-level.md)). *Reading:* an estimate of $\mu$; it varies from sample to sample by about one standard error.
- $y_i$: the $i$-th observed value of $y$ (this page).
- $\bar y$: mean of the $y$ values (this page).

## 3. Pearson correlation $r$

Divide the covariance by both standard deviations to remove the units:

```math
r = \frac{\text{cov}(x, y)}{s_x\, s_y} = \frac{\sum (x_i - \bar x)(y_i - \bar y)}{\sqrt{\sum (x_i - \bar x)^2 \, \sum (y_i - \bar y)^2}} = \frac{S_{xy}}{\sqrt{S_{xx} S_{yy}}}
```

*Where:*
- $r$: Pearson correlation coefficient of the sample, between −1 and 1 (this page). *Reading:* near ±1 means points close to a straight line; near 0 means no linear relation (there may still be a curved one).
- $\text{Cov}(\cdot)$: covariance: how two variables vary together (this page).
- $x$: first variable (e.g. hours) (this page).
- $y$: second variable (e.g. score) (this page).
- $s_x$: sample standard deviation of $x$ (this page).
- $s_y$: sample standard deviation of $y$ (this page).
- $x_i$: the $i$-th observed value ([Expectation and variance](02-01-02-expectation.md)).
- $\bar x$: sample mean: the average of the observed values ([Confidence level](02-01-07-confidence-level.md)). *Reading:* an estimate of $\mu$; it varies from sample to sample by about one standard error.
- $y_i$: the $i$-th observed value of $y$ (this page).
- $\bar y$: mean of the $y$ values (this page).
- $S_{xy}$: sum of products of deviations: $\sum (x_i - \bar x)(y_i - \bar y)$ (this page).
- $S_{xx}$: sum of squared deviations of $x$: $\sum (x_i - \bar x)^2$ (this page).
- $S_{yy}$: sum of squared deviations of $y$: $\sum (y_i - \bar y)^2$ (this page).

- It measures the strength of a **linear** (straight-line) relation.
- It does not change when you rescale or shift a variable (cm or inches, °C or °F).
- $r^2$ is the share of the variation in one variable that goes with the other: it equals $R^2$ of the
  [simple regression line](02-01-13-linear-regression.md).

*Where:*
- $r^2$: square of the correlation: share of variation in one variable that goes with the other (this page). *Reading:* 0 to 1; higher means more shared variation.
- $R^2$: coefficient of determination: share of the variation in $y$ explained by the model, $1 - SSE/SST$ ([Linear regression](02-01-13-linear-regression.md)). *Reading:* 0 to 1; higher means the model explains more, but check the residuals too.

## 4. Spearman correlation $\rho$

Replace each value by its **rank** (1 for the smallest) and compute Pearson's $r$ on the ranks. Without ties this is

```math
\rho = 1 - \frac{6 \sum d_i^2}{n(n^2 - 1)}, \qquad d_i = \text{rank}(x_i) - \text{rank}(y_i)
```

*Where:*
- $\rho$: correlation in the population (or Spearman's rank correlation, $\rho$) (this page). *Reading:* near ±1 means a strong relation; near 0 means none of that kind.
- $d_i$: rank difference of observation $i$ (this page).
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $x_i$: the $i$-th observed value ([Expectation and variance](02-01-02-expectation.md)).
- $y_i$: the $i$-th observed value of $y$ (this page).

| | Pearson $r$ | Spearman $\rho$ |
|---|---|---|
| Measures | linear relation | monotonic relation (always up or always down) |
| Uses | the values | the ranks |
| Curved but one-directional data | below 1 | 1 if the order is perfect |
| Outliers | can change it a lot, even its sign | limited effect |
| Ordinal data (ratings, ranks) | not appropriate | appropriate |

*Where:*
- $r$: Pearson correlation coefficient of the sample, between −1 and 1 (this page). *Reading:* near ±1 means points close to a straight line; near 0 means no linear relation (there may still be a curved one).

## 5. Is the correlation real? Testing $\rho = 0$

With a sample of $n$ pairs, $r$ will rarely be exactly 0 even when there is no relation. Test $H_0$: the population
correlation is 0:

```math
t = \frac{r\sqrt{n - 2}}{\sqrt{1 - r^2}}, \qquad df = n - 2
```

The smallest $|r|$ that is significant at 5% depends heavily on $n$:

*Where:*
- $t$: t statistic: estimate minus its value under $H_0$, divided by its standard error ([T-tests](02-01-09-t-tests.md)). *Reading:* near 0 means the data agree with $H_0$; a large $\lvert t \rvert$, beyond the critical value, is evidence against $H_0$.
- $r$: Pearson correlation coefficient of the sample, between −1 and 1 (this page). *Reading:* near ±1 means points close to a straight line; near 0 means no linear relation (there may still be a curved one).
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $r^2$: square of the correlation: share of variation in one variable that goes with the other (this page). *Reading:* 0 to 1; higher means more shared variation.
- $df$: degrees of freedom: how many values are still free to vary after the estimated quantities are fixed ([T-tests: degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df)). *Reading:* small $df$ means a shaky estimate and heavier tails (larger critical values); large $df$ (30+) behaves like the normal.

| $n$ | 8 | 20 | 50 | 100 | 500 |
|---|---|---|---|---|---|
| significant if $\lvert r \rvert >$ | 0.71 | 0.44 | 0.28 | 0.20 | 0.09 |

In a large data set, a tiny correlation is "significant", so judge its **size** as well. A common rough guide for $|r|$:
below 0.1 negligible, 0.1–0.3 weak, 0.3–0.5 moderate, above 0.5 strong.

## 6. The correlation matrix and the heatmap

With many numeric columns, compute every pair at once. The result is a square, symmetric matrix with 1 on the diagonal.
A **heatmap** colours each cell (for example red for positive, blue for negative, white near 0), so strong relations stand
out immediately ([e3](02-01-12-correlation-examples/02-01-12-e3.md)).

## 7. Correlation is not causation

A strong correlation does not mean that one variable causes the other.

| Explanation | Example |
|---|---|
| a third variable drives both (confounder) | ice-cream sales and drownings both rise in hot weather |
| the cause runs the other way | more police in areas with more crime |
| coincidence, among many pairs tried | two unrelated series that both trend upward over time |

Showing cause needs a controlled experiment (like an A/B test) or careful causal analysis.

## 8. Where it shows up in ML

- **Feature selection**: keep features correlated with the target; drop one of two features that are highly correlated with each other.
- **Multicollinearity**: highly correlated features make regression coefficients unstable ([linear regression](02-01-13-linear-regression.md)).
- **EDA**: a correlation heatmap is one of the first plots made on a new data set ([EDA](02-01-14-eda.md)).
- **Evaluating models**: correlation between predictions and true values; Spearman for ranking and recommendation quality.

## 9. Case studies

| # | Case study | Question | Key result |
|---|------------|----------|------------|
| e1 | [Pearson r by hand: study hours and exam score](02-01-12-correlation-examples/02-01-12-e1.md) ([code](../02-03-implementation/02-03-12-e1.py)) | 8 students, hours vs score | $r = 0.990$, $t = 17.25$, $p = 0.000002$; 95% CI [0.944, 0.998] |
| e2 | [Spearman rho: when the relation is curved or has outliers](02-01-12-correlation-examples/02-01-12-e2.md) ([code](../02-03-implementation/02-03-12-e2.py)) | 8 days of app downloads with a jump | Pearson $r = 0.75$, Spearman $\rho = 1$; one typo flips Pearson to −0.36 |
| e3 | [A correlation matrix and a seaborn heatmap: house prices](02-01-12-correlation-examples/02-01-12-e3.md) ([code](../02-03-implementation/02-03-12-e3.py)) | 5 columns of 500 houses | price: size 0.86, rooms 0.71, distance −0.42; size–rooms 0.80 |

*Where:*
- $r$: Pearson correlation coefficient of the sample, between −1 and 1 (this page). *Reading:* near ±1 means points close to a straight line; near 0 means no linear relation (there may still be a curved one).
- $t$: t statistic: estimate minus its value under $H_0$, divided by its standard error ([T-tests](02-01-09-t-tests.md)). *Reading:* near 0 means the data agree with $H_0$; a large $\lvert t \rvert$, beyond the critical value, is evidence against $H_0$.
- $p$: p-value: the chance of a result at least this extreme if $H_0$ is true ([Hypothesis testing](02-01-08-hypothesis-testing.md)). *Reading:* small (below $\alpha$) is evidence against $H_0$; a large p-value means the data are consistent with $H_0$, not that $H_0$ is proven.
- $\rho$: correlation in the population (or Spearman's rank correlation, $\rho$) (this page). *Reading:* near ±1 means a strong relation; near 0 means none of that kind.

## Reading the key numbers

What each number on this page is for, and how to read its size.

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| covariance | the direction of a joint movement | | | nothing: its size depends on the units, so use $r$ |
| Pearson $r$ | the strength of a straight-line relation | near 0: no linear relation | near ±1: points close to a line | below 0.1 negligible, 0.3 moderate, above 0.5 strong (rough guide) |
| $r^2$ | the share of variation the two variables share | | | equals $R^2$ of the simple regression line |
| Spearman $\rho$ | the strength of a monotonic relation (on ranks) | | | Pearson $r$: a big gap means curvature or outliers |
| p-value of $r$ | whether $r$ could be chance | the relation is real | could be chance | the size of $r$: with large $n$ even tiny $r$ is significant |

## Summary

| Idea | Takeaway |
|------|----------|
| Covariance | sign shows the direction; its size depends on the units |
| Pearson $r$ | covariance / ($s_x s_y$); linear relation; between −1 and 1 |
| Spearman $\rho$ | Pearson on ranks; monotonic relation; robust to outliers |
| Test | $t = r\sqrt{n-2}/\sqrt{1-r^2}$, $df = n - 2$; large $n$ makes small $r$ significant |
| Matrix | all pairs at once; a heatmap makes it readable |
| Caution | $r \approx 0$ can hide a curved relation; correlation is not causation |

*Where:*
- $r$: Pearson correlation coefficient of the sample, between −1 and 1 (this page). *Reading:* near ±1 means points close to a straight line; near 0 means no linear relation (there may still be a curved one).
- $s_x$: sample standard deviation of $x$ (this page).
- $s_y$: sample standard deviation of $y$ (this page).
- $\rho$: correlation in the population (or Spearman's rank correlation, $\rho$) (this page). *Reading:* near ±1 means a strong relation; near 0 means none of that kind.
- $t$: t statistic: estimate minus its value under $H_0$, divided by its standard error ([T-tests](02-01-09-t-tests.md)). *Reading:* near 0 means the data agree with $H_0$; a large $\lvert t \rvert$, beyond the critical value, is evidence against $H_0$.
- $n$: sample size: the number of observations ([Confidence level](02-01-07-confidence-level.md)). *Reading:* larger $n$ gives smaller standard errors, narrower intervals and more power.
- $r^2$: square of the correlation: share of variation in one variable that goes with the other (this page). *Reading:* 0 to 1; higher means more shared variation.
- $df$: degrees of freedom: how many values are still free to vary after the estimated quantities are fixed ([T-tests: degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df)). *Reading:* small $df$ means a shaky estimate and heavier tails (larger critical values); large $df$ (30+) behaves like the normal.

---

**Back:** [← ANOVA](02-01-11-anova.md) · **Next:** [Linear regression →](02-01-13-linear-regression.md)
