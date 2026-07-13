import sqlite3
import os

# Resolve DB path relative to this file so it works regardless of working directory
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "econchain.db")


def get_connection() -> sqlite3.Connection:
    """Establishes and returns a connection to the SQLite database.

    Uses WAL journal mode to prevent write contention when Streamlit
    reruns concurrent sessions, and sets a 10-second busy timeout
    so reads never deadlock against writes.
    """
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn
