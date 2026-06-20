import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv

from utils.cricbuzz_api import (
    endpoint_catalog,
    flatten_matches,
    live_matches,
    match_info,
    scorecard,
    scorecard_tables,
)
from utils.rapidapi_snippets import fetch_snippet, load_notebook_snippets


load_dotenv()

st.title("Live Match Center")
st.caption("Real-time match listing, match information, scorecards, and notebook-driven API tabs.")

auto_refresh = st.toggle("Auto refresh every 30 seconds", value=False)
if auto_refresh:
    components.html("<script>setTimeout(() => window.parent.location.reload(), 30000)</script>", height=0)

top_left, top_right = st.columns([2, 1])

with top_left:
    st.subheader("Live Match Listing")
    try:
        live_payload = live_matches()
        matches_df = flatten_matches(live_payload)
        if matches_df.empty:
            st.info("No live matches returned by the API.")
        else:
            st.dataframe(matches_df, use_container_width=True, hide_index=True)
    except Exception as exc:
        matches_df = endpoint_catalog().head(0)
        st.warning(f"Live match API unavailable: {exc}")

with top_right:
    st.subheader("Match Lookup")
    match_id = st.text_input("Match ID", placeholder="Example: 41881")
    load_info = st.button("Load Match Details", type="primary")

if match_id and load_info:
    info_tab, batting_tab, bowling_tab, raw_tab = st.tabs(
        ["Match Information", "Batting Scorecard", "Bowling Scorecard", "Raw API"]
    )
    try:
        info_payload = match_info(match_id)
        scard_payload = scorecard(match_id)
        batting_df, bowling_df = scorecard_tables(scard_payload)

        with info_tab:
            header = info_payload.get("matchInfo") or info_payload.get("matchHeader") or info_payload
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Match ID", match_id)
            c2.metric("State", header.get("state", "NA") if isinstance(header, dict) else "NA")
            c3.metric("Status", header.get("status", "NA") if isinstance(header, dict) else "NA")
            c4.metric("Format", header.get("matchFormat", "NA") if isinstance(header, dict) else "NA")
            st.json(header, expanded=False)

        with batting_tab:
            if batting_df.empty:
                st.info("No batting scorecard rows found.")
            else:
                st.dataframe(batting_df, use_container_width=True, hide_index=True)

        with bowling_tab:
            if bowling_df.empty:
                st.info("No bowling scorecard rows found.")
            else:
                st.dataframe(bowling_df, use_container_width=True, hide_index=True)

        with raw_tab:
            st.json(scard_payload, expanded=False)
    except Exception as exc:
        st.error(f"Unable to load match details: {exc}")

st.divider()
st.subheader("RapidAPI Notebook Tabs")
st.caption("Each tab name comes from the first comment in a notebook code cell. Use the button inside a tab to run that cell's endpoint.")

snippets = load_notebook_snippets()
if not snippets:
    st.warning("No snippets found in `notebooks/data_fetching.ipynb`.")
else:
    tabs = st.tabs([snippet["title"].replace("GET ", "") for snippet in snippets])
    for tab, snippet in zip(tabs, snippets):
        with tab:
            st.markdown(f"**{snippet['comment']}**")
            st.caption(snippet["url"])
            show_code = st.checkbox("Show notebook code", key=f"code-{snippet['title']}")
            if show_code:
                st.code(snippet["code"], language="python")
            if st.button("Run this API request", key=f"run-{snippet['title']}", type="primary"):
                try:
                    st.json(fetch_snippet(snippet["url"]), expanded=False)
                except Exception as exc:
                    st.error(f"Request failed: {exc}")
