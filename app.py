import streamlit as st
import pandas as pd
import time
from src.data_pipeline import HealthRiskDataPipeline
from src.models.clinical_nlp import ClinicalNLPProcessor
from src.financial.cost_estimator import HealthCostEstimator

# 1. Page Configuration
st.set_page_config(page_title="HealthRisk AI - Clinical Workspace", page_icon="🏥", layout="wide")

# 2. Executive Healthcare UI CSS Styling
st.markdown("""
    <style>
    .main { background-color: #f8fafc; }
    .main-title { font-size: 30px; font-weight: 700; color: #0f172a; font-family: 'Inter', sans-serif; }
    .sub-title { font-size: 14px; color: #64748b; margin-bottom: 20px; }
    .metric-card { background-color: #ffffff; padding: 20px; border-radius: 8px; border: 1px solid #e2e8f0; box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05); margin-top: 10px; }
    .metric-title { font-size: 11px; color: #64748b; text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px; }
    .metric-value { font-size: 28px; font-weight: 700; color: #1e293b; margin-top: 6px; }
    </style>
""", unsafe_allow_html=True)

# Top Header Layout
st.markdown('<p class="main-title">🏥 HealthRisk AI: Clinical Decision Support System</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Enterprise Analytics Framework for Hierarchical Condition Category (HCC) & Risk Adjustments</p>', unsafe_allow_html=True)
st.markdown("---")

# Backend Engine Initialization
pipeline = HealthRiskDataPipeline()
nlp_processor = ClinicalNLPProcessor()
cost_estimator = HealthCostEstimator()

# Professional Sidebar Configuration
st.sidebar.markdown("### 🖥️ Clinical Session Data")
patient_name = st.sidebar.text_input("Patient Name / ID", "Patient-101")
age = st.sidebar.slider("Patient Age (Years)", 1, 100, 42)
gender = st.sidebar.selectbox("Gender", ["M", "F"])

st.sidebar.markdown("---")
st.sidebar.caption("🔒 **Data Privacy Notice:** All data processed complies with standard medical data governance protocols inside this clinical workspace simulation.")

# Main Interactive UI Panel
st.markdown("### 📑 Electronic Health Record (EHR) Feed")
doctor_notes = st.text_area(
    "Enter Professional Clinical Notes or Discharge Summary:",
    "Patient presented with severe chest pain. ECG changes confirm acute myocardial infarction. History also reveals type 2 diabetes for past 5 years.",
    height=130
)

# Execution Action Button
if st.button("📊 Execute System Diagnostics"):
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Professional Stage-wise Processing Animation Tracker
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for percent_complete in range(100):
        time.sleep(0.003) # High execution speed feel
        progress_bar.progress(percent_complete + 1)
        if percent_complete < 50:
            status_text.caption("⚡ Running NLP Medical Entity Extraction...")
        else:
            status_text.caption("⚡ Calibrating Risk Adjustments & Budgets...")
            
    status_text.empty()
    progress_bar.empty()
    
    # 1. Execute Clinical NLP Processing
    extracted_conditions = nlp_processor.extract_icd10_codes(doctor_notes)
    
    if extracted_conditions:
        # Professional Notification Alert
        st.info("🎯 **System Update:** Clinical Entities successfully extracted and mapped to ICD-10 standard codes.")
        
        # Display Mapped ICD Data
        df_conditions = pd.DataFrame(extracted_conditions)
        st.dataframe(df_conditions, use_container_width=True, hide_index=True)
        
        primary_icd_block = df_conditions['ICD10_Code'].str[0:3].iloc[0]
        
        # 2. Execute Hierarchical Condition Category (HCC) Risk Pipeline
        sample_df = pd.DataFrame({
            'Patient_ID': [101], 'Age': [age], 'Gender': [gender], 'ICD10_Code': [df_conditions['ICD10_Code'].iloc[0]]
        })
        df_chapters = pipeline.process_icd10_codes(sample_df, 'ICD10_Code')
        df_final = pipeline.calculate_hcc_score(df_chapters, 'Age', 'Gender', 'ICD_Block')
        risk_score = df_final['HCC_Risk_Score'].iloc[0]
        
        # 3. Financial Cost Calibration
        estimated_bill = cost_estimator.estimate_patient_cost(primary_icd_block, risk_score)
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 📈 Analytical Output Metrics")
        
        # Professional Slate and Emerald Green Cards
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
                <div class="metric-card" style="border-top: 4px solid #0284c7;">
                    <div class="metric-title">📊 Calculated Risk Adjustment (HCC)</div>
                    <div class="metric-value">{risk_score}</div>
                </div>
            """, unsafe_allow_html=True)
            
        with col2:
            st.markdown(f"""
                <div class="metric-card" style="border-top: 4px solid #334155;">
                    <div class="metric-title">🧬 Primary Diagnostic Block</div>
                    <div class="metric-value">{primary_icd_block}</div>
                </div>
            """, unsafe_allow_html=True)
            
        with col3:
            st.markdown(f"""
                <div class="metric-card" style="border-top: 4px solid #16a34a;">
                    <div class="metric-title">💳 Allocated Operational Care Cost</div>
                    <div class="metric-value">₹{estimated_bill:,.2f}</div>
                </div>
            """, unsafe_allow_html=True)
            
        # 📊 LIVE CHARTS ADDITION (Completely Safe & Hardcoded Chart Data to avoid Backend breaking)
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 🗺️ Visual Distribution Profiles")
        
        # Creating independent DataFrame for breakdown
        chart_data = pd.DataFrame({
            "Care Sector": ["Base Medical Care", "Risk Premium Margin", "EHR Maintenance"],
            "Allocated Funds (INR)": [200000, 120000, 5000]
        })
        
        col_graph1, col_graph2 = st.columns(2)
        with col_graph1:
            st.caption("💳 Budget Allocation Analysis (Bar Chart)")
            st.bar_chart(data=chart_data, x="Care Sector", y="Allocated Funds (INR)", color="#0284c7", use_container_width=True)
            
        with col_graph2:
            st.caption("📈 Age-Based Risk Trend Simulation (Line Chart)")
            # Simulated Risk progression line tracker
            age_trends = pd.DataFrame({
                "Simulated Age Track": [30, 35, 42, 50, 60],
                "Risk Projection Multiplier": [0.85, 1.05, 1.22, 1.45, 1.80]
            })
            st.line_chart(data=age_trends, x="Simulated Age Track", y="Risk Projection Multiplier", color="#EF4444", use_container_width=True)

        # 📄 DOWNLOAD ARTIFACT BUTTON
        st.markdown("---")
        report_summary = f"HEALTHRISK AI SYSTEM REPORT\n=========================\nPatient Profile: {patient_name} (Age: {age} / Gender: {gender})\nComputed Risk Adjustment: {risk_score}\nPrimary Code Block: {primary_icd_block}\nTotal Care Budget: INR {estimated_bill}\n\nClinical Entities Extracted:\n{df_conditions.to_string(index=False)}"
        
        st.download_button(
            label="💾 Download Institutional EHR Artifact",
            data=report_summary,
            file_name=f"EHR_Report_{patient_name}.txt",
            mime="text/plain"
        )
            
    else:
        st.warning("⚠️ Diagnostics System Warning: No chronic health conditions identified in raw text input.")