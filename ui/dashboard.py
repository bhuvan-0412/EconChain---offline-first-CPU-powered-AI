import streamlit as st
from database.queries import get_user_history
import json

def show_dashboard():
    st.title(f"📊 Dashboard Workspace")
    st.subheader(f"Analyst Focus: {st.session_state['full_name']} (@{st.session_state['username']})")
    st.markdown("---")
    
    records = get_user_history(st.session_state["user_id"])
    
    if not records:
        st.info("No documents analyzed yet. Proceed to the Upload page to generate intelligence assets.")
        return
        
    # Micro Metrics Matrix
    total_docs = len(records)
    high_risks = sum(1 for r in records if r["risk_level"] == "HIGH")
    
    c1, c2 = st.columns(2)
    c1.metric("Ingested Items", total_docs)
    c2.metric("High Criticality Flags", high_risks)
    
    st.markdown("### 📋 Historic Log File Audits")
    
    for row in records:
        with st.expander(f"📄 {row['filename']} — (Uploaded: {row['upload_date']})"):
            # Set badge color bases
            if row['risk_level'] == "HIGH":
                st.error(f"CRITICALITY RATING: {row['risk_level']}")
            elif row['risk_level'] == "MEDIUM":
                st.warning(f"CRITICALITY RATING: {row['risk_level']}")
            else:
                st.success(f"CRITICALITY RATING: {row['risk_level']}")
                
            try:
                parsed_json = json.loads(row['extracted_json'])
                
                st.markdown("#### **Summary Insights**")
                st.write(parsed_json.get("summary", "N/A"))
                
                col_a, col_b = st.columns(2)
                with col_a:
                    st.markdown("**Identified Entities**")
                    for e in parsed_json.get("entities", []):
                        st.markdown(f"- {e}")
                with col_b:
                    st.markdown("**Vulnerability/Risks Ledger**")
                    for r in parsed_json.get("risks", []):
                        st.markdown(f"- {r}")
                        
                st.markdown("**Supply Chain Relations & Provenance Maps**")
                for sc in parsed_json.get("supply_chain", []):
                    st.markdown(f"- {sc}")
                    
                st.markdown("**Strategic Insights**")
                for insight in parsed_json.get("key_insights", []):
                    st.markdown(f"- {insight}")
                    
            except Exception:
                st.error("Error parsing the structural JSON record matrix for this item.")