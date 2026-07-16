import streamlit as st
import pandas as pd
from database.db import get_connection


def show_admin_dashboard():
    st.title("👑 Master System Control Panel")
    st.markdown(
        "Track all analyst accounts, live security logins, and file uploads completely offline."
    )
    st.markdown("---")

    try:
        with get_connection() as conn:
            # Pass the raw underlying connection to pandas for native query execution compatibility
            raw_conn = getattr(conn, "conn", conn)

            # 1. Fetch Registered User Accounts
            users_df = pd.read_sql_query(
                'SELECT id AS "User ID", username AS "Username", email AS "Email Address", created_at AS "Account Created" FROM users ORDER BY id DESC',
                raw_conn,
            )

            # 2. Fetch Master Audit Logs
            logs_df = pd.read_sql_query(
                'SELECT timestamp AS "Time", username AS "User", action AS "Action Taken", details AS "Activity Details" FROM audit_logs ORDER BY id DESC',
                raw_conn,
            )

            # 3. Fetch Ingested Documents
            docs_df = pd.read_sql_query(
                'SELECT d.id AS "File ID", u.username AS "Uploaded By", d.filename AS "File Name", d.file_type AS "Format", d.upload_date AS "Time Uploaded" FROM documents d JOIN users u ON d.user_id = u.id ORDER BY d.id DESC',
                raw_conn,
            )

        # Layout Section 1: Session Actions & Security logs
        st.subheader("👁️ Live Security & Action Activity Logs")
        if logs_df.empty:
            st.info("No system activity logged yet.")
        else:
            st.dataframe(logs_df, use_container_width=True)

        st.markdown("---")

        # Layout Section 2: User Profiles & File Lists side-by-side
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("👥 Registered Accounts")
            if users_df.empty:
                st.caption("No accounts created yet.")
            else:
                st.dataframe(users_df, use_container_width=True)

        with col2:
            st.subheader("📄 Uploaded Files Ledger")
            if docs_df.empty:
                st.caption("No files uploaded yet.")
            else:
                st.dataframe(docs_df, use_container_width=True)

    except Exception as e:
        st.error(f"Could not load tracking logs: {str(e)}")
