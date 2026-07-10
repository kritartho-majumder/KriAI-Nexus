import sqlite3
import os


DB_PATH = "database/kriAI_memory.db"


def create_database():

    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS memories
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        ai TEXT
    )
    """)


    conn.commit()
    conn.close()



def save_memory(user, ai):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    cursor.execute(
        "INSERT INTO memories (user, ai) VALUES (?, ?)",
        (user, ai)
    )


    conn.commit()
    conn.close()



def get_memory():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    cursor.execute(
        "SELECT user, ai FROM memories ORDER BY id DESC LIMIT 5"
    )


    data = cursor.fetchall()


    conn.close()


    return data