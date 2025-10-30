import os
from google import genai

api_key = os.getenv("GOOGLE_API_KEY")  # use the standard var name
if not api_key:
    raise RuntimeError(
        "Missing GOOGLE_API_KEY. Set it in your environment, e.g. `export GOOGLE_API_KEY=...`"
    )

client = genai.Client(api_key=api_key)

def query_gemini(prompt: str) -> str:
    try:
        resp = client.models.generate_content(
            model="models/gemini-2.5-flash",  # keep your model; change if needed
            contents=prompt,
        )
        return (resp.text or "").strip()
    except Exception as e:
        return f"Error: {e}"

def main():
    print("Type 'exit' to quit.")
    while True:
        prompt = input("\nPrompt: ").strip()
        if prompt.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        print("\n--- Thinking... ---")
        print("\n--- LLM RESPONSE ---")
        print(query_gemini(prompt))
        print("--------------------")

if __name__ == "__main__":
    main()
