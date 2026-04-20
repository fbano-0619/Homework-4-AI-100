"""
Homework #4 - Local LLM API Interaction
Using Ollama with llama3.2:1b model
"""

import ollama
import time

# Define your test inputs (at least 2-3 different types)
test_inputs = [
    "What is the capital of Bhutan?",
    "Write a haiku about debugging code.",
    """If a train leaves Station A at 60 mph and another train leaves Station B 
    30 minutes later at 75 mph, when do they meet? Stations are 150 miles apart."""
]

def query_model(prompt, model="llama3.2:1b"):
    """Send a prompt to the local LLM and return the response."""
    try:
        response = ollama.chat(
            model=model,
            messages=[{'role': 'user', 'content': prompt}]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    print("=" * 60)
    print("Homework #4: Local LLM API Interaction")
    print(f"Model: llama3.2:1b (running locally via Ollama)")
    print("=" * 60)
    
    for i, user_input in enumerate(test_inputs, 1):
        print(f"\n--- Input {i} ---")
        print(f"Prompt: {user_input}")
        print("\n--- Response ---")
        
        response = query_model(user_input)
        print(response)
        
        print("\n" + "-" * 40)
        time.sleep(1)  # Small delay between queries

        with open("output_results.txt", "a", encoding="utf-8") as f:
            f.write(f"Prompt: {user_input}\n")
            f.write(f"Response: {response}\n")
            f.write("-" * 40 + "\n")

if __name__ == "__main__":
    main()