import streamlit as st
from database.queries import authenticate_user_login

def process_login(username, password):
    """Bridges the login UI with the updated database validation queries."""
    if not username.strip() or not password.strip():
        return False, "Username and password fields cannot be left blank."
        
    user_data, message = authenticate_user_login(username, password)
    
    if user_data:
        st.session_state["authenticated"] = True
        st.session_state["username"] = user_data["username"]
        st.session_state["user_id"] = user_data["user_id"]
        return True, f"Welcome back, {user_data['username']}!"
        
    return False, message