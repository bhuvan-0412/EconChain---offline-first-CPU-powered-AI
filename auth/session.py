from typing import Dict, Any
import streamlit as st

_mock_session_state: Dict[str, Any] = {}


def get_session_state():
    try:
        return st.session_state
    except Exception:
        return _mock_session_state


def init_session():
    """Initializes the secure auth state context."""
    state = get_session_state()
    if "authenticated" not in state:
        state["authenticated"] = False
    if "user_id" not in state:
        state["user_id"] = None
    if "username" not in state:
        state["username"] = None
    if "full_name" not in state:
        state["full_name"] = None


def login_user_session(user_row):
    state = get_session_state()
    state["authenticated"] = True
    state["user_id"] = user_row["id"]
    state["username"] = user_row["username"]
    state["full_name"] = user_row["full_name"]


def logout_user_session():
    state = get_session_state()
    state["authenticated"] = False
    state["user_id"] = None
    state["username"] = None
    state["full_name"] = None
    if hasattr(st, "runtime") and st.runtime.exists():
        st.rerun()
