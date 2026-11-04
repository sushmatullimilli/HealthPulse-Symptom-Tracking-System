import sqlite3

def connect_db():
    return sqlite3.connect("healthpulse.db")


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS symptoms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            symptom_name TEXT NOT NULL,
            severity TEXT NOT NULL,
            date TEXT NOT NULL,
            duration TEXT,
            notes TEXT
        )
    """)

    conn.commit()
    conn.close() 