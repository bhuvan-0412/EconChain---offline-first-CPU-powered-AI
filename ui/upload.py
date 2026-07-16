import streamlit as st
from services.pdf_reader import extract_text_from_pdf
from services.ocr import extract_text_from_image
from services.llm import analyze_supply_chain_text, check_ollama_status
from utils.helpers import clean_extracted_text
from database.queries import insert_document, insert_extracted_data, insert_audit_log
import json



def show_upload():
    st.title("📤 Upload & Analyze Documents")

    # Pre-flight startup check
    ollama_ok, ollama_err = check_ollama_status()
    if not ollama_ok:
        st.error(f"⚠️ AI Server Unavailable: {ollama_err}")
        st.warning(
            "Please make sure the local AI server (llama-server) is running before attempting to analyze files. "
            "See the README for startup instructions."
        )

    st.markdown("---")

    # --- WHAT YOU CAN UPLOAD SECTION ---
    st.markdown("### 📋 What kind of documents can I upload?")
    st.markdown(
        "This app is built to read files about business, shipping, and trade. Here is what works best:"
    )

    col1, col2 = st.columns(2)
    with col1:
        with st.expander("📄 Text Documents (PDF)", expanded=True):
            st.markdown("""
            * **Company Risk Reports:** Reports that talk about business problems, shortages, or factory issues.
            * **Logistics & Shipping Guides:** Manuals on how goods are sent from one country to another.
            * **Economic & Trade News:** Articles or reports about new taxes, tariffs, or port delays.
            """)

    with col2:
        with st.expander("🖼️ Images of Documents (PNG, JPG)", expanded=True):
            st.markdown("""
            * **Shipping Receipts & Bills:** Clear pictures of shipping forms showing who sent what.
            * **Customs Forms:** Papers that show where products came from and where they are going.
            * **Invoices & Store Receipts:** Lists of orders, items, prices, and seller names.
            """)

    st.markdown("---")

    # --- UPLOAD SECTION ---
    st.markdown("### ⚡ Upload Your File")
    uploaded_file = st.file_uploader(
        "Drag and drop your file here (PDF or Image)",
        type=["pdf", "png", "jpg", "jpeg"],
    )

    if uploaded_file is not None:
        filename = uploaded_file.name
        file_type = uploaded_file.type
        file_bytes = uploaded_file.read()

        st.success(f"Ready to scan: {filename}")

        st.markdown("#### 🎯 What is inside this file? (Check all that apply)")
        st.checkbox("Company names or brands", key="cb_companies")
        st.checkbox("Countries, shipping routes, or locations", key="cb_countries")
        st.checkbox("Business risks, money problems, or delays", key="cb_risks")

        if st.button("🚀 Start AI Analysis"):
            # Verify AI server is still reachable before sending the document
            ollama_ok, ollama_err = check_ollama_status()
            if not ollama_ok:
                st.error(f"Cannot start analysis: {ollama_err}")
                return

            # Step 1: Read the text
            with st.spinner("Reading the text from your file..."):
                if "pdf" in file_type.lower():
                    raw_text = extract_text_from_pdf(file_bytes)
                else:
                    raw_text = extract_text_from_image(file_bytes)

                cleaned_text = clean_extracted_text(raw_text)

            if not cleaned_text.strip() or cleaned_text.startswith("Error"):
                if cleaned_text.startswith("Error"):
                    st.error(cleaned_text)
                else:
                    st.error(
                        "We couldn't read any text from this file. Please make sure the text is clear and readable."
                    )
                return

            # Step 2: Send to Local AI
            st.info("Text found! Sending it to the local AI model...")

            with st.spinner(
                "AI is analyzing the text (this runs entirely on your computer)..."
            ):
                structured_analysis = analyze_supply_chain_text(cleaned_text)
                if structured_analysis.get("_validation_failed"):
                    st.error(
                        structured_analysis.get(
                            "summary",
                            "Extraction failed due to invalid schema/format returned by the model.",
                        )
                    )
                    with st.expander("🛠️ View Raw Data (JSON)"):
                        st.json(structured_analysis)
                    return
                risk_level = structured_analysis.get("risk_level", "MEDIUM").upper()

            # Step 3: Save to Database
            try:
                with st.spinner("Saving results to your local history..."):
                    doc_id = insert_document(
                        st.session_state["user_id"], filename, file_type, cleaned_text
                    )
                    insert_extracted_data(
                        user_id=st.session_state["user_id"],
                        document_id=doc_id,
                        extracted_json=json.dumps(structured_analysis),
                        risk_level=risk_level,
                    )
                    insert_audit_log(
                        st.session_state["username"],
                        "DOCUMENT_INGESTION",
                        f"Analyzed and ingested document '{filename}' (Type: {file_type}, Risk: {risk_level})."
                    )
            except Exception as e:
                import logging
                logging.getLogger(__name__).error(f"Database insertion error: {e}", exc_info=True)
                st.error("⚠️ Failed to save results to database. Please check your database space and permissions.")
                return

            st.success("All done! Your analysis is saved.")
            st.markdown("---")

            # --- ✨ CLEAN & INFORMATIVE REPORT ✨ ---
            st.subheader("💡 EconChain AI Intelligence Report")

            # Top row: Visual Cards for Status
            metric_col1, metric_col2, metric_col3 = st.columns(3)

            with metric_col1:
                if risk_level == "HIGH":
                    st.error("🚨 THREAT LEVEL: HIGH RISK")
                elif risk_level == "MEDIUM":
                    st.warning("⚠️ THREAT LEVEL: MEDIUM RISK")
                else:
                    st.success("✅ THREAT LEVEL: LOW RISK")

            with metric_col2:
                st.metric(
                    "Companies/Places Found",
                    len(structured_analysis.get("entities", [])),
                )
            with metric_col3:
                st.metric("Risks Identified", len(structured_analysis.get("risks", [])))

            # Fixed Executive Summary box using plain st.info
            st.markdown("### 📝 Executive Summary")
            st.info(structured_analysis.get("summary", "No summary generated."))

            # Two column breakdown for quick reading
            data_col1, data_col2 = st.columns(2)

            with data_col1:
                st.markdown("#### 🏢 Key Players & Places")
                entities = structured_analysis.get("entities", [])
                if entities:
                    for entity in entities:
                        st.markdown(f"🔹 **{entity}**")
                else:
                    st.write("*None found.*")

            with data_col2:
                st.markdown("#### 🔴 Threats & Risks Found")
                risks = structured_analysis.get("risks", [])
                if risks:
                    for risk in risks:
                        st.markdown(f"- {risk}")
                else:
                    st.write("*None found.*")

            st.markdown("---")

            # Supply Chain Maps and Action Items rows
            st.markdown("#### 🗺️ Shipping & Supply Chain Connections")
            supply_chains = structured_analysis.get("supply_chain", [])
            if supply_chains:
                for link in supply_chains:
                    st.markdown(f"📦 {link}")
            else:
                st.write("*No direct connections mentioned.*")

            st.markdown("#### 🎯 Recommended Next Steps")
            insights = structured_analysis.get(
                "recommendations", []
            ) or structured_analysis.get("key_insights", [])
            if insights:
                for insight in insights:
                    st.markdown(f"💡 *{insight}*")
            else:
                st.write("*No steps found.*")

            # Developer raw data dropdown
            with st.expander("🛠️ View Raw Data (JSON)"):
                st.json(structured_analysis)
