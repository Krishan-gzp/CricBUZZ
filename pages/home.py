import streamlit as st

from utils.cricbuzz_api import api_ready, endpoint_catalog
from utils.db_connection import count_table, test_connection


st.title("Home Dashboard")
st.caption("Project overview, navigation center, system status, and documentation.")

api_ok, api_message = api_ready()
db_ok, db_message = test_connection()

metric_cols = st.columns(5)
stats = [
    ("Total Players", count_table("players")),
    ("Total Matches", count_table("matches")),
    ("Total Teams", count_table("teams")),
    ("Active Series", count_table("series")),
    ("API Tabs", len(endpoint_catalog())),
]
for col, (label, value) in zip(metric_cols, stats):
    col.metric(label, value)

left, right = st.columns([1.5, 1])

with left:
    st.subheader("Project Introduction")
    st.write(
        """
        Cricbuzz LiveStats is a Streamlit cricket analytics platform that combines
        Cricbuzz RapidAPI endpoints, Supabase tables, SQL analytics, and CRUD
        screens for a complete project demonstration.
        """
    )

    st.subheader("Navigation")
    st.markdown(
        """
        - **Live Match Center**: live, upcoming, recent matches and scorecards
        - **Top Player Statistics**: batting and bowling leaderboards with charts
        - **SQL Analytics Engine**: 25 predefined cricket SQL problems
        - **CRUD Operations**: manage Supabase player records
        """
    )

with right:
    st.subheader("System Status")
    st.success(api_message) if api_ok else st.warning(api_message)
    st.success(db_message) if db_ok else st.warning(db_message)
    if not db_ok:
        st.info("Run `database/supabase_setup.sql` in Supabase SQL Editor to create the live demo database.")

    st.subheader("Technology Stack")
    st.write("Python, Streamlit, pandas, requests, RapidAPI, Supabase, PostgreSQL, SQL")

st.subheader("Folder Structure")
st.code(
    """
cricbuzz_livestats/
├── app.py
├── requirements.txt
├── README.md
├── pages/
│   ├── home.py
│   ├── live_matches.py
│   ├── top_stats.py
│   ├── sql_queries.py
│   └── crud_operations.py
├── utils/
│   ├── cricbuzz_api.py
│   ├── db_connection.py
│   ├── rapidapi_snippets.py
│   └── sql_analytics.py
├── database/
│   └── supabase_setup.sql
└── notebooks/
    └── data_fetching.ipynb
    """,
    language="text",
)

st.subheader("Notebook API Tabs")
st.dataframe(endpoint_catalog(), use_container_width=True, hide_index=True)
