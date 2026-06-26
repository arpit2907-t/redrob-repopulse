import pytest
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from redrob_repopulse.recommendations import get_enhancement_tips

def test_get_enhancement_tips_junior():
    metrics = {"architectural_depth": 85, "code_hygiene": 80}
    res = get_enhancement_tips(metrics, "Junior Python Developer", 3)
    assert "schedule" in res
    assert len(res["schedule"]) > 0
    assert res["schedule"][0]["day"] == "Day 1"
    assert any("HashMap" in item["topic"] for item in res["schedule"])

def test_get_enhancement_tips_ml():
    metrics = {"architectural_depth": 85, "code_hygiene": 80}
    res = get_enhancement_tips(metrics, "Machine Learning Engineer", 2)
    assert "schedule" in res
    assert len(res["schedule"]) > 0
    assert any("Matrix" in item["topic"] for item in res["schedule"])

def test_get_enhancement_tips_frontend():
    metrics = {"architectural_depth": 85, "code_hygiene": 80}
    res = get_enhancement_tips(metrics, "Frontend UI Specialist", 4)
    assert "schedule" in res
    assert len(res["schedule"]) > 0
    assert any("Event Loops" in item["topic"] for item in res["schedule"])
