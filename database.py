import sqlite3

def connect_db():
    conn = sqlite3.connect("students.db")
    return conn

def create_table():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
     CREATE TABLE IF NOT EXISTS students(
                   student_id INTEGER PRIMARY KEY,
                   name TEXT,
                   age INTEGER,
                   grade REAL,
                   attendence REAL,
                   email TEXT)
                   """)
    conn.commit()
    conn.close()
