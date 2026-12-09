# Chi-square Test

**Back:** [← T-tests](02-01-09-t-tests.md) · Related: [Hypothesis testing](02-01-08-hypothesis-testing.md), [Poisson distribution](02-01-05-poisson-distribution.md)

## 1. The idea

T-tests compare **means** of numeric data. The chi-square ($\chi^2$) test works with **counts in categories**: faces of a
die, ad shown and clicked or not, number of calls per hour. It asks whether the **observed counts** $O$ are close enough
to the **expected counts** $E$ that a hypothesis predicts:

```math
\chi^2 = \sum_{\text{all categories}} \frac{(O - E)^2}{E}
```

Each term is large when a category is far from its expected count **relative to** that count. If $H_0$ is true,
$\chi^2$ follows a chi-square distribution with a certain number of degrees of freedom; a large value means a poor fit.

*Where:*
- $\chi^2$: chi-square statistic: $\sum (O-E)^2/E$ over all cells (this page). *Reading:* close to $df$ is a normal fit; much larger than $df$ means the counts disagree with $H_0$.
- $O$: observed count in a category or cell (this page).
- $E$: expected count in a category or cell if $H_0$ is true (this page).

## 2. The chi-square distribution

![Chi-square densities for df 1, 2, 3, 5 and 8](images/chi2_family.png)

It is the distribution of a sum of $df$ squared standard normals, so it is never negative, is skewed to the right, and has
mean $df$. Only the **right tail** counts: a small $\chi^2$ means a good fit.

*Where:*
- $\chi^2$: chi-square statistic: $\sum (O-E)^2/E$ over all cells (this page). *Reading:* close to $df$ is a normal fit; much larger than $df$ means the counts disagree with $H_0$.

| $df$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 10 |
|---|---|---|---|---|---|---|---|---|
| 5% critical value | 3.84 | 5.99 | 7.81 | 9.49 | 11.07 | 12.59 | 14.07 | 18.31 |

*Where:*
- $df$: degrees of freedom: how many values are still free to vary after the estimated quantities are fixed ([T-tests: degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df)). *Reading:* small $df$ means a shaky estimate and heavier tails (larger critical values); large $df$ (30+) behaves like the normal.

## 3. The two chi-square tests

| | Goodness of fit | Test of independence |
|---|---|---|
| Question | do the counts of **one** categorical variable follow a given distribution? | are **two** categorical variables related? |
| Example | is the die fair? do calls follow a Poisson? | does the click rate depend on the ad? |
| $H_0$ | the category probabilities are $p_1, \dots, p_k$ | the variables are independent |
| Expected count | $E_i = n \, p_i$ | $E_{ij} = \dfrac{\text{row total}_i \times \text{column total}_j}{n}$ |
| Degrees of freedom | $k - 1 - (\text{number of estimated parameters})$ | $(\text{rows} - 1)(\text{columns} - 1)$ |

*Where:*
- $H_0$: null hypothesis: the "no effect" claim being tested ([Hypothesis testing](02-01-08-hypothesis-testing.md)).
- $p_1$: probability of category 1 (this page).
- $p_k$: probability of the last category $k$ (this page).
- $E_i$: expected count of category $i$ (this page).
- $n$: total number of observations (grand total) (this page).
- $p_i$: probability of category $i$ under $H_0$ (this page).
- $E_{ij}$: expected count of the cell in row $i$, column $j$ (this page).
- $i$: row (or category) index (this page).
- $j$: column index (this page).
- $k$: number of categories (this page).

**Why those degrees of freedom?** (What [degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df) are in general is explained on the T-tests page.) The counts must add up to $n$, so one count is determined by the others (−1). Each
parameter estimated from the same data (like $\lambda$ for a Poisson) makes the fit look better than it is, so it costs one
more. In an $r \times c$ table, the row and column totals fix the last row and the last column.

*Where:*
- $r$: number of rows in the table (this page).
- $c$: number of columns in the table (this page).

## 4. Goodness of fit, worked

A die rolled 120 times gives 14, 22, 18, 25, 16, 25 ([e1](02-01-10-chi-square-test-examples/02-01-10-e1.md)). With $E = 20$
for each face:

```math
\chi^2 = \frac{36 + 4 + 4 + 25 + 16 + 25}{20} = 5.50, \qquad df = 5, \qquad p = 0.36
```

