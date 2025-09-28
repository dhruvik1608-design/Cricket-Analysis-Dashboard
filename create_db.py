import sqlite3
from pathlib import Path

schema_path = Path("sql") / "schema.sql"
if not schema_path.exists():
    raise SystemExit("sql/schema.sql not found")

sql = schema_path.read_text()
conn = sqlite3.connect("cricket.db")
conn.executescript(sql)
conn.close()
print("cricket.db created/updated from sql/schema.sql")