# cost_tracker.py
# Simulates token processing pricing for evaluation inputs and outputs.

PRICING = {
    "Redrob 2B": {
        "input_per_million": 0.03,
        "output_per_million": 0.03
    },
    "Llama-Redrob 8B": {
        "input_per_million": 0.15,
        "output_per_million": 0.15
    },
    "Llama-Redrob 70B": {
        "input_per_million": 0.60,
        "output_per_million": 0.60
    }
}

# 1 USD = 83 INR, 1 INR = 100 Paisa -> 1 USD = 8300 Paisa
USD_TO_PAISA = 83.0 * 100.0

def calculate_evaluation_cost(model_name="Redrob 2B", input_tokens=20900, output_tokens=3800):
    pricing = PRICING.get(model_name, PRICING["Redrob 2B"])
    
    cost_input_usd = (input_tokens / 1000000.0) * pricing["input_per_million"]
    cost_output_usd = (output_tokens / 1000000.0) * pricing["output_per_million"]
    total_cost_usd = cost_input_usd + cost_output_usd
    
    total_cost_paisa = total_cost_usd * USD_TO_PAISA
    
    return {
        "model_name": model_name,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cost_usd": round(total_cost_usd, 6),
        "cost_paisa": round(total_cost_paisa, 4)
    }