$5.50 < 11.07$: no evidence that the die is unfair.

*Where:*
- $E$: expected count in a category or cell if $H_0$ is true (this page).
- $\chi^2$: chi-square statistic: $\sum (O-E)^2/E$ over all cells (this page). *Reading:* close to $df$ is a normal fit; much larger than $df$ means the counts disagree with $H_0$.
- $df$: degrees of freedom: how many values are still free to vary after the estimated quantities are fixed ([T-tests: degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df)). *Reading:* small $df$ means a shaky estimate and heavier tails (larger critical values); large $df$ (30+) behaves like the normal.
- $p$: p-value: the chance of a result at least this extreme if $H_0$ is true ([Hypothesis testing](02-01-08-hypothesis-testing.md)). *Reading:* small (below $\alpha$) is evidence against $H_0$; a large p-value means the data are consistent with $H_0$, not that $H_0$ is proven.

## 5. Independence, worked

Ads A, B, C, 200 visitors each, with 30, 46 and 24 clicks ([e2](02-01-10-chi-square-test-examples/02-01-10-e2.md)).
Under independence every ad expects $200 \times 100/600 = 33.3$ clicks and 166.7 non-clicks:

```math
\chi^2 = \frac{3.33^2}{33.3} + \frac{3.33^2}{166.7} + \frac{12.67^2}{33.3} + \frac{12.67^2}{166.7} + \frac{9.33^2}{33.3} + \frac{9.33^2}{166.7} = 9.31
```

With $df = (3-1)(2-1) = 2$ the critical value is 5.99, so we reject: the click rate depends on the ad ($p = 0.0095$).

*Where:*
- $\chi^2$: chi-square statistic: $\sum (O-E)^2/E$ over all cells (this page). *Reading:* close to $df$ is a normal fit; much larger than $df$ means the counts disagree with $H_0$.
- $df$: degrees of freedom: how many values are still free to vary after the estimated quantities are fixed ([T-tests: degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df)). *Reading:* small $df$ means a shaky estimate and heavier tails (larger critical values); large $df$ (30+) behaves like the normal.
- $p$: p-value: the chance of a result at least this extreme if $H_0$ is true ([Hypothesis testing](02-01-08-hypothesis-testing.md)). *Reading:* small (below $\alpha$) is evidence against $H_0$; a large p-value means the data are consistent with $H_0$, not that $H_0$ is proven.

**How strong is the association?** Cramér's $V = \sqrt{\chi^2 / (n(\min(r,c) - 1))}$ runs from 0 (independent) to 1
(perfectly related). Here $V = 0.125$: weak.

*Where:*
- $V$: Cramér's V: strength of association, from 0 (none) to 1 (this page). *Reading:* below 0.1 negligible, around 0.3 moderate, 0.5+ strong.
- $n$: total number of observations (grand total) (this page).
- $r$: number of rows in the table (this page).
- $c$: number of columns in the table (this page).

## 6. Conditions

| Condition | Why | If it fails |
|---|---|---|
| use **counts**, not percentages or means | the formula's scale depends on $n$ | convert shares back to counts |
| each observation in exactly one cell, observations independent | the distribution assumes independent counts | do not use the test (for example, repeated answers of the same person) |
| expected counts at least about 5 in every cell | the chi-square approximation is poor for small $E$ | merge categories ([e3](02-01-10-chi-square-test-examples/02-01-10-e3.md)), or for a 2 × 2 table use Fisher's exact test |
| 2 × 2 tables | the approximation is a little too optimistic | Yates' continuity correction (applied by default in common software) |

*Where:*
- $n$: total number of observations (grand total) (this page).
- $E$: expected count in a category or cell if $H_0$ is true (this page).

## 7. Where it shows up in ML

- **Feature selection** for categorical features: test each feature against the class label and keep the related ones.
- **Data drift**: compare a category's frequencies in production with the training data (goodness of fit).
- **A/B tests on conversion**: the 2 × 2 table (version × converted) is a chi-square test, equivalent to the two-proportion z-test.
- Checking whether a generative model produces categories in the right proportions.

## 8. Case studies

