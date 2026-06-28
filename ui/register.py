import streamlit as st
from database.queries import register_user_profile

def show_register():
    st.title("📝 Create an Analyst Account")
    st.markdown("---")
    
    with st.form("register_form"):
        new_user = st.text_input("Choose Username")
        new_email = st.text_input("Enter Email Address")
        new_pass = st.text_input("Choose Password", type="password")
        submit_btn = st.form_submit_button("Create Account Profile")
        
        if submit_btn:
            if not new_user.strip() or not new_email.strip() or not new_pass.strip():
                st.error("Please fill in all input fields.")
                return
                
            success, msg = register_user_profile(new_user, new_email, new_pass)
            if success:
                st.success(msg)
                st.info("Account created! Head over to 'Secure Access Login' to unlock your workspace.")
            else:
                st.error(msg)