# Cricbuzz LiveStats: Real-Time Cricket Insights & SQL-Based Analytics

A comprehensive cricket analytics dashboard built with Streamlit that integrates live data from the Cricbuzz API with a SQL database for interactive analysis. Perfect for sports analytics, fantasy cricket, and cricket data science learning.

## 🏆 Project Overview

**Cricbuzz LiveStats** delivers:
- ⚡ **Real-time match updates** via Cricbuzz RapidAPI
- 📊 **Detailed player statistics** and leaderboards
- 🗄️ **SQL-driven analytics** with 25 comprehensive queries (Beginner to Advanced)
- 🔧 **Full CRUD operations** for data management
- 📈 **Interactive visualizations** and performance tracking

## 🎯 Business Use Cases

1. **Sports Media & Broadcasting** – Real-time commentary, player analysis, match predictions
2. **Fantasy Cricket Platforms** – Player form tracking, head-to-head stats, score updates
3. **Cricket Analytics Firms** – Statistical modeling, performance trends, team evaluation
4. **Educational Institutions** – Database operations, SQL practice, API integration learning
5. **Sports Betting & Prediction** – Historical analysis, form tracking, venue insights

## 📁 Folder Structure

```
cricbuzz_livestats/
├── app.py                          # Main Streamlit entry point
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── .env                           # Environment variables (API keys, DB URLs)
├── .env.example                   # Template for .env
├── pages/
│   ├── home.py                    # Project overview & system status
│   ├── live_matches.py            # Real-time matches from API
│   ├── top_stats.py               # Batting/bowling leaders
│   ├── sql_queries.py             # 25 SQL analytics queries
│   └── crud_operations.py         # Create, Read, Update, Delete players
├── utils/
│   ├── cricbuzz_api.py            # Cricbuzz API integration
│   ├── db_connection.py           # Supabase/PostgreSQL connector
│   ├── sql_analytics.py           # 25 predefined SQL queries
│   ├── rapidapi_snippets.py       # Notebook snippet parser
│   └── sql_questions.py           # Query question definitions
├── database/
│   └── supabase_setup.sql         # Complete database schema & sample data
└── notebooks/
    └── data_fetching.ipynb        # 50+ Cricbuzz API request examples
```

## ⚙️ Technology Stack

- **Frontend:** Streamlit (Python web framework)
- **Backend:** PostgreSQL/Supabase (Cloud database)
- **APIs:** Cricbuzz RapidAPI (50+ cricket endpoints)
- **Data Processing:** pandas, requests, psycopg2
- **Language:** Python 3.9+

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.9 or higher
- pip package manager
- Supabase account (free tier available)
- Cricbuzz RapidAPI key

### 2. Installation

Clone and install dependencies:

```bash
cd CricBUZZ
pip install -r requirements.txt
```

### 3. Environment Setup

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Update `.env` with your credentials:

```env
# Cricbuzz RapidAPI
CRICBUZZ_API_KEY=your_api_key_here
CRICBUZZ_API_HOST=cricbuzz-cricket.p.rapidapi.com
CRICBUZZ_API_BASE_URL=https://cricbuzz-cricket.p.rapidapi.com

# Supabase
SUPABASE_URL=your_supabase_url
SUPABASE_PUBLISHABLE_KEY=your_publishable_key

# Optional: For advanced SQL queries
DATABASE_URL=postgresql://user:password@host:port/database
```

### 4. Database Setup

1. Go to your Supabase project dashboard
2. Open SQL Editor
3. Copy and run `database/supabase_setup.sql`

This creates:
- Players, Teams, Venues, Series tables
- Match & Performance statistics tables
- Batting/Bowling scorecards with partnerships
- Sample data (6 players, 4 teams, 6 test matches)

### 5. Run the Application

```bash
streamlit run app.py
```

Access at: `http://localhost:8501`

## 📖 Dashboard Pages

### 🏠 Home Dashboard
- Project overview and quick navigation
- System status (API & Database connectivity)
- Technology stack info
- Table record counts

### ⚡ Live Match Center
- Live, upcoming, and recent matches from Cricbuzz API
- Match scorecards (batting & bowling)
- Match information lookup by Match ID
- 50+ API endpoints tested directly in the UI

### 🏆 Top Player Statistics
- Batting leaders (most runs, highest average, best strike rate)
- Bowling leaders (most wickets, best economy)
- Rankings by format (Test, ODI, T20I)
- Interactive visualizations and charts

### 🗄️ SQL Analytics Engine
**25 Professional Cricket Analytics Queries:**

**Beginner (Q1-8):** SELECT, WHERE, GROUP BY, ORDER BY
- Q1: Players by country
- Q2: Recent matches
- Q3: Top run scorers
- Q4: Large stadiums
- Q5: Team wins
- Q6: Player roles
- Q7: Highest scores by format
- Q8: Series in 2024

