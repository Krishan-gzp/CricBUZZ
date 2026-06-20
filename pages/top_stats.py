import pandas as pd
import streamlit as st
from dotenv import load_dotenv

from utils.cricbuzz_api import flatten_rankings, rankings


load_dotenv()

st.title("Top Player Statistics")
st.caption("Batting and bowling leaders with analytics views and charts.")


def fallback_stats() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {"Player": "Virat Kohli", "Country": "India", "Runs": 13848, "Average": 58.7, "Strike Rate": 93.6, "Wickets": 5, "Economy": 6.2},
            {"Player": "Rohit Sharma", "Country": "India", "Runs": 10709, "Average": 49.1, "Strike Rate": 92.0, "Wickets": 9, "Economy": 5.3},
            {"Player": "Joe Root", "Country": "England", "Runs": 12402, "Average": 50.1, "Strike Rate": 56.8, "Wickets": 69, "Economy": 3.5},
            {"Player": "Ravindra Jadeja", "Country": "India", "Runs": 2756, "Average": 32.4, "Strike Rate": 85.4, "Wickets": 220, "Economy": 4.9},
            {"Player": "Pat Cummins", "Country": "Australia", "Runs": 492, "Average": 12.6, "Strike Rate": 75.1, "Wickets": 141, "Economy": 5.3},
            {"Player": "Trent Boult", "Country": "New Zealand", "Runs": 198, "Average": 9.9, "Strike Rate": 72.4, "Wickets": 211, "Economy": 4.9},
        ]
    )


format_type = st.selectbox("Format", ["test", "odi", "t20"], index=1)

batting_tab, bowling_tab, charts_tab = st.tabs(["Batting Analytics", "Bowling Analytics", "Visualizations"])

with batting_tab:
    st.subheader("Batting Leaders")
    category = st.selectbox("Batting category", ["batsmen", "allrounders"], key="bat-cat")
    if st.button("Load Batting Rankings", type="primary"):
        try:
            df = flatten_rankings(rankings(category, format_type))
            if df.empty:
                st.info("API returned no ranking rows.")
            else:
                st.dataframe(df, use_container_width=True, hide_index=True)
        except Exception as exc:
            st.warning(f"API unavailable, showing demo analytics: {exc}")
            demo = fallback_stats().sort_values("Runs", ascending=False)
            st.dataframe(demo[["Player", "Country", "Runs", "Average", "Strike Rate"]], use_container_width=True, hide_index=True)

    st.markdown("**Tracked metrics:** Most Runs, Highest Score, Best Average, Best Strike Rate, Most Centuries, Most Fifties.")

with bowling_tab:
    st.subheader("Bowling Leaders")
    if st.button("Load Bowling Rankings", type="primary"):
        try:
            df = flatten_rankings(rankings("bowlers", format_type))
            if df.empty:
                st.info("API returned no ranking rows.")
            else:
                st.dataframe(df, use_container_width=True, hide_index=True)
        except Exception as exc:
            st.warning(f"API unavailable, showing demo analytics: {exc}")
            demo = fallback_stats().sort_values("Wickets", ascending=False)
            st.dataframe(demo[["Player", "Country", "Wickets", "Economy"]], use_container_width=True, hide_index=True)

    st.markdown("**Tracked metrics:** Most Wickets, Best Economy, Best Bowling Figure, Best Average, Most Five-Wicket Hauls.")

with charts_tab:
    st.subheader("Player Analytics Visualizations")
    demo = fallback_stats()
    col1, col2 = st.columns(2)
    with col1:
        st.write("Top Run Scorers")
        st.bar_chart(demo.set_index("Player")["Runs"])
        st.write("Batting Average Comparison")
        st.bar_chart(demo.set_index("Player")["Average"])
    with col2:
        st.write("Top Wicket Takers")
        st.bar_chart(demo.set_index("Player")["Wickets"])
        st.write("Strike Rate Analysis")
        st.bar_chart(demo.set_index("Player")["Strike Rate"])
