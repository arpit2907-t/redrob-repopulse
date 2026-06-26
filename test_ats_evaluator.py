import pytest
import sys
import os

# Ensure src is in import path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from redrob_repopulse.ats_evaluator import calculate_ats_match

def test_junior_developer_match():
    metrics = {"code_hygiene": 85, "architectural_depth": 70, "security_posture": 20}
    # Junior weights: 50% hygiene (42.5), 30% depth (21), 20% security (4) = 67.5%
    # Threshold: 70 -> Fail
    res = calculate_ats_match(metrics, "Junior Python Developer")
    assert res["match_percentage"] == 67.5
    assert "cleanliness" in res["hiring_feedback"]

def test_junior_developer_match_success():
    metrics = {"code_hygiene": 90, "architectural_depth": 80, "security_posture": 70}
    # Junior weights: 50% hygiene (45), 30% depth (24), 20% security (14) = 83.0%
    # Threshold: 70 -> Pass
    res = calculate_ats_match(metrics, "Junior Python Developer")
    assert res["match_percentage"] == 83.0
    assert "Strong code hygiene" in res["hiring_feedback"]

def test_security_engineer_match():
    metrics = {"code_hygiene": 85, "architectural_depth": 70, "security_posture": 90}
    # Security weights: 20% hygiene (17), 20% depth (14), 60% security (54) = 85.0%
    # Threshold: 80 -> Pass
    res = calculate_ats_match(metrics, "Security Engineer")
    assert res["match_percentage"] == 85.0
    assert "Exceptional security" in res["hiring_feedback"]

def test_security_engineer_match_fail():
    metrics = {"code_hygiene": 85, "architectural_depth": 70, "security_posture": 20}
    # Security weights: 20% hygiene (17), 20% depth (14), 60% security (12) = 43.0%
    # Threshold: 80 -> Fail
    res = calculate_ats_match(metrics, "Security Engineer")
    assert res["match_percentage"] == 43.0
    assert "critical vulnerabilities" in res["hiring_feedback"]
