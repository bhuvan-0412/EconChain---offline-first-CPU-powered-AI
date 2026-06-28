import sqlite3
import bcrypt
from database.schema import get_db_connection

def register_user_profile(username, email, raw_password):
    """Hashes password and inserts a verified user row into the database."""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(raw_password.encode('utf-8'), salt).decode('utf-8')
    
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO users (username, email, password_hash)
                VALUES (?, ?, ?)
            """, (username.strip(), email.strip(), hashed))
            conn.commit()
            return True, "Account registered successfully!"
    except sqlite3.IntegrityError as e:
        if "username" in str(e):
            return False, "This username is already taken."
        elif "email" in str(e):
            return False, "This email address is already registered."
        return False, "Database integrity conflict."

def authenticate_user_login(username, raw_password):
    """Checks the database to verify credentials using bcrypt."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT user_id, username, password_hash FROM users WHERE username = ?", (username.strip(),))
        record = cursor.fetchone()
        
    if not record:
        return None, "Invalid username."
        
    user_id, name, stored_hash = record
    
    if bcrypt.checkpw(raw_password.encode('utf-8'), stored_hash.encode('utf-8')):
        return {"user_id": user_id, "username": name}, "Verification successful."
    
    return None, "Incorrect password."

def insert_document(user_id, filename, file_type, raw_text):
    """Logs raw text data matrix file inputs into the database."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO documents (user_id, filename, file_type, raw_text)
            VALUES (?, ?, ?, ?)
        """, (user_id, filename, file_type, raw_text))
        conn.commit()
        return cursor.lastrowid

def insert_extracted_data(user_id, document_id, extracted_json, risk_level):
    """Saves structured analysis data into the ledger database."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO extracted_data (user_id, document_id, extracted_json, risk_status)
            VALUES (?, ?, ?, ?)
        """, (user_id, document_id, extracted_json, risk_level))
        conn.commit()
        return cursor.lastrowid