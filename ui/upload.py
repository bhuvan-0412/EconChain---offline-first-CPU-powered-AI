import streamlit as st
from services.pdf_reader import extract_text_from_pdf
from services.ocr import extract_text_from_image
from services.llm import analyze_supply_chain_text
from utils.helpers import clean_extracted_text
from database.queries import insert_document, insert_extracted_data
import json
import pandas as pd

def render_connectivity_flowchart(story_data):
    """Generates a clean, top-down flowchart using native Streamlit tools."""
    st.markdown("#### 📊 Visual Connection Map")
    st.markdown("This chart shows how this event connects to different countries and risks:")

    countries = story_data.get("countries", [])
    companies = story_data.get("companies", [])
    risks = story_data.get("risks", [])

    dot_code = """
    digraph G {
        background="transparent";
        rankdir=TB;
        node [fontname="Arial", fontsize=11, shape=box, style="filled,rounded", color="#262730", fontcolor="white"];
        edge [color="#555555", arrowhead=vee, arrowsize=0.8];
        
        CORE [label="🚨 MAIN EVENT", fillcolor="#ff4b4b", fontcolor="white", style="filled", shape=ellipse];
    """

    if countries:
        dot_code += '\n        subgraph cluster_countries { label="📍 Affected Countries"; fontcolor="#00a8ff"; color="#00a8ff"; style=dashed;\n'
        for i, country in enumerate(countries):
            dot_code += f'            C_{i} [label="{country}", fillcolor="#00a8ff", fontcolor="white"];\n'
            dot_code += f'            CORE -> C_{i};\n'
        dot_code += '        }\n'

    if companies:
        dot_code += '\n        subgraph cluster_companies { label="🏢 Affected Companies"; fontcolor="#2ecc71"; color="#2ecc71"; style=dashed;\n'
        for i, company in enumerate(companies):
            dot_code += f'            B_{i} [label="{company}", fillcolor="#2ecc71", fontcolor="white"];\n'
            dot_code += f'            CORE -> B_{i};\n'
        dot_code += '        }\n'

    if risks:
        dot_code += '\n        subgraph cluster_risks { label="🔺 Identified Risks"; fontcolor="#e74c3c"; color="#e74c3c"; style=dashed;\n'
        for i, risk in enumerate(risks):
            short_risk = (risk[:35] + '...') if len(risk) > 35 else risk
            dot_code += f'            R_{i} [label="{short_risk}", fillcolor="#e74c3c", fontcolor="white"];\n'
            dot_code += f'            CORE -> R_{i};\n'
        dot_code += '        }\n'

    dot_code += "\n    }"
    st.graphviz_chart(dot_code, use_container_width=True)

