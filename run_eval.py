#!/usr/bin/env python3
"""
Braintrust evaluation script for legal email thread processing.
Tests cheapest models from Anthropic, OpenAI, and Google.
"""

import os
import json
import time
from braintrust import Eval, init_logger
from datetime import datetime

# Set API keys
os.environ["BRAINTRUST_API_KEY"] = "sk-63u8YabL14MLBn536IfE5cvChihHAV6b6J0eXbQM7KWdRErM"

# Read API keys from files
with open("claude_braintrust_apikey.txt", "r") as f:
    os.environ["ANTHROPIC_API_KEY"] = f.read().strip()

with open("openai_braintrust_apikey.txt", "r") as f:
    os.environ["OPENAI_API_KEY"] = f.read().strip()

with open("gemini_apikey.txt", "r") as f:
    os.environ["GOOGLE_API_KEY"] = f.read().strip()

# Read test data
with open("test_system_message.txt", "r") as f:
    system_message = f.read()

with open("test_thread_1.txt", "r") as f:
    thread_context = f.read()

with open("correct_response_1.txt", "r") as f:
    expected_output = f.read()

# Create dataset
dataset = [
    {
        "input": {
            "system": system_message,
            "user": thread_context
        },
        "expected": expected_output
    }
]

# Models to test - cheapest from each provider
models = [
    {
        "name": "claude-3-5-haiku-20241022",
        "provider": "anthropic",
        "cost_per_1k_input": 0.001,  # $1/M input tokens
        "cost_per_1k_output": 0.005  # $5/M output tokens
    },
    {
        "name": "gpt-4o-mini",
        "provider": "openai",
        "cost_per_1k_input": 0.00015,  # $0.150/M input tokens
        "cost_per_1k_output": 0.0006   # $0.600/M output tokens
    },
    {
        "name": "gemini-flash-latest",
        "provider": "google",
        "cost_per_1k_input": 0.000075,  # $0.075/M input tokens (<=128k)
        "cost_per_1k_output": 0.0003    # $0.300/M output tokens (<=128k)
    }
]

def call_model(model_info, system_msg, user_msg):
    """Call the specified model and return response with timing/cost info."""
    start_time = time.time()

    provider = model_info["provider"]
    model_name = model_info["name"]

    if provider == "anthropic":
        import anthropic
        client = anthropic.Anthropic()
        response = client.messages.create(
            model=model_name,
            max_tokens=8192,
            system=system_msg,
            messages=[{"role": "user", "content": user_msg}]
        )
        output_text = response.content[0].text
        input_tokens = response.usage.input_tokens
        output_tokens = response.usage.output_tokens

    elif provider == "openai":
        from openai import OpenAI
        client = OpenAI()
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": system_msg},
                {"role": "user", "content": user_msg}
            ]
        )
        output_text = response.choices[0].message.content
        input_tokens = response.usage.prompt_tokens
        output_tokens = response.usage.completion_tokens

    elif provider == "google":
        import google.generativeai as genai
        genai.configure()
        model = genai.GenerativeModel(
            model_name=f"models/{model_name}",
            system_instruction=system_msg
        )
        response = model.generate_content(user_msg)
        output_text = response.text
        # Google doesn't provide token counts in the same way, estimate based on text length
        input_tokens = (len(system_msg) + len(user_msg)) // 4
        output_tokens = len(output_text) // 4

    latency = time.time() - start_time

    # Calculate cost
    cost = (
        (input_tokens / 1000) * model_info["cost_per_1k_input"] +
        (output_tokens / 1000) * model_info["cost_per_1k_output"]
    )

    return {
        "output": output_text,
        "latency": latency,
        "cost": cost,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens
    }

def score_output(output, expected):
    """Score the model output against expected output."""
    scores = {}

    # Parse JSON outputs
    try:
        output_json = json.loads(output)
        expected_json = json.loads(expected)

        # Exact match
        scores["exact_match"] = 1.0 if output == expected else 0.0

        # Field-level accuracy
        task_count_match = len(output_json.get("tasks", [])) == len(expected_json.get("tasks", []))
        calendar_count_match = len(output_json.get("calendar", [])) == len(expected_json.get("calendar", []))
        contact_count_match = len(output_json.get("contacts", [])) == len(expected_json.get("contacts", []))
        wiki_count_match = len(output_json.get("wikiEntities", [])) == len(expected_json.get("wikiEntities", []))

        scores["field_count_accuracy"] = sum([
            task_count_match,
            calendar_count_match,
            contact_count_match,
            wiki_count_match
        ]) / 4.0

        # Valid JSON
        scores["valid_json"] = 1.0

    except json.JSONDecodeError:
        scores["exact_match"] = 0.0
        scores["field_count_accuracy"] = 0.0
        scores["valid_json"] = 0.0

    return scores

def run_evaluation():
    """Run the evaluation across all models."""

    print("Starting evaluation...")
    print(f"Testing {len(models)} models on {len(dataset)} example(s)\n")

    results = []

    for model_info in models:
        print(f"Testing {model_info['name']} ({model_info['provider']})...")

        for idx, example in enumerate(dataset):
            try:
                # Call model
                result = call_model(
                    model_info,
                    example["input"]["system"],
                    example["input"]["user"]
                )

                # Score output
                scores = score_output(result["output"], example["expected"])

                # Combine results
                eval_result = {
                    "model": model_info["name"],
                    "provider": model_info["provider"],
                    "example_idx": idx,
                    "latency_seconds": round(result["latency"], 2),
                    "cost_usd": round(result["cost"], 6),
                    "input_tokens": result["input_tokens"],
                    "output_tokens": result["output_tokens"],
                    **scores,
                    "output": result["output"]
                }

                results.append(eval_result)

                print(f"  ✓ Latency: {eval_result['latency_seconds']}s | Cost: ${eval_result['cost_usd']:.6f} | Valid JSON: {scores['valid_json']}")

            except Exception as e:
                print(f"  ✗ Error: {e}")
                results.append({
                    "model": model_info["name"],
                    "provider": model_info["provider"],
                    "example_idx": idx,
                    "error": str(e)
                })

    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"eval_results_{timestamp}.json"

    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\n✓ Results saved to {output_file}")

    # Print summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)

    for model_info in models:
        model_results = [r for r in results if r.get("model") == model_info["name"] and "error" not in r]
        if model_results:
            avg_latency = sum(r["latency_seconds"] for r in model_results) / len(model_results)
            avg_cost = sum(r["cost_usd"] for r in model_results) / len(model_results)
            avg_valid = sum(r["valid_json"] for r in model_results) / len(model_results)
            avg_field_acc = sum(r["field_count_accuracy"] for r in model_results) / len(model_results)

            print(f"\n{model_info['name']} ({model_info['provider']})")
            print(f"  Avg Latency: {avg_latency:.2f}s")
            print(f"  Avg Cost: ${avg_cost:.6f}")
            print(f"  Valid JSON: {avg_valid*100:.0f}%")
            print(f"  Field Count Accuracy: {avg_field_acc*100:.0f}%")

if __name__ == "__main__":
    run_evaluation()
