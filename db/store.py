import sqlite3

conn = sqlite3.connect("db/data.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id TEXT PRIMARY KEY,
    balance INTEGER NOT NULL
)
""")
conn.commit()

def get_balance(user_id: str) -> int:
    cur.execute("SELECT balance FROM users WHERE user_id=?", (user_id,))
    row = cur.fetchone()
    if row is None:
        cur.execute("INSERT INTO users VALUES (?, ?)", (user_id, 0))
        conn.commit()
        return 0
    return row[0]

def add_balance(user_id: str, delta: int):
    get_balance(user_id)
    cur.execute(
        "UPDATE users SET balance = balance + ? WHERE user_id=?",
        (delta, user_id)
    )
    conn.commit()

