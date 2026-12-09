"""Binomial case study 3: airline overbooking.

Theory: ../02-01-theory/02-01-04-binomial-distribution.md
Worked by hand (read first): ../02-01-theory/02-01-04-binomial-distribution-examples/02-01-04-e3.md
A plane has 100 seats. Each ticket holder shows up with probability 0.92, independently.
If the airline sells t tickets, the number who show up is Binomial(t, 0.92).
Expectation decides how many tickets to sell.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

seats, p = 100, 0.92
fare, bump_cost = 200, 600           # non-refundable fare per ticket, cost per passenger who cannot board

def summary(t):
    k = np.arange(t + 1)
    pmf = stats.binom.pmf(k, t, p)
    p_over = pmf[k > seats].sum()                          # P(X > seats)
    e_bumped = np.sum(np.maximum(k - seats, 0) * pmf)      # E[g(X)] with g = max(X - seats, 0)
    e_profit = t * fare - bump_cost * e_bumped
    return p_over, e_bumped, e_profit

# 1. Selling 105 tickets
t = 105
print(f"t = {t}: E[show] = t p = {t * p:.1f}, Var = t p (1-p) = {t * p * (1 - p):.3f}")
p_over, e_bumped, e_profit = summary(t)
print(f"P(overbooked) = {p_over:.4f}, E[bumped] = {e_bumped:.4f}, E[profit] = {e_profit:,.0f}")

# 2. Check by simulating 200,000 flights
rng = np.random.default_rng(5)
show = rng.binomial(t, p, size=200_000)
print(f"simulated: mean {show.mean():.3f}, var {show.var(ddof=1):.3f}, "
      f"P(overbooked) {np.mean(show > seats):.4f}, mean bumped {np.maximum(show - seats, 0).mean():.4f}")

# 3. Try every ticket count from 100 to 115
print("\ntickets  P(overbooked)  E[bumped]  E[profit]")
rows = []
for t in range(100, 116):
    rows.append((t, *summary(t)))
    print(f"{t:7d}  {rows[-1][1]:13.4f}  {rows[-1][2]:9.3f}  {rows[-1][3]:9,.0f}")
safe = max(r[0] for r in rows if r[1] < 0.05)
best = max(rows, key=lambda r: r[3])[0]
print(f"most tickets with P(overbooked) < 5%: {safe}")
print(f"tickets with the highest expected profit: {best}")

# 4. Plot expected profit and overbooking risk
ts = [r[0] for r in rows]
fig, ax1 = plt.subplots()
ax1.plot(ts, [r[3] for r in rows], "o-", label="expected profit")
ax1.set_xlabel("tickets sold"); ax1.set_ylabel("expected profit")
ax2 = ax1.twinx()
ax2.plot(ts, [r[1] for r in rows], "s--", c="tab:red", label="P(overbooked)")
ax2.set_ylabel("P(overbooked)", color="tab:red")
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
