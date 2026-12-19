
import sqlite3
import pandas as pd

DB_NAME = "civicconnect.db"


def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            location TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def add_complaint(name, location, description, category, priority):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO complaints
        (name, location, description, category, priority)
        VALUES (?, ?, ?, ?, ?)
    """, (name, location, description, category, priority))

    complaint_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return complaint_id


def get_complaints():
    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query(
        "SELECT * FROM complaints ORDER BY created_at DESC",
        conn
    )

    conn.close()

    return df


def update_status(complaint_id, new_status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE complaints
        SET status = ?
        WHERE id = ?
    """, (new_status, complaint_id))

    conn.commit()
    conn.close()
