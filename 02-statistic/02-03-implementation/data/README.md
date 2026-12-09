# Data for the 02-03 case studies

All data here are **synthetic**: made up with a fixed random seed so that the numbers match the walkthroughs in
[02-01-theory](../../02-01-theory/README.md). Each walkthrough has a "The data" section that explains its columns and why the
analysis fits them.

## The rule: CSV for small data, seeded generation for large data

- **1,000 rows or fewer:** stored here as a CSV file. The script reads it with `pd.read_csv(DATA / "<file>.csv")`.
- **More than 1,000 rows:** not stored. The script generates the rows at the top with `np.random.default_rng(42)`.
  The seed 42 makes the rows, and every printed number, identical on every run.

How both are used in code: [02-02 Libraries, sections 2 and 8](../../02-02-lib/README.md).

## CSV files

| File | Rows | Columns | What it is | Used by |
|------|------|---------|------------|---------|
| [02-03-01-e3-box.csv](02-03-01-e3-box.csv) | 40 | `part_no`, `defective` | One inspected box of 40 parts: which parts were defective (parts 7, 18, 22). | [02-03-01-e3.py](../02-03-01-e3.py) |
| [02-03-03-e1-heights.csv](02-03-03-e1-heights.csv) | 1,000 | `person_id`, `height_cm` | Heights of 1,000 adults, in cm. | [02-03-03-e1.py](../02-03-03-e1.py) |
| [02-03-03-e2-bolts.csv](02-03-03-e2-bolts.csv) | 500 | `bolt_id`, `diameter_mm` | Diameters of 500 bolts from one production run, in mm. | [02-03-03-e2.py](../02-03-03-e2.py) |
| [02-03-04-e1-inbox.csv](02-03-04-e1-inbox.csv) | 1,000 | `email_no`, `is_spam` | 1,000 past emails, each marked spam or not. | [02-03-04-e1.py](../02-03-04-e1.py) |
| [02-03-04-e2-test-results.csv](02-03-04-e2-test-results.csv) | 200 | `case_id`, `correct` | A classifier's answers on 200 test cases: correct or not. | [02-03-04-e2.py](../02-03-04-e2.py) |
| [02-03-04-e3-flights.csv](02-03-04-e3-flights.csv) | 400 | `flight_id`, `tickets_sold`, `showed_up` | 400 past flights: tickets sold and passengers who showed up. | [02-03-04-e3.py](../02-03-04-e3.py) |
| [02-03-05-e2-errors.csv](02-03-05-e2-errors.csv) | 365 | `day`, `errors`, `incident` | One year of daily server error counts, and whether there was a real incident. | [02-03-05-e2.py](../02-03-05-e2.py) |
| [02-03-06-e1-deliveries.csv](02-03-06-e1-deliveries.csv) | 8 | `parcel_id`, `days` | Delivery times of 8 parcels, in days. | [02-03-06-e1.py](../02-03-06-e1.py) |
| [02-03-07-e1-sample.csv](02-03-07-e1-sample.csv) | 100 | `person_id`, `height_cm` | A random sample of 100 adult heights, in cm. | [02-03-07-e1.py](../02-03-07-e1.py) |
| [02-03-07-e3-batteries.csv](02-03-07-e3-batteries.csv) | 10 | `battery_id`, `hours` | Lifetimes of 10 tested batteries, in hours. | [02-03-07-e3.py](../02-03-07-e3.py) |
| [02-03-08-e1-coin-flips.csv](02-03-08-e1-coin-flips.csv) | 100 | `flip_no`, `heads` | 100 flips of a coin suspected of being biased (61 heads). | [02-03-08-e1.py](../02-03-08-e1.py) |
| [02-03-08-e3-bags.csv](02-03-08-e3-bags.csv) | 25 | `bag_id`, `weight_g` | Weights of 25 bags from a filling machine set to 500 g. | [02-03-08-e3.py](../02-03-08-e3.py) |
| [02-03-09-e1-cereal-boxes.csv](02-03-09-e1-cereal-boxes.csv) | 12 | `box_id`, `weight_g` | Weights of 12 cereal boxes labelled 500 g. | [02-03-09-e1.py](../02-03-09-e1.py) |
| [02-03-09-e2-exam-scores.csv](02-03-09-e2-exam-scores.csv) | 20 | `student_id`, `method`, `score` | Exam scores of 20 students taught with method A or B. | [02-03-09-e2.py](../02-03-09-e2.py) |
| [02-03-09-e3-blood-pressure.csv](02-03-09-e3-blood-pressure.csv) | 8 | `patient_id`, `before`, `after` | Blood pressure of 8 patients before and after a treatment. | [02-03-09-e3.py](../02-03-09-e3.py) |
| [02-03-10-e1-die-rolls.csv](02-03-10-e1-die-rolls.csv) | 120 | `roll_no`, `face` | 120 rolls of one die. | [02-03-10-e1.py](../02-03-10-e1.py) |
| [02-03-10-e2-ad-clicks.csv](02-03-10-e2-ad-clicks.csv) | 600 | `visitor_id`, `ad`, `clicked` | 600 visitors, which of 3 ads each saw, and whether they clicked. | [02-03-10-e2.py](../02-03-10-e2.py) |
| [02-03-10-e3-hotline-calls.csv](02-03-10-e3-hotline-calls.csv) | 200 | `hour`, `calls` | Number of hotline calls in each of 200 hours. | [02-03-10-e3.py](../02-03-10-e3.py) |
| [02-03-11-e1-plant-growth.csv](02-03-11-e1-plant-growth.csv) | 15 | `plant_id`, `fertiliser`, `growth_cm` | Growth of 15 plants with fertiliser A, B or C. | [02-03-11-e1.py](../02-03-11-e1.py) |
| [02-03-11-e3-couriers.csv](02-03-11-e3-couriers.csv) | 120 | `parcel_id`, `courier`, `hours` | Delivery times of 30 parcels for each of 4 couriers. | [02-03-11-e3.py](../02-03-11-e3.py) |
| [02-03-12-e1-study-hours.csv](02-03-12-e1-study-hours.csv) | 8 | `student_id`, `hours`, `score` | Study hours and exam scores of 8 students. | [02-03-12-e1.py](../02-03-12-e1.py) |
| [02-03-12-e2-app-downloads.csv](02-03-12-e2-app-downloads.csv) | 8 | `day`, `downloads` | Daily downloads of a new app over 8 days. | [02-03-12-e2.py](../02-03-12-e2.py) |
| [02-03-12-e3-houses.csv](02-03-12-e3-houses.csv) | 500 | `house_id`, `size_m2`, `rooms`, `age_years`, `distance_km`, `price_k` | 500 houses: four features and the price (thousands). | [02-03-12-e3.py](../02-03-12-e3.py), [02-03-13-e3.py](../02-03-13-e3.py) |
| [02-03-13-e1-ads-sales.csv](02-03-13-e1-ads-sales.csv) | 6 | `month`, `ad_spend`, `sales` | Advertising spend and sales over 6 months. | [02-03-13-e1.py](../02-03-13-e1.py) |
| [02-03-13-e2-flats.csv](02-03-13-e2-flats.csv) | 200 | `flat_id`, `size_m2`, `price_k` | Size and price of 200 flats. | [02-03-13-e2.py](../02-03-13-e2.py) |
| [02-03-14-students.csv](02-03-14-students.csv) | 300 | `student_id`, `school`, `method`, `study_hours`, `sleep_hours`, `attendance_pct`, `score`, `passed` | 300 students, with missing values and one typing error on purpose, for EDA. | [02-03-14-e1.py](../02-03-14-e1.py), [02-03-14-e2.py](../02-03-14-e2.py), [02-03-14-e3.py](../02-03-14-e3.py) |

