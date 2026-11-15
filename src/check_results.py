import csv
import os

for run in ("baseline", "phase1", "phase1b"):
    path = f"eval/results_{run}.csv"
    if not os.path.exists(path):
        print(run, "MISSING")
        continue
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    errors = sum(r["answer"].startswith("ERROR") for r in rows)
    print(run, len(rows), "rows,", errors, "errors")