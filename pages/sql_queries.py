import streamlit as st

from utils.db_connection import get_database_url, run_select_query, test_connection
from utils.sql_analytics import SQL_QUERIES


st.title("SQL Analytics Engine")
st.caption("25 predefined cricket analytics queries grouped by beginner, intermediate, and advanced levels.")

db_ok, db_message = test_connection()
st.success(db_message) if db_ok else st.warning(db_message)

if not get_database_url():
    st.info("Add Supabase PostgreSQL `DATABASE_URL` in `.env` to execute all SQL queries directly. The query catalog is still visible for your examiner.")

level = st.radio("Difficulty", list(SQL_QUERIES.keys()), horizontal=True)
query_title = st.selectbox("Analytics problem", list(SQL_QUERIES[level].keys()))
query = SQL_QUERIES[level][query_title]

left, right = st.columns([1.2, 1])

with left:
    st.subheader(query_title)
    if level == "Beginner":
        st.write("Focus: SELECT, WHERE, GROUP BY, ORDER BY.")
    elif level == "Intermediate":
        st.write("Focus: JOINs, subqueries, and aggregate analysis.")
    else:
        st.write("Focus: CTEs, window functions, ranking, and time-series analytics.")

    st.code(query, language="sql")

    if st.button("Run Selected Query", type="primary"):
        try:
            st.dataframe(run_select_query(query), use_container_width=True, hide_index=True)
        except Exception as exc:
            st.error(f"Query execution failed: {exc}")

with right:
    st.subheader("Query Groups")
    st.metric("Beginner Queries", len(SQL_QUERIES["Beginner"]))
    st.metric("Intermediate Queries", len(SQL_QUERIES["Intermediate"]))
    st.metric("Advanced Queries", len(SQL_QUERIES["Advanced"]))
    st.metric("Total Queries", sum(len(group) for group in SQL_QUERIES.values()))

st.divider()
st.subheader("Custom SQL")
custom_sql = st.text_area("Run a read-only SELECT query", height=140)
if st.button("Run Custom SQL"):
    if not custom_sql.strip().lower().startswith("select"):
        st.warning("Only SELECT statements are allowed from the app.")
    else:
        try:
            st.dataframe(run_select_query(custom_sql), use_container_width=True, hide_index=True)
        except Exception as exc:
            st.error(f"Custom query failed: {exc}")
