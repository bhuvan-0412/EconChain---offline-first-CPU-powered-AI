import bcrypt
from database.queries import get_user_by_username, update_last_login, insert_audit_log
from auth.session import login_user_session


def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def process_login(username, password):
    try:
        user = get_user_by_username(username)
        if user and verify_password(password, user["password_hash"]):
            update_last_login(user["id"])
            login_user_session(user)
            insert_audit_log(username, "LOGIN_SUCCESS", f"User logged in successfully (User ID: {user['id']}).")
            return True, "Login successful."
        insert_audit_log(username, "LOGIN_FAILURE", "Failed login attempt: invalid credentials.")
        return False, "Invalid username or password."
    except Exception as e:
        import logging
        logging.getLogger(__name__).error(f"Login error: {e}", exc_info=True)
        insert_audit_log(username, "LOGIN_ERROR", f"System error during login execution: {str(e)}")
        return False, "A system error occurred during login. Please try again."

