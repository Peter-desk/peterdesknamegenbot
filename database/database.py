import sqlite3
import json
import os

DB_PATH = "peterdesk.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            user_id INTEGER PRIMARY KEY,
            name TEXT,
            keyword TEXT,
            category TEXT,
            step TEXT,
            generated_names TEXT DEFAULT '[]'
        )
    """)
    conn.commit()
    conn.close()

def get_session(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT name, keyword, category, step, generated_names FROM sessions WHERE user_id = ?", (user_id,))
    row = c.fetchone()
    conn.close()
    if row:
        return {
            "name": row[0],
            "keyword": row[1],
            "category": row[2],
            "step": row[3],
            "generated_names": json.loads(row[4] or "[]")
        }
    return {"name": None, "keyword": None, "category": None, "step": None, "generated_names": []}

def save_session(user_id, data):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        INSERT OR REPLACE INTO sessions (user_id, name, keyword, category, step, generated_names)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        data.get("name"),
        data.get("keyword"),
        data.get("category"),
        data.get("step"),
        json.dumps(data.get("generated_names", []))
    ))
    conn.commit()
    conn.close()

def clear_session(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM sessions WHERE user_id = ?", (user_id,))
    conn.commit()
    conn.close()
