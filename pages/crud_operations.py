import streamlit as st

from utils.db_connection import delete_player, get_players, insert_player, setup_players_table, update_player


st.title("CRUD Operations")

try:
    setup_players_table()
except Exception as exc:
    st.error(exc)
    st.stop()

create_tab, read_tab, update_tab, delete_tab = st.tabs(["Create", "Read", "Update", "Delete"])

with create_tab:
    with st.form("create_player"):
        name = st.text_input("Player name")
        country = st.text_input("Country")
        role = st.selectbox("Role", ["Batsman", "Bowler", "All-rounder", "Wicket-keeper"])
        runs = st.number_input("Runs", min_value=0, step=1)
        wickets = st.number_input("Wickets", min_value=0, step=1)
        submitted = st.form_submit_button("Add Player", type="primary")

    if submitted:
        insert_player(name, country, role, int(runs), int(wickets))
        st.success("Player added.")

with read_tab:
    st.dataframe(get_players(), use_container_width=True)

with update_tab:
    players = get_players()
    if players.empty:
        st.info("No players found.")
    else:
        player_id = st.selectbox("Select player", players["id"].tolist())
        new_runs = st.number_input("New runs", min_value=0, step=1)
        new_wickets = st.number_input("New wickets", min_value=0, step=1)
        if st.button("Update Player", type="primary"):
            update_player(int(player_id), int(new_runs), int(new_wickets))
            st.success("Player updated.")

with delete_tab:
    players = get_players()
    if players.empty:
        st.info("No players found.")
    else:
        player_id = st.selectbox("Select player to delete", players["id"].tolist(), key="delete_id")
        if st.button("Delete Player"):
            delete_player(int(player_id))
            st.success("Player deleted.")
