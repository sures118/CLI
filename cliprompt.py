import os
import pandas as pd
from google import genai

# Initialize Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def summarize_dataframe(df, max_rows=5):
    """Generate a text summary of the dataset."""
    summary = []
    summary.append("Here is a quick summary of the dataset:")
    summary.append(f"- Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    summary.append("\nColumn types:\n" + str(df.dtypes))
    summary.append("\nSample data:\n" + df.head(max_rows).to_string(index=False))
    return "\n".join(summary)

def analyze_file(filename, question):
    """Analyze a file and ask Gemini about it."""
    try:
        # Load file based on extension
        if filename.endswith(".sas7bdat"):
            df = pd.read_sas(filename)
        elif filename.endswith(".csv"):
            df = pd.read_csv(filename)
        else:
            return "Unsupported file type. Please use .csv or .sas7bdat."

        # Create data summary
        summary = summarize_dataframe(df)

        # Send question + summary to Gemini
        prompt = f"You are a data analyst. Analyze this dataset and answer the question.\n\n{summary}\n\nQuestion: {question}"
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt
        )
        return response.text.strip()
    except Exception as e:
        return f"Error: {e}"

def main():
    print("=== J&J LLM CLI (Gemini Data Analysis Mode) ===")
    filename = input("Enter the path to your data file (.csv or .sas7bdat): ").strip()
    if not os.path.exists(filename):
        print("File not found. Please place it in the same folder and try again.")
        return

    while True:
        question = input("\nAsk a question about the data (or type 'exit' to quit): ").strip()
        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        print("\n--- Thinking... ---")
        answer = analyze_file(filename, question)
        print("\n--- LLM RESPONSE ---")
        print(answer)
        print("--------------------")

if __name__ == "__main__":
    main()
