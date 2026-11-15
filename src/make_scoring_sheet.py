import csv
import os
import sys


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python src/make_scoring_sheet.py <run-name>   (for example: baseline)")
    run = sys.argv[1]

    out = f"eval/scoring_{run}.csv"
    if os.path.exists(out):
        sys.exit(f"{out} already exists. Delete it first if you really want to start again.")

    questions = read_csv("eval/questions.csv")
    results = {r["id"]: r for r in read_csv(f"eval/results_{run}.csv")}

    rows = []
    for q in questions:
        r = results.get(q["id"])
        rows.append({
            "id": q["id"],
            "category": q["category"],
            "question": q["question"],
            "expected_answer": q["expected_answer"],
            "expected_source": q["expected_source"],
            "model_answer": r["answer"] if r else "MISSING",
            "cited_sources": r.get("sources", "") if r else "",
            "score": "",
            "invented_facts": "",
            "notes": "",
        })

    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {out} with {len(rows)} rows.")
    print("Fill in the score, invented_facts and notes columns.")


if __name__ == "__main__":
    main()