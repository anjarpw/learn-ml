# Linear Regression

**Back:** [← Correlation](02-01-12-correlation.md) · Related: [Matrix theory](../../01-matrix/01-01-theory/README.md), [Confidence level](02-01-07-confidence-level.md), [T-tests](02-01-09-t-tests.md)

## 1. The idea

[Correlation](02-01-12-correlation.md) says how strongly two variables move together. **Regression** goes one step further:
it finds the line that **predicts** one variable from another.

```math
\hat y = b_0 + b_1 x
```

*Where:*
- $\hat y$: predicted (fitted) value of $y$ (this page).
- $b_0$: intercept of the fitted line (this page).
- $b_1$: slope of the fitted line (coefficient of $x$ or $x_1$) (this page). *Reading:* the sign gives the direction; the size is the change in $\hat y$ per unit of $x$.
- $x$: the feature (input) value (this page).

| Symbol | Name | Meaning |
|---|---|---|
| $y$ | response, target | what we want to predict (price, sales) |
| $x$ | feature, predictor | what we predict from (size, ad spend) |
| $b_1$ | slope | change in $\hat y$ when $x$ increases by 1 |
| $b_0$ | intercept | $\hat y$ when $x = 0$ (often outside the data, so not always meaningful) |
| $e = y - \hat y$ | residual | what the line does not explain |

## 2. Least squares

![Data points, the least squares line, and the residuals as vertical segments](images/least_squares.png)

Among all possible lines, choose the one with the smallest **sum of squared residuals**:

```math
SSE = \sum_{i=1}^{n} (y_i - b_0 - b_1 x_i)^2 \;\to\; \text{minimum}
```

Setting the derivatives with respect to $b_0$ and $b_1$ to 0 gives:

*Where:*
- $SSE$: sum of squared errors (residuals), $\sum (y_i - \hat y_i)^2$ (this page). *Reading:* smaller means the line is closer to the points.
- $n$: number of observations (this page).
- $y_i$: the $i$-th observed value of $y$ ([Correlation](02-01-12-correlation.md)).
- $b_0$: intercept of the fitted line (this page).
- $b_1$: slope of the fitted line (coefficient of $x$ or $x_1$) (this page). *Reading:* the sign gives the direction; the size is the change in $\hat y$ per unit of $x$.
- $x_i$: the $i$-th observed value ([Expectation and variance](02-01-02-expectation.md)).

```math
b_1 = \frac{S_{xy}}{S_{xx}} = \frac{\sum (x_i - \bar x)(y_i - \bar y)}{\sum (x_i - \bar x)^2} = r\,\frac{s_y}{s_x}, \qquad b_0 = \bar y - b_1 \bar x
```

So the line always passes through $(\bar x, \bar y)$, and with an intercept the residuals add up to 0. Squaring makes
large misses count more and gives a unique, easy-to-compute answer.

*Where:*
- $S_{xy}$: sum of products of deviations: $\sum (x_i - \bar x)(y_i - \bar y)$ ([Correlation](02-01-12-correlation.md)).
- $S_{xx}$: sum of squared deviations of $x$: $\sum (x_i - \bar x)^2$ ([Correlation](02-01-12-correlation.md)).
- $\bar x$: sample mean: the average of the observed values ([Confidence level](02-01-07-confidence-level.md)). *Reading:* an estimate of $\mu$; it varies from sample to sample by about one standard error.
- $\bar y$: mean of the $y$ values ([Correlation](02-01-12-correlation.md)).
- $r$: Pearson correlation coefficient of the sample, between −1 and 1 ([Correlation](02-01-12-correlation.md)). *Reading:* near ±1 means points close to a straight line; near 0 means no linear relation (there may still be a curved one).
- $s_y$: sample standard deviation of $y$ ([Correlation](02-01-12-correlation.md)).
- $s_x$: sample standard deviation of $x$ ([Correlation](02-01-12-correlation.md)).

