import csv
import glob
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

load_dotenv()

ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
MODEL = os.getenv("MODEL_DEPLOYMENT")

DOCS_PATTERN = "data/documents/*.md"
QUESTIONS_FILE = "eval/questions.csv"

BASE = (
    "You are an assistant that answers questions about the PPS Index Fund. "
    "You do not give personal investment advice. "
    "If you do not know something, say so instead of guessing. "
)
DOC_RULE = (
    "Answer only from the fund documents, which you can search with the file_search tool. "
    "Name the document and section your answer came from. "
    "If the documents do not contain the answer, say you cannot find it in the documents. "
)
PRECEDENCE_RULE = (
    "If documents give different answers, prefer the Information Memorandum, "
    "which prevails over the other documents, and mention that another document differs. "
)

INSTRUCTIONS = {
    "phase1": BASE + DOC_RULE,
    "phase1b": BASE + DOC_RULE + PRECEDENCE_RULE,
}


def make_client():
    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(), "https://ai.azure.com/.default"
    )
    return OpenAI(base_url=ENDPOINT, api_key=token_provider)


def delete_store(client, store_id):
    try:
        client.vector_stores.delete(store_id)
    except Exception as ex:
        print(f"Could not delete the vector store: {ex}")


def upload_documents(client):
    paths = sorted(glob.glob(DOCS_PATTERN))
    if not paths:
        sys.exit(f"No files found matching {DOCS_PATTERN}")
    print(f"Uploading {len(paths)} documents...")

    vector_store = client.vector_stores.create(name="fund-documents")
    streams = [open(p, "rb") for p in paths]
    try:
        batch = client.vector_stores.file_batches.upload_and_poll(
            vector_store_id=vector_store.id, files=streams
        )
    finally:
        for s in streams:
            s.close()

    print(f"Indexed: {batch.file_counts.completed}, failed: {batch.file_counts.failed}")
    if batch.file_counts.completed != len(paths):
        delete_store(client, vector_store.id)
        sys.exit("Not every document was indexed. Check the file type and try again.")
    return vector_store.id


def ask(client, store_id, instructions, text, previous_id=None):
    return client.responses.create(
        model=MODEL,
        instructions=instructions,
        input=text,
        previous_response_id=previous_id,
        tools=[{"type": "file_search", "vector_store_ids": [store_id]}],
    )


def cited_files(response):
    # Collect the file names the model cited, if the response includes them
    names = []
    for item in response.output:
        if getattr(item, "type", "") == "message":
            for part in item.content:
                for ann in getattr(part, "annotations", None) or []:
                    name = getattr(ann, "filename", None)
                    if name and name not in names:
                        names.append(name)
    return names


def run_eval(client, store_id, run):
    with open(QUESTIONS_FILE, newline="", encoding="utf-8-sig") as f:
        questions = list(csv.DictReader(f))
    print(f"Loaded {len(questions)} questions")

    results = []
    for q in questions:
        try:
            response = ask(client, store_id, INSTRUCTIONS[run], q["question"])
            answer = response.output_text
            sources = "; ".join(cited_files(response))
        except Exception as ex:
            answer, sources = f"ERROR: {ex}", ""
        results.append({
            "id": q["id"],
            "category": q["category"],
            "question": q["question"],
            "answer": answer,
            "sources": sources,
        })
        print(f"Question {q['id']} done")

    out = f"eval/results_{run}.csv"
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "category", "question", "answer", "sources"])
        writer.writeheader()
        writer.writerows(results)
    print(f"Saved results to {out}")


def run_chat(client, store_id, run):
    last_id = None
    while True:
        text = input('\nEnter a prompt (or type "quit" to exit): ')
        if text.lower() == "quit":
            break
        if not text.strip():
            continue
        response = ask(client, store_id, INSTRUCTIONS[run], text, last_id)
        print(response.output_text)
        cited = cited_files(response)
        if cited:
            print("Sources: " + ", ".join(cited))
        last_id = response.id


def main():
    if not ENDPOINT or not MODEL:
        sys.exit("Set AZURE_OPENAI_ENDPOINT and MODEL_DEPLOYMENT in your .env file first.")
    if len(sys.argv) < 2 or sys.argv[1] not in ("chat", "eval"):
        sys.exit("Usage: python src/rag_phase1.py chat|eval [phase1|phase1b]")

    mode = sys.argv[1]
    run = sys.argv[2] if len(sys.argv) > 2 else "phase1"
    if run not in INSTRUCTIONS:
        sys.exit(f"Unknown run name '{run}'. Use one of: {', '.join(INSTRUCTIONS)}")

    client = make_client()
    store_id = upload_documents(client)
    try:
        if mode == "eval":
            run_eval(client, store_id, run)
        else:
            run_chat(client, store_id, run)
    finally:
        delete_store(client, store_id)
        print("Vector store deleted.")


if __name__ == "__main__":
    main()