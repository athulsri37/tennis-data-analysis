# Tableau Dashboard Build Blueprint — Tennis Data Analysis

Connect Tableau to `data/matches_clean.csv` (generate it by running `scripts/clean_data.py`
against the raw yearly CSVs — see main README for the data source).

## Setup
1. Tableau Public → Connect to Data → Text File → select `matches_clean.csv`
2. Confirm `tourney_date` is recognized as a Date field
3. Build 3 sheets per page below, then assemble into dashboards the same way as the
   supply chain project (Automatic size, side-by-side drop zones, Show Sheet Tabs on publish)

---

## Page 1 — Upsets & Ranking Gaps
**Goal: does ranking actually predict who wins?**

- **KPI cards:** Total Matches, Overall Upset Rate % (calculated field: `AVG([Is Upset]) * 100`)
- **Bar chart:** Upset Rate % by rank-gap bucket (you'll need a calculated field bucketing
  `rank_gap` into 0-5, 6-15, 16-30, 31-50, 50+ — same CASE/IF pattern as the discount buckets
  in the supply chain project). Sort by the natural bucket order, not alphabetically.
- **Line chart:** Upset Rate % by season (2015-2025) — shows whether upsets are becoming
  more or less common over time
- **Filter controls:** Surface, Tournament Level

## Page 2 — Surface & Tournament Effects
**Goal: how much does surface and tournament level change the game?**

- **KPI cards:** Grand Slam Upset Rate % vs. Non-Slam Upset Rate % (this is your standout
  finding — 29.0% vs. ~37%)
- **Bar chart:** Upset Rate % by Tournament Level (250, 500, Masters, Grand Slam)
- **Grouped bar chart:** Upset Rate % by Surface, split by Grand Slam vs. non-Slam
  (drag `Is Grand Slam` onto Color)
- **Bar chart:** Average Match Duration (minutes) by Round — shows early rounds at Slams
  run long due to best-of-5

## Page 3 — Players & Rivalries
**Goal: who's dominating, and which rivalries define the era?**

- **Bar chart:** Top 15 most active players by matches played, colored/labeled with win rate %
- **Bar chart:** Top 15 head-to-head rivalries by matches played (Alcaraz-Sinner, Djokovic-Nadal,
  etc. — genuinely recognizable names make this chart land well with any viewer)
- **Filter control:** Season range slider, so a viewer can isolate "the Alcaraz-Sinner era" (2022+)
  vs. earlier years

---

## Design notes
- Same principle as the supply chain dashboard: consistent color for "expected" vs.
  "upset" outcomes throughout, don't let default palette carry meaning
- Player/rivalry names are a real strength here — lean into them in chart labels and tooltips,
  since recognizable names make the dashboard more engaging to click through than pure numbers

## Story to tell in interviews
"I analyzed 28,000+ ATP matches from 2015-2025 and found that Grand Slams have a notably
lower upset rate than regular tour events — 29% versus 39% at the lowest tier — which makes
sense given the best-of-5 format gives higher-ranked players more room to recover from a bad
set. I also quantified how ranking gap predicts upset likelihood: matches between closely-ranked
players are upset almost half the time, while a 50+ ranking gap drops that to under 30%."
