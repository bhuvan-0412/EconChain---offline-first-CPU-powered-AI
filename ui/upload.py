import streamlit as st
from services.pdf_reader import extract_text_from_pdf
from services.ocr.py import extract_text_from_image # corrected path standard
from services.ocr import extract_text_from_image
from services.llm import analyze_supply_chain_text
from utils.helpers import clean_extracted_text
from database.queries import insert_document, insert_extracted_data
import json

def show_upload():
    st.title("📤 Intelligence Intake Pipeline")
    st.markdown("---")
    
    uploaded_file = st.file_uploader("Upload Supply Chain Document / Ledger Image", type=["pdf", "png", "jpg", "jpeg"])
    
    if uploaded_file is not None:
        file_bytes = uploaded_file.read()
        filename = uploaded_file.name
        file_type = uploaded_file.type
        
        st.success(f"File uploaded successfully: {filename}")
        
        if st.button("🚀 Run Local Analysis Pipeline"):
            with st.spinner("Extracting raw document text..."):
                if "pdf" in file_type.lower():
                    raw_text = extract_text_from_pdf(file_bytes)
                else:
                    raw_text = extract_text_from_image(file_bytes)
                
                cleaned_text = clean_extracted_text(raw_text)
            
            if not cleaned_text.strip() or cleaned_text.startswith("Error"):
                st.error("Could not extract any structural text from the provided file source.")
                return

            st.info("Raw text successfully isolated. Dispatching to local Ollama runtime context...")
            
            with st.spinner("Running local qwen2.5:3b synthesis (CPU execution mode)..."):
                structured_analysis = analyze_supply_chain_text(cleaned_text)
                risk_level = structured_analysis.get("risk_level", "MEDIUM").upper()
            
            with st.spinner("Persisting analytical state records to SQLite..."):
                doc_id = insert_document(st.session_state["user_id"], filename, file_type, cleaned_text)
                insert_extracted_data(
                    user_id=st.session_state["user_id"],
                    document_id=doc_id,
                    extracted_json=json.dumps(structured_analysis),
                    risk_level=risk_level
                )
                
            st.success("Analysis cycle completed! Data saved securely.")
            
            # Show live output summary
            st.markdown("### 📊 Immediate Output Stream")
            st.json(structured_analysis)