## 3. How good is the fit?

| Quantity | Formula | Meaning |
|---|---|---|
| total variation | $SST = \sum (y_i - \bar y)^2$ | spread of $y$ around its mean |
| unexplained | $SSE = \sum (y_i - \hat y_i)^2$ | spread around the line |
| $R^2$ | $1 - SSE / SST$ | share of the variation explained by the model (0 to 1); equals $r^2$ with one feature |
| residual sd | $s = \sqrt{SSE / (n - p - 1)}$ | typical size of a miss, in the units of $y$ |

*Where:*
- $SST$: total sum of squares, $\sum (y_i - \bar y)^2$ (this page).
- $y_i$: the $i$-th observed value of $y$ ([Correlation](02-01-12-correlation.md)).
- $\bar y$: mean of the $y$ values ([Correlation](02-01-12-correlation.md)).
- $y$: the response (target) variable, the value to predict (this page).
- $SSE$: sum of squared errors (residuals), $\sum (y_i - \hat y_i)^2$ (this page). *Reading:* smaller means the line is closer to the points.
- $\hat y_i$: fitted value for observation $i$ (this page).
- $R^2$: coefficient of determination: share of the variation in $y$ explained by the model, $1 - SSE/SST$ (this page). *Reading:* 0 to 1; higher means the model explains more, but check the residuals too.
- $r^2$: square of the correlation: share of variation in one variable that goes with the other ([Correlation](02-01-12-correlation.md)). *Reading:* 0 to 1; higher means more shared variation.
- $s$: sample standard deviation, computed from the data with $n-1$ in the denominator ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means the values are spread out; compare it with the mean, and use it to estimate $\sigma$.
- $n$: number of observations (this page).
- $p$: number of features in the model (this page).

$p$ is the number of features (1 for a single line). The divisor $n - p - 1$ is the [degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df): each of the $p + 1$ estimated coefficients uses one up, just as $s^2$ divides by $n - 1$ after estimating one mean. A high $R^2$ does not prove the model is right: a curved relation
can still give a high $R^2$ for a straight line, which the residual plot will show.

*Where:*
- $s^2$: sample variance ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the square of $s$, in squared units.

## 4. How sure are we about the slope?

The data are a sample, so $b_1$ is an estimate with a standard error:

```math
SE(b_1) = \frac{s}{\sqrt{S_{xx}}}, \qquad t = \frac{b_1}{SE(b_1)}, \quad df = n - 2
```

*Where:*
- $SE$: standard error: the standard deviation of an estimate, e.g. $\sigma/\sqrt n$ for a mean ([Confidence level](02-01-07-confidence-level.md)). *Reading:* small means a precise estimate; it shrinks like $1/\sqrt n$ as the sample grows.
- $b_1$: slope of the fitted line (coefficient of $x$ or $x_1$) (this page). *Reading:* the sign gives the direction; the size is the change in $\hat y$ per unit of $x$.
- $s$: sample standard deviation, computed from the data with $n-1$ in the denominator ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means the values are spread out; compare it with the mean, and use it to estimate $\sigma$.
- $S_{xx}$: sum of squared deviations of $x$: $\sum (x_i - \bar x)^2$ ([Correlation](02-01-12-correlation.md)).
- $t$: t statistic: estimate minus its value under $H_0$, divided by its standard error ([T-tests](02-01-09-t-tests.md)). *Reading:* near 0 means the data agree with $H_0$; a large $\lvert t \rvert$, beyond the critical value, is evidence against $H_0$.
- $df$: degrees of freedom: how many values are still free to vary after the estimated quantities are fixed ([T-tests: degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df)). *Reading:* small $df$ means a shaky estimate and heavier tails (larger critical values); large $df$ (30+) behaves like the normal.
- $n$: number of observations (this page).

