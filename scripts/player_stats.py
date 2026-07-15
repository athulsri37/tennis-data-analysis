"""
Player-level stats computed with pandas (not SQL) — demonstrates the same
analysis done two different ways.

Builds:
  - top_players.csv: most active players (100+ matches) with win rate
  - surface_specialists.csv: best win rate per surface, among players with
    at least 20 matches on that surface
"""
import pandas as pd

DATA_DIR = "data"
df = pd.read_csv(f"{DATA_DIR}/matches_clean.csv", low_memory=False)
df = df[df["surface"].isin(["Hard", "Clay", "Grass"])].copy()

# --- Build a long "player-match" table: one row per player per match ---
wins = df[["winner_name", "surface"]].rename(columns={"winner_name": "player_name"})
wins["result"] = "win"

losses = df[["loser_name", "surface"]].rename(columns={"loser_name": "player_name"})
losses["result"] = "loss"

player_matches = pd.concat([wins, losses], ignore_index=True)

# --- Top players by activity + overall win rate ---
activity = (
    player_matches.groupby("player_name")
    .agg(matches_played=("result", "count"), wins=("result", lambda s: (s == "win").sum()))
    .reset_index()
)
activity["win_rate_pct"] = (100 * activity["wins"] / activity["matches_played"]).round(1)

top_players = (
    activity[activity["matches_played"] >= 100]
    .sort_values("matches_played", ascending=False)
    .head(15)
)
top_players.to_csv(f"{DATA_DIR}/top_players_py.csv", index=False)
print(f"top_players_py.csv: {len(top_players)} players")
print(top_players.to_string(index=False))

# --- Surface specialists: best win rate per surface, min 20 matches on that surface ---
surface_stats = (
    player_matches.groupby(["player_name", "surface"])
    .agg(matches_played=("result", "count"), wins=("result", lambda s: (s == "win").sum()))
    .reset_index()
)
surface_stats["win_rate_pct"] = (100 * surface_stats["wins"] / surface_stats["matches_played"]).round(1)
surface_stats = surface_stats[surface_stats["matches_played"] >= 20]

specialists = (
    surface_stats.sort_values(["surface", "win_rate_pct"], ascending=[True, False])
    .groupby("surface")
    .head(10)
    .sort_values(["surface", "win_rate_pct"], ascending=[True, False])
)
specialists.to_csv(f"{DATA_DIR}/surface_specialists_py.csv", index=False)
print(f"\nsurface_specialists_py.csv: {len(specialists)} rows")
print(specialists.to_string(index=False))
