import bcrypt
from database.queries import get_user_by_username, update_last_login
from auth.session import login_user_session


def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def process_login(username, password):
    user = get_user_by_username(username)
    if user and verify_password(password, user["password_hash"]):
        update_last_login(user["id"])
        login_user_session(user)
        return True, "Login successful."
    return False, "Invalid username or password."