| Question | Tool |
|---|---|
| is there any linear relation? | test $H_0: \beta_1 = 0$ with the t statistic (same p-value as testing $\rho = 0$) |
| how big is the effect? | 95% CI: $b_1 \pm t_{0.975,\,n-2} \cdot SE(b_1)$ |
| what is the **average** $y$ at $x_0$? | confidence interval: $\hat y_0 \pm t \cdot s\sqrt{\frac1n + \frac{(x_0 - \bar x)^2}{S_{xx}}}$ |
| what will **one** new $y$ at $x_0$ be? | prediction interval: $\hat y_0 \pm t \cdot s\sqrt{1 + \frac1n + \frac{(x_0 - \bar x)^2}{S_{xx}}}$, much wider |

*Where:*
- $H_0$: null hypothesis: the "no effect" claim being tested ([Hypothesis testing](02-01-08-hypothesis-testing.md)).
- $\beta_1$: true (population) slope, estimated by $b_1$ (this page).
- $\rho$: correlation in the population (or Spearman's rank correlation, $\rho$) ([Correlation](02-01-12-correlation.md)). *Reading:* near ±1 means a strong relation; near 0 means none of that kind.
- $t_{0.975,\,n-2}$: critical value of Student's t distribution (degrees of freedom and probability in the subscript) ([T-tests](02-01-09-t-tests.md)). *Reading:* $\lvert t \rvert$ must exceed it to reject $H_0$; it is larger when $df$ is small.
- $y$: the response (target) variable, the value to predict (this page).
- $x_0$: the $x$ value at which we predict (this page).
- $\hat y_0$: predicted value at $x_0$ (this page).
- $\bar x$: sample mean: the average of the observed values ([Confidence level](02-01-07-confidence-level.md)). *Reading:* an estimate of $\mu$; it varies from sample to sample by about one standard error.

## 5. Multiple regression

With several features, $\hat y = b_0 + b_1 x_1 + \dots + b_p x_p$. Write the data as a matrix $X$ (a column of 1s plus one
column per feature) and the targets as a vector $y$. Least squares gives the **normal equations**:

```math
X^\top X\, b = X^\top y \quad\Rightarrow\quad b = (X^\top X)^{-1} X^\top y, \qquad \text{Cov}(b) = s^2 (X^\top X)^{-1}
```

*Where:*
- $\hat y$: predicted (fitted) value of $y$ (this page).
- $b_0$: intercept of the fitted line (this page).
- $b_1$: slope of the fitted line (coefficient of $x$ or $x_1$) (this page). *Reading:* the sign gives the direction; the size is the change in $\hat y$ per unit of $x$.
- $x_1$: the feature with that index (this page).
- $b_p$: coefficient of the feature with the same index (this page).
- $X$: design matrix: a column of 1s plus one column per feature (this page).
- $X^\top$: transpose: rows become columns ([Matrix theory](../../01-matrix/01-01-theory/README.md)).
- $b$: vector of all regression coefficients (this page).
- $y$: the response (target) variable, the value to predict (this page).
- $(\cdot)^{-1}$: inverse (of a function or matrix) ([Gaussian distribution](02-01-03-gaussian-distribution.md)).
- $\text{Cov}(\cdot)$: covariance matrix of the coefficient estimates (this page).
- $s^2$: sample variance ([Expectation and variance](02-01-02-expectation.md)). *Reading:* the square of $s$, in squared units.

This is the matrix algebra of [01 Matrix theory](../../01-matrix/01-01-theory/README.md) at work. Points to remember:

| Point | Why it matters |
|---|---|
| each $b_j$ is the effect of $x_j$ **with the other features held fixed** | it can differ from the simple-regression slope |
| correlated features (multicollinearity) | coefficients get large SEs and can change sign or size between models |
| adjusted $R^2 = 1 - (1 - R^2)\frac{n-1}{n-p-1}$ | plain $R^2$ never falls when a feature is added; adjusted $R^2$ does if the feature does not help |
| standardised coefficients | features in different units can be compared |
| categorical features | enter as 0/1 dummy columns, one fewer than the number of categories ([EDA](02-01-14-eda.md)) |

*Where:*
- $R^2$: coefficient of determination: share of the variation in $y$ explained by the model, $1 - SSE/SST$ (this page). *Reading:* 0 to 1; higher means the model explains more, but check the residuals too.
- $n$: number of observations (this page).
- $p$: number of features in the model (this page).

## 6. Assumptions and checks

| Assumption | Check | If it fails |
|---|---|---|
| the relation is linear | residuals vs fitted: no curve | transform ($\log$), add $x^2$, or use another model |
| errors independent | design; residuals vs time for time series | time-series models |
| constant spread (homoscedasticity) | residuals vs fitted: no funnel shape | transform $y$, robust standard errors |
| errors roughly normal | histogram or Q–Q plot of residuals | matters mainly for intervals with small $n$ |
| no extreme influential points | look for points far from the rest | check them; refit without them to compare |

*Where:*
- $x$: the feature (input) value (this page).
- $y$: the response (target) variable, the value to predict (this page).
- $n$: number of observations (this page).

## 7. Where it shows up in ML

- **The baseline model** for any numeric prediction: fit it first, then see if anything more complex beats it.
- **Neural networks**: a single neuron without activation is a linear regression; training with mean squared error is least squares by gradient descent.
- **Regularisation**: ridge and lasso add a penalty on the size of $b$ to least squares, to cope with many or correlated features.
- **Interpretability**: coefficients and their CIs explain how each feature moves the prediction.
- **Logistic regression** for classification keeps the linear part $b_0 + b_1 x_1 + \dots$ and passes it through a sigmoid.

*Where:*
- $b_0$: intercept of the fitted line (this page).
- $b_1$: slope of the fitted line (coefficient of $x$ or $x_1$) (this page). *Reading:* the sign gives the direction; the size is the change in $\hat y$ per unit of $x$.
- $x_1$: the feature with that index (this page).

## 8. Case studies

| # | Case study | Question | Key result |
|---|------------|----------|------------|
| e1 | [Least squares by hand: advertising spend and sales](02-01-13-linear-regression-examples/02-01-13-e1.md) ([code](../02-03-implementation/02-03-13-e1.py)) | 6 months, ad spend vs sales | sales = 0.867 + 1.943 × spend; $R^2 = 0.981$ |
| e2 | [Fitting with linregress: how sure is the slope? (flat prices)](02-01-13-linear-regression-examples/02-01-13-e2.md) ([code](../02-03-implementation/02-03-13-e2.py)) | 200 flats, size vs price | slope 2.53 k/m², 95% CI [2.43, 2.64]; at 100 m²: mean [287.7, 295.2], one flat [240.9, 342.0] |
| e3 | [Multiple regression: several features at once (house prices)](02-01-13-linear-regression-examples/02-01-13-e3.md) ([code](../02-03-implementation/02-03-13-e3.py)) | 500 houses, 4 features | $R^2 = 0.908$; size coefficient 2.74 alone, 2.58 with the others |

*Where:*
- $R^2$: coefficient of determination: share of the variation in $y$ explained by the model, $1 - SSE/SST$ (this page). *Reading:* 0 to 1; higher means the model explains more, but check the residuals too.

## Reading the key numbers

What each number on this page is for, and how to read its size.

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| slope $b_1$ | the change in $\hat y$ for one more unit of $x$ | (near 0) $x$ barely moves $y$ | $x$ moves $y$ strongly | its standard error: $t = b_1/SE(b_1)$ |
| intercept $b_0$ | the predicted $y$ at $x = 0$ | | | often outside the data, so read it with care |
| residuals $e$ | what the model misses | close fit | poor fit | a pattern in them (curve, funnel) means a wrong model |
| residual sd $s$ | the typical prediction error, in units of $y$ | precise predictions | rough predictions | the sd of $y$: how much the model improved on just using $\bar y$ |
| $R^2$ | the share of variation in $y$ explained | the features explain little | the features explain a lot | adjusted $R^2$ when comparing models with different numbers of features |
| $SE(b_1)$, CI, p-value | how sure we are about the slope | a precise slope | an uncertain slope | 0: if the CI excludes 0, the relation is significant |

## Summary

| Idea | Takeaway |
|------|----------|
| Model | $\hat y = b_0 + b_1 x$; residual $e = y - \hat y$ |
| Least squares | $b_1 = S_{xy}/S_{xx}$, $b_0 = \bar y - b_1 \bar x$; matrix form $b = (X^\top X)^{-1}X^\top y$ |
| Fit | $R^2 = 1 - SSE/SST$; residual sd $s$ |
| Inference | $SE(b_1) = s/\sqrt{S_{xx}}$, t-test on $n - p - 1$ df; prediction intervals are wider than confidence intervals |
| Multiple | coefficients hold the other features fixed; watch for multicollinearity |
| Check | plot residuals against fitted values |

*Where:*
- $\hat y$: predicted (fitted) value of $y$ (this page).
- $b_0$: intercept of the fitted line (this page).
- $b_1$: slope of the fitted line (coefficient of $x$ or $x_1$) (this page). *Reading:* the sign gives the direction; the size is the change in $\hat y$ per unit of $x$.
- $x$: the feature (input) value (this page).
- $e$: residual: actual minus fitted value, $y - \hat y$ (this page). *Reading:* small residuals mean a close fit; a pattern in them means the model misses something.
- $y$: the response (target) variable, the value to predict (this page).
- $S_{xy}$: sum of products of deviations: $\sum (x_i - \bar x)(y_i - \bar y)$ ([Correlation](02-01-12-correlation.md)).
- $S_{xx}$: sum of squared deviations of $x$: $\sum (x_i - \bar x)^2$ ([Correlation](02-01-12-correlation.md)).
- $\bar y$: mean of the $y$ values ([Correlation](02-01-12-correlation.md)).
- $\bar x$: sample mean: the average of the observed values ([Confidence level](02-01-07-confidence-level.md)). *Reading:* an estimate of $\mu$; it varies from sample to sample by about one standard error.
- $b$: vector of all regression coefficients (this page).
- $X$: design matrix: a column of 1s plus one column per feature (this page).
- $X^\top$: transpose: rows become columns ([Matrix theory](../../01-matrix/01-01-theory/README.md)).
- $(\cdot)^{-1}$: inverse (of a function or matrix) ([Gaussian distribution](02-01-03-gaussian-distribution.md)).
- $R^2$: coefficient of determination: share of the variation in $y$ explained by the model, $1 - SSE/SST$ (this page). *Reading:* 0 to 1; higher means the model explains more, but check the residuals too.
- $SSE$: sum of squared errors (residuals), $\sum (y_i - \hat y_i)^2$ (this page). *Reading:* smaller means the line is closer to the points.
- $SST$: total sum of squares, $\sum (y_i - \bar y)^2$ (this page).
- $s$: sample standard deviation, computed from the data with $n-1$ in the denominator ([Expectation and variance](02-01-02-expectation.md)). *Reading:* large means the values are spread out; compare it with the mean, and use it to estimate $\sigma$.
- $SE$: standard error: the standard deviation of an estimate, e.g. $\sigma/\sqrt n$ for a mean ([Confidence level](02-01-07-confidence-level.md)). *Reading:* small means a precise estimate; it shrinks like $1/\sqrt n$ as the sample grows.
- $n$: number of observations (this page).
- $p$: number of features in the model (this page).

---

**Back:** [← Correlation](02-01-12-correlation.md) · **Next:** [Exploratory data analysis →](02-01-14-eda.md)
