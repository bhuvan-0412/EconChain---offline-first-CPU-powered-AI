import bcrypt
from database.queries import create_user, insert_audit_log


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")


def process_registration(full_name, username, email, password):
    if not full_name or not username or not email or not password:
        return False, "All fields are required."

    try:
        password_hash = hash_password(password)
        success = create_user(full_name, username, email, password_hash)
        if success:
            insert_audit_log(username, "USER_REGISTRATION", f"Successfully registered account for '{full_name}' (Email: {email}).")
            return True, "Registration successful! Proceed to Login."
        else:
            insert_audit_log(username, "USER_REGISTRATION_FAILED", f"Registration attempt failed: Username '{username}' or email '{email}' already exists.")
            return False, "Username or Email already exists."
    except Exception as e:
        import logging
        logging.getLogger(__name__).error(f"Registration error: {e}", exc_info=True)
        insert_audit_log(username, "USER_REGISTRATION_ERROR", f"System error during user registration execution: {str(e)}")
        return False, "A system error occurred during registration. Please try again."

