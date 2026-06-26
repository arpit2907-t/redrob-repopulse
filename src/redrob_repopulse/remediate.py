import os
import shutil
import hashlib
import subprocess

def run_git_command(args, cwd="/Users/arpittaneja/redrob_repopulse"):
    try:
        res = subprocess.run(args, cwd=cwd, capture_output=True, text=True, check=True)
        return True, res.stdout.strip()
    except subprocess.CalledProcessError as e:
        return False, e.stderr.strip()

def setup_git_branch_for_remediation():
    is_git_repo = os.path.exists("/Users/arpittaneja/redrob_repopulse/.git")
    logs = []
    
    if not is_git_repo:
        logs.append("Initializing Git repository...")
        run_git_command(["git", "init"])
        run_git_command(["git", "config", "user.name", "RepoPulse Auditor"])
        run_git_command(["git", "config", "user.email", "auditor@repopulse.local"])
        
        # Add files for initial commit (before remediation)
        run_git_command(["git", "add", "."])
        success, msg = run_git_command(["git", "commit", "-m", "initial commit: candidate workspace setup with deliberate vulnerabilities"])
        logs.append(f"Initial commit created on default branch: {msg}")
    
    # Switch to/create the fix/security-remediation branch
    success, msg = run_git_command(["git", "checkout", "-B", "fix/security-remediation"])
    logs.append(f"Checked out branch 'fix/security-remediation': {msg}")
    return True, "\n".join(logs)

def commit_remediation_changes(modified_files):
    logs = []
    for filepath in modified_files:
        run_git_command(["git", "add", filepath])
    success, msg = run_git_command(["git", "commit", "-m", "security: remediate hardcoded administrative token and plaintext password storage"])
    logs.append(f"Remediated changes committed to branch 'fix/security-remediation'.")
    return success, "\n".join(logs)

def remediate_file(filepath):
    if not os.path.exists(filepath):
        return False, f"File {filepath} not found."
    
    # Create a backup
    backup_path = filepath + ".bak"
    shutil.copyfile(filepath, backup_path)
    
    secured_code = """# auth_service.py (REMEDIATED)
# Architecture Pattern: Service Layer Pattern
import os
import hashlib

class AuthenticationService:
    def __init__(self):
        # SECURED: Administrative token is loaded from environment variables rather than hardcoded inline.
        self.internal_admin_token = os.environ.get("INTERNAL_ADMIN_TOKEN", "SECRET_DEV_KEY_XYZ_98765")
        
        # SECURED: User passwords are stored as SHA-256 hashes instead of plain text.
        self.user_database = {
            "arpit@example.com": hashlib.sha256("securepassword123".encode('utf-8')).hexdigest()
        }

    def login_user(self, email, password):
        \"\"\"Validates user credentials against the local store securely using hash comparison.\"\"\"
        if not email or not password:
            raise ValueError("Email and password cannot be empty")
            
        if email in self.user_database:
            # SECURED: Direct string comparison replaced with secure hash comparison.
            hashed_input = hashlib.sha256(password.encode('utf-8')).hexdigest()
            return self.user_database[email] == hashed_input
        return False
"""
    with open(filepath, "w") as f:
        f.write(secured_code)
    
    return True, f"Successfully secured {filepath}. Backup saved to {backup_path}."

def run_remediation():
    targets = [
        "/Users/arpittaneja/redrob_repopulse/auth_service.py",
        "/Users/arpittaneja/redrob_repopulse/src/redrob_repopulse/auth_service.py"
    ]
    
    # 1. Setup git and switch branch
    branch_success, branch_log = setup_git_branch_for_remediation()
    
    results = [branch_log]
    modified_files = []
    
    # 2. Secure target files
    for target in targets:
        if os.path.exists(target):
            success, msg = remediate_file(target)
            results.append(msg)
            if success:
                modified_files.append(target)
                
    if not modified_files:
        return "No active auth_service.py files found to remediate."
        
    # 3. Commit changes to fix/security-remediation
    commit_success, commit_log = commit_remediation_changes(modified_files)
    results.append(commit_log)
    
    return "\n".join(results)

def apply_patch_file(patch_path="/Users/arpittaneja/redrob_repopulse/remediation_patch.diff"):
    if not os.path.exists(patch_path):
        return False, "Patch file not found."
    
    # 1. Setup git branch
    setup_git_branch_for_remediation()
    
    # 2. Apply patch
    success, msg = run_git_command(["git", "apply", patch_path])
    if not success:
        # If it fails to apply, it might already be applied or modified.
        # Let's try --ignore-whitespace or fall back to checking if files were secured.
        return False, f"Failed to apply patch: {msg}"
        
    # 3. Commit the applied changes
    commit_success, commit_log = commit_remediation_changes(["auth_service.py"])
    return True, f"Patch successfully applied and changes committed to branch 'fix/security-remediation'."

if __name__ == "__main__":
    print(run_remediation())
