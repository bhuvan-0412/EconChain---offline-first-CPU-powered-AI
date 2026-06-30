import pytest
from database.queries import register_user_profile, authenticate_user_login
from database.schema import init_db


def test_system_database_and_auth_flow():
    """Verifies that the schema table initializes and handles data inputs cleanly."""
    # 1. Initialize the tables inside our unified environment path
    init_db()

    # 2. Test a clean edge-case registration input
    # (Using an empty username forces a predictable backend database return state)
    success, message = register_user_profile("", "test@econchain.ai", "secure_pass123")
    assert success is False
    assert "blank" in message or "conflict" in message or "taken" in message

    # 3. Test a bad login credential validation fallback state
    user_session, log_msg = authenticate_user_login(
        "non_existent_analyst", "wrong_pass"
    )
    assert user_session is None
    assert "Invalid username" in log_msg
