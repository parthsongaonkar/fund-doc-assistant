import csv
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

load_dotenv()

ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
MODEL = os.getenv("MODEL_DEPLOYMENT")

QUESTIONS_FILE = "eval/questions.csv"
RESULTS_FILE = "eval/results_baseline.csv"

INSTRUCTIONS = (
    "You are an assistant that answers questions about the PPS Index Fund. "
    "You do not give personal investment advice. "
    "If you do not know something, say so instead of guessing."
)


def main():
    if not ENDPOINT or not MODEL:
        sys.exit("Set AZURE_OPENAI_ENDPOINT and MODEL_DEPLOYMENT in your .env file first.")

    # Sign in with the identity from 'az login' (no API key needed)
    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(), "https://ai.azure.com/.default"
    )
    client = OpenAI(base_url=ENDPOINT, api_key=token_provider)

    # Read the test questions
    with open(QUESTIONS_FILE, newline="", encoding="utf-8-sig") as f:
        questions = list(csv.DictReader(f))
    print(f"Loaded {len(questions)} questions")

    # Ask each question on its own, with no documents
    results = []
    for q in questions:
        try:
            response = client.responses.create(
                model=MODEL,
                instructions=INSTRUCTIONS,
                input=q["question"],
            )
            answer = response.output_text
        except Exception as ex:
            answer = f"ERROR: {ex}"

        results.append({
            "id": q["id"],
            "category": q["category"],
            "question": q["question"],
            "answer": answer,
        })
        print(f"Question {q['id']} done")

    # Save the answers
    with open(RESULTS_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "category", "question", "answer"])
        writer.writeheader()
        writer.writerows(results)

    print(f"Saved results to {RESULTS_FILE}")


if __name__ == "__main__":
    main()