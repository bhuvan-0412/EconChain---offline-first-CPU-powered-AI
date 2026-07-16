"""Database query functions for EconChain AI.

All functions open a connection, execute their query, and explicitly close the
connection to avoid leaking file descriptors under Streamlit's concurrent rerun model.
"""

from database.db import get_connection
from datetime import datetime


# ---------------------------------------------------------------------------
# User queries
# ---------------------------------------------------------------------------

def create_user(full_name: str, username: str, email: str, password_hash: str) -> bool:
    """Insert a new user. Returns True on success, False if username/email already exists."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (full_name, username, email, password_hash) VALUES (?, ?, ?, ?)",
            (full_name, username, email, password_hash),
        )
        conn.commit()
        return True
    except Exception:
        conn.rollback()
        return False
    finally:
        conn.close()


def get_user_by_username(username: str):
    """Return the user row for the given username, or None if not found."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        return cursor.fetchone()
    finally:
        conn.close()


def update_last_login(user_id: int) -> None:
    """Update the last_login timestamp for the given user."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE users SET last_login = ? WHERE id = ?",
            (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), user_id),
        )
        conn.commit()
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Document & intelligence queries
# ---------------------------------------------------------------------------

def insert_document(user_id: int, filename: str, file_type: str, extracted_text: str) -> int:
    """Insert a document record and return its new primary key."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO documents (user_id, filename, file_type, extracted_text) VALUES (?, ?, ?, ?)",
            (user_id, filename, file_type, extracted_text),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def insert_extracted_data(
    user_id: int, document_id: int, extracted_json: str, risk_level: str
) -> int:
    """Insert an extracted-data record and return its new primary key."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO extracted_data (user_id, document_id, extracted_json, risk_level) "
            "VALUES (?, ?, ?, ?)",
            (user_id, document_id, extracted_json, risk_level),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def get_user_history(user_id: int) -> list:
    """Return all documents (with extracted data) uploaded by a user, newest first."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT
                d.id          AS doc_id,
                d.filename,
                d.file_type,
                d.upload_date,
                e.extracted_json,
                e.risk_level,
                e.id          AS ext_id
            FROM documents d
            LEFT JOIN extracted_data e ON d.id = e.document_id
            WHERE d.user_id = ?
            ORDER BY d.upload_date DESC
            """,
            (user_id,),
        )
        return cursor.fetchall()
    finally:
        conn.close()


def insert_audit_log(username: str, action: str, details: str) -> None:
    """Insert a new master system control panel audit log entry."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO audit_logs (username, action, details) VALUES (?, ?, ?)",
            (username, action, details),
        )
        conn.commit()
    except Exception as e:
        import logging
        logging.getLogger(__name__).error(f"Failed to insert audit log: {e}", exc_info=True)
        conn.rollback()
    finally:
        conn.close()

