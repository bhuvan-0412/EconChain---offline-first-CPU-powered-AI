import streamlit as st
from database.queries import get_user_history
import json


def show_dashboard():
    st.title("📊 Dashboard Workspace")
    st.subheader(f"Analyst Focus: {st.session_state['full_name']}")
    st.markdown("---")

    try:
        records = get_user_history(st.session_state["user_id"])
    except Exception as e:
        import logging
        logging.getLogger(__name__).error(f"Error retrieving user history: {e}", exc_info=True)
        st.error("⚠️ Unable to load dashboard records from the database. Please try again.")
        return

    if not records:
        st.info(
            "No documents analyzed yet. Go to the Upload page to generate intelligence assets."
        )
        return

    total_docs = len(records)
    high_risks = sum(1 for r in records if r["risk_level"] == "HIGH")

    c1, c2 = st.columns(2)
    c1.metric("Ingested Items", total_docs)
    c2.metric("High Criticality Flags", high_risks)

    # --- 🔍 NEW FULL VERSION LOCAL SEARCH ENGINE ---
    st.markdown("### 🔍 Filter and Query Local Intelligence Database")
    search_query = st.text_input(
        "⚡ Quick Search by Keyword (Company, Country, Product, or Risk name):"
    ).lower()
    risk_filter = st.selectbox(
        "Filter by Risk Severity:", ["ALL", "HIGH", "MEDIUM", "LOW"]
    )

    st.markdown("### 📋 Filtered Audit Logs")

    for row in records:
        try:
            parsed_json = json.loads(row["extracted_json"])
        except Exception:
            parsed_json = {}

        # Combine text values for standard searching matching logic
        combined_search_blob = (
            f"{row['filename']} {row['risk_level']} {parsed_json.get('summary', '')} "
            f"{' '.join(parsed_json.get('companies', []))} "
            f"{' '.join(parsed_json.get('countries', []))} "
            f"{' '.join(parsed_json.get('products', []))} "
            f"{' '.join(parsed_json.get('risks', []))}".lower()
        )

        # Filtering logic matching block
        if search_query and search_query not in combined_search_blob:
            continue
        if risk_filter != "ALL" and row["risk_level"] != risk_filter:
            continue

        with st.expander(f"📄 {row['filename']} — (Uploaded: {row['upload_date']})"):
            if row["risk_level"] == "HIGH":
                st.error(f"CRITICALITY RATING: {row['risk_level']}")
            elif row["risk_level"] == "MEDIUM":
                st.warning(f"CRITICALITY RATING: {row['risk_level']}")
            else:
                st.success(f"CRITICALITY RATING: {row['risk_level']}")

            st.markdown("#### **Summary Insights**")
            st.write(parsed_json.get("summary", "N/A"))

            col_x, col_y = st.columns(2)
            with col_x:
                st.markdown("**Companies Tracked**")
                for c in parsed_json.get("companies", []):
                    st.markdown(f"- {c}")
                st.markdown("**Products Tracked**")
                for p in parsed_json.get("products", []):
                    st.markdown(f"- {p}")
            with col_y:
                st.markdown("**Countries Tracked**")
                for co in parsed_json.get("countries", []):
                    st.markdown(f"- {co}")
                st.markdown("**Threats Found**")
                for r in parsed_json.get("risks", []):
                    st.markdown(f"- {r}")
