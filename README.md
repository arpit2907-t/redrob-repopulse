# Redrob RepoPulse

RepoPulse is an automated technical workspace auditor integrated into the Redrob AI workforce evaluation pipeline. It evaluates local engineering workspaces and generates structured telemetry data about candidate metrics, design patterns, and code safety.

## Features

- **Telemetry Evaluation**: Parses `AGENTS.md` to extract candidate evaluation metrics.
- **Metrics Visualizer Dashboard**: Interactive Streamlit-based web dashboard to analyze:
  - Code Hygiene
  - Architectural Depth
  - Security Posture
- **Automated Security Remediation**: Fixes hardcoded secret keys and plaintext database passwords with a single click.

## File Structure

- [auth_service.py](file:///Users/arpittaneja/redrob_repopulse/auth_service.py) - The candidate's target authentication service code (with a deliberate security vulnerability).
- [test_auth_service.py](file:///Users/arpittaneja/redrob_repopulse/test_auth_service.py) - Unit test suite for the authentication service.
- [AGENTS.md](file:///Users/arpittaneja/redrob_repopulse/AGENTS.md) - The workspace auditor rules and JSON telemetry schema configuration.
- [src/redrob_repopulse/dashboard.py](file:///Users/arpittaneja/redrob_repopulse/src/redrob_repopulse/dashboard.py) - Streamlit dashboard visualizing metrics and hosting the remediation controls.
- [src/redrob_repopulse/remediate.py](file:///Users/arpittaneja/redrob_repopulse/src/redrob_repopulse/remediate.py) - Python script containing the automated security remediation algorithms.

## Getting Started

### 1. Install Dependencies
```bash
python3 -m pip install -r requirements.txt
```

### 2. Run the Candidate Tests
Run the default pytest suite:
```bash
pytest
```

### 3. Launch the RepoPulse Dashboard
Start the Streamlit dashboard server:
```bash
python3 -m streamlit run src/redrob_repopulse/dashboard.py
```
This will open the dashboard in your web browser at [http://localhost:8501](http://localhost:8501).

### 4. Perform Remediation
Click the **"Remediate Vulnerabilities"** button in the dashboard. The dashboard will automatically:
1. Replace hardcoded tokens in `auth_service.py` with environment variable lookups.
2. Upgrade password storage to use secure SHA-256 hashes instead of plain text.
3. Automatically refresh and elevate the **Security Posture** metric from **20%** to **95%**.
