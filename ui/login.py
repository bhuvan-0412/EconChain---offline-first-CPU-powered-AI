import streamlit as st
from auth.login import process_login

def show_login():
    st.title("🔐 Secure System Gate")
    st.markdown("---")
    
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Verify & Open Workspace")
        
        if submit:
            if not username.strip() or not password.strip():
                st.error("Username and password fields cannot be left blank.")
                return

            success, msg = process_login(username, password)
            if success:
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)