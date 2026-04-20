# Homework #4 - Local LLM API Interaction

**Course:** AI 100 | **Date:** April 20, 2026 | **Model:** Llama 3.2 1B (via Ollama)

---

## Requirements
- Python 3.8+
- Ollama installed ([ollama.com/download](https://ollama.com/download))
- 4GB+ RAM

---

## Installation

### 1. Install Ollama & Download Model
```bash
ollama pull llama3.2:1b
```

### 2. Install Python Library
```bash
python -m pip install ollama
```
### Run the Script
```bash
python AI100 HW4.py
```
Outputs to console and saves to output_results.txt

## Test Inputs

The script tests three different types of LLM capabilities:

| # | Type | Input |
|---|------|-------|
| 1 | **Factual** | "What is the capital of Bhutan?" |
| 2 | **Creative** | "Write a haiku about debugging code." |
| 3 | **Reasoning** | "If a train leaves Station A at 60 mph and another train leaves Station B 30 minutes later at 75 mph, when do they meet? Stations are 150 miles apart." |