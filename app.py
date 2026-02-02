"""Contract Analysis & Risk Assessment Bot - Main Application"""

import streamlit as st
import json
from utils.file_parser import extract_text, preprocess_text, segment_into_clauses, extract_metadata
from utils.nlp_analyzer import ContractAnalyzer
from utils.risk_assessment import RiskAssessmentEngine
from utils.llm_integration import LLMIntegration
from utils.audit_logger import AuditLogger
from utils.pdf_export import PDFReportGenerator

# Configure Streamlit
st.set_page_config(
    page_title="Contract Analysis & Risk Assessment Bot",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
<style>
    .high-risk { color: #d32f2f; font-weight: bold; }
    .medium-risk { color: #f57c00; font-weight: bold; }
    .low-risk { color: #388e3c; font-weight: bold; }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "analysis_complete" not in st.session_state:
    st.session_state.analysis_complete = False
if "analysis_data" not in st.session_state:
    st.session_state.analysis_data = None

# Initialize components
analyzer = ContractAnalyzer()
risk_engine = RiskAssessmentEngine()
llm = LLMIntegration()
audit_log = AuditLogger()
pdf_gen = PDFReportGenerator()

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")
    tab = st.radio("Navigation", ["Analyze Contract", "Templates", "Audit Logs", "Help"])

# Main Title
st.title("📄 Contract Analysis & Risk Assessment Bot")
st.caption("AI-powered legal assistant for Indian SMEs - Understand contracts, identify risks, make informed decisions")

if tab == "Analyze Contract":
    st.header("📋 Contract Analysis")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        uploaded_file = st.file_uploader(
            "Upload a contract (PDF, DOCX, TXT)",
            type=["pdf", "docx", "txt"],
            help="Supported formats: PDF, DOCX, DOC, TXT"
        )
    
    with col2:
        analyze_button = st.button("🔍 Analyze", key="analyze_btn", use_container_width=True)
    
    if uploaded_file and analyze_button:
        try:
            with st.spinner("🔄 Analyzing contract..."):
                # Log file upload
                event_id = audit_log.log_file_upload(
                    filename=uploaded_file.name,
                    file_type=uploaded_file.type,
                    file_size=uploaded_file.size
                )
                
                # Extract text
                contract_text = extract_text(uploaded_file)
                if not contract_text:
                    st.error("❌ Could not extract text from file. Ensure it's a valid contract document.")
                else:
                    # Preprocess
                    cleaned_text = preprocess_text(contract_text)
                    clauses = segment_into_clauses(cleaned_text)
                    
                    # Log analysis start
                    audit_log.log_analysis_started(event_id, "General Contract")
                    
                    # Perform analysis
                    contract_type = analyzer.classify_contract_type(cleaned_text)
                    entities = analyzer.extract_named_entities(cleaned_text)
                    obligations = analyzer.identify_obligations(cleaned_text)
                    rights = analyzer.identify_rights(cleaned_text)
                    prohibitions = analyzer.identify_prohibitions(cleaned_text)
                    ambiguities = analyzer.detect_ambiguities(cleaned_text)
                    risky_clauses = analyzer.find_risky_clauses(cleaned_text)
                    
                    # Risk assessment
                    risk_score = risk_engine.calculate_contract_risk_score(clauses)
                    unfavorable_terms = risk_engine.identify_unfavorable_terms(cleaned_text)
                    compliance_check = risk_engine.check_compliance(cleaned_text)
                    
                    # Prepare analysis data
                    analysis_data = {
                        "contract_type": contract_type,
                        "entities": entities,
                        "clauses": analyzer.segment_clauses(cleaned_text),
                        "obligations": obligations,
                        "rights": rights,
                        "prohibitions": prohibitions,
                        "ambiguities": ambiguities,
                        "risky_clauses": risky_clauses,
                        "risk_score": risk_score,
                        "unfavorable_terms": unfavorable_terms,
                        "compliance": compliance_check,
                    }
                    
                    # Log completion
                    audit_log.log_analysis_completed(event_id, analysis_data)
                    
                    # Store in session
                    st.session_state.analysis_data = analysis_data
                    st.session_state.analysis_complete = True
        
        except Exception as e:
            st.error(f"❌ Error analyzing contract: {str(e)}")
            audit_log.log_error("ANALYSIS", str(e))
    
    # Display results
    if st.session_state.analysis_complete and st.session_state.analysis_data:
        data = st.session_state.analysis_data
        
        # Executive Summary
        st.header("📊 Executive Summary")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "Contract Type",
                data["contract_type"],
                delta="Identified"
            )
        
        with col2:
            risk_score = data["risk_score"]["overall_score"]
            severity = data["risk_score"]["severity"]
            color = "🔴" if severity == "high" else "🟡" if severity == "medium" else "🟢"
            st.metric("Risk Level", f"{color} {severity.upper()}", delta=f"{risk_score:.2f}")
        
        with col3:
            st.metric(
                "High-Risk Clauses",
                data["risk_score"]["high_risk_count"],
                delta="Found"
            )
        
        with col4:
            st.metric(
                "Compliance Score",
                f"{data['compliance']['compliance_score']:.0%}",
                delta="Evaluated"
            )
        
        # Tabs for detailed analysis
        tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
            "📋 Metadata", "⚠️ Risk Analysis", "📜 Clauses", 
            "💡 Recommendations", "✅ Compliance", "📥 Export"
        ])
        
        # Tab 1: Metadata
        with tab1:
            st.subheader("Contract Details")
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Parties Involved")
                for party in data["entities"].get("parties", []):
                    st.write(f"• {party}")
            
            with col2:
                st.subheader("Key Information")
                st.write(f"**Jurisdiction:** {data['entities'].get('jurisdiction', 'Not specified')}")
                st.write(f"**Dates Found:** {len(data['entities'].get('dates', []))}")
                st.write(f"**Financial Amounts:** {len(data['entities'].get('amounts', []))}")
        
        # Tab 2: Risk Analysis
        with tab2:
            st.subheader("Risk Assessment")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Risk Distribution:**")
                risk_data = data["risk_score"]
                st.write(f"🔴 High Risk: {risk_data['high_risk_count']}")
                st.write(f"🟡 Medium Risk: {risk_data['medium_risk_count']}")
                st.write(f"🟢 Low Risk: {risk_data['low_risk_count']}")
            
            with col2:
                st.write("**Risky Clauses Found:**")
                for risk_level, clauses in data["risky_clauses"].items():
                    if clauses:
                        st.write(f"\n{risk_level.upper()}:")
                        for clause in clauses[:2]:
                            st.write(f"• {clause[:80]}...")
        
        # Tab 3: Clauses
        with tab3:
            st.subheader("Contract Clauses")
            for clause in data["clauses"][:5]:
                with st.expander(clause.get("title", "Clause")):
                    st.write(clause.get("content", ""))
        
        # Tab 4: Recommendations
        with tab4:
            st.subheader("Recommendations & Alternatives")
            
            if data["unfavorable_terms"]:
                st.subheader("⚠️ Unfavorable Terms Found:")
                for term in data["unfavorable_terms"][:5]:
                    st.warning(f"**{term.get('term')}**: {term.get('issue')}")
            
            st.subheader("💡 Suggested Renegotiation Points:")
            alternatives = risk_engine.suggest_alternatives(
                " ".join([c.get("content", "") for c in data["clauses"][:3]]),
                data["risk_score"]["severity"]
            )
            for alt in alternatives[:5]:
                st.info(alt)
        
        # Tab 5: Compliance
        with tab5:
            st.subheader("Compliance Check")
            
            st.metric("Compliance Score", f"{data['compliance']['compliance_score']:.0%}")
            
            if data["compliance"]["issues"]:
                st.subheader("Issues Found:")
                for issue in data["compliance"]["issues"]:
                    st.warning(issue)
            
            if data["compliance"]["recommendations"]:
                st.subheader("Recommendations:")
                for rec in data["compliance"]["recommendations"]:
                    st.info(rec)
        
        # Tab 6: Export
        with tab6:
            st.subheader("Export Analysis Report")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("📄 Download as HTML"):
                    html_report = pdf_gen.generate_html_report(data)
                    st.download_button(
                        label="Download HTML Report",
                        data=html_report,
                        file_name="contract_analysis.html",
                        mime="text/html"
                    )
            
            with col2:
                if st.button("📋 Download as Text"):
                    text_report = pdf_gen.generate_text_report(data)
                    st.download_button(
                        label="Download Text Report",
                        data=text_report,
                        file_name="contract_analysis.txt",
                        mime="text/plain"
                    )
            
            with col3:
                if st.button("📊 Download as JSON"):
                    json_report = pdf_gen.generate_json_report(data)
                    st.download_button(
                        label="Download JSON Report",
                        data=json_report,
                        file_name="contract_analysis.json",
                        mime="application/json"
                    )

elif tab == "Templates":
    st.header("📋 SME-Friendly Contract Templates")
    
    # Load templates
    with open("templates/contract_templates.json", "r") as f:
        templates = json.load(f)
    
    for template_name, template_data in templates.items():
        with st.expander(f"📄 {template_name}"):
            st.write(f"**Description:** {template_data['description']}")
            st.write("\n---\n")
            st.text_area("Template Content", template_data["content"], height=300)
            
            st.download_button(
                label=f"Download {template_name}",
                data=template_data["content"],
                file_name=f"{template_name.replace(' ', '_').lower()}.txt",
                mime="text/plain"
            )

elif tab == "Audit Logs":
    st.header("📋 Audit Trail")
    
    audit_report = audit_log.generate_audit_report()
    
    if audit_report.get("total_events", 0) > 0:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Events", audit_report["total_events"])
        
        with col2:
            st.metric("Event Types", len(audit_report.get("event_summary", {})))
        
        with col3:
            st.metric("Last Activity", audit_report.get("last_event_time", "N/A")[:10])
        
        st.subheader("Recent Activity")
        for trail_item in audit_report.get("audit_trail", [])[-10:]:
            st.write(f"**{trail_item['timestamp']}** - {trail_item['event']}: {trail_item['details']}")
    else:
        st.info("No audit events yet. Analyze a contract to start creating audit logs.")

elif tab == "Help":
    st.header("❓ Help & Documentation")
    
    st.subheader("How to Use This Tool")
    st.write("""
    1. **Upload a Contract**: Click on the file uploader to select your contract (PDF, DOCX, or TXT)
    2. **Click Analyze**: The AI will analyze the contract and identify risks
    3. **Review Results**: Check the risk assessment, clauses, and recommendations
    4. **Export Report**: Download the analysis as HTML, Text, or JSON
    """)
    
    st.subheader("Contract Types Supported")
    st.write("""
    • Employment Agreements
    • Vendor Contracts
    • Lease Agreements
    • Partnership Deeds
    • Service Contracts
    • NDAs & Confidentiality Agreements
    """)
    
    st.subheader("Risk Levels")
    st.write("""
    • 🔴 **HIGH RISK**: Critical issues requiring immediate attention
    • 🟡 **MEDIUM RISK**: Important concerns to address
    • 🟢 **LOW RISK**: Minor items or standard terms
    """)
    
    st.subheader("Disclaimer")
    st.warning("""
    This tool is designed to assist with contract analysis and is powered by AI. 
    The analysis should NOT be considered legal advice. Always consult with a qualified 
    legal professional before signing any contract or making important business decisions.
    """)
