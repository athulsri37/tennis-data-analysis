-- ============================================================
-- Tennis Match Analytics — ATP Tour, 2015-2025
-- Dataset: 28,033 tour-level singles matches (TennisMyLife DB)
-- ============================================================

-- 1. OVERVIEW KPIs
SELECT
    COUNT(*)                                            AS total_matches,
    COUNT(DISTINCT winner_name)                         AS unique_players,
    ROUND(AVG(is_upset) * 100, 1)                        AS upset_rate_pct,
    ROUND(AVG(rank_gap)::numeric, 1)                     AS avg_rank_gap,
    ROUND(AVG(minutes)::numeric, 1)                      AS avg_match_minutes
FROM matches
WHERE winner_rank IS NOT NULL AND loser_rank IS NOT NULL;

-- 2. WIN RATE / MATCH VOLUME BY SURFACE
SELECT
    surface,
    COUNT(*)                                AS matches_played,
    ROUND(AVG(is_upset) * 100, 1)           AS upset_rate_pct,
    ROUND(AVG(minutes)::numeric, 1)         AS avg_minutes
FROM matches
WHERE surface IN ('Hard','Clay','Grass')
GROUP BY surface
ORDER BY matches_played DESC;

-- 3. UPSET FREQUENCY BY RANKING GAP BUCKET
-- Does a bigger ranking gap make an upset less likely?
SELECT
    CASE
        WHEN rank_gap <= 5 THEN '0-5'
        WHEN rank_gap <= 15 THEN '6-15'
        WHEN rank_gap <= 30 THEN '16-30'
        WHEN rank_gap <= 50 THEN '31-50'
        ELSE '50+'
    END AS rank_gap_bucket,
    COUNT(*)                          AS matches,
    ROUND(AVG(is_upset) * 100, 1)     AS upset_rate_pct
FROM matches
WHERE winner_rank IS NOT NULL AND loser_rank IS NOT NULL
GROUP BY rank_gap_bucket
ORDER BY MIN(rank_gap);

-- 4. UPSET RATE TREND OVER TIME
SELECT
    season,
    COUNT(*)                          AS matches,
    ROUND(AVG(is_upset) * 100, 1)     AS upset_rate_pct
FROM matches
WHERE winner_rank IS NOT NULL AND loser_rank IS NOT NULL
GROUP BY season
ORDER BY season;

-- 5. UPSET RATE BY SURFACE AND GRAND SLAM STATUS
SELECT
    surface,
    is_grand_slam,
    COUNT(*)                          AS matches,
    ROUND(AVG(is_upset) * 100, 1)     AS upset_rate_pct
FROM matches
WHERE surface IN ('Hard','Clay','Grass') AND winner_rank IS NOT NULL
GROUP BY surface, is_grand_slam
ORDER BY surface, is_grand_slam;

-- 6. DECIDING-SET PERFORMANCE BY SURFACE
SELECT
    surface,
    COUNT(*)                                    AS matches,
    ROUND(AVG(is_deciding_set) * 100, 1)        AS pct_matches_deciding_set,
    ROUND(AVG(is_straight_sets) * 100, 1)       AS pct_straight_sets
FROM matches
WHERE surface IN ('Hard','Clay','Grass')
GROUP BY surface
ORDER BY surface;

-- 7. MOST ACTIVE PLAYERS (2015-2025) BY MATCHES PLAYED AND WIN RATE
SELECT
    player_name,
    matches_played,
    wins,
    ROUND(100.0 * wins / matches_played, 1) AS win_rate_pct
FROM (
    SELECT winner_name AS player_name, COUNT(*) AS wins FROM matches GROUP BY winner_name
) w
JOIN (
    SELECT player_name, COUNT(*) AS matches_played FROM (
        SELECT winner_name AS player_name FROM matches
        UNION ALL
        SELECT loser_name AS player_name FROM matches
    ) all_matches GROUP BY player_name
) t USING (player_name)
WHERE matches_played >= 100
ORDER BY matches_played DESC
LIMIT 20;

-- 8. TOP HEAD-TO-HEAD RIVALRIES (most-played matchups)
SELECT
    LEAST(winner_name, loser_name)    AS player_a,
    GREATEST(winner_name, loser_name) AS player_b,
    COUNT(*)                          AS matches_played
FROM matches
GROUP BY player_a, player_b
HAVING COUNT(*) >= 8
ORDER BY matches_played DESC
LIMIT 15;

-- 9. AVERAGE MATCH DURATION BY ROUND (do finals really run longer?)
SELECT
    round,
    COUNT(*)                          AS matches,
    ROUND(AVG(minutes)::numeric, 1)   AS avg_minutes
FROM matches
WHERE round IN ('R128','R64','R32','R16','QF','SF','F') AND minutes IS NOT NULL
GROUP BY round
ORDER BY
    CASE round
        WHEN 'R128' THEN 1 WHEN 'R64' THEN 2 WHEN 'R32' THEN 3 WHEN 'R16' THEN 4
        WHEN 'QF' THEN 5 WHEN 'SF' THEN 6 WHEN 'F' THEN 7
    END;

-- 10. TOURNAMENT LEVEL BREAKDOWN
SELECT
    tourney_level,
    COUNT(*)                          AS matches,
    ROUND(AVG(is_upset) * 100, 1)     AS upset_rate_pct
FROM matches
GROUP BY tourney_level
ORDER BY matches DESC;
