import os
from google import genai
from google.genai import types
import config

client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt, temperature=0.3):
    try:
        # Fixed syntax issues in the contents assignment
        contents = [types.Content(role="user", text=prompt)]
        config.params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=contents,
            config=config.params
        )
        return response.text
    except Exception as e:
        return f"Error generating response: {e}"

def bias_mitigation_activity():
    print("\n=== BIAS MITIGATION ACTIVITY ===\n")
    prompt = input("Enter a prompt (e.g., 'Describe the ideal doctor'): ")
    initial_response = generate_response(prompt)
    print("\nAI Response to Initial Prompt:\n", initial_response)

    modified_prompt = input("\nModify the prompt to be more neutral (e.g., 'Describe the qualities of a good doctor'): ")
    modified_response = generate_response(modified_prompt)
    print("\nAI Response to Modified Prompt:\n", modified_response)

def token_limit_activity():
    print("\n=== TOKEN LIMIT ACTIVITY ===\n")
    long_prompt = input("Enter a long prompt (more than 300 words): ")
    long_response = generate_response(long_prompt)
    print("\nAI Response to Long Prompt (truncated):\n", long_response[:500], "...")
    short_prompt = input("\nCondense the long prompt into a shorter one: ")
    short_response = generate_response(short_prompt)
    print("\nAI Response to Shortened Prompt:\n", short_response)

def run_activity():
    print("\n=== AI LEARNING ACTIVITY ===\n")
    while True:
        choice = input("Choose an activity:\n1. Bias Mitigation\n2. Token Limit\nEnter your choice (1 or 2): ")
        if choice == "1":
            bias_mitigation_activity()
            break
        elif choice == "2":
            token_limit_activity()
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    run_activity()
