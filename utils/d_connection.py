import sqlite3

DB_NAME = "cricket.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    return conn
