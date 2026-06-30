from database.db import get_connection
from datetime import datetime


# --- USER QUERIES ---
def create_user(full_name, username, email, password_hash):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (full_name, username, email, password_hash) VALUES (?, ?, ?, ?)",
                (full_name, username, email, password_hash),
            )
            conn.commit()
            return True
    except Exception:
        return False


def get_user_by_username(username):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        return cursor.fetchone()


def update_last_login(user_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE users SET last_login = ? WHERE id = ?",
            (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), user_id),
        )
        conn.commit()


# --- DOCUMENT & INTELLIGENCE QUERIES ---
def insert_document(user_id, filename, file_type, extracted_text):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO documents (user_id, filename, file_type, extracted_text) VALUES (?, ?, ?, ?)",
            (user_id, filename, file_type, extracted_text),
        )
        conn.commit()
        return cursor.lastrowid


def insert_extracted_data(user_id, document_id, extracted_json, risk_level):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO extracted_data (user_id, document_id, extracted_json, risk_level) VALUES (?, ?, ?, ?)",
            (user_id, document_id, extracted_json, risk_level),
        )
        conn.commit()
        return cursor.lastrowid


def get_user_history(user_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT d.id as doc_id, d.filename, d.file_type, d.upload_date, 
                   e.extracted_json, e.risk_level, e.id as ext_id
            FROM documents d
            LEFT JOIN extracted_data e ON d.id = e.document_id
            WHERE d.user_id = ?
            ORDER BY d.upload_date DESC
        """,
            (user_id,),
        )
        return cursor.fetchall()
