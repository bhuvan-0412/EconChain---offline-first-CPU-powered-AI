import streamlit as st
import pandas as pd
from database.schema import get_db_connection

def show_dashboard():
    st.title("📊 Analyst Dashboard Workspace")
    st.markdown("Review your saved documents and analysis history:")
    st.markdown("---")
    
    # Safely pull current active session analytical token index ID
    user_id = st.session_state.get("user_id", 1)
    
    try:
        with get_db_connection() as conn:
            # Query documents uploaded by the logged-in user matching indices
            query = "SELECT doc_id, filename, file_type, uploaded_at FROM documents WHERE user_id = ? ORDER BY doc_id DESC"
            df = pd.read_sql_query(query, conn, params=(user_id,))
            
        if df.empty:
            st.info("You haven't uploaded any documents yet in this session. Go to the Ingestion Pipeline to upload your first file!")
        else:
            # Reformat columns for easy reading
            df.columns = ["File ID", "Document Name", "File Type", "Date Uploaded"]
            
            st.subheader("📁 Your Uploaded Documents History")
            st.dataframe(df, use_container_width=True)
            
            st.markdown("---")
            
            # Interactive Inspection Dropdown Menu Frame
            st.subheader("🔍 Inspect Document Text Content")
            selected_file = st.selectbox("Select a file from your history to read raw text:", df["Document Name"])
            
            if selected_file:
                with get_db_connection() as conn:
                    cursor = conn.cursor()
                    cursor.execute("SELECT raw_text FROM documents WHERE filename = ? AND user_id = ?", (selected_file, user_id))
                    text_content = cursor.fetchone()
                    
                    if text_content:
                        st.text_area("Extracted Raw Content Paragraph Matrix:", text_content[0], height=250)
                    else:
                        st.warning("Could not read text data bytes for the selected document record.")
                        
    except Exception as e:
        st.error(f"Failed to load dashboard data states from unified data ledger: {str(e)}")