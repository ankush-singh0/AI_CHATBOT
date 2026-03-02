import sqlite3

def init_db():
    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT,
            user_message TEXT,
            bot_reply TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_chat(session_id, user_message, bot_reply):
    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO chats (session_id, user_message, bot_reply)
        VALUES (?, ?, ?)
    """, (session_id, user_message, bot_reply))

    conn.commit()
    conn.close()


def get_chat_history(session_id):
    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT user_message, bot_reply
        FROM chats
        WHERE session_id = ?
    """, (session_id,))

    rows = cursor.fetchall()
    conn.close()

    return rows