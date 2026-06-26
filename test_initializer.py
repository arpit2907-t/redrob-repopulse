import pytest
import sys
import os
import shutil

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from redrob_repopulse.initializer import auto_configure_repo

def test_auto_configure_repo():
    local_git = "/Users/arpittaneja/redrob_repopulse"
    agents_path = "/Users/arpittaneja/redrob_repopulse/AGENTS.md"
    
    # Save original content
    original_content = None
    if os.path.exists(agents_path):
        with open(agents_path, "r") as f:
            original_content = f.read()
            
    try:
        res = auto_configure_repo(local_git)
        assert res["success"] is True
        assert "Python" in res["detected_tech_stack"]
        assert res["requirements_verified"] is True
        
        # Verify requirement file
        cloned_req = os.path.join(res["cloned_path"], "requirements.txt")
        assert os.path.exists(cloned_req)
        
        # Clean up cloned folder
        if os.path.exists(res["cloned_path"]):
            try:
                shutil.rmtree(res["cloned_path"])
            except Exception:
                pass
    finally:
        # Restore original content
        if original_content is not None:
            with open(agents_path, "w") as f:
                f.write(original_content)
