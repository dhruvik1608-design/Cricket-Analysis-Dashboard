CREATE TABLE IF NOT EXISTS players (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    role TEXT,
    team TEXT,
    runs INTEGER DEFAULT 0,
    wickets INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS matches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    match_id TEXT UNIQUE,
    team1 TEXT,
    team2 TEXT,
    score TEXT,
    status TEXT
);
