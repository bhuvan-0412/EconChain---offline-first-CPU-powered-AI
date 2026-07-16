"""Database schema initialisation for EconChain AI."""

from database.db import get_connection


def init_db() -> None:
    """Create all required tables if they do not already exist.

    Safe to call on every application start — uses CREATE TABLE IF NOT EXISTS.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()

        # 1. Users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name     TEXT    NOT NULL,
                username      TEXT    UNIQUE NOT NULL,
                email         TEXT    UNIQUE NOT NULL,
                password_hash TEXT    NOT NULL,
                created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login    TIMESTAMP,
                is_active     INTEGER DEFAULT 1
            )
        """)

        # 2. Documents table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id             INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id        INTEGER NOT NULL,
                filename       TEXT    NOT NULL,
                file_type      TEXT    NOT NULL,
                extracted_text TEXT    NOT NULL,
                upload_date    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

        # 3. Extracted data table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS extracted_data (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id       INTEGER NOT NULL,
                document_id   INTEGER NOT NULL,
                extracted_json TEXT   NOT NULL,
                risk_level    TEXT    NOT NULL,
                created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id)     REFERENCES users(id)     ON DELETE CASCADE,
                FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE CASCADE
            )
        """)

        # 4. Audit logs table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS audit_logs (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                username   TEXT    NOT NULL,
                action     TEXT    NOT NULL,
                details    TEXT    NOT NULL
            )
        """)

        conn.commit()
    finally:
        conn.close()
