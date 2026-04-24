import sqlite3


def init_db():

    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT,
            bot_reply TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_chat(user_message, bot_reply):

    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO chats (user_message, bot_reply)
        VALUES (?, ?)
    """, (user_message, bot_reply))

    conn.commit()
    conn.close()


def get_all_chats():

    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, user_message, bot_reply, created_at
        FROM chats
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows