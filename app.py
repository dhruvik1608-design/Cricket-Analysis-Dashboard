import streamlit as st
import pandas as pd
import altair as alt
from services.api import get_live_matches, get_player_stats
from crud.player_crud import add_player, update_player, delete_player, fetch_players
from utils.d_connection import get_connection

st.set_page_config(
    page_title="🏏 Cricket Analytics Dashboard",
    layout="wide",
    page_icon="🏏"
)

st.markdown("""
<style>
body, .main {
    background-color: #f4f4f8;
    color: #1f2937;
    font-family: 'Segoe UI', sans-serif;
}

/* Sidebar gradient */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #3b82f6 0%, #60a5fa 100%);
    color: white;
    font-weight: bold;
    border-right: 2px solid #2563eb;
}

/* Titles */
h1 {
    color: #1e40af; 
    font-size: 45px; 
    font-weight: bold;
    text-align: center;
}
h2, h3 {
    color: #2563eb;
}

/* Buttons */
.stButton>button {
    background-color: #f59e0b;
    color: white;
    font-weight: bold;
    border-radius: 10px;
    padding: 10px 20px;
    font-size: 16px;
}
.stButton>button:hover {
    background-color: #d97706;
}

/* Card styling */
.css-1kyxreq {
    border-radius: 15px;
    padding: 15px;
    background-color: #ffffff;
    box-shadow: 2px 2px 15px rgba(0,0,0,0.1);
    margin-bottom: 15px;
}

/* Table headers */
.stDataFrame th {
    background-color: #3b82f6;
    color: white;
}
.stDataFrame td {
    background-color: #ffffff;
    color: #1f2937;
}

/* Team name luxury gradient */
.team-name {
    font-weight: bold;
    font-size: 18px;
    background: linear-gradient(90deg, #3b82f6, #f59e0b);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
</style>
""", unsafe_allow_html=True)

st.title("🏏 Cricket Analytics Dashboard")

menu = st.sidebar.selectbox("Navigation", ["Live Matches", "Player Stats", "Manage Players", "Player Charts", "SQL Console"])

if menu == "Live Matches":
    st.header("⚡ Real-Time Match Updates")
    data = get_live_matches()
    
    if data:
        for match in data.get("typeMatches", []):
            for series in match.get("seriesMatches", []):
                if "seriesAdWrapper" in series:
                    for match_info in series["seriesAdWrapper"]["matches"]:
                        match_data = match_info["matchInfo"]
                        team1 = match_data['team1']['teamName']
                        team2 = match_data['team2']['teamName']
                        score = match_data.get("status", "Score not available")
                        match_type = match_data.get("matchDesc", "")

                        st.markdown(f"""
                        <div style="
                            background: linear-gradient(135deg, #ffffff 0%, #f0f0f5 100%);
                            border-radius: 15px;
                            padding: 20px;
                            margin-bottom: 20px;
                            box-shadow: 0 8px 20px rgba(0,0,0,0.2);
                            transition: transform 0.3s;
                        ">
                            <div style="display:flex; align-items:center; justify-content: space-between;">
                                <div style="text-align:center;" class="team-name">
                                    {team1}
                                </div>
                                <div style="text-align:center;">
                                    <h4 style='color:#2563eb; margin:5px 0'>{match_type}</h4>
                                    <p style='color:#1f2937; font-weight:bold; font-size:16px;'>{score}</p>
                                </div>
                                <div style="text-align:center;" class="team-name">
                                    {team2}
                                </div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
    else:
        st.warning("No live matches available.")

elif menu == "Player Stats":
    st.header("📊 Player Statistics")
    player_name = st.text_input("Enter Player Name")
    if st.button("Fetch Stats"):
        stats = get_player_stats(player_name)
        if "error" in stats:
            st.warning(stats["error"])
        else:
            with st.container():
                col1, col2, col3 = st.columns(3)
                col1.metric("Runs 🏏", stats['runs'])
                col2.metric("Wickets 🎯", stats['wickets'])
                col3.metric("Team 🏟️", stats['team'])
                st.markdown(f"**Player Name:** {stats['name']}")
                st.markdown(f"**Role:** {stats['role']}")

elif menu == "Manage Players":
    st.header("🛠️ Player Management")
    choice = st.radio("Select Operation", ["Add", "Update", "Delete", "View"])

    if choice == "Add":
        with st.form("add_form"):
            name = st.text_input("Name")
            role = st.text_input("Role")
            team = st.text_input("Team")
            runs = st.number_input("Runs", min_value=0)
            wickets = st.number_input("Wickets", min_value=0)
            submit = st.form_submit_button("Add Player")
            if submit:
                add_player(name, role, team, runs, wickets)
                st.success(f"Player {name} added!")

    elif choice == "Update":
        players = fetch_players()
        if players:
            player_id = st.selectbox("Select Player", [p[0] for p in players])
            with st.form("update_form"):
                name = st.text_input("Name")
                role = st.text_input("Role")
                team = st.text_input("Team")
                runs = st.number_input("Runs", min_value=0)
                wickets = st.number_input("Wickets", min_value=0)
                submit = st.form_submit_button("Update Player")
                if submit:
                    update_player(player_id, name, role, team, runs, wickets)
                    st.success("Player updated successfully!")

    elif choice == "Delete":
        players = fetch_players()
        if players:
            player_id = st.selectbox("Select Player", [p[0] for p in players])
            if st.button("Delete Player"):
                delete_player(player_id)
                st.success("Player deleted!")

    elif choice == "View":
        players = fetch_players()
        df = pd.DataFrame(players, columns=["ID", "Name", "Role", "Team", "Runs", "Wickets"])
        st.dataframe(df, use_container_width=True)

elif menu == "Player Charts":
    st.header("📈 Player Statistics Charts")
    players = fetch_players()
    if players:
        df = pd.DataFrame(players, columns=["ID", "Name", "Role", "Team", "Runs", "Wickets"])

        st.subheader("🏏 Runs per Player")
        runs_chart = alt.Chart(df).mark_bar(
            cornerRadiusTopLeft=5,
            cornerRadiusTopRight=5,
            color='#3b82f6'
        ).encode(
            x=alt.X('Name', axis=alt.Axis(labelAngle=0)),
            y='Runs',
            tooltip=['Name', 'Runs']
        ).properties(width=700, height=400)
        st.altair_chart(runs_chart, use_container_width=True)

        st.subheader("🎯 Wickets per Player")
        wickets_chart = alt.Chart(df).mark_bar(
            cornerRadiusTopLeft=5,
            cornerRadiusTopRight=5,
            color='#f59e0b'
        ).encode(
            x=alt.X('Name', axis=alt.Axis(labelAngle=0)),
            y='Wickets',
            tooltip=['Name', 'Wickets']
        ).properties(width=700, height=400)
        st.altair_chart(wickets_chart, use_container_width=True)
    else:
        st.warning("No player data available.")

elif menu == "SQL Console":
    st.header("🔍 Run Custom SQL Queries")
    query = st.text_area("Enter SQL Query")
    if st.button("Run Query"):
        try:
            conn = get_connection()
            df = pd.read_sql_query(query, conn)
            st.dataframe(df, use_container_width=True)
            conn.close()
        except Exception as e:
            st.error(f"Error: {e}")
