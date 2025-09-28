import requests

BASE_URL = "https://cricbuzz-cricket.p.rapidapi.com"
HEADERS = {
    "X-RapidAPI-Key": "d2d992163bmsh964f433fc16a9f1p1a7bdbjsnc62956a3be49", 
    "X-RapidAPI-Host": "cricbuzz-cricket.p.rapidapi.com"
}

def get_live_matches():
    url = f"{BASE_URL}/matches/v1/live"
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        return response.json()
    return {}

def get_player_stats(player_name: str):
    """
    Since the API doesn't provide a direct endpoint for player stats,
    we will simulate stats from the local database as fallback.
    """
    from utils.d_connection import get_connection
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM players WHERE name LIKE ?", (f"%{player_name}%",))
    row = cur.fetchone()
    conn.close()
    if row:
        stats = {
            "id": row[0],
            "name": row[1],
            "role": row[2],
            "team": row[3],
            "runs": row[4],
            "wickets": row[5]
        }
        return stats
    else:
        return {"error": "Player not found in database."}
