import streamlit as st
import pandas as pd
from utils.db_connection import execute_query

def get_all_queries():
    return {
        "beginner": [
            {
                "id": 1,
                "title": "Find all players who represent India",
                "query": """
                    SELECT name, role, batting_style, bowling_style
                    FROM players
                    WHERE country = 'India'
                    ORDER BY name;
                """
            },
            {
                "id": 2,
                "title": "Show all cricket matches from the last few days",
                "query": """
                    SELECT m.match_description, t1.team_name as team1, t2.team_name as team2,
                           v.venue_name, v.city, m.match_date
                    FROM matches m
                    JOIN teams t1 ON m.team1_id = t1.team_id
                    JOIN teams t2 ON m.team2_id = t2.team_id
                    JOIN venues v ON m.venue_id = v.venue_id
                    ORDER BY m.match_date DESC;
                """
            },
            {
                "id": 3,
                "title": "Top 10 highest run scorers in ODI cricket",
                "query": """
                    SELECT p.name, ps.runs, ps.average, ps.centuries
                    FROM player_stats ps
                    JOIN players p ON ps.player_id = p.player_id
                    WHERE ps.format = 'ODI'
                    ORDER BY ps.runs DESC
                    LIMIT 10;
                """
            },
            {
                "id": 4,
                "title": "Cricket venues with seating capacity > 25,000",
                "query": """
                    SELECT venue_name, city, country, capacity
                    FROM venues
                    WHERE capacity > 25000
                    ORDER BY capacity DESC
                    LIMIT 10;
                """
            },
            {
                "id": 5,
                "title": "Count matches won by each team",
                "query": """
                    SELECT t.team_name, COUNT(*) as total_wins
                    FROM matches m
                    JOIN teams t ON m.winner_team_id = t.team_id
                    WHERE m.winner_team_id IS NOT NULL
                    GROUP BY t.team_name
                    ORDER BY total_wins DESC;
                """
            },
            {
                "id": 6,
                "title": "Count players by playing role",
                "query": """
                    SELECT role, COUNT(*) as player_count
                    FROM players
                    GROUP BY role
                    ORDER BY player_count DESC;
                """
            },
            {
                "id": 7,
                "title": "Highest individual batting score by format",
                "query": """
                    SELECT DISTINCT bs.format, MAX(bs.runs) as highest_score
                    FROM (
                        SELECT ps.format, ps.highest_score as runs FROM player_stats ps
                        UNION ALL
                        SELECT 'ODI' as format, runs FROM batting_scorecard WHERE 1=1
                    ) bs
                    WHERE bs.format IN ('Test', 'ODI', 'T20I')
                    GROUP BY bs.format;
                """
            },
            {
                "id": 8,
                "title": "Cricket series that started in 2024",
                "query": """
                    SELECT series_name, host_country, match_type, start_date, total_matches
                    FROM series
                    WHERE EXTRACT(YEAR FROM start_date) = 2024
                    ORDER BY start_date;
                """
            }
        ],
        "intermediate": [
            {
                "id": 9,
                "title": "All-rounders with 1000+ runs AND 50+ wickets",
                "query": """
                    SELECT p.name, ps.runs, ps.wickets, ps.format
                    FROM player_stats ps
                    JOIN players p ON ps.player_id = p.player_id
                    WHERE p.role = 'All-rounder'
                    AND ps.runs > 1000
                    AND ps.wickets > 50
                    ORDER BY ps.runs DESC;
                """
            },
            {
                "id": 10,
                "title": "Last 20 completed matches with details",
                "query": """
                    SELECT m.match_description, t1.team_name as team1, t2.team_name as team2,
                           tw.team_name as winning_team, m.victory_margin, m.victory_type, v.venue_name
                    FROM matches m
                    JOIN teams t1 ON m.team1_id = t1.team_id
                    JOIN teams t2 ON m.team2_id = t2.team_id
                    LEFT JOIN teams tw ON m.winner_team_id = tw.team_id
                    JOIN venues v ON m.venue_id = v.venue_id
                    WHERE m.status = 'completed'
                    ORDER BY m.match_date DESC
                    LIMIT 20;
                """
            },
            {
                "id": 11,
                "title": "Player performance across different formats",
                "query": """
                    SELECT p.name,
                           MAX(CASE WHEN ps.format = 'Test' THEN ps.runs END) as test_runs,
                           MAX(CASE WHEN ps.format = 'ODI' THEN ps.runs END) as odi_runs,
                           MAX(CASE WHEN ps.format = 'T20I' THEN ps.runs END) as t20i_runs,
                           AVG(ps.average) as overall_average
                    FROM player_stats ps
                    JOIN players p ON ps.player_id = p.player_id
                    GROUP BY p.name
                    HAVING COUNT(DISTINCT ps.format) >= 2
                    ORDER BY overall_average DESC;
                """
            },
            {
                "id": 12,
                "title": "Team performance - Home vs Away",
                "query": """
                    SELECT t.team_name,
                           SUM(CASE WHEN tr.condition = 'Home' AND tr.result = 'Win' THEN 1 ELSE 0 END) as home_wins,
                           SUM(CASE WHEN tr.condition = 'Away' AND tr.result = 'Win' THEN 1 ELSE 0 END) as away_wins
                    FROM team_results tr
                    JOIN teams t ON tr.team_id = t.team_id
                    GROUP BY t.team_name
                    ORDER BY home_wins DESC;
                """
            },
            {
                "id": 13,
                "title": "Batting partnerships with 100+ combined runs",
                "query": """
                    SELECT p1.name as player1, p2.name as player2,
                           pr.partnership_runs, pr.innings
                    FROM partnerships pr
                    JOIN players p1 ON pr.player1_id = p1.player_id
                    JOIN players p2 ON pr.player2_id = p2.player_id
                    WHERE pr.partnership_runs >= 100
                    ORDER BY pr.partnership_runs DESC;
                """
            },
            {
                "id": 14,
                "title": "Bowling performance at different venues",
                "query": """
                    SELECT p.name, v.venue_name,
                           AVG(bs.economy) as avg_economy,
                           COUNT(DISTINCT bs.match_id) as matches_at_venue,
                           SUM(bs.wickets) as total_wickets
                    FROM bowling_scorecard bs
                    JOIN players p ON bs.bowler_id = p.player_id
                    JOIN venues v ON bs.venue_id = v.venue_id
                    WHERE bs.overs >= 4
                    GROUP BY p.name, v.venue_name
                    HAVING COUNT(DISTINCT bs.match_id) >= 3
                    ORDER BY avg_economy ASC;
                """
            },
            {
                "id": 15,
                "title": "Players performing in close matches",
                "query": """
                    SELECT p.name,
                           AVG(bs.runs) as avg_runs_in_close_matches,
                           COUNT(DISTINCT bs.match_id) as close_matches_played,
                           SUM(CASE WHEN tr.result = 'Win' THEN 1 ELSE 0 END) as close_matches_won
                    FROM batting_scorecard bs
                    JOIN players p ON bs.player_id = p.player_id
                    JOIN matches m ON bs.match_id = m.match_id
                    LEFT JOIN team_results tr ON m.match_id = tr.match_id AND p.country =
                        (SELECT country FROM teams WHERE team_id = tr.team_id)
                    WHERE (m.victory_margin < 50 AND m.victory_type = 'runs')
                       OR (m.victory_margin < 5 AND m.victory_type = 'wickets')
                    GROUP BY p.name
                    ORDER BY avg_runs_in_close_matches DESC;
                """
            },
            {
                "id": 16,
                "title": "Player batting performance changes over years",
                "query": """
                    SELECT p.name,
                           EXTRACT(YEAR FROM m.match_date) as year,
                           AVG(bs.runs) as avg_runs_per_match,
                           AVG(bs.strike_rate) as avg_strike_rate,
                           COUNT(*) as matches_in_year
                    FROM batting_scorecard bs
                    JOIN players p ON bs.player_id = p.player_id
                    JOIN matches m ON bs.match_id = m.match_id
                    WHERE EXTRACT(YEAR FROM m.match_date) >= 2020
                    GROUP BY p.name, EXTRACT(YEAR FROM m.match_date)
                    HAVING COUNT(*) >= 5
                    ORDER BY p.name, year;
                """
            }
        ],
        "advanced": [
            {
                "id": 17,
                "title": "Toss advantage analysis",
                "query": """
                    SELECT
                           td.toss_decision,
                           COUNT(*) as total_matches,
                           SUM(CASE WHEN m.toss_winner_team_id = m.winner_team_id THEN 1 ELSE 0 END) as won_after_winning_toss,
                           ROUND(100.0 * SUM(CASE WHEN m.toss_winner_team_id = m.winner_team_id THEN 1 ELSE 0 END)
                                    / COUNT(*), 2) as win_percentage
                    FROM matches m
                    CROSS JOIN (SELECT DISTINCT toss_decision FROM matches WHERE toss_decision IS NOT NULL) td
                    WHERE m.toss_decision = td.toss_decision AND m.status = 'completed'
                    GROUP BY td.toss_decision;
                """
            },
            {
                "id": 18,
                "title": "Most economical bowlers in limited-overs cricket",
                "query": """
                    SELECT p.name,
                           AVG(bs.economy) as overall_economy,
                           SUM(bs.wickets) as total_wickets,
                           COUNT(DISTINCT bs.match_id) as matches_played,
                           AVG(bs.overs) as avg_overs_per_match
                    FROM bowling_scorecard bs
                    JOIN players p ON bs.bowler_id = p.player_id
                    JOIN matches m ON bs.match_id = m.match_id
                    WHERE m.format IN ('ODI', 'T20I')
                    GROUP BY p.name
                    HAVING COUNT(DISTINCT bs.match_id) >= 10
                           AND AVG(bs.overs) >= 2
                    ORDER BY overall_economy ASC;
                """
            },
            {
                "id": 19,
                "title": "Most consistent batsmen",
                "query": """
                    SELECT p.name,
                           AVG(bs.runs) as avg_runs,
                           STDDEV(bs.runs) as runs_std_dev,
                           COUNT(DISTINCT bs.match_id) as matches,
                           AVG(bs.balls) as avg_balls_faced
                    FROM batting_scorecard bs
                    JOIN players p ON bs.player_id = p.player_id
                    JOIN matches m ON bs.match_id = m.match_id
                    WHERE bs.balls >= 10
                    AND EXTRACT(YEAR FROM m.match_date) >= 2022
                    GROUP BY p.name
                    HAVING COUNT(*) >= 1
                    ORDER BY runs_std_dev ASC;
                """
            },
            {
                "id": 20,
                "title": "Player format statistics",
                "query": """
                    SELECT p.name,
                           COUNT(CASE WHEN ps.format = 'Test' THEN 1 END) as test_matches,
                           MAX(CASE WHEN ps.format = 'Test' THEN ps.average END) as test_avg,
                           COUNT(CASE WHEN ps.format = 'ODI' THEN 1 END) as odi_matches,
                           MAX(CASE WHEN ps.format = 'ODI' THEN ps.average END) as odi_avg,
                           COUNT(CASE WHEN ps.format = 'T20I' THEN 1 END) as t20i_matches,
                           MAX(CASE WHEN ps.format = 'T20I' THEN ps.average END) as t20i_avg
                    FROM player_stats ps
                    JOIN players p ON ps.player_id = p.player_id
                    GROUP BY p.name
                    HAVING SUM(ps.matches_played) >= 20
                    ORDER BY p.name;
                """
            },
            {
                "id": 21,
                "title": "Player performance ranking system",
                "query": """
                    SELECT p.name, ps.format,
                           ROUND((ps.runs * 0.01) + (ps.average * 0.5) + (ps.strike_rate * 0.3), 2) as batting_points,
                           ROUND((ps.wickets * 2) + ((50 - ps.bowling_average) * 0.5) + ((6 - ps.economy) * 2), 2) as bowling_points,
                           ROUND((ps.catches * 1) + (ps.stumpings * 2), 2) as fielding_points,
                           ROUND((ps.runs * 0.01) + (ps.average * 0.5) + (ps.strike_rate * 0.3)
                                 + (ps.wickets * 2) + ((50 - COALESCE(ps.bowling_average, 0)) * 0.5)
                                 + ((6 - COALESCE(ps.economy, 0)) * 2) + (ps.catches * 1), 2) as total_score
                    FROM player_stats ps
                    JOIN players p ON ps.player_id = p.player_id
                    WHERE ps.format IN ('Test', 'ODI', 'T20I')
                    ORDER BY ps.format, total_score DESC;
                """
            },
            {
                "id": 22,
                "title": "Head-to-head team analysis",
                "query": """
                    SELECT t1.team_name as team1, t2.team_name as team2,
                           COUNT(*) as total_matches,
                           SUM(CASE WHEN m.winner_team_id = t1.team_id THEN 1 ELSE 0 END) as team1_wins,
                           SUM(CASE WHEN m.winner_team_id = t2.team_id THEN 1 ELSE 0 END) as team2_wins,
                           ROUND(100.0 * SUM(CASE WHEN m.winner_team_id = t1.team_id THEN 1 ELSE 0 END) / COUNT(*), 2) as team1_win_percentage
                    FROM matches m
                    JOIN teams t1 ON m.team1_id = t1.team_id
                    JOIN teams t2 ON m.team2_id = t2.team_id
                    WHERE m.status = 'completed'
                    GROUP BY t1.team_name, t2.team_name
                    HAVING COUNT(*) >= 5
                    ORDER BY team1_win_percentage DESC;
                """
            },
            {
                "id": 23,
                "title": "Recent player form and momentum",
                "query": """
                    SELECT p.name,
                           (SELECT AVG(runs) FROM batting_scorecard WHERE player_id = p.player_id
                            ORDER BY match_id DESC LIMIT 5) as last_5_avg,
                           (SELECT AVG(runs) FROM batting_scorecard WHERE player_id = p.player_id
                            ORDER BY match_id DESC LIMIT 10) as last_10_avg,
                           (SELECT COUNT(*) FROM batting_scorecard WHERE player_id = p.player_id
                            AND runs >= 50 ORDER BY match_id DESC LIMIT 10) as scores_above_50,
                           CASE
                               WHEN (SELECT AVG(runs) FROM batting_scorecard WHERE player_id = p.player_id
                                    ORDER BY match_id DESC LIMIT 5) > 50 THEN 'Excellent Form'
                               WHEN (SELECT AVG(runs) FROM batting_scorecard WHERE player_id = p.player_id
                                    ORDER BY match_id DESC LIMIT 5) > 40 THEN 'Good Form'
                               WHEN (SELECT AVG(runs) FROM batting_scorecard WHERE player_id = p.player_id
                                    ORDER BY match_id DESC LIMIT 5) > 25 THEN 'Average Form'
                               ELSE 'Poor Form'
                           END as form_status
                    FROM players p
                    WHERE EXISTS (SELECT 1 FROM batting_scorecard bs WHERE bs.player_id = p.player_id);
                """
            },
            {
                "id": 24,
                "title": "Successful batting partnerships",
                "query": """
                    SELECT p1.name as player1, p2.name as player2,
                           COUNT(*) as total_partnerships,
                           AVG(pr.partnership_runs) as avg_partnership_runs,
                           SUM(CASE WHEN pr.partnership_runs >= 50 THEN 1 ELSE 0 END) as good_partnerships,
                           MAX(pr.partnership_runs) as highest_partnership,
                           ROUND(100.0 * SUM(CASE WHEN pr.partnership_runs >= 50 THEN 1 ELSE 0 END) / COUNT(*), 2) as success_rate
                    FROM partnerships pr
                    JOIN players p1 ON pr.player1_id = p1.player_id
                    JOIN players p2 ON pr.player2_id = p2.player_id
                    WHERE ABS(pr.batting_position_p1 - pr.batting_position_p2) = 1
                    GROUP BY p1.name, p2.name
                    HAVING COUNT(*) >= 5
                    ORDER BY success_rate DESC;
                """
            },
            {
                "id": 25,
                "title": "Player performance evolution over time",
                "query": """
                    SELECT p.name,
                           (EXTRACT(YEAR FROM m.match_date)::TEXT || '-Q' || CEIL(EXTRACT(MONTH FROM m.match_date)/3.0)::TEXT) as quarter,
                           COUNT(DISTINCT bs.match_id) as matches,
                           AVG(bs.runs) as avg_runs,
                           AVG(bs.strike_rate) as avg_strike_rate,
                           CASE
                               WHEN LAG(AVG(bs.runs)) OVER (PARTITION BY p.name ORDER BY m.match_date) IS NULL THEN 'Starting'
                               WHEN AVG(bs.runs) > LAG(AVG(bs.runs)) OVER (PARTITION BY p.name ORDER BY m.match_date) THEN 'Improving'
                               WHEN AVG(bs.runs) < LAG(AVG(bs.runs)) OVER (PARTITION BY p.name ORDER BY m.match_date) THEN 'Declining'
                               ELSE 'Stable'
                           END as performance_trend
                    FROM batting_scorecard bs
                    JOIN players p ON bs.player_id = p.player_id
                    JOIN matches m ON bs.match_id = m.match_id
                    GROUP BY p.name,
                             (EXTRACT(YEAR FROM m.match_date)::TEXT || '-Q' || CEIL(EXTRACT(MONTH FROM m.match_date)/3.0)::TEXT),
                             m.match_date
                    HAVING COUNT(DISTINCT bs.match_id) >= 3
                    ORDER BY p.name, quarter;
                """
            }
        ]
    }

def get_query_by_id(query_id):
    all_queries = get_all_queries()
    for level in all_queries.values():
        for query in level:
            if query["id"] == query_id:
                return query
    return None

def execute_sql_query(query_text):
    try:
        result = execute_query(query_text)
        return result, None
    except Exception as e:
        return None, str(e)

def format_results(df):
    if df is None or len(df) == 0:
        return None
    return df
