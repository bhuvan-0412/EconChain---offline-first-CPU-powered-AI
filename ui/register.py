import streamlit as st
from auth.register import process_registration


def show_register():
    st.title("📝 Create Account")
    st.markdown("---")

    with st.form("registration_form"):
        full_name = st.text_input("Full Name")
        username = st.text_input("Choose Username")
        email = st.text_input("Email Address")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Register Account")

        if submit:
            success, msg = process_registration(full_name, username, email, password)
            if success:
                st.success(msg)
                st.session_state["anonymous_nav"] = "Secure Access Login"
                st.rerun()
            else:
                st.error(msg)
