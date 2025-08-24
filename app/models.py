import sqlite3, os
from datetime import datetime

DB_FILE = os.getenv("DB_FILE","notifications.db")

def _connect():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with _connect() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS logs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            channel TEXT,
            recipient TEXT,
            message TEXT,
            status TEXT,
            ts TEXT
        )""")
        conn.commit()

def log_notification(channel,to,message,status):
    with _connect() as conn:
        conn.execute("INSERT INTO logs(channel,recipient,message,status,ts) VALUES(?,?,?,?,?)",
                     (channel,to,message,status,datetime.utcnow().isoformat()))
        conn.commit()

def get_logs(limit=10):
    with _connect() as conn:
        rows = conn.execute("SELECT * FROM logs ORDER BY id DESC LIMIT ?",(limit,)).fetchall()
    return [dict(r) for r in rows]
