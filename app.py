import streamlit as st

from utils.db_connection import test_connection
from utils.cricbuzz_api import api_ready


st.set_page_config(page_title="Cricbuzz LiveStats", page_icon="🏏", layout="wide")

st.markdown(
    """
    <style>
    .stApp { background: #f4f7f4; }
    div[data-testid="stSidebar"] { background: #0b5d1e; }
    div[data-testid="stSidebar"] * { color: white; }
    .metric-card {
        background: white;
        border-left: 5px solid #0b8f34;
        padding: 18px;
        border-radius: 8px;
        box-shadow: 0 1px 6px rgba(0,0,0,.08);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Cricbuzz LiveStats")
st.subheader("Real-time cricket insights, Cricbuzz API data, and Supabase SQL analytics")

st.write(
    """
    Use the sidebar to open the Home Dashboard, Live Match Center, Top Player
    Statistics, SQL Analytics Engine, and CRUD Operations.
    """
)

st.markdown(
    """
    ### Pages
    - **Home**: Project overview
    - **Live Matches**: Cricbuzz API live match data
    - **Top Stats**: Batting and bowling rankings
    - **SQL Queries**: Query interface for Supabase/PostgreSQL analytics
    - **CRUD Operations**: Add, view, update, and delete player records
    """
)

api_ok, api_message = api_ready()
db_ok, db_message = test_connection()

col1, col2 = st.columns(2)
with col1:
    st.success(api_message) if api_ok else st.warning(api_message)
with col2:
    st.success(db_message) if db_ok else st.warning(db_message)

st.info("Start with `Home` for project status and navigation.")
