import pytest
import sys
import os

# Ensure src is in import path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from redrob_repopulse.linter import get_code_health_score, get_linter_suggestions

def test_linter_health_score():
    target = "/Users/arpittaneja/redrob_repopulse/auth_service.py"
    if os.path.exists(target):
        score = get_code_health_score(target)
        assert isinstance(score, float)
        assert -10.0 <= score <= 10.0

def test_linter_suggestions():
    target = "/Users/arpittaneja/redrob_repopulse/auth_service.py"
    if os.path.exists(target):
        suggestions = get_linter_suggestions(target)
        assert isinstance(suggestions, list)
        # Should return a list (possibly empty if code is perfectly clean, or with strings matching pylint)
        for s in suggestions:
            assert isinstance(s, str)
