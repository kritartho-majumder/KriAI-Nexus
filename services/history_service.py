import sqlite3
from datetime import datetime


class HistoryService:

    def __init__(self):

        self.db = "database/chat_history.db"

        self.create_table()

    def create_table(self):

        conn = sqlite3.connect(self.db)
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS messages(

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                sender TEXT,

                message TEXT,

                created_at TEXT
            )
        """)

        conn.commit()
        conn.close()

    def save(self, sender, message):

        conn = sqlite3.connect(self.db)
        cur = conn.cursor()

        cur.execute(

            """
            INSERT INTO messages(
                sender,
                message,
                created_at
            )
            VALUES(?,?,?)
            """,

            (
                sender,
                message,
                datetime.now().isoformat()
            )
        )

        conn.commit()
        conn.close()

    def all_messages(self):

        conn = sqlite3.connect(self.db)
        cur = conn.cursor()

        cur.execute("""

            SELECT
                sender,
                message
            FROM messages

            ORDER BY id

        """)

        rows = cur.fetchall()

        conn.close()

        return rows

    def clear(self):

        conn = sqlite3.connect(self.db)

        cur = conn.cursor()

        cur.execute("DELETE FROM messages")

        conn.commit()

        conn.close()


history = HistoryService()