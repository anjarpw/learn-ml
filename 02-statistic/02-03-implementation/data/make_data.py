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

# ---- Topics 08-14. Each block has its own generator, so changing one file never changes another. ----

# 08-e1: 100 coin flips, 61 heads
r = np.random.default_rng(801)
save(pd.DataFrame({"flip_no": np.arange(1, 101), "heads": r.permutation(np.r_[np.ones(61, int), np.zeros(39, int)])}),
     "02-03-08-e1-coin-flips.csv")

# 08-e3: 25 bags from a filling machine that should put 500 g in each (mean of this sample exactly 497.0)
r = np.random.default_rng(803)
w = r.normal(497, 10, 25)
w = np.round(w - w.mean() + 497, 1)
w[0] = round(w[0] + 497 * 25 - w.sum(), 1)
save(pd.DataFrame({"bag_id": np.arange(1, 26), "weight_g": w}), "02-03-08-e3-bags.csv")

# 09-e1: 12 cereal boxes labelled 500 g
save(pd.DataFrame({"box_id": np.arange(1, 13),
                   "weight_g": [498.2, 501.1, 495.6, 497.9, 499.3, 494.8, 500.2, 496.5, 498.7, 495.9, 497.4, 499.0]}),
     "02-03-09-e1-cereal-boxes.csv")

# 09-e2: exam scores of two independent classes taught with method A and method B
a = [72, 75, 68, 80, 77, 74, 70, 79, 73, 76]
b = [78, 82, 75, 85, 80, 79, 84, 77, 81, 83]
save(pd.DataFrame({"student_id": np.arange(1, 21), "method": ["A"] * 10 + ["B"] * 10, "score": a + b}),
     "02-03-09-e2-exam-scores.csv")

# 09-e3: systolic blood pressure of 8 patients before and after a treatment
save(pd.DataFrame({"patient_id": np.arange(1, 9),
                   "before": [142, 138, 150, 145, 160, 135, 148, 152],
                   "after": [136, 135, 144, 141, 151, 133, 142, 147]}), "02-03-09-e3-blood-pressure.csv")

# 10-e1: 120 rolls of a die (counts 14, 22, 18, 25, 16, 25)
r = np.random.default_rng(1001)
rolls = r.permutation(np.repeat(np.arange(1, 7), [14, 22, 18, 25, 16, 25]))
save(pd.DataFrame({"roll_no": np.arange(1, 121), "face": rolls}), "02-03-10-e1-die-rolls.csv")

# 10-e2: 600 visitors, each shown ad A, B or C; clicked or not (30, 46, 24 clicks of 200)
r = np.random.default_rng(1002)
ad = np.repeat(["A", "B", "C"], 200)
click = np.r_[np.repeat([1, 0], [30, 170]), np.repeat([1, 0], [46, 154]), np.repeat([1, 0], [24, 176])]
order = r.permutation(600)
save(pd.DataFrame({"visitor_id": np.arange(1, 601), "ad": ad[order], "clicked": click[order]}), "02-03-10-e2-ad-clicks.csv")

# 10-e3: calls to a hotline in 200 hours
r = np.random.default_rng(1003)
save(pd.DataFrame({"hour": np.arange(1, 201), "calls": r.poisson(3.0, 200)}), "02-03-10-e3-hotline-calls.csv")

# 11-e1: plant growth (cm) with three fertilisers, 5 plants each
save(pd.DataFrame({"plant_id": np.arange(1, 16), "fertiliser": ["A"] * 5 + ["B"] * 5 + ["C"] * 5,
                   "growth_cm": [20, 22, 19, 24, 20, 25, 27, 24, 28, 26, 22, 23, 21, 25, 24]}),
     "02-03-11-e1-plant-growth.csv")

# 11-e3: delivery times (hours) of 4 couriers, 30 parcels each
r = np.random.default_rng(1103)
cour = np.repeat(["North", "East", "South", "West"], 30)
mean = np.repeat([24.0, 25.0, 29.0, 24.5], 30)
save(pd.DataFrame({"parcel_id": np.arange(1, 121), "courier": cour, "hours": np.round(r.normal(mean, 4.0), 1)}),
     "02-03-11-e3-couriers.csv")

# 12-e1: hours studied and exam score of 8 students
save(pd.DataFrame({"student_id": np.arange(1, 9), "hours": [2, 3, 5, 1, 4, 6, 8, 7],
                   "score": [55, 60, 68, 50, 65, 70, 85, 78]}), "02-03-12-e1-study-hours.csv")

# 12-e2: downloads of a new app in its first 8 days (it goes viral on day 8)
save(pd.DataFrame({"day": np.arange(1, 9), "downloads": [10, 14, 20, 30, 45, 70, 110, 400]}),
     "02-03-12-e2-app-downloads.csv")

# 12-e3 and 13-e3: 500 houses with size, rooms, age, distance to the centre and price
r = np.random.default_rng(1203)
size = np.clip(r.normal(110, 30, 500), 40, 250)
rooms = np.clip(np.round(size / 30 + r.normal(0, 0.7, 500)), 1, 8).astype(int)
age = r.uniform(0, 60, 500)
dist = np.clip(r.exponential(8, 500), 0.5, 40)
price = 50 + 2.4 * size + 8 * rooms - 1.1 * age - 4 * dist + r.normal(0, 30, 500)
save(pd.DataFrame({"house_id": np.arange(1, 501), "size_m2": size.round(1), "rooms": rooms, "age_years": age.round(1),
                   "distance_km": dist.round(1), "price_k": price.round(1)}), "02-03-12-e3-houses.csv")

# 13-e1: advertising spend (k$) and sales (k units) over 6 months
save(pd.DataFrame({"month": np.arange(1, 7), "ad_spend": [1, 2, 3, 4, 5, 6], "sales": [3, 5, 6, 9, 10, 13]}),
     "02-03-13-e1-ads-sales.csv")

# 13-e2: 200 flats: size and price
r = np.random.default_rng(1302)
size = np.round(r.uniform(30, 150, 200), 1)
save(pd.DataFrame({"flat_id": np.arange(1, 201), "size_m2": size,
                   "price_k": np.round(40 + 2.5 * size + r.normal(0, 25, 200), 1)}), "02-03-13-e2-flats.csv")

# 14: 300 students for the EDA capstone (with a few missing values and one typing error)
r = np.random.default_rng(1400)
n = 300
study = np.round(np.clip(r.normal(6, 2.5, n), 0, 15), 1)
sleep = np.round(np.clip(r.normal(7, 1, n), 4, 10), 1)
att = np.clip(np.round(r.normal(85, 10, n)), 40, 100)
method = r.choice(["A", "B"], n)
school = r.choice(["X", "Y", "Z"], n)
score = (15 + 4 * study + 2 * sleep + 0.2 * att + 3 * (method == "B") + np.select([school == "Y", school == "Z"], [2, -3], 0)
         + r.normal(0, 6, n))
score = np.clip(np.round(score), 0, 100)
st = pd.DataFrame({"student_id": np.arange(1, n + 1), "school": school, "method": method, "study_hours": study,
                   "sleep_hours": sleep, "attendance_pct": att, "score": score.astype(int)})
st["passed"] = (st.score >= 65).astype(int)
st.loc[r.choice(n, 6, replace=False), "sleep_hours"] = np.nan
st.loc[r.choice(n, 4, replace=False), "attendance_pct"] = np.nan
st.loc[57, "study_hours"] = 99.0          # a typing error: 9.9 entered as 99
save(st, "02-03-14-students.csv")
