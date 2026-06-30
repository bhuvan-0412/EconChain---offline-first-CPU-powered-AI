import pytest
import os
import database.db
from database.schema import init_db
from database.queries import create_user, get_user_by_username
from auth.register import process_registration
from auth.login import process_login
from auth.session import (
    set_session_provider,
    get_session_provider,
    InMemorySessionProvider,
    StreamlitSessionProvider,
)

TEST_DB_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), "test_econchain.db"
)


@pytest.fixture(autouse=True)
def setup_test_db():
    # Set up in-memory session provider to isolate tests from Streamlit runtime
    test_session = InMemorySessionProvider()
    set_session_provider(test_session)

    # Override database path
    original_db_path = database.db.DB_PATH
    database.db.DB_PATH = TEST_DB_PATH

    # Ensure a clean database file by removing or dropping tables
    if os.path.exists(TEST_DB_PATH):
        try:
            os.remove(TEST_DB_PATH)
        except Exception:
            try:
                with database.db.get_connection() as conn:
                    conn.execute("DROP TABLE IF EXISTS extracted_data")
                    conn.execute("DROP TABLE IF EXISTS documents")
                    conn.execute("DROP TABLE IF EXISTS users")
                    conn.commit()
            except Exception:
                pass

    # Initialize the database schema
    init_db()

    yield

    # Clean up the test database file
    if os.path.exists(TEST_DB_PATH):
        try:
            os.remove(TEST_DB_PATH)
        except Exception:
            pass

    database.db.DB_PATH = original_db_path
    # Restore the production Streamlit session provider
    set_session_provider(StreamlitSessionProvider())


def test_create_user_success():
    # Test that create_user() successfully inserts a user and returns True
    username = "test_user_unique"
    email = "test_user_unique@example.com"
    success = create_user(
        full_name="Test User",
        username=username,
        email=email,
        password_hash="mock_hash_123",
    )
    assert success is True

    # Retrieve user and check details
    user = get_user_by_username(username)
    assert user is not None
    assert user["username"] == username
    assert user["email"] == email
    assert user["full_name"] == "Test User"
    assert user["password_hash"] == "mock_hash_123"


def test_create_user_duplicate():
    # Test that creating a duplicate username/email returns False
    username = "dup_user"
    email = "dup_user@example.com"

    # Insert first user
    success1 = create_user(
        full_name="User One", username=username, email=email, password_hash="hash1"
    )
    assert success1 is True

    # Attempt to insert same username but different email
    success2 = create_user(
        full_name="User Two",
        username=username,
        email="other_email@example.com",
        password_hash="hash2",
    )
    assert success2 is False

    # Attempt to insert same email but different username
    success3 = create_user(
        full_name="User Three",
        username="other_username",
        email=email,
        password_hash="hash3",
    )
    assert success3 is False


def test_get_user_by_username_nonexistent():
    # Test that get_user_by_username() returns None for a nonexistent user
    user = get_user_by_username("nonexistent_user")
    assert user is None


def test_auth_process_registration():
    # Test registration failure (e.g. blank full name)
    success, message = process_registration(
        full_name="",
        username="reg_user",
        email="reg_user@example.com",
        password="password123",
    )
    assert not success
    assert "required" in message.lower() or "fields" in message.lower()

    # Test successful registration
    success, message = process_registration(
        full_name="Register Test",
        username="reg_user_ok",
        email="reg_user_ok@example.com",
        password="password123",
    )
    assert success is True
    assert "successful" in message.lower()

    # Retrieve registered user and check
    user = get_user_by_username("reg_user_ok")
    assert user is not None
    assert user["full_name"] == "Register Test"
    # The password should be hashed, not plain
    assert user["password_hash"] != "password123"


def test_auth_process_login():
    provider = get_session_provider()
    # Ensure session state variables are present so process_login doesn't fail on successful paths
    if "authenticated" not in provider:
        provider["authenticated"] = False
    if "user_id" not in provider:
        provider["user_id"] = None
    if "username" not in provider:
        provider["username"] = None
    if "full_name" not in provider:
        provider["full_name"] = None

    # Register a user for login testing
    reg_success, _ = process_registration(
        full_name="Login Test User",
        username="login_test",
        email="login_test@example.com",
        password="correctpassword",
    )
    assert reg_success is True

    # Test login failure for a non-existent user
    success, message = process_login("non_existent_user", "some_pass")
    assert not success
    assert "invalid" in message.lower() or "username" in message.lower()

    # Test login failure with wrong password
    success, message = process_login("login_test", "wrongpassword")
    assert not success
    assert "invalid" in message.lower() or "password" in message.lower()

    # Test successful login
    success, message = process_login("login_test", "correctpassword")
    assert success is True
    assert "successful" in message.lower()
    assert provider["authenticated"] is True
    assert provider["username"] == "login_test"
    assert provider["full_name"] == "Login Test User"