| # | Case study | Question | Key result |
|---|------------|----------|------------|
| e1 | [Goodness of fit: is the die fair?](02-01-10-chi-square-test-examples/02-01-10-e1.md) ([code](../02-03-implementation/02-03-10-e1.py)) | 120 rolls against 20 per face | $\chi^2 = 5.50$, $df = 5$, $p = 0.36$: consistent with fair |
| e2 | [Test of independence: does the ad version change the click rate?](02-01-10-chi-square-test-examples/02-01-10-e2.md) ([code](../02-03-implementation/02-03-10-e2.py)) | 3 ads × click / no click, 600 visitors | $\chi^2 = 9.31$, $df = 2$, $p = 0.0095$; Cramér's V = 0.125 |
| e3 | [Goodness of fit to a distribution: do hotline calls follow a Poisson?](02-01-10-chi-square-test-examples/02-01-10-e3.md) ([code](../02-03-implementation/02-03-10-e3.py)) | 200 hours of call counts, $\lambda$ estimated | $\chi^2 = 5.18$, $df = 6$, $p = 0.52$: Poisson fits |

*Where:*
- $\chi^2$: chi-square statistic: $\sum (O-E)^2/E$ over all cells (this page). *Reading:* close to $df$ is a normal fit; much larger than $df$ means the counts disagree with $H_0$.
- $df$: degrees of freedom: how many values are still free to vary after the estimated quantities are fixed ([T-tests: degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df)). *Reading:* small $df$ means a shaky estimate and heavier tails (larger critical values); large $df$ (30+) behaves like the normal.
- $p$: p-value: the chance of a result at least this extreme if $H_0$ is true ([Hypothesis testing](02-01-08-hypothesis-testing.md)). *Reading:* small (below $\alpha$) is evidence against $H_0$; a large p-value means the data are consistent with $H_0$, not that $H_0$ is proven.
- $\lambda$: average number of events per interval (Poisson rate) ([Poisson distribution](02-01-05-poisson-distribution.md)).

## Reading the key numbers

What each number on this page is for, and how to read its size.

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| observed $O$ vs expected $E$ | the raw comparison, cell by cell | | | each other: $(O - E)^2/E$ shows which cells disagree most |
| $\chi^2$ | the total disagreement over all cells | a good fit, consistent with $H_0$ | a poor fit | $df$: under $H_0$ the average $\chi^2$ equals $df$ |
| $df$ | the number of cells free to vary | | | the 5% critical values (3.84 for 1, 5.99 for 2, 11.07 for 5) |
| expected count $E$ | the count $H_0$ predicts | below 5: the test is unreliable | | 5: merge categories if smaller |
| Cramér's $V$ | the strength of the association | weak (below 0.1 negligible) | strong (0.5 or more) | the p-value, which large samples make small even for weak associations |

## Summary

| Idea | Takeaway |
|------|----------|
| Statistic | $\chi^2 = \sum (O - E)^2 / E$ over all categories or cells |
| Goodness of fit | $E_i = n p_i$; $df = k - 1 -$ estimated parameters |
| Independence | $E_{ij}$ = row total × column total / $n$; $df = (r-1)(c-1)$ |
| Decision | only large values are evidence; compare with the right-tail critical value |
| Conditions | counts, independent observations, expected counts ≥ 5 |

*Where:*
- $\chi^2$: chi-square statistic: $\sum (O-E)^2/E$ over all cells (this page). *Reading:* close to $df$ is a normal fit; much larger than $df$ means the counts disagree with $H_0$.
- $O$: observed count in a category or cell (this page).
- $E$: expected count in a category or cell if $H_0$ is true (this page).
- $E_i$: expected count of category $i$ (this page).
- $n$: total number of observations (grand total) (this page).
- $p_i$: probability of category $i$ under $H_0$ (this page).
- $df$: degrees of freedom: how many values are still free to vary after the estimated quantities are fixed ([T-tests: degrees of freedom](02-01-09-t-tests.md#3-degrees-of-freedom-df)). *Reading:* small $df$ means a shaky estimate and heavier tails (larger critical values); large $df$ (30+) behaves like the normal.
- $k$: number of categories (this page).
- $E_{ij}$: expected count of the cell in row $i$, column $j$ (this page).
- $r$: number of rows in the table (this page).
- $c$: number of columns in the table (this page).

---

**Back:** [← T-tests](02-01-09-t-tests.md) · **Next:** [ANOVA →](02-01-11-anova.md)
