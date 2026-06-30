import streamlit as st


def init_session():
    """Initializes the secure auth state context."""
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False
    if "user_id" not in st.session_state:
        st.session_state["user_id"] = None
    if "username" not in st.session_state:
        st.session_state["username"] = None
    if "full_name" not in st.session_state:
        st.session_state["full_name"] = None


def login_user_session(user_row):
    st.session_state["authenticated"] = True
    st.session_state["user_id"] = user_row["id"]
    st.session_state["username"] = user_row["username"]
    st.session_state["full_name"] = user_row["full_name"]


def logout_user_session():
    st.session_state["authenticated"] = False
    st.session_state["user_id"] = None
    st.session_state["username"] = None
    st.session_state["full_name"] = None
    st.rerun()
