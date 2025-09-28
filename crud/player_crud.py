from utils.d_connection import get_connection

def add_player(name, role, team, runs=0, wickets=0):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO players (name, role, team, runs, wickets) VALUES (?, ?, ?, ?, ?)",
                (name, role, team, runs, wickets))
    conn.commit()
    conn.close()

def update_player(player_id, name, role, team, runs, wickets):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE players SET name=?, role=?, team=?, runs=?, wickets=? WHERE id=?",
                (name, role, team, runs, wickets, player_id))
    conn.commit()
    conn.close()

def delete_player(player_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM players WHERE id=?", (player_id,))
    conn.commit()
    conn.close()

def fetch_players():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM players")
    rows = cur.fetchall()
    conn.close()
    return rows
