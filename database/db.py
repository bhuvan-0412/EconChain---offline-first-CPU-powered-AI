import os
import sqlite3
import ssl
from urllib.parse import urlparse

# Resolve DB path relative to this file so it works regardless of working directory
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "econchain.db")

# Detect database configuration
DATABASE_URL = os.getenv("DATABASE_URL") or os.getenv("POSTGRES_URL")


class DictLikeRow(tuple):
    """A custom row object that acts like a tuple (for pandas/SQLite compatibility)
    but allows indexing by column names (like sqlite3.Row).
    """
    def __new__(cls, colnames, row_data):
        return super(DictLikeRow, cls).__new__(cls, row_data)

    def __init__(self, colnames, row_data):
        self._colnames = colnames
        self._col_to_idx = {col: i for i, col in enumerate(colnames)}

    def __getitem__(self, key):
        if isinstance(key, (int, slice)):
            return super().__getitem__(key)
        if key in self._col_to_idx:
            return super().__getitem__(self._col_to_idx[key])
        raise KeyError(key)

    def keys(self):
        return self._colnames

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default


class CursorWrapper:
    """A unified cursor wrapper that handles SQLite and PostgreSQL dialect differences
    such as placeholder conversion, AUTOINCREMENT translations, and lastrowid emulation.
    """
    def __init__(self, cursor, is_postgres):
        self.cursor = cursor
        self.is_postgres = is_postgres
        self._lastrowid = None

    def __getattr__(self, name):
        return getattr(self.cursor, name)

    def execute(self, sql, params=None):
        if self.is_postgres:
            # SQLite uses ? placeholders, PostgreSQL uses %s
            sql = sql.replace("?", "%s")
            
            # PostgreSQL doesn't support cursor.lastrowid; emulate using RETURNING id
            sql_upper = sql.strip().upper()
            if sql_upper.startswith("INSERT") and "RETURNING" not in sql_upper:
                sql += " RETURNING id"
                if params is not None:
                    self.cursor.execute(sql, params)
                else:
                    self.cursor.execute(sql)
                try:
                    row = self.cursor.fetchone()
                    if row:
                        self._lastrowid = row[0]
                except Exception:
                    pass
                return self

            # Translate SQLite table creations to PostgreSQL syntax
            if sql_upper.startswith("CREATE TABLE"):
                sql = sql.replace("INTEGER PRIMARY KEY AUTOINCREMENT", "SERIAL PRIMARY KEY")

        if params is not None:
            self.cursor.execute(sql, params)
        else:
            self.cursor.execute(sql)
        return self

    @property
    def lastrowid(self):
        if self.is_postgres:
            return self._lastrowid
        return self.cursor.lastrowid

    def fetchone(self):
        row = self.cursor.fetchone()
        if not row:
            return None
        if self.is_postgres and self.cursor.description:
            colnames = [desc[0] for desc in self.cursor.description]
            return DictLikeRow(colnames, row)
        return row

    def fetchall(self):
        rows = self.cursor.fetchall()
        if self.is_postgres and self.cursor.description:
            colnames = [desc[0] for desc in self.cursor.description]
            return [DictLikeRow(colnames, r) for r in rows]
        return rows

    def close(self):
        self.cursor.close()


class ConnectionWrapper:
    """A connection wrapper that exposes SQLite and PostgreSQL under a standard interface."""
    def __init__(self, conn, is_postgres):
        self.conn = conn
        self.is_postgres = is_postgres

    def __getattr__(self, name):
        return getattr(self.conn, name)

    def cursor(self):
        return CursorWrapper(self.conn.cursor(), self.is_postgres)

    def commit(self):
        self.conn.commit()

    def rollback(self):
        self.conn.rollback()

    def close(self):
        self.conn.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.rollback()
        else:
            self.commit()
        self.close()


def get_connection() -> ConnectionWrapper:
    """Establishes and returns a connection to either SQLite or PostgreSQL.

    Uses pg8000 for serverless-ready PostgreSQL if DATABASE_URL or POSTGRES_URL
    is present, otherwise defaults to local SQLite.
    """
    if DATABASE_URL:
        import pg8000
        url = urlparse(DATABASE_URL)
        username = url.username
        password = url.password
        database = url.path[1:]
        hostname = url.hostname
        port = url.port or 5432

        ssl_ctx = None
        if hostname not in ("localhost", "127.0.0.1"):
            ssl_ctx = ssl.create_default_context()

        conn = pg8000.connect(
            user=username,
            password=password,
            host=hostname,
            port=port,
            database=database,
            ssl_context=ssl_ctx
        )
        return ConnectionWrapper(conn, is_postgres=True)
    else:
        conn = sqlite3.connect(DB_PATH, timeout=10)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA foreign_keys=ON")
        return ConnectionWrapper(conn, is_postgres=False)

