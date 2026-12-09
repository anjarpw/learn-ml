# Bayes' Theorem and a Medical-Test Case Study

**Back:** [← Probability and statistics theory](README.md) · Deep dive: [Probability, Bayes' theorem and linear regression](https://claude.ai/artifact/GMtWTfVukjgWpTgVLbZSgd)

## 1. The idea in one sentence

Bayes' theorem tells you how to **update a belief** when new evidence arrives:
start with what you believed before (the **prior**), weigh it by how well each explanation predicts the evidence
(the **likelihood**), and you get what you should believe now (the **posterior**).

## 2. Conditional probability first

$P(A \mid B)$ reads "the probability of A **given** B": we only look at the cases where B happened.

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened (this page).
- $A$: an event (this page).
- $B$: another event (the evidence or condition) (this page).

```math
P(A \mid B) = \frac{P(A \cap B)}{P(B)}
```

The two directions are **not** the same thing:

- $P(\text{positive test} \mid \text{sick})$: of the sick people, how many test positive? (a property of the **test**)
- $P(\text{sick} \mid \text{positive test})$: of the people who test positive, how many are sick? (what the **patient** wants to know)

Bayes' theorem is the bridge from the first to the second.

## 3. The formula

Both directions share the same joint probability $P(A \cap B)$, so $P(A \mid B)\,P(B) = P(B \mid A)\,P(A)$. Divide by $P(B)$:

```math
\underbrace{P(H \mid E)}_{\text{posterior}} \;=\; \frac{\overbrace{P(E \mid H)}^{\text{likelihood}}\;\cdot\;\overbrace{P(H)}^{\text{prior}}}{\underbrace{P(E)}_{\text{evidence}}}
```

`H` is the hypothesis (the patient is sick), `E` is the evidence (the test came back positive).
The bottom line, $P(E)$, adds up every way the evidence can happen (law of total probability):

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened (this page).
- $A$: an event (this page).
- $B$: another event (the evidence or condition) (this page).
- $H$: hypothesis: the possible cause we want the probability of (this page).
- $E$: evidence: what we observed (this page).

```math
P(E) = P(E \mid H)\,P(H) + P(E \mid \text{not } H)\,P(\text{not } H)
```

## 4. The vocabulary of a test

| Term | Meaning | In symbols |
|------|---------|------------|
| **Prior** (prevalence) | how common the disease is before testing | $P(D)$ |
| **Sensitivity** (true positive rate, recall) | of the sick, the share the test catches | $P(+ \mid D)$ |
| **Specificity** (true negative rate) | of the healthy, the share the test clears | $P(- \mid \neg D)$ |
| **False positive rate** | of the healthy, the share wrongly flagged | $P(+ \mid \neg D) = 1 - \text{specificity}$ |
| **False negative rate** | of the sick, the share the test misses | $P(- \mid D) = 1 - \text{sensitivity}$ |
| **Posterior** (positive predictive value) | of the positives, the share truly sick | $P(D \mid +)$ |

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened (this page).
- $D$: event: the person has the disease (this page).

## 5. Case study: a positive test for a rare disease

A disease affects **1%** of people. A test has **95% sensitivity** and **90% specificity**.
You test positive. How likely is it that you are sick?

Most people guess "about 90 to 95%". Let's count.

### Step 1: imagine 10,000 people and fill in the table

- Sick: 1% of 10,000 = **100**. Healthy: **9,900**.
- Of the 100 sick, 95% test positive: **95** true positives, **5** false negatives.
- Of the 9,900 healthy, 90% test negative: **8,910** true negatives, and the other 10% are **990** false positives.

| | Test positive | Test negative | Total |
|---|---:|---:|---:|
| **Sick** | 95 (true positive) | 5 (false negative) | 100 |
| **Healthy** | 990 (false positive) | 8,910 (true negative) | 9,900 |
| **Total** | **1,085** | 8,915 | 10,000 |

### Step 2: read the answer off the "Test positive" column

```math
P(D \mid +) = \frac{\text{sick and positive}}{\text{all positives}} = \frac{95}{95 + 990} = \frac{95}{1085} \approx 0.088
```

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened (this page).
- $D$: event: the person has the disease (this page).

Only about **8.8%**. A positive result raises the chance from 1% to 8.8% (almost 9 times higher), but most positives are still false alarms.

![10,000 people as a grid: 95 sick positives against 990 false alarms](images/bayes_grid.png)

### Step 3: the same thing with the formula

```math
P(+) = \underbrace{0.95 \times 0.01}_{0.0095} + \underbrace{0.10 \times 0.99}_{0.0990} = 0.1085
```

```math
P(D \mid +) = \frac{0.95 \times 0.01}{0.1085} = \frac{0.0095}{0.1085} \approx 0.0876
```

Same number. The table and the formula are the same calculation; the table is just easier to trust.

### Why so low? The base rate

The healthy group is **99 times bigger** than the sick group, so even a small false positive rate (10%) applied to a huge group
(9,900) produces far more false alarms (990) than the true cases (95). Ignoring the prior is called the **base rate fallacy**.

### What a negative result tells you

```math
P(\neg D \mid -) = \frac{8910}{8910 + 5} = \frac{8910}{8915} \approx 0.9994
```

A negative result is very reassuring (99.94% healthy). Rare-disease tests are good at ruling out, weak at ruling in.

## 6. Two ways to get a more useful positive

**A higher prior.** If the patient already has symptoms and the doctor estimates a 10% prior instead of 1%:

| | Positive | Negative | Total |
|---|---:|---:|---:|
| Sick | 950 | 50 | 1,000 |
| Healthy | 900 | 8,100 | 9,000 |

```math
P(D \mid +) = \frac{950}{950 + 900} = \frac{950}{1850} \approx 0.514
```

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened (this page).
- $D$: event: the person has the disease (this page).

Same test, same result, but now about **51%**. The prior matters as much as the test.

**A second test.** Today's posterior becomes tomorrow's prior. Start from 0.0876 and test positive again (assuming the two tests err independently):

```math
P(D \mid ++) = \frac{0.95 \times 0.0876}{0.95 \times 0.0876 + 0.10 \times 0.9124} = \frac{0.0832}{0.0832 + 0.0912} \approx 0.477
```

Two positives take you from 1% to about **48%**. This "posterior becomes the next prior" loop is how Bayesian learning works.

## 7. Where Bayes shows up in ML

- **Naive Bayes classifiers** (spam filters): $P(\text{spam} \mid \text{words}) \propto P(\text{words} \mid \text{spam})\,P(\text{spam})$.
- **Precision vs recall** in classification are exactly PPV ($P(D \mid +)$) vs sensitivity ($P(+ \mid D)$). With imbalanced classes, high recall can still give low precision, as in the table above.
- **Bayesian inference**: the prior over model parameters is updated by the data's likelihood. The distributions on the next pages (Gaussian, binomial, Poisson) are the usual likelihood pieces.

*Where:*
- $P(\cdot)$: probability of the event in brackets; $P(A \mid B)$ means the probability of $A$ given that $B$ happened (this page).
- $D$: event: the person has the disease (this page).

## 8. Case studies

Each case study has a **by-hand walkthrough** (the link: problem, computation step by step, picture; no code). Read it first,
then run the matching script in [02-03 Implementation](../02-03-implementation/README.md) to check the numbers.

| # | Case study | Question | Key result |
|---|------------|----------|------------|
| e1 | [A positive test for a rare disease](02-01-01-bayes-theorem-examples/02-01-01-e1.md) ([code](../02-03-implementation/02-03-01-e1.py)) | The example above, checked on 1,000,000 simulated people; how the answer depends on the prior | 8.8% after one positive, 48% after two; 51% if the prior is 10% |
| e2 | [A tiny Naive Bayes spam filter](02-01-01-bayes-theorem-examples/02-01-01-e2.md) ([code](../02-03-implementation/02-03-01-e2.py)) | Three words with known spam and ham rates. Is "free + winner" spam? | 99.7%; in log-odds each word just adds its evidence |
| e3 | [Which machine made the defective part?](02-01-01-bayes-theorem-examples/02-01-01-e3.md) ([code](../02-03-implementation/02-03-01-e3.py)) | Three machines, different defect rates; then updating part by part on a box from one machine | the 5%-defect machine is 48% likely; 3 defects in 40 parts make it 72% |

## Reading the key numbers

What each number on this page is for, and how to read its size.

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| prior $P(H)$ | what we believed before seeing the evidence | the cause is rare, so even strong evidence may not make it likely | the cause is common, so little evidence is needed | the posterior: how much the evidence moved it |
| likelihood $P(E \mid H)$ | how well the cause explains the evidence | the evidence is unusual if $H$ is true | the evidence is typical if $H$ is true | $P(E \mid \neg H)$: their ratio decides the direction and size of the update |
| evidence $P(E)$ | normalises the result so the posteriors add up to 1 | the evidence is surprising overall, so it moves beliefs a lot | the evidence happens often anyway, so it says little | the likelihood $P(E \mid H)$ |
| posterior $P(H \mid E)$ | what we believe after the evidence; the number we act on | the cause is still unlikely | the cause is now likely | the prior: up means the evidence supports $H$ |
| likelihood ratio $P(E \mid H) / P(E \mid \neg H)$ | the strength of the evidence on its own | below 1: evidence against $H$ | above 1: evidence for $H$ (10 or more is strong) | 1, which means the evidence is useless |

## Summary

| Idea | Takeaway |
|------|----------|
| $P(A \mid B) \ne P(B \mid A)$ | sensitivity is not the chance you are sick |
| Posterior ∝ likelihood × prior | evidence only **updates** a belief, it does not replace it |
| Table of counts | imagine 10,000 people; fill the four cells; read the column you observed |
| Base rate | rare condition + imperfect test → most positives are false |
| Repeat testing | posterior of one test = prior of the next |

---

**Back:** [← Probability and statistics theory](README.md) · **Next:** [Expectation and variance →](02-01-02-expectation.md)
