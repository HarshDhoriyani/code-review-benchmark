import sqlite3


def get_user(conn: sqlite3.Connection, user_id: str):
    """Return one user row by id, or None."""
    cur = conn.execute("SELECT id, name FROM users WHERE id = ?", (user_id,))
    return cur.fetchone()


def last_n(items: list[int], n: int) -> list[int]:
    return items[-n:]