**Intermediate (Q9-16):** JOINs, Subqueries, Aggregations
- Q9: All-rounders (1000+ runs, 50+ wickets)
- Q10: Last 20 completed matches
- Q11: Cross-format player comparison
- Q12: Home vs Away records
- Q13: Batting partnerships (100+ runs)
- Q14: Venue bowling analysis
- Q15: Close match performers
- Q16: Year-wise batting trends

**Advanced (Q17-25):** Window Functions, CTEs, Complex Analytics
- Q17: Toss advantage analysis
- Q18: Economical limited-over bowlers
- Q19: Consistent batsmen (low standard deviation)
- Q20: Format-wise statistics
- Q21: Player ranking score system
- Q22: Head-to-head team analysis
- Q23: Recent player form classification
- Q24: Successful batting partnerships
- Q25: Quarterly performance evolution

Execute any query with one click and see instant results!

### ⚙️ CRUD Operations
- **Create:** Add new players with stats
- **Read:** View all player records
- **Update:** Modify runs and wickets
- **Delete:** Remove player records

## 📊 Database Schema

### Core Tables
- **players** – Player info (name, country, role, style)
- **teams** – Team details
- **venues** – Stadium information (capacity, location)
- **series** – Tournament details
- **matches** – Match records with results

### Statistics Tables
- **player_stats** – Format-specific career stats
- **batting_scorecard** – Individual innings
- **bowling_scorecard** – Bowling performance per match
- **partnerships** – Batting pair combinations
- **team_results** – Home/away win tracking

## 🔌 API Integration

The `notebooks/data_fetching.ipynb` contains 50+ Cricbuzz API request examples:

**Matches:** live, upcoming, recent, info, scorecard, commentaries, overs
**Series:** list, archives, matches, squads, venues, points table, stats
**Teams:** list, schedules, results, players, stats
**Players:** trending, careers, stats (batting/bowling), search
**News:** articles, categories, topics, photos
**Stats:** ICC rankings, standings, records

Each notebook cell creates a UI tab for live API testing.

## 🛡️ Security Considerations

- API keys stored in `.env` (excluded from git)
- Row Level Security (RLS) enabled on all database tables
- Public read policy for demo data
- Restrict to authenticated users in production
- Database credentials never exposed in code

## 📚 SQL Learning Resources

The 25 SQL queries cover real-world cricket analytics scenarios:

- **Data Filtering:** WHERE, complex conditions
- **Aggregations:** GROUP BY, COUNT, SUM, AVG
- **Relationships:** INNER JOIN, LEFT JOIN, multiple joins
- **Subqueries:** Nested SELECT, filtering subqueries
- **Analytics:** Window functions, ranking, trends
- **Case Logic:** Conditional calculations
- **Time Series:** Quarterly/yearly analysis

Perfect for learning SQL with engaging cricket data!

## 🐛 Troubleshooting

**API key not working:**
- Verify `CRICBUZZ_API_KEY` in `.env`
- Check RapidAPI subscription is active
- Ensure `CRICBUZZ_API_HOST` is correct

**Database connection fails:**
- Run `database/supabase_setup.sql` in Supabase
- Verify `SUPABASE_URL` and key in `.env`
- Check network connectivity

**SQL queries return no results:**
- Ensure `DATABASE_URL` is set for advanced queries
- Sample data in `supabase_setup.sql` is minimal
- Custom queries work only with `DATABASE_URL`

## 📈 Performance Optimization Tips

- Add database indexes for frequently filtered columns
- Use pagination for large result sets
- Cache API responses for 5-10 minutes
- Optimize CTEs and window functions
- Use connection pooling for multiple queries

## 🎓 Learning Path

1. Start with **Home** page to understand the project
2. Explore **Live Matches** to see API integration
3. View **Top Stats** for visualization examples
4. Practice SQL with **Beginner queries** (Questions 1-8)
5. Graduate to **Intermediate queries** (Questions 9-16)
6. Master **Advanced queries** (Questions 17-25)
7. Use **CRUD Operations** for hands-on database practice

## 🤝 Contributing

To extend this project:
1. Add more API endpoints in `utils/cricbuzz_api.py`
2. Create custom SQL queries in `utils/sql_analytics.py`
3. Add new pages in `pages/` directory
4. Extend database schema as needed

## 📝 License

This project is for educational purposes.

## 🔗 Resources

- [Streamlit Docs](https://docs.streamlit.io/)
- [Supabase Docs](https://supabase.com/docs)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Cricbuzz RapidAPI](https://rapidapi.com/api-sports/api/cricbuzz-cricket)
- [SQL Tutorial](https://www.w3schools.com/sql/)
# cricBUZZ
