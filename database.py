import sqlite3
import json
from datetime import datetime

DB_PATH = "data/attendance.db"

def connect():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        embedding TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        date TEXT,
        punch_in TEXT,
        punch_out TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_user(name, embedding):
    conn = connect()
    cur = conn.cursor()

    emb_json = json.dumps(embedding.tolist())

    cur.execute(
        "INSERT INTO users (name, embedding) VALUES (?, ?)",
        (name, emb_json)
    )

    conn.commit()
    conn.close()


def get_all_users():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT id, name, embedding FROM users")
    rows = cur.fetchall()

    users = []

    for r in rows:
        users.append({
            "id": r[0],
            "name": r[1],
            "embedding": json.loads(r[2])
        })

    conn.close()
    return users
