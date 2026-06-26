# linter.py
# Uses pylint to analyze code health and extracts evaluation scores and suggestions.

import subprocess
import re
import os

def get_code_health_score(file_path):
    if not os.path.exists(file_path):
        return 0.0
        
    try:
        # Run pylint (do not set check=True because non-zero exit codes represent warnings/refactors)
        res = subprocess.run(
            ["pylint", file_path],
            capture_output=True,
            text=True
        )
        
        output = res.stdout
        
        # Match "Your code has been rated at X.XX/10"
        match = re.search(r"Your code has been rated at (-?\d+\.\d+)/10", output)
        if match:
            return float(match.group(1))
            
        # Fallback if no matching rate statement
        return 10.0
    except Exception:
        # Return 0.0 on complete subprocess failure
        return 0.0

def get_linter_suggestions(file_path):
    if not os.path.exists(file_path):
        return []
        
    try:
        # Run pylint with custom msg-template
        res = subprocess.run(
            ["pylint", "--msg-template={msg_id}: {msg} (line {line})", file_path],
            capture_output=True,
            text=True
        )
        
        output = res.stdout
        suggestions = []
        
        # Parse lines and filter for warnings/errors/conventions starting with C, R, W, E
        pattern = re.compile(r"^([CRWE]\d{4}: .* \(line \d+\))$")
        for line in output.splitlines():
            line = line.strip()
            if pattern.match(line):
                suggestions.append(line)
                
        # Return top 4 suggestions
        return suggestions[:4]
    except Exception:
        return []