`make_data.py` rebuilds these CSV files (`python make_data.py`). The files for topics 01–07 share one random stream with seed 2026; each file for topics 08–14 has its own seed, so adding a block never changes the others. You never need to run it: the files are already here.

**Supplementary:** [02-03-s1-random-data.csv](02-03-s1-random-data.csv) (1,000 rows, 9 columns) is written by [02-03-s1-random-data.py](../02-03-s1-random-data.py): the first 1,000 seeded draws of eight distributions, as an example of saving generated data.

## Datasets generated in the script (seed 42)

| Script | Dataset |
|--------|---------|
| [02-03-01-e1.py](../02-03-01-e1.py) | 10,000 patients: sick or not, test positive or not |
| [02-03-01-e2.py](../02-03-01-e2.py) | 5,000 labelled emails with three word flags |
| [02-03-01-e3.py](../02-03-01-e3.py) | production log of 20,000 parts: machine and defective |
| [02-03-02-e1.py](../02-03-02-e1.py) | 5,000 insurance policies and their payouts |
| [02-03-03-e3.py](../02-03-03-e3.py) | 6,400 temperature readings from one sensor |
| [02-03-05-e1.py](../02-03-05-e1.py) | 2,000 hours of help-desk ticket counts |
| [02-03-05-e3.py](../02-03-05-e3.py) | about 20,000 arrival times, plus 5,000 hourly counts from a second shop |
| [02-03-06-e2.py](../02-03-06-e2.py) | 20,000 house prices |
| [02-03-06-e3.py](../02-03-06-e3.py) | 2,520 daily price changes (10 years) |
| [02-03-07-e2.py](../02-03-07-e2.py) | 1,000 test cases for each of two models |
| [02-03-08-e2.py](../02-03-08-e2.py) | 10,000 A/A experiments × 2 groups × 1,000 visitors |
| [02-03-11-e2.py](../02-03-11-e2.py) | 10,000 experiments × 3 groups × 10 values, all from the same distribution |

---

**Back:** [← 02-03 Implementation](../README.md)
