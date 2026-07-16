import streamlit as st
from database.schema import init_db
from auth.session import init_session, logout_user_session
from ui.home import show_home
from ui.login import show_login
from ui.register import show_register
from ui.upload import show_upload
from ui.dashboard import show_dashboard
from ui.admin import show_admin_dashboard


# Configure core dashboard window framework
st.set_page_config(page_title="EconChain AI Platform", page_icon="🌐", layout="wide")

# Initialize data context matrices on application load execution
try:
    init_db()
except Exception as e:
    import logging
    logging.getLogger(__name__).critical(f"Database initialization failed: {e}", exc_info=True)
    st.error("🚨 Critical Error: Could not initialize database. Please check disk space, write permissions, or if database file is locked.")
    st.stop()

init_session()

# Sidebar Navigation Structure Engine
st.sidebar.title("🌐 EconChain navigation")

if st.session_state["authenticated"]:
    st.sidebar.success(f"Active Session: {st.session_state['username']}")
    nav_options = ["Dashboard Workspace", "Upload Ingestion Pipeline"]
    if st.session_state["username"] == "admin":
        nav_options.append("Master System Control Panel")
    app_mode = st.sidebar.radio(
        "Navigation Workspace Slots",
        nav_options,
    )
    st.sidebar.markdown("---")
    if st.sidebar.button("🚪 Kill Local Session"):
        logout_user_session()
else:
    st.sidebar.info("Anonymous Node Profile")
    options = ["Platform Home", "Secure Access Login", "Register New Identity"]
    default_idx = 0
    if "anonymous_nav" in st.session_state:
        target = st.session_state.pop("anonymous_nav")
        if target in options:
            default_idx = options.index(target)
    app_mode = st.sidebar.radio(
        "Navigation Workspace Slots",
        options,
        index=default_idx,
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
elif app_mode == "Master System Control Panel":
    if not st.session_state["authenticated"]:
        st.error("Access Refused: Session token not verified.")
    elif st.session_state["username"] != "admin":
        st.error("Access Refused: Administrator profile required.")
    else:
        show_admin_dashboard()
