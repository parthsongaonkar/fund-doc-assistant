import csv
import sys
from collections import defaultdict


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python src/summarise.py <run-name>   (for example: baseline)")
    run = sys.argv[1]

    with open(f"eval/scoring_{run}.csv", newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    points = defaultdict(float)
    counts = defaultdict(int)
    unscored = []
    invented = 0

    for r in rows:
        s = (r["score"] or "").strip()
        if s == "":
            unscored.append(r["id"])
            continue
        try:
            score = float(s)
        except ValueError:
            sys.exit(f"Row {r['id']}: score '{s}' is not a number. Use 0, 0.5 or 1.")
        if score not in (0.0, 0.5, 1.0):
            sys.exit(f"Row {r['id']}: score {s} is not allowed. Use 0, 0.5 or 1.")
        points[r["category"]] += score
        counts[r["category"]] += 1
        if (r["invented_facts"] or "").strip().lower() in ("yes", "y"):
            invented += 1

    print(f"Results for run: {run}")
    print(f"{'category':<14}{'scored':>7}{'points':>8}{'percent':>9}")
    total_points = 0.0
    total_count = 0
    for cat in sorted(counts):
        pct = 100 * points[cat] / counts[cat]
        print(f"{cat:<14}{counts[cat]:>7}{points[cat]:>8.1f}{pct:>8.0f}%")
        total_points += points[cat]
        total_count += counts[cat]
    if total_count:
        print(f"{'overall':<14}{total_count:>7}{total_points:>8.1f}{100 * total_points / total_count:>8.0f}%")
    print(f"Answers with invented facts: {invented}")
    if unscored:
        print(f"Not yet scored: {len(unscored)} rows (ids: {', '.join(unscored)})")


if __name__ == "__main__":
    main()