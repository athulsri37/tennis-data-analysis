# Tennis Data Analysis — ATP Tour 2015-2025

Descriptive analysis of 28,033 ATP tour-level singles matches to understand what actually
predicts upsets, how surface and tournament format change outcomes, and which rivalries
have defined the last decade of men's tennis.

[**Live Tableau Dashboard →**](#) *https://public.tableau.com/app/profile/athul.sriram.sampathkumar/viz/tennis-analytics-dashboard/UpsetsRankingGaps?publish=yes* 

## Business Questions

1. Does ranking gap reliably predict who wins a match?
2. Do Grand Slams (best-of-5) produce fewer upsets than regular tour events (best-of-3)?
3. How does upset frequency vary by surface, and has it changed over the last decade?
4. Which players and rivalries have been most active in this window?

## Data Source

[TennisMyLife Database](https://stats.tennismylife.org/tennis-match-database) — a live-updated,
MIT-licensed ATP match database (2015-2025 subset used here), mirrored on GitHub at
[Tennismylife/TML-Database](https://github.com/Tennismylife/TML-Database).

To reproduce:

1. Download `2015.csv` through `2025.csv` from the source above into `data/`
2. Run `python scripts/clean\_data.py` to produce `data/matches\_clean.csv`

## Methodology

* **Cleaning (Python/Pandas):** combined 11 seasons of match-level CSVs, filtered to tour-level
singles matches, and engineered fields for ranking gap, upset flag, straight-sets flag,
deciding-set flag, and Grand Slam flag.
* **Analysis (SQL/PostgreSQL):** aggregate queries covering upset rate by ranking gap, surface,
tournament level, and season. Full queries in `sql/analysis\_queries.sql`.
* **Player, rivalry, and surface-specialist analysis (Python/Pandas):** win rate, head-to-head,
and surface-specialist stats were computed independently in `scripts/player\_stats.py` and
`scripts/rivalry\_h2h.py`, using a pandas-based long-format transformation (union of winner/loser
rows) rather than SQL — the same underlying logic implemented two different ways, with results
cross-validated against the SQL version.
* **Visualization (Tableau Public):** 3-page interactive dashboard — see
`docs/tableau\_dashboard\_blueprint.md` for the full build spec.

## Key Findings

**1. Ranking gap strongly predicts upset likelihood — but upsets are still common even
between similarly-ranked players.**

|Ranking Gap|Matches|Upset Rate|
|-|-|-|
|0-5|2,101|45.7%|
|6-15|3,974|41.9%|
|16-30|5,331|39.4%|
|31-50|5,302|36.4%|
|50+|11,251|29.7%|

**2. Grand Slams produce meaningfully fewer upsets than regular tour events.**
Overall upset rate at Grand Slams was 29.0%, compared to 39.5% at 250-level events —
consistent with the idea that best-of-5 format gives higher-ranked players more room to
recover from a slow start, while best-of-3 events are more volatile.

**3. Clay produces the highest upset rate of the three main surfaces (36.5%)**, with Hard
at 35.2% and Grass at 35.9% — surprisingly close overall, though the gap widens
significantly at Grand Slam level specifically (see dashboard Page 2).

**4. The overall ATP upset rate has crept upward over the decade**, from 32.1% in 2015 to
35-37% in most recent seasons — suggesting the tour has become somewhat less predictable.

**5. Novak Djokovic posted the best win rate in the dataset (85.7%)** across 631 matches,
while Alexander Zverev played the most matches overall (709).

**6. The Alcaraz–Sinner rivalry already ranks among the most-played modern matchups**
(16 meetings in this window), alongside longer-running rivalries like Djokovic–Nadal (17)
and Zverev–Medvedev (22).

**7. Surface specialization is real and quantifiable.** Among players with at least 20
matches on a given surface, Rafael Nadal has the best clay-court win rate (85.9%), while
Novak Djokovic — not historically thought of as a grass specialist — actually posts the
best grass-court win rate in the dataset (91.7%), ahead of Federer (85.9%) and Alcaraz (89.7%).

## Repo Structure

```
├── data/                      # raw + cleaned data (gitignored — see Data Source)
├── scripts/
│   └── clean\_data.py          # cleaning + feature engineering
├── sql/
│   ├── schema.sql             # Postgres table schema
│   └── analysis\_queries.sql   # all analysis queries
├── exports/                   # small aggregate CSVs (dashboard-ready)
├── docs/
│   └── tableau\_dashboard\_blueprint.md   # page-by-page dashboard spec
└── README.md
```

## Tools

Python (Pandas) · PostgreSQL · SQL · Tableau Public

