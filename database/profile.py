import sqlite3
import os


DB_PATH = "database/kriAI_profile.db"



def create_profile_database():

    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS profile
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        key TEXT UNIQUE,
        value TEXT
    )
    """)


    conn.commit()
    conn.close()




def save_profile(key, value):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO profile (key, value)
        VALUES (?, ?)

        ON CONFLICT(key)
        DO UPDATE SET value=excluded.value
        """,
        (key, value)
    )


    conn.commit()
    conn.close()




def get_profile(key):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    cursor.execute(
        "SELECT value FROM profile WHERE key=?",
        (key,)
    )


    result = cursor.fetchone()


    conn.close()


    if result:
        return result[0]

    return None