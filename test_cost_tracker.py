import pytest
import sys
import os

# Ensure src is in import path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from redrob_repopulse.cost_tracker import calculate_evaluation_cost

def test_cost_tracker_redrob_2b():
    # 20.9k in, 3.8k out -> total 24.7k tokens
    # Pricing: $0.03 / 1M.
    # Cost USD: (24700 / 1000000) * 0.03 = 0.0247 * 0.03 = 0.000741 USD
    # Cost Paisa: 0.000741 * 8300 = 6.1503 Paisa
    res = calculate_evaluation_cost("Redrob 2B", 20900, 3800)
    assert res["cost_usd"] == 0.000741
    assert res["cost_paisa"] == 6.1503

def test_cost_tracker_llama_8b():
    # 20.9k in, 3.8k out -> total 24.7k tokens
    # Pricing: $0.15 / 1M.
    # Cost USD: (24700 / 1000000) * 0.15 = 0.0247 * 0.15 = 0.003705 USD
    # Cost Paisa: 0.003705 * 8300 = 30.7515 Paisa
    res = calculate_evaluation_cost("Llama-Redrob 8B", 20900, 3800)
    assert res["cost_usd"] == 0.003705
    assert res["cost_paisa"] == 30.7515
