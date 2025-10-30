import os
from google import genai

# Initialize the Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def query_gemini(prompt):
    """Generate a response from Gemini."""
    try:
        # contents must be a string or list of strings
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt  # <-- just pass the prompt string
        )
        return response.text.strip()
    except Exception as e:
        return f"Error: {e}"

def main():
    print("=== J&J LLM CLI (Gemini Corrected) ===")
    print("Type your prompt below (or 'exit' to quit).")

    while True:
        prompt = input("\nPrompt: ").strip()
        if prompt.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        print("\n--- Thinking... ---")
        answer = query_gemini(prompt)
        print("\n--- LLM RESPONSE ---")
        print(answer)
        print("--------------------")

if __name__ == "__main__":
    main()
