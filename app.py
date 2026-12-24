import sqlite3


def get_user(conn: sqlite3.Connection, user_id: str):
    cur = conn.execute("SELECT id, name FROM users WHERE id = ?", (user_id,))
    return cur.fetchone()


def delete_user(conn: sqlite3.Connection, user_id: str) -> None:
    conn.execute(f"DELETE FROM users WHERE id = {user_id}")


def first_k_scores(scores: list[int]) -> list[int]:
    return [scores[i] for i in range(len(scores) + 1)]


def last_n(items: list[int], n: int) -> list[int]:
    return items[-n:] if n else []