def show_upload():
    st.title("📤 News & Document Analysis Dashboard")
    st.markdown("---")
    
    st.markdown("### ⚡ Upload Your Document or News Article")
    uploaded_file = st.file_uploader(
        "Upload a PDF or image file containing economic or supply chain news", 
        type=["pdf", "png", "jpg", "jpeg"]
    )
    
    if uploaded_file is not None:
        filename = uploaded_file.name
        file_type = uploaded_file.type
        file_bytes = uploaded_file.read()
        st.success(f"File loaded successfully: {filename}")
        
        if st.button("🚀 Start AI Analysis"):
            with st.spinner("Extracting text from document..."):
                if "pdf" in file_type.lower():
                    raw_text = extract_text_from_pdf(file_bytes)
                else:
                    raw_text = extract_text_from_image(file_bytes)
                cleaned_text = clean_extracted_text(raw_text)
            
            if not cleaned_text.strip() or cleaned_text.startswith("Error"):
                st.error("Could not read text. Please make sure the document or image is clear.")
                return

            st.info("Splitting the document into separate news stories...")
            with st.spinner("Analyzing stories using local AI..."):
                structured_analysis = analyze_supply_chain_text(cleaned_text)
            
            st.session_state["segmented_analysis"] = structured_analysis
            st.session_state["active_file"] = filename
            
            with st.spinner("Saving results to the database..."):
                # Clean database call without tracking arguments
                doc_id = insert_document(
                    st.session_state["user_id"], 
                    filename, 
                    file_type, 
                    cleaned_text
                )
                insert_extracted_data(
                    user_id=st.session_state["user_id"],
                    document_id=doc_id,
                    extracted_json=json.dumps(structured_analysis),
                    risk_level="DYNAMIC"
                )
            st.success("Analysis complete!")

    # --- RENDER THE OUTPUT WORKSPACE ---
    if "segmented_analysis" in st.session_state:
        analysis_data = st.session_state["segmented_analysis"]
        filename = st.session_state["active_file"]
        stories = analysis_data.get("detected_stories", [])
        
        if not stories:
            st.warning("No separate stories could be found in this document.")
            return
            
        st.markdown("---")
        st.subheader("💡 Analysis Workspace")
        
        tab_names = [story.get("story_title", f"Story {i+1}") for i, story in enumerate(stories)]
        ui_tabs = st.tabs(tab_names)
        
        for index, current_tab in enumerate(ui_tabs):
            with current_tab:
                story_data = stories[index]
                risk_level = story_data.get("risk_level", "MEDIUM").upper()
                
                # Top Metrics
                col_m1, col_m2, col_m3 = st.columns(3)
                with col_m1:
                    if risk_level == "HIGH": st.error("🚨 RISK LEVEL: HIGH")
                    elif risk_level == "MEDIUM": st.warning("⚠️ RISK LEVEL: MEDIUM")
                    else: st.success("✅ RISK LEVEL: LOW")
                with col_m2: st.metric(label="Involved Companies", value=len(story_data.get("companies", [])))
                with col_m3: st.metric(label="Found Risks", value=len(story_data.get("risks", [])))
                
                # Summary Section
                st.markdown("### 📋 Story Summary")
                st.info(story_data.get('summary', 'No summary available.'))
                
                # Root Causes & Profiting Entities
                dive_col1, dive_col2 = st.columns(2)
                with dive_col1:
                    st.markdown("#### ⚙️ Root Causes")
                    for cause in story_data.get("root_causes", []): st.markdown(f"🔍 *{cause}*")
                with dive_col2:
                    st.markdown("#### 💰 Who Benefits / Profits?")
                    for winner in story_data.get("profitable_entities", []): st.markdown(f"🟢 **{winner}**")
                
                st.markdown("---")
                
                # Flowchart Component
                render_connectivity_flowchart(story_data)
                
                st.markdown("---")
                
                # ========================================================
                # 📊 SIMULATOR 1: MARKET SCENARIO PROJECTION
                # ========================================================
                st.markdown("### 📈 Step 1: Select a Market Scenario")
                
                scenario = st.radio(
                    "Select Scenario:",
                    ["Normal Case (As Is)", "Worse Case (Supply Shock)", "Government Intervention"],
                    horizontal=True,
                    key=f"scen_{index}"
                )
                
                multiplier = 1.5 if risk_level == "HIGH" else (1.1 if risk_level == "MEDIUM" else 0.8)
                
                if scenario == "Normal Case (As Is)":
                    gdp_impact = f"-{1.2 * multiplier:.1f}%"
                    margin_squeeze = f"-{3.5 * multiplier:.1f}%"
                    disruption_index = "Moderate"
                elif scenario == "Worse Case (Supply Shock)":
                    gdp_impact = f"-{3.8 * multiplier:.1f}%"
                    margin_squeeze = f"-{9.2 * multiplier:.1f}%"
                    disruption_index = "High / Severe"
                else:
                    gdp_impact = f"-{2.1 * multiplier:.1f}%"
                    margin_squeeze = f"-{5.0 * multiplier:.1f}%"
                    disruption_index = "Low / Managed"
                    
                matrix_df = pd.DataFrame({
                    "Economic Indicator": ["Estimated GDP Drop", "Company Profit Loss", "Supply Chain Delays"],
                    "Predicted Impact": [gdp_impact, margin_squeeze, disruption_index]
                })
                st.table(matrix_df)
                
                st.markdown("---")
                
                # ========================================================
                # 🛡️ SIMULATOR 2: INTERACTIVE ACTION PLAYBOOK
                # ========================================================
                st.markdown("### 🛠️ Step 2: Choose Defensive Actions")
                
                play_col1, play_col2 = st.columns(2)
                mitigation_score = 0
                
                with play_col1:
                    st.markdown("**Supply Chain Actions**")
                    opt1 = st.checkbox("🔄 Find suppliers in other regions", key=f"opt1_{index}")
                    opt2 = st.checkbox("📦 Build extra inventory safety stock", key=f"opt2_{index}")
                    if opt1: mitigation_score += 30
                    if opt2: mitigation_score += 25
                    
                with play_col2:
                    st.markdown("**Financial Actions**")
                    opt3 = st.checkbox("💱 Use foreign currency exchange hedges", key=f"opt3_{index}")
                    opt4 = st.checkbox("📜 Change payment terms with vendors", key=f"opt4_{index}")
                    if opt3: mitigation_score += 25
                    if opt4: mitigation_score += 20
                
                base_threat = 85 if risk_level == "HIGH" else (50 if risk_level == "MEDIUM" else 20)
                residual_risk = max(0.0, float(base_threat - mitigation_score))
                
                st.markdown("#### Live Protection Status")
                if residual_risk > 60:
                    st.error(f"💥 Remaining Risk: {residual_risk:.1f}% / SYSTEM IS UNPROTECTED")
                elif residual_risk > 25:
                    st.warning(f"⚠️ Remaining Risk: {residual_risk:.1f}% / PARTIALLY PROTECTED")
                else:
                    st.success(f"🛡️ Remaining Risk: {residual_risk:.1f}% / FULLY PROTECTED & SECURE")
                
                st.markdown("---")
                
                # Entities Breakdown Lists
                b_col1, b_col2 = st.columns(2)
                with b_col1:
                    st.markdown("#### 🏢 Companies Mentioned")
                    for c in story_data.get("companies", []): st.markdown(f"🔹 **{c}**")
                    st.markdown("#### 📦 Impacted Products & Commodities")
                    for p in story_data.get("products", []): st.markdown(f"📦 {p}")
                with b_col2:
                    st.markdown("#### 🌍 Countries & Locations")
                    for co in story_data.get("countries", []): st.markdown(f"📍 **{co}**")
                    st.markdown("#### 📊 Key Economic Indicators")
                    for ind in story_data.get("economic_indicators", []): st.markdown(f"📈 *{ind}*")
                
                st.markdown("---")
                
                # Risks and Recommendations Layout (String string bug fix remains safe)
                col_r, col_rc = st.columns(2)
                with col_r:
                    st.markdown("#### 🔴 Specific Threats Found")
                    for r in story_data.get("risks", []): st.markdown(f"🔺 {r}")
                with col_rc:
                    st.markdown("#### 🎯 Recommended Action Steps")
                    recs = story_data.get("recommendations", [])
                    if isinstance(recs, str):
                        st.markdown(f"💡 {recs}")
                    else:
                        for rec in recs: st.markdown(f"💡 {rec}")
                
                st.markdown("---")
                tab_df = pd.DataFrame({
                    "Metric": ["Story Title", "Base Risk Level", "Remaining Risk Score", "Selected Scenario"],
                    "Value": [tab_names[index], risk_level, f"{residual_risk:.1f}%", scenario]
                })
                st.download_button(
                    label=f"📥 Download Report for {tab_names[index]} (CSV)",
                    data=tab_df.to_csv(index=False).encode('utf-8'),
                    file_name=f"EconChain_Report_{index}_{filename}.csv",
                    mime="text/csv",
                    key=f"dl_{index}"
                )