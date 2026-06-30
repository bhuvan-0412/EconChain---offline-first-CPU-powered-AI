import streamlit as st
from database.schema import init_db
from auth.session import init_session, logout_user_session
from ui.home import show_home
from ui.login import show_login
from ui.register import show_register
from ui.upload import show_upload
from ui.dashboard import show_dashboard

# Configure core dashboard window framework
st.set_page_config(page_title="EconChain AI Platform", page_icon="🌐", layout="wide")

# Initialize data context matrices on application load execution
init_db()
init_session()

# Sidebar Navigation Structure Engine
st.sidebar.title("🌐 EconChain navigation")

if st.session_state["authenticated"]:
    st.sidebar.success(f"Active Session: {st.session_state['username']}")
    app_mode = st.sidebar.radio(
        "Navigation Workspace Slots",
        ["Dashboard Workspace", "Upload Ingestion Pipeline"],
    )
    st.sidebar.markdown("---")
    if st.sidebar.button("🚪 Kill Local Session"):
        logout_user_session()
else:
    st.sidebar.info("Anonymous Node Profile")
    app_mode = st.sidebar.radio(
        "Navigation Workspace Slots",
        ["Platform Home", "Secure Access Login", "Register New Identity"],
    )

# View Execution Routing Router
if app_mode == "Platform Home":
    show_home()
elif app_mode == "Secure Access Login":
    show_login()
elif app_mode == "Register New Identity":
    show_register()
elif app_mode == "Dashboard Workspace":
    if not st.session_state["authenticated"]:
        st.error("Access Refused: Session token not verified.")
    else:
        show_dashboard()
elif app_mode == "Upload Ingestion Pipeline":
    if not st.session_state["authenticated"]:
        st.error("Access Refused: Session token not verified.")
    else:
        show_upload()
