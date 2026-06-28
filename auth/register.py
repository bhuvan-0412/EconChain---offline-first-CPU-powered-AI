import bcrypt
from database.queries import create_user

def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def process_registration(full_name, username, email, password):
    if not full_name or not username or not email or not password:
        return False, "All fields are required."
    
    password_hash = hash_password(password)
    success = create_user(full_name, username, email, password_hash)
    if success:
        return True, "Registration successful! Proceed to Login."
    else:
        return False, "Username or Email already exists."