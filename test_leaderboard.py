import pytest
import sys
import os

# Ensure src is in import path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from redrob_repopulse.leaderboard import get_leaderboard_rank

def test_leaderboard_rank_high_score():
    # If candidate scores 100 on everything, they should be ranked 1st
    metrics = {"code_hygiene": 100, "architectural_depth": 100, "security_posture": 100}
    leaderboard, rank, percentile = get_leaderboard_rank(metrics)
    assert rank == 1
    assert percentile == 100.0
    assert leaderboard[0]["Name"] == "Active Candidate (You)"

def test_leaderboard_rank_low_score():
    # If candidate scores 0 on everything, they should be ranked last
    metrics = {"code_hygiene": 0, "architectural_depth": 0, "security_posture": 0}
    leaderboard, rank, percentile = get_leaderboard_rank(metrics)
    assert rank == len(leaderboard)
    assert percentile == 0.0
    assert leaderboard[-1]["Name"] == "Active Candidate (You)"
