-- Players table
CREATE TABLE IF NOT EXISTS players (
    id BIGSERIAL PRIMARY KEY,
    player_id INT UNIQUE,
    name TEXT NOT NULL,
    country TEXT NOT NULL,
    role TEXT NOT NULL,
    batting_style TEXT,
    bowling_style TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Teams table
CREATE TABLE IF NOT EXISTS teams (
    id BIGSERIAL PRIMARY KEY,
    team_id INT UNIQUE,
    team_name TEXT NOT NULL UNIQUE,
    country TEXT NOT NULL
);

-- Venues table
CREATE TABLE IF NOT EXISTS venues (
    id BIGSERIAL PRIMARY KEY,
    venue_id INT UNIQUE,
    venue_name TEXT NOT NULL,
    city TEXT NOT NULL,
    country TEXT NOT NULL,
    capacity INTEGER DEFAULT 0
);

-- Series table
CREATE TABLE IF NOT EXISTS series (
    id BIGSERIAL PRIMARY KEY,
    series_id INT UNIQUE,
    series_name TEXT NOT NULL,
    host_country TEXT NOT NULL,
    match_type TEXT NOT NULL,
    start_date DATE NOT NULL,
    total_matches INTEGER DEFAULT 0
);

-- Matches table (comprehensive for all queries)
CREATE TABLE IF NOT EXISTS matches (
    id BIGSERIAL PRIMARY KEY,
    match_id INT UNIQUE,
    match_description TEXT NOT NULL,
    match_date DATE NOT NULL,
    format TEXT NOT NULL,
    team1_id INT REFERENCES teams(team_id),
    team2_id INT REFERENCES teams(team_id),
    venue_id INT REFERENCES venues(venue_id),
    status TEXT,
    winner_team_id INT REFERENCES teams(team_id),
    victory_margin INTEGER DEFAULT 0,
    victory_type TEXT,
    toss_winner_team_id INT REFERENCES teams(team_id),
    toss_decision TEXT
);

-- Player stats by format
CREATE TABLE IF NOT EXISTS player_stats (
    id BIGSERIAL PRIMARY KEY,
    player_id INT REFERENCES players(player_id),
    format TEXT NOT NULL,
    matches_played INTEGER DEFAULT 0,
    runs INTEGER DEFAULT 0,
    highest_score INTEGER DEFAULT 0,
    average NUMERIC DEFAULT 0,
    strike_rate NUMERIC DEFAULT 0,
    centuries INTEGER DEFAULT 0,
    fifties INTEGER DEFAULT 0,
    wickets INTEGER DEFAULT 0,
    bowling_average NUMERIC DEFAULT 0,
    economy NUMERIC DEFAULT 0,
    catches INTEGER DEFAULT 0,
    stumpings INTEGER DEFAULT 0
);

-- Batting scorecard (for individual innings)
CREATE TABLE IF NOT EXISTS batting_scorecard (
    id BIGSERIAL PRIMARY KEY,
    match_id INT REFERENCES matches(match_id),
    player_id INT REFERENCES players(player_id),
    innings INTEGER,
    batting_position INTEGER,
    runs INTEGER DEFAULT 0,
    balls INTEGER DEFAULT 0,
    fours INTEGER DEFAULT 0,
    sixes INTEGER DEFAULT 0,
    strike_rate NUMERIC DEFAULT 0,
    dismissed_by TEXT,
    dismissal_type TEXT
);

-- Bowling scorecard (for individual matches)
CREATE TABLE IF NOT EXISTS bowling_scorecard (
    id BIGSERIAL PRIMARY KEY,
    match_id INT REFERENCES matches(match_id),
    bowler_id INT REFERENCES players(player_id),
    venue_id INT REFERENCES venues(venue_id),
    overs NUMERIC DEFAULT 0,
    maidens INTEGER DEFAULT 0,
    runs_conceded INTEGER DEFAULT 0,
    wickets INTEGER DEFAULT 0,
    economy NUMERIC DEFAULT 0
);

-- Partnerships (for batting partnerships)
CREATE TABLE IF NOT EXISTS partnerships (
    id BIGSERIAL PRIMARY KEY,
    match_id INT REFERENCES matches(match_id),
    player1_id INT REFERENCES players(player_id),
    player2_id INT REFERENCES players(player_id),
    partnership_runs INTEGER DEFAULT 0,
    innings INTEGER DEFAULT 1,
    batting_position_p1 INTEGER,
    batting_position_p2 INTEGER
);

-- Team results (for home/away analysis)
CREATE TABLE IF NOT EXISTS team_results (
    id BIGSERIAL PRIMARY KEY,
    match_id INT REFERENCES matches(match_id),
    team_id INT REFERENCES teams(team_id),
    condition TEXT NOT NULL,
    result TEXT NOT NULL
);

-- Insert sample teams
INSERT INTO teams (team_id, team_name, country) VALUES
(1, 'India', 'India'),
(2, 'Australia', 'Australia'),
(3, 'England', 'England'),
(4, 'New Zealand', 'New Zealand'),
(5, 'Pakistan', 'Pakistan'),
(6, 'South Africa', 'South Africa'),
(7, 'West Indies', 'West Indies'),
(8, 'Sri Lanka', 'Sri Lanka')
ON CONFLICT DO NOTHING;

-- Insert sample venues
INSERT INTO venues (venue_id, venue_name, city, country, capacity) VALUES
(1, 'Narendra Modi Stadium', 'Ahmedabad', 'India', 132000),
(2, 'Melbourne Cricket Ground', 'Melbourne', 'Australia', 100024),
(3, 'Lord''s', 'London', 'England', 31000),
(4, 'Eden Park', 'Auckland', 'New Zealand', 50000),
(5, 'Arun Jaitley Stadium', 'Delhi', 'India', 41820),
(6, 'Wankhede Stadium', 'Mumbai', 'India', 33108),
(7, 'M.A. Chidambaram Stadium', 'Chennai', 'India', 50000),
(8, 'Eden Gardens', 'Kolkata', 'India', 66349),
(9, 'Optus Stadium', 'Perth', 'Australia', 60000),
(10, 'Sydney Cricket Ground', 'Sydney', 'Australia', 48000)
ON CONFLICT DO NOTHING;

-- Insert sample players
INSERT INTO players (player_id, name, country, role, batting_style, bowling_style) VALUES
(1, 'Virat Kohli', 'India', 'Batsman', 'Right-hand', NULL),
(2, 'Rohit Sharma', 'India', 'Batsman', 'Right-hand', NULL),
(3, 'Ravindra Jadeja', 'India', 'All-rounder', 'Left-hand', 'Left-arm'),
(4, 'Jasprit Bumrah', 'India', 'Bowler', NULL, 'Right-arm'),
(5, 'Steve Smith', 'Australia', 'Batsman', 'Right-hand', NULL),
(6, 'Ben Stokes', 'England', 'All-rounder', 'Left-hand', 'Right-arm'),
(7, 'Pat Cummins', 'Australia', 'Bowler', NULL, 'Right-arm'),
(8, 'Babar Azam', 'Pakistan', 'Batsman', 'Right-hand', NULL),
(9, 'Kane Williamson', 'New Zealand', 'Batsman', 'Right-hand', NULL),
(10, 'Rashid Khan', 'Afghanistan', 'All-rounder', 'Right-hand', 'Right-arm')
ON CONFLICT DO NOTHING;

-- Insert sample series
INSERT INTO series (series_id, series_name, host_country, match_type, start_date, total_matches) VALUES
(1, 'India vs Australia ODI Series 2024', 'India', 'ODI', '2024-03-01', 3),
(2, 'England Tour of India 2024', 'India', 'Test', '2024-01-20', 5),
(3, 'ICC T20 World Cup 2024', 'USA', 'T20I', '2024-06-01', 55)
ON CONFLICT DO NOTHING;

-- Insert sample matches
INSERT INTO matches (match_id, match_description, match_date, format, team1_id, team2_id, venue_id, status, winner_team_id, victory_margin, victory_type, toss_winner_team_id, toss_decision) VALUES
(1, 'India vs Australia, 1st ODI', '2024-03-05', 'ODI', 1, 2, 1, 'completed', 1, 42, 'runs', 2, 'bowl'),
(2, 'India vs Australia, 2nd ODI', '2024-03-09', 'ODI', 1, 2, 1, 'completed', 2, 4, 'wickets', 1, 'bat'),
(3, 'India vs England, 1st Test', '2024-01-25', 'Test', 1, 3, 3, 'completed', 3, 28, 'runs', 3, 'bat'),
(4, 'India vs New Zealand, T20I', '2024-06-15', 'T20I', 1, 4, 5, 'completed', 1, 18, 'runs', 4, 'bowl'),
(5, 'Australia vs England, ODI', '2024-03-20', 'ODI', 2, 3, 2, 'completed', 2, 35, 'runs', 3, 'bat'),
(6, 'India vs Pakistan, T20I', '2024-06-10', 'T20I', 1, 5, 5, 'completed', 1, 6, 'wickets', 5, 'bowl')
ON CONFLICT DO NOTHING;

-- Insert sample player stats
INSERT INTO player_stats (player_id, format, matches_played, runs, highest_score, average, strike_rate, centuries, fifties, wickets, bowling_average, economy, catches, stumpings) VALUES
(1, 'ODI', 250, 13848, 183, 58.7, 93.6, 50, 72, 5, 100.0, 6.2, 120, 0),
(1, 'Test', 110, 9000, 254, 52.3, 56.2, 32, 45, 0, NULL, NULL, 85, 0),
(1, 'T20I', 120, 4200, 122, 42.0, 143.2, 0, 28, 2, 150.0, 7.5, 60, 0),
(2, 'ODI', 240, 10709, 264, 49.1, 92.0, 31, 55, 9, 110.0, 5.3, 95, 0),
(2, 'Test', 65, 3920, 161, 45.0, 54.0, 10, 22, 3, 120.0, 3.8, 45, 0),
(3, 'ODI', 200, 2756, 143, 32.4, 85.4, 0, 13, 220, 35.2, 4.9, 150, 0),
(3, 'Test', 95, 3000, 158, 35.2, 62.3, 2, 18, 198, 32.5, 3.1, 98, 5),
(4, 'ODI', 100, 91, 34, 7.0, 57.2, 0, 0, 149, 22.5, 4.6, 45, 0),
(4, 'Test', 32, 200, 47, 6.2, 38.5, 0, 0, 108, 21.5, 3.2, 18, 0),
(5, 'Test', 85, 9685, 239, 57.0, 53.5, 32, 41, 19, 60.0, 3.2, 120, 0)
ON CONFLICT DO NOTHING;

-- Insert sample batting scorecards
INSERT INTO batting_scorecard (match_id, player_id, innings, batting_position, runs, balls, fours, sixes, strike_rate, dismissed_by, dismissal_type) VALUES
(1, 1, 1, 3, 92, 84, 9, 1, 109.5, 'Pat Cummins', 'caught'),
(1, 2, 1, 1, 78, 65, 8, 3, 120.0, 'Mitchell Starc', 'bowled'),
(2, 5, 2, 3, 88, 81, 7, 2, 108.6, 'Jasprit Bumrah', 'caught'),
(3, 1, 1, 4, 66, 91, 7, 1, 72.5, 'Ben Stokes', 'bowled'),
(4, 1, 1, 2, 102, 65, 12, 2, 156.9, NULL, 'not out'),
(5, 5, 2, 4, 73, 58, 8, 1, 125.8, 'Ben Stokes', 'caught'),
(6, 2, 1, 1, 45, 32, 5, 1, 140.6, 'Shadab Khan', 'caught')
ON CONFLICT DO NOTHING;

-- Insert sample bowling scorecards
INSERT INTO bowling_scorecard (match_id, bowler_id, venue_id, overs, maidens, runs_conceded, wickets, economy) VALUES
(1, 4, 1, 10, 1, 38, 4, 3.8),
(1, 3, 1, 10, 0, 45, 2, 4.5),
(2, 7, 1, 10, 2, 42, 3, 4.2),
(3, 6, 3, 18, 3, 53, 2, 2.9),
(4, 4, 5, 4, 0, 28, 2, 7.0),
(6, 10, 5, 4, 0, 35, 2, 8.75)
ON CONFLICT DO NOTHING;

-- Insert sample partnerships
INSERT INTO partnerships (match_id, player1_id, player2_id, partnership_runs, innings, batting_position_p1, batting_position_p2) VALUES
(1, 2, 1, 170, 1, 1, 3),
(3, 1, 9, 123, 1, 4, 5),
(4, 2, 1, 180, 1, 1, 2)
ON CONFLICT DO NOTHING;

-- Insert sample team results
INSERT INTO team_results (match_id, team_id, condition, result) VALUES
(1, 1, 'Home', 'Win'),
(1, 2, 'Away', 'Loss'),
(2, 2, 'Away', 'Win'),
(2, 1, 'Home', 'Loss'),
(3, 3, 'Away', 'Win'),
(3, 1, 'Home', 'Loss'),
(4, 1, 'Home', 'Win'),
(4, 4, 'Away', 'Loss'),
(5, 2, 'Away', 'Win'),
(5, 3, 'Home', 'Loss'),
(6, 1, 'Home', 'Win'),
(6, 5, 'Away', 'Loss')
ON CONFLICT DO NOTHING;

-- Enable RLS
ALTER TABLE players ENABLE ROW LEVEL SECURITY;
ALTER TABLE teams ENABLE ROW LEVEL SECURITY;
ALTER TABLE venues ENABLE ROW LEVEL SECURITY;
ALTER TABLE series ENABLE ROW LEVEL SECURITY;
ALTER TABLE matches ENABLE ROW LEVEL SECURITY;
ALTER TABLE player_stats ENABLE ROW LEVEL SECURITY;
ALTER TABLE batting_scorecard ENABLE ROW LEVEL SECURITY;
ALTER TABLE bowling_scorecard ENABLE ROW LEVEL SECURITY;
ALTER TABLE partnerships ENABLE ROW LEVEL SECURITY;
ALTER TABLE team_results ENABLE ROW LEVEL SECURITY;

-- Create policies for public access
DO $$
DECLARE
    table_name text;
BEGIN
    FOREACH table_name IN ARRAY ARRAY['players','teams','venues','series','matches','player_stats','batting_scorecard','bowling_scorecard','partnerships','team_results']
    LOOP
        EXECUTE format('DROP POLICY IF EXISTS "public read %I" ON %I', table_name, table_name);
        EXECUTE format('CREATE POLICY "public read %I" ON %I FOR SELECT TO anon USING (true)', table_name, table_name);
    END LOOP;
END $$;

-- Insert policies for write access
DROP POLICY IF EXISTS "public insert players" ON players;
CREATE POLICY "public insert players" ON players FOR INSERT TO anon WITH CHECK (true);
DROP POLICY IF EXISTS "public update players" ON players;
CREATE POLICY "public update players" ON players FOR UPDATE TO anon USING (true) WITH CHECK (true);
DROP POLICY IF EXISTS "public delete players" ON players;
CREATE POLICY "public delete players" ON players FOR DELETE TO anon USING (true);
