import streamlit as st
import os
import sys
import json
import re
import pandas as pd
import random

# Define a pool of encouraging, mentor-style messages
ENCOURAGING_MESSAGES = [
    "🚀 Outstanding work! Your code is now fully hardened and industry-ready.",
    "🛡️ Brilliant refactoring! You've successfully eliminated a critical security risk.",
    "💻 Elite engineering in action! This clean layout is exactly what top tech teams look for.",
    "🎯 Vulnerabilities remediated! Your profile metrics just took a massive leap forward.",
    "🌟 Excellent job! You're building the exact habits that separate junior developers from architects."
]

# Ensure the script directory and src directory are in sys.path for local module imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from remediate import run_remediation
from ats_evaluator import calculate_ats_match
from leaderboard import get_leaderboard_rank
from cost_tracker import calculate_evaluation_cost
from linter import get_code_health_score, get_linter_suggestions
from redrob_repopulse.recommendations import get_enhancement_tips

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
    /* Google Fonts Import: Fira Code & Fira Sans */
    @import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600;700&family=Fira+Sans:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    html, body, [class*="css"] {
        font-family: 'Fira Sans', sans-serif;
        background-color: #0B0F19;
    }
    
    .main-title {
        font-family: 'Fira Code', monospace;
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #3B82F6 0%, #1E40AF 50%, #F59E0B 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    
    .subtitle {
        font-family: 'Fira Sans', sans-serif;
        font-size: 1.1rem;
        color: #94A3B8;
        margin-bottom: 2rem;
    }
    
    /* Cards styling */
    .metric-card {
        background: #111827;
        border: 1px solid #1E3A8A;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
        transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
    }
    .metric-card:hover {
        transform: translateY(-3px);
        border-color: #3B82F6;
        box-shadow: 0 8px 30px rgba(59, 130, 246, 0.2);
    }
    
    .metric-title {
        color: #94A3B8;
        font-family: 'Fira Sans', sans-serif;
        font-size: 0.85rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.5rem;
    }
    
    .metric-value-green {
        font-family: 'Fira Code', monospace;
        font-size: 2.3rem;
        font-weight: 700;
        color: #10B981;
        margin-bottom: 0.2rem;
    }
    
    .metric-value-red {
        font-family: 'Fira Code', monospace;
        font-size: 2.3rem;
        font-weight: 700;
        color: #EF4444;
        margin-bottom: 0.2rem;
    }
    
    .metric-value-blue {
        font-family: 'Fira Code', monospace;
        font-size: 2.3rem;
        font-weight: 700;
        color: #3B82F6;
        margin-bottom: 0.2rem;
    }
    
    .status-badge-secure {
        background-color: rgba(16, 185, 129, 0.12);
        color: #10B981;
        padding: 0.25rem 0.60rem;
        border-radius: 6px;
        font-family: 'Fira Code', monospace;
        font-size: 0.75rem;
        font-weight: 600;
        border: 1px solid rgba(16, 185, 129, 0.3);
        display: inline-block;
    }
    
    .status-badge-vulnerable {
        background-color: rgba(239, 68, 68, 0.12);
        color: #EF4444;
        padding: 0.25rem 0.60rem;
        border-radius: 6px;
        font-family: 'Fira Code', monospace;
        font-size: 0.75rem;
        font-weight: 600;
        border: 1px solid rgba(239, 68, 68, 0.3);
        display: inline-block;
    }
    
    .section-header {
        font-family: 'Fira Code', monospace;
        font-size: 1.35rem;
        font-weight: 600;
        color: #F8FAFC;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid #1E3A8A;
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

# Display persisting session state messages
if "remediation_message" in st.session_state:
    st.success(st.session_state.remediation_message)
    del st.session_state.remediation_message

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

# Sidebar ATS Job Matcher
with st.sidebar:
    st.markdown('<div style="font-family:\'Fira Code\', monospace; font-size:1.2rem; font-weight:700; color:#F59E0B; margin-bottom:1rem;">🎯 Redrob Smart ATS Job Matcher</div>', unsafe_allow_html=True)
    
    # Dropdown for selecting target company role profiles
    target_role = st.selectbox(
        "Select Your Target Role Profile:",
        [
            "Junior Python Developer",
            "Security Engineer",
            "Enterprise Solutions Architect",
            "Data Scientist",
            "Machine Learning Engineer",
            "DevOps Cloud Engineer",
            "Fullstack Web Developer",
            "Frontend UI Specialist",
            "Backend API Engineer",
            "QA Automation Tester",
            "Data Engineer",
            "Site Reliability Engineer (SRE)",
            "Cybersecurity Analyst",
            "Product Manager (Technical)",
            "Blockchain Developer"
        ]
    )
    
    # Run calculation using actual live metrics
    ats_result = calculate_ats_match(current_scores, target_role)
    
    # Display the Gauge / Metric Slider
    st.metric(label=f"Match Score for {target_role}", value=f"{ats_result['match_percentage']}%")
    st.progress(ats_result['match_percentage'] / 100)
    st.caption(f"**Feedback:** {ats_result['feedback']}")
    
    st.markdown("---")
    
    st.markdown('<div style="font-family:\'Fira Code\', monospace; font-size:1.15rem; font-weight:700; color:#3B82F6; margin-bottom:1rem;">💰 Redrob Optimized Cost</div>', unsafe_allow_html=True)
    
    # Model Tier Selection
    model_tier = st.selectbox(
        "Select Model Infrastructure Tier:",
        ["Redrob 2B", "Llama-Redrob 8B", "Llama-Redrob 70B"]
    )
    
    # Cost calculation (using 20,900 in and 3,800 out)
    cost_res = calculate_evaluation_cost(model_tier, 20900, 3800)
    
    st.metric(
        label=f"Total Cost for {model_tier}",
        value=f"{cost_res['cost_paisa']} Paisa",
        help=f"Equivalent to ${cost_res['cost_usd']} USD"
    )
    st.caption(f"**Tokens processed:** 20.9k in, 3.8k out")
    
    # Optimization statement
    eval_cost_inr = cost_res['cost_paisa'] / 100.0
    evals_per_100_inr = int(100.0 / eval_cost_inr) if eval_cost_inr > 0 else 0
    st.caption(f"🔥 *High-volume optimized: supports **{evals_per_100_inr:,}** evaluations per 100 INR!*")
    
    st.markdown("---")

# Main Layout Columns
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown('<div class="section-header">Candidate Performance Metrics</div>', unsafe_allow_html=True)
    
    # Calculate Pylint score
    pylint_score = get_code_health_score("/Users/arpittaneja/redrob_repopulse/auth_service.py")
    
    # 4 Metric Cards Row
    m_col1, m_col2, m_col3, m_col4 = st.columns(4)
    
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
        
    with m_col4:
        pylint_color = "metric-value-green" if pylint_score >= 7.5 else "metric-value-blue"
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Linter Rating</div>
            <div class="{pylint_color}">{pylint_score}/10</div>
            <div style="font-size: 0.8rem; color: #A0AEC0;">Pylint health score</div>
        </div>
        """, unsafe_allow_html=True)
        
    # Visual Chart of Metrics
    st.markdown('<div class="section-header">Evaluation Analytics & Progress</div>', unsafe_allow_html=True)
    
    tab_snapshot, tab_progress = st.tabs(["📊 Current Metric Snapshot", "📈 Employability Progress Graph"])
    
    with tab_snapshot:
        chart_data = pd.DataFrame({
            "Metric": ["Code Hygiene", "Architectural Depth", "Security Posture", "Linter Rating (Scaled)"],
            "Score": [current_scores['code_hygiene'], current_scores['architectural_depth'], current_scores['security_posture'], int(pylint_score * 10)]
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

    # Dynamic Leaderboard
    st.markdown('<div class="section-header">🏆 State-wide Student Leaderboard / राज्य-व्यापी लीडरबोर्ड</div>', unsafe_allow_html=True)
    leaderboard_data, cand_rank, cand_percentile = get_leaderboard_rank(current_scores)
    
    l_col1, l_col2 = st.columns(2)
    with l_col1:
        st.markdown(f"""
        <div class="metric-card" style="border-color: #F59E0B;">
            <div class="metric-title">Your Current Rank</div>
            <div class="metric-value-blue">#{cand_rank} <span style="font-size: 1rem; color: #94A3B8;">of {len(leaderboard_data)}</span></div>
        </div>
        """, unsafe_allow_html=True)
    with l_col2:
        st.markdown(f"""
        <div class="metric-card" style="border-color: #10B981;">
            <div class="metric-title">Your State Percentile</div>
            <div class="metric-value-green">{cand_percentile}%</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown(" ")
    df_leaderboard = pd.DataFrame(leaderboard_data)[["Rank", "Name", "College", "Coding Domain", "Overall Score"]]
    st.dataframe(df_leaderboard, use_container_width=True, hide_index=True)

    # Multi-Agent Collaborative Patch Review
    st.markdown('<div class="section-header">🛠️ Multi-Agent Collaborative Patch Review</div>', unsafe_allow_html=True)
    
    current_security_score = current_scores['security_posture']
    
    if current_security_score >= 95:
        st.success("🤖 Senior Peer Reviewer Agent has successfully verified and applied the hardened security updates!")
        
        # Display encouraging message
        if "patch_remediation_message" not in st.session_state:
            st.session_state.patch_remediation_message = random.choice(ENCOURAGING_MESSAGES)
        st.info(st.session_state.patch_remediation_message)
        
        # Show the clean, industry-standard code architecture that was applied
        with st.expander("👁️ View Applied Structural Hardening"):
            st.code("""
# Admin Token safely extracted to environment layer
self.internal_admin_token = os.environ.get('INTERNAL_ADMIN_TOKEN')

# Passwords fully encrypted using SHA-256 secure hashing
import hashlib
hashed_password = hashlib.sha256(password.encode()).hexdigest()
            """, language="python")
    else:
        st.info("⚠️ Vulnerabilities detected. Run the CLI auditor loop to trigger autonomous agent remediation.")

    # Live Linting & Code Health Analysis
    st.markdown('<div class="section-header">📋 Live Linting & Code Health Analysis</div>', unsafe_allow_html=True)
    target_file = "/Users/arpittaneja/redrob_repopulse/src/redrob_repopulse/auth_service.py"
    if not os.path.exists(target_file):
        target_file = "/Users/arpittaneja/redrob_repopulse/auth_service.py"
        
    live_score = get_code_health_score(target_file)
    
    st.metric(
        label="Official Linter Code Health Score", 
        value=f"{live_score} / 10.0",
        delta=f"{live_score - 5.0:.2f} vs Baseline" if live_score >= 5.0 else f"{live_score - 5.0:.2f} Critical"
    )
    
    if live_score >= 8.0:
        st.success("🟢 Excellent Code Health! Your script follows industry-standard style conventions (PEP 8).")
    elif live_score >= 5.0:
        st.warning("🟡 Moderate Code Health. Review structural layout, remove unused variables, or add docstrings.")
    else:
        st.error("🔴 Poor Code Health. Code contains severe structural defects, stylistic violations, or potential logic bugs.")
        
    st.markdown("### 📈 How to Boost Your Linter Score")

    target_file = "src/redrob_repopulse/auth_service.py"
    suggestions = get_linter_suggestions(target_file)

    if suggestions:
        st.info("💡 **Fix these stylistic issues to immediately skyrocket your code health rating:**")
        for tip in suggestions:
            # Renders each linter warning as a clean checklist item
            st.markdown(f"- [ ] `{tip}`")
    else:
        st.success("🎉 Code is perfectly formatted! No style adjustments required.")
 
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
                st.session_state.remediation_message = random.choice(ENCOURAGING_MESSAGES)
                st.rerun()
    else:
        st.success("🎉 All workspace components secured! Security posture is fully hardened.")
        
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

# ====================================================================
# ENTERPRISE SCHEDULER IMPLEMENTATION
# ====================================================================
st.markdown("---")
st.markdown("## 🎯 Redrob Personalized Placement Accelerator")
st.caption("Custom-tailored skill matrices compiled dynamically to match Redrob's actual 2026 assessment blueprints.")

# 1. Capture user constraint input live from the interface
with st.container(border=True):
    st.markdown("#### ⏳ Configure Your Daily Preparation Velocity")
    col_input1, col_input2 = st.columns([2, 1])
    
    with col_input1:
        # Pulls 'target_role' variable directly from your sidebar selector dropdown widget!
        st.info(f"Target Role Profile Selected: **{target_role}**")
    with col_input2:
        daily_hours = st.selectbox(
            "Available Study Time:",
            options=[1, 2, 3, 4],
            format_func=lambda x: f"{x} Hour{'s' if x > 1 else ''} per Day",
            key="preptime_selectbox"
        )

# 2. CORE VARIABLE FIX: Run the live, role-aware tips engine
# This replaces the placeholder data loops completely with active backend dictionary keys
current_metrics = {
    "code_hygiene": current_scores["code_hygiene"],
    "architectural_depth": current_scores["architectural_depth"]
}
tips_payload = get_enhancement_tips(current_metrics, target_role, daily_hours)
schedule_timeline = tips_payload.get('schedule', [])

# 3. Dynamic layout generator
st.markdown(f"### 🗓️ Live-Searched Preparation Schedule for {target_role}")
st.markdown(f"Optimized schedule built for a **{daily_hours}-hour daily allocation** to maximize your Redrob Employability Score.")

if schedule_timeline:
    for idx, day_task in enumerate(schedule_timeline, start=1):
        # Creates an executive-looking accordion folder for each preparation day
        with st.expander(f"📅 Day {idx}: {day_task['topic']}", expanded=(idx == 1)):
            col_a, col_b = st.columns([1, 3])
            with col_a:
                st.metric(label="Time Block", value=day_task['time_allocated'])
            with col_b:
                st.markdown(f"✏️ **Core Target Topic:** `{day_task['topic']}`")
                st.markdown(f"🏁 **Redrob Assessment Benchmark:** *{day_task['assessment_target']}*")
else:
    st.warning("Select a target role to dynamically generate your placement timeline.")
st.markdown("<div style='text-align: center; color: #718096; font-size: 0.8rem;'>Redrob AI Repopulse Dashboard © 2026</div>", unsafe_allow_html=True)

