"""
Head-to-head rivalry breakdown computed with pandas.

For the top 15 most-played rivalries (min 8 meetings), shows who won each
individual match and on which surface — not just how many times they played.
"""
import pandas as pd

DATA_DIR = "data"
df = pd.read_csv(f"{DATA_DIR}/matches_clean.csv", low_memory=False)
df = df[df["surface"].isin(["Hard", "Clay", "Grass"])].copy()

# Build a normalized pair key so "A vs B" and "B vs A" count as the same rivalry
df["player_a"] = df[["winner_name", "loser_name"]].min(axis=1)
df["player_b"] = df[["winner_name", "loser_name"]].max(axis=1)
df["rivalry"] = df["player_a"] + " vs " + df["player_b"]

# Find the top 15 rivalries by matches played
rivalry_counts = df.groupby("rivalry").size().reset_index(name="matches_played")
top_rivalries = (
    rivalry_counts[rivalry_counts["matches_played"] >= 8]
    .sort_values("matches_played", ascending=False)
    .head(15)["rivalry"]
)

# For those rivalries, break down wins by actual winner and surface
h2h = (
    df[df["rivalry"].isin(top_rivalries)]
    .groupby(["rivalry", "winner_name", "surface"])
    .size()
    .reset_index(name="wins")
    .sort_values(["rivalry", "winner_name", "surface"])
)

h2h.to_csv(f"{DATA_DIR}/rivalry_head_to_head_py.csv", index=False)
print(f"rivalry_head_to_head_py.csv: {len(h2h)} rows across {h2h['rivalry'].nunique()} rivalries")
print(h2h.to_string(index=False))
