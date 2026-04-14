import sqlite3

DB_NAME = "data.db"

def connect():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS progress (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        topic TEXT,
        subtopic TEXT,
        questions INTEGER,
        time_spent REAL,
        difficulty TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_data(date, topic, subtopic, questions, time_spent, difficulty):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO progress (date, topic, subtopic, questions, time_spent, difficulty)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (date, topic, subtopic, questions, time_spent, difficulty))

    conn.commit()
    conn.close()

def fetch_all():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM progress")
    data = cursor.fetchall()

    conn.close()
    return data