"""
Clean and prep 2015-2025 ATP match data for SQL analysis + Tableau.
- Combines 11 seasons into one file
- Engineers ranking-gap, upset, and surface fields
- Writes a clean CSV for loading into Postgres / Tableau
"""
import pandas as pd

DATA_DIR = "data"
OUT_PATH = f"{DATA_DIR}/matches_clean.csv"

dfs = []
for year in range(2015, 2026):
    df = pd.read_csv(f"{DATA_DIR}/{year}.csv", low_memory=False)
    df["season"] = year
    dfs.append(df)
df = pd.concat(dfs, ignore_index=True)

# Keep only tour-level singles matches with a real result (drop retirements/walkovers without stats issues later if needed)
df = df[df["tourney_level"].isin(["G", "M", "A", "500", "250", "F"])].copy()

# Parse tourney_date
df["tourney_date"] = pd.to_datetime(df["tourney_date"], format="%Y%m%d")

# Engineered fields
df["rank_gap"] = (df["loser_rank"] - df["winner_rank"]).abs()
df["is_upset"] = (df["winner_rank"] > df["loser_rank"]).astype(int)  # winner ranked worse than loser = upset
df["higher_ranked_won"] = (df["winner_rank"] < df["loser_rank"]).astype(int)
df["is_straight_sets"] = df["score"].astype(str).apply(
    lambda s: 1 if len(s.replace("RET", "").replace("W/O", "").split()) <= 2 and "RET" not in s and "W/O" not in s else 0
)
df["is_deciding_set"] = df.apply(
    lambda r: 1 if (r["best_of"] == 3 and str(r["score"]).count("-") >= 3) or
                    (r["best_of"] == 5 and str(r["score"]).count("-") >= 5) else 0,
    axis=1
)
df["is_grand_slam"] = (df["tourney_level"] == "G").astype(int)
df["tourney_year"] = df["tourney_date"].dt.year

# Standardize column names to snake_case
df.columns = df.columns.str.strip().str.replace(r"[^\w\s]", "", regex=True).str.replace(r"\s+", "_", regex=True).str.lower()

df.to_csv(OUT_PATH, index=False)
print(f"Wrote {len(df):,} rows, {len(df.columns)} columns -> {OUT_PATH}")
print(df.dtypes)
