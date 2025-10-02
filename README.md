# LLM Legal Email Processing Evaluation

Evaluation framework for testing multiple LLMs on extracting structured data from complex legal email threads.

## Overview

This project compares the performance of leading LLMs (Claude, GPT, Gemini) on parsing legal email threads and extracting:
- Tasks and action items
- Calendar events
- Contact information
- Wiki entities (companies and projects)

## Results Summary

| Model | Latency | Cost | Field Accuracy |
|-------|---------|------|----------------|
| Gemini Flash | 16.77s | $0.000612 | **100%** ✅ |
| GPT-4o-mini | 13.06s | $0.000825 | 25% |
| Claude Haiku | 13.70s | $0.007962 | 50% |

**Winner:** Gemini Flash - Best quality at lowest cost

See [model_comparison.md](model_comparison.md) for detailed analysis.

## Files

- `run_eval.py` - Main evaluation script
- `test_system_message.txt` - System prompt defining extraction rules
- `test_thread_1.txt` - Example email thread (Helix Acquisition)
- `correct_response_1.txt` - Gold standard output
- `model_comparison.md` - Detailed model comparison report

## Setup

1. Install dependencies:
```bash
pip install braintrust anthropic openai google-generativeai
```

2. Add API keys in txt files:
- `claude_braintrust_apikey.txt`
- `openai_braintrust_apikey.txt`
- `gemini_apikey.txt`
- `braintrust_apikey.txt`

3. Run evaluation:
```bash
python run_eval.py
```

## Evaluation Metrics

- **Speed**: Latency (seconds)
- **Price**: Cost per request (USD)
- **Quality**:
  - Valid JSON output
  - Field count accuracy (tasks, calendar, contacts, wiki entities)

## Use Case

Legal M&A assistant that processes email threads to extract:
- Action items with status tracking
- Meeting scheduling
- Professional contacts
- Company/project knowledge base

Perfect for law firms handling complex multi-party negotiations and transactions.
