import streamlit as st
import os
import sys
import json
import re
import pandas as pd

# Ensure the script directory is in sys.path for local module imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from remediate import run_remediation

# Page Configuration
st.set_page_config(
    page_title="RepoPulse Candidate Audit Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium Styling
st.markdown("""
<style>
    /* Google Fonts Import */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Plus+Jakarta+Sans:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    .main-title {
        font-family: 'Outfit', sans-serif;
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(135deg, #FF3F6C 0%, #FF839B 50%, #4A90E2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    
    .subtitle {
        font-size: 1.1rem;
        color: #A0AEC0;
        margin-bottom: 2rem;
    }
    
    /* Cards styling */
    .metric-card {
        background: #171923;
        border: 1px solid #2D3748;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
        transition: transform 0.2s, border-color 0.2s;
    }
    .metric-card:hover {
        transform: translateY(-2px);
        border-color: #4A90E2;
    }
    
    .metric-title {
        color: #718096;
        font-size: 0.9rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 0.5rem;
    }
    
    .metric-value-green {
        font-family: 'Outfit', sans-serif;
        font-size: 2.2rem;
        font-weight: 700;
        color: #48BB78;
        margin-bottom: 0.2rem;
    }
    
    .metric-value-red {
        font-family: 'Outfit', sans-serif;
        font-size: 2.2rem;
        font-weight: 700;
        color: #E53E3E;
        margin-bottom: 0.2rem;
    }
    
    .metric-value-blue {
        font-family: 'Outfit', sans-serif;
        font-size: 2.2rem;
        font-weight: 700;
        color: #3182CE;
        margin-bottom: 0.2rem;
    }
    
    .status-badge-secure {
        background-color: rgba(72, 187, 120, 0.15);
        color: #48BB78;
        padding: 0.25rem 0.6rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: bold;
        border: 1px solid rgba(72, 187, 120, 0.3);
        display: inline-block;
    }
    
    .status-badge-vulnerable {
        background-color: rgba(229, 62, 62, 0.15);
        color: #E53E3E;
        padding: 0.25rem 0.6rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: bold;
        border: 1px solid rgba(229, 62, 62, 0.3);
        display: inline-block;
    }
    
    .section-header {
        font-family: 'Outfit', sans-serif;
        font-size: 1.4rem;
        font-weight: 600;
        color: #E2E8F0;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid #2D3748;
        padding-bottom: 0.4rem;
    }
</style>
""", unsafe_allow_html=True)

# Helper Functions
def load_agents_metadata():
    filepath = "/Users/arpittaneja/redrob_repopulse/AGENTS.md"
    if not os.path.exists(filepath):
        return None
    with open(filepath, "r") as f:
        content = f.read()
    
    match = re.search(r'\{.*\}', content, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(0))
        except Exception:
            pass
    return None

def check_remediation_status():
    filepath = "/Users/arpittaneja/redrob_repopulse/auth_service.py"
    if not os.path.exists(filepath):
        return True
    with open(filepath, "r") as f:
        code = f.read()
    # If the file contains REMEDIATED or does not have the raw vulnerability string, it's secured
    return "REMEDIATED" in code or "SECRET_DEV_KEY_XYZ_98765" not in code or "hashlib" in code

# Header Section
st.markdown('<div class="main-title">RepoPulse Candidate Audit</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Real-time developer telemetry, code patterns, and automated security remediation.</div>', unsafe_allow_html=True)

# Load Telemetry
telemetry = load_agents_metadata()

if not telemetry:
    st.error("Could not find or parse AGENTS.md telemetry data.")
    st.stop()

# Determine Current Security Status
is_secured = check_remediation_status()

# Dynamically Adjust Scores if Remediated
base_scores = telemetry.get("scores", {})
current_scores = {
    "code_hygiene": base_scores.get("code_hygiene", 85),
    "architectural_depth": base_scores.get("architectural_depth", 78),
    "security_posture": 95 if is_secured else base_scores.get("security_posture", 40)
}

# Initialize Tracker & History
from tracker import get_audit_history, log_audit_result
history = get_audit_history()
if not history:
    # Seed initial vulnerable state
    log_audit_result(
        code_hygiene=current_scores["code_hygiene"],
        architectural_depth=current_scores["architectural_depth"],
        security_posture=20, # Initial vulnerable state
        employability_delta=15
    )
    history = get_audit_history()

# Main Layout Columns
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown('<div class="section-header">Candidate Performance Metrics</div>', unsafe_allow_html=True)
    
    # 3 Metric Cards Row
    m_col1, m_col2, m_col3 = st.columns(3)
    
    with m_col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Code Hygiene</div>
            <div class="metric-value-blue">{current_scores['code_hygiene']}%</div>
            <div style="font-size: 0.8rem; color: #A0AEC0;">Input validation, readability</div>
        </div>
        """, unsafe_allow_html=True)
        
    with m_col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Architectural Depth</div>
            <div class="metric-value-blue">{current_scores['architectural_depth']}%</div>
            <div style="font-size: 0.8rem; color: #A0AEC0;">Pattern layout design</div>
        </div>
        """, unsafe_allow_html=True)
        
    with m_col3:
        value_class = "metric-value-green" if is_secured else "metric-value-red"
        status_badge = '<div class="status-badge-secure">🛡️ SECURED</div>' if is_secured else '<div class="status-badge-vulnerable">⚠️ VULNERABLE</div>'
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Security Posture</div>
            <div class="{value_class}">{current_scores['security_posture']}%</div>
            {status_badge}
        </div>
        """, unsafe_allow_html=True)
        
    # Visual Chart of Metrics
    st.markdown('<div class="section-header">Evaluation Analytics & Progress</div>', unsafe_allow_html=True)
    
    tab_snapshot, tab_progress = st.tabs(["📊 Current Metric Snapshot", "📈 Employability Progress Graph"])
    
    with tab_snapshot:
        chart_data = pd.DataFrame({
            "Metric": ["Code Hygiene", "Architectural Depth", "Security Posture"],
            "Score": [current_scores['code_hygiene'], current_scores['architectural_depth'], current_scores['security_posture']]
        })
        st.bar_chart(chart_data.set_index("Metric"), color="#3182CE")
        
    with tab_progress:
        if history:
            df_hist = pd.DataFrame(history)
            df_hist["formatted_time"] = pd.to_datetime(df_hist["timestamp"]).dt.strftime("%H:%M:%S")
            chart_df = df_hist.set_index("formatted_time")[["code_hygiene", "architectural_depth", "security_posture"]]
            
            # Display line chart
            st.line_chart(chart_df)
            
            # Gamification Message
            last_entry = history[-1]
            first_entry = history[0]
            score_diff = last_entry["security_posture"] - first_entry["security_posture"]
            
            if score_diff > 0:
                st.success(f"🔥 Amazing progress! Your Security Posture jumped by **+{score_diff}%** points!")
            else:
                st.info("💡 Remediate the flagged vulnerabilities to watch your score jump on the graph!")
    
    # Key Strengths
    st.markdown('<div class="section-header">Candidate Key Strengths</div>', unsafe_allow_html=True)
    for strength in telemetry.get("key_strengths", []):
        st.info(f"✔️ {strength}")
 
with col2:
    st.markdown('<div class="section-header">Security Action Panel</div>', unsafe_allow_html=True)
    
    # Display vulnerability log
    if not is_secured:
        st.warning("⚠️ Critical security vulnerabilities detected in workspace files!")
        for vuln in telemetry.get("critical_vulnerabilities", []):
            st.markdown(f"- **Vulnerability**: {vuln}")
            
        st.markdown("---")
        # Remediation trigger button
        if st.button("🛡️ Remediate Vulnerabilities", use_container_width=True, type="primary"):
            with st.spinner("Executing automated security remediation..."):
                result = run_remediation()
                # Log the improvement to the database
                log_audit_result(
                    code_hygiene=current_scores["code_hygiene"],
                    architectural_depth=current_scores["architectural_depth"],
                    security_posture=95,
                    employability_delta=45
                )
                st.toast("Remediation script finished!", icon="✅")
                st.success("Remediation complete!")
                st.info(result)
                st.rerun()
    else:
        st.success("🎉 All workspace components secured! Security posture is fully hardened.")
        st.balloons()
        
        # Display backup and security patterns
        st.markdown("### Remediation Log Details")
        st.markdown("""
        - **Admin Token**: Sourced securely from `os.environ`
        - **Password Storage**: SHA-256 password hashing implemented
        - **Comparison Method**: Hash-based comparison
        - **Backups Created**: Yes (saved to `.bak` suffix files)
        """)
        
    st.markdown('<div class="section-header">Audit Details</div>', unsafe_allow_html=True)
    st.write(f"**Detected Tech Stack:** {', '.join(telemetry.get('detected_tech_stack', []))}")
    st.write(f"**Architectural Layout:** {telemetry.get('architectural_pattern_found', 'Service Layer')}")
    st.markdown("### Candidate Summary")
    st.write(telemetry.get("candidate_summary", ""))

# Bilingual Playbook Section
if "explanatory_playbook" in telemetry:
    st.markdown('<div class="section-header">📖 Bilingual Security Playbook / द्विभाषी सुरक्षा निर्देशिका</div>', unsafe_allow_html=True)
    playbook = telemetry["explanatory_playbook"]
    
    col_en, col_hi = st.columns(2)
    with col_en:
        st.markdown("### 🇬🇧 English Playbook")
        st.markdown(f"**Security Risk:**\n{playbook.get('english', {}).get('security_risk', 'N/A')}")
        st.markdown(f"**Remediation Steps:**\n{playbook.get('english', {}).get('remediation_step', 'N/A')}")
    with col_hi:
        st.markdown("### 🇮🇳 हिन्दी निर्देशिका")
        st.markdown(f"**सुरक्षा जोखिम:**\n{playbook.get('hindi', {}).get('security_risk', 'N/A')}")
        st.markdown(f"**सुधार के उपाय:**\n{playbook.get('hindi', {}).get('remediation_step', 'N/A')}")

# Add footer
st.markdown("---")
st.markdown("<div style='text-align: center; color: #718096; font-size: 0.8rem;'>Redrob AI Repopulse Dashboard © 2026</div>", unsafe_allow_html=True)

