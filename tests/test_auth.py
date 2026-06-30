import streamlit as st
from database.schema import init_db
from auth.register import process_registration
from auth.login import process_login


def test_system_database_and_auth_flow():
    # Initialize the database schema
    init_db()

    # Test registration failure (e.g. blank full name)
    success, message = process_registration(
        full_name="",
        username="test@econchain.ai",
        email="test_email@econchain.ai",
        password="secure_pass123",
    )
    assert not success
    assert (
        "required" in message.lower()
        or "blank" in message.lower()
        or "fields" in message.lower()
    )

    # Ensure session state variables are present so process_login doesn't fail on successful paths
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False
    if "user_id" not in st.session_state:
        st.session_state["user_id"] = None
    if "username" not in st.session_state:
        st.session_state["username"] = None
    if "full_name" not in st.session_state:
        st.session_state["full_name"] = None

    # Test login failure for a non-existent user
    success_login, message_login = process_login("non_existent_analyst", "wrong_pass")
    assert not success_login
    assert "invalid" in message_login.lower() or "username" in message_login.lower()
