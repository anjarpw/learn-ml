"""Builds the small CSV files (1,000 rows or fewer) used by the 02-03 case-study scripts.
Larger datasets are generated inside each script with np.random.default_rng(42) instead.

The data are synthetic (made up for teaching) but realistic: they are drawn at random from the
model each case study is about, then nudged so that the headline numbers match the hand-worked
pages in 02-01-theory exactly (for example exactly 95 true positives in 10,000 patients).
Run it again to rebuild every file: python make_data.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).parent
rng = np.random.default_rng(2026)


def save(df, name):
    df.to_csv(HERE / name, index=False)
    print(f"{name}: {len(df):,} rows, columns {list(df.columns)}")


def exact_ones(n, k):
    """A shuffled 0/1 array of length n with exactly k ones."""
    a = np.zeros(n, dtype=int)
    a[:k] = 1
    return rng.permutation(a)


def exact_mean_sd(x, mean, sd, decimals):
    """Rescale x to the given mean and sample sd, then round."""
    z = (x - x.mean()) / x.std(ddof=1)
    return np.round(mean + sd * z, decimals)


# 01-e3: one inspected box of 40 parts (parts 7, 18 and 22 defective)
box = np.zeros(40, int); box[[6, 17, 21]] = 1
save(pd.DataFrame({"part_no": np.arange(1, 41), "defective": box}), "02-03-01-e3-box.csv")

# 03-e1: 1,000 measured adult heights (cm)
h = exact_mean_sd(rng.normal(170, 10, 1000), 170, 10, 1)
save(pd.DataFrame({"person_id": np.arange(1, 1001), "height_cm": h}), "02-03-03-e1-heights.csv")

# 03-e2: 500 measured bolt diameters (mm)
d = exact_mean_sd(rng.normal(10, 0.02, 500), 10.0, 0.02, 3)
save(pd.DataFrame({"bolt_id": np.arange(1, 501), "diameter_mm": d}), "02-03-03-e2-bolts.csv")

# 04-e1: the last 1,000 emails in arrival order, 200 of them spam
save(pd.DataFrame({"email_no": np.arange(1, 1001), "is_spam": exact_ones(1000, 200)}), "02-03-04-e1-inbox.csv")

# 04-e2: one model's results on a 200-case test set (170 correct)
save(pd.DataFrame({"case_id": np.arange(1, 201), "correct": exact_ones(200, 170)}), "02-03-04-e2-test-results.csv")

# 04-e3: 400 past flights, each with 105 tickets sold; how many showed up (total exactly 92%)
show = rng.binomial(105, 0.92, 400)
diff = int(round(0.92 * 105 * 400)) - show.sum()
for i in rng.permutation(400)[:abs(diff)]:
    show[i] += np.sign(diff)
save(pd.DataFrame({"flight_id": np.arange(1, 401), "tickets_sold": 105, "showed_up": show}), "02-03-04-e3-flights.csv")

# 05-e2: one year of daily error counts; 5 days later confirmed as incidents
r = np.random.default_rng(14)
days = r.poisson(3.0, 365)
inc = r.choice(365, size=5, replace=False)
days[inc] = r.poisson(12.0, 5)
flag = np.zeros(365, int); flag[inc] = 1
save(pd.DataFrame({"day": np.arange(1, 366), "errors": days, "incident": flag}), "02-03-05-e2-errors.csv")

# 06-e1: delivery times of 8 parcels (days)
save(pd.DataFrame({"parcel_id": np.arange(1, 9), "days": [1, 2, 2, 3, 3, 3, 4, 10]}), "02-03-06-e1-deliveries.csv")

# 07-e1: heights of a sample of 100 adults (mean exactly 171.2 cm)
s = rng.normal(171.2, 10, 100)
s = np.round(s - s.mean() + 171.2, 1)
s[0] += round(171.2 * 100 - s.sum(), 1)
save(pd.DataFrame({"person_id": np.arange(1, 101), "height_cm": s}), "02-03-07-e1-sample.csv")

# 07-e3: lifetimes of 10 batteries (hours)
save(pd.DataFrame({"battery_id": np.arange(1, 11), "hours": [9.8, 10.4, 11.1, 9.5, 10.9, 10.2, 9.9, 10.7, 10.0, 10.5]}),
     "02-03-07-e3-batteries.csv")
