#!/usr/bin/env python3
"""List striking-distance queries: average position 4-20 with meaningful impressions.

"Striking distance" is industry convention, not a Google definition. Check that
the ranking page is the intended target before recommending an improvement.

Input: a CSV of Search Console query x page data: query, page, clicks,
impressions, position. Extra columns are ignored.

Output (stdout, CSV): query, page, impressions, clicks, position, sorted by
impressions, largest first.

Usage:
  python3 striking_distance.py query_page.csv
  python3 striking_distance.py query_page.csv --min-impressions 200 --max-position 15
"""
import argparse
import csv
import sys

# Top 3 is "maintain" in the research rules, so the band starts at 4.
MIN_POSITION = 4.0
# Page two still counts; beyond 20 an improvement is closer to new content.
MAX_POSITION = 20.0
# "Meaningful" depends on the site; 100 impressions in the export window is a
# floor that keeps one-off queries out. Raise it for large sites.
MIN_IMPRESSIONS = 100


def num(value: str) -> float:
    try:
        return float(value or 0)
    except ValueError:
        return 0.0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv_path")
    parser.add_argument("--min-position", type=float, default=MIN_POSITION)
    parser.add_argument("--max-position", type=float, default=MAX_POSITION)
    parser.add_argument("--min-impressions", type=float, default=MIN_IMPRESSIONS)
    args = parser.parse_args()

    rows = []
    try:
        with open(args.csv_path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            missing = {"query", "page", "clicks", "impressions", "position"} - {c.strip().lower() for c in (reader.fieldnames or [])}
            if missing:
                print(f"Missing columns: {', '.join(sorted(missing))}.", file=sys.stderr)
                return 2
            for row in reader:
                row = {k.strip().lower(): v for k, v in row.items()}
                pos, impr = num(row["position"]), num(row["impressions"])
                if args.min_position <= pos <= args.max_position and impr >= args.min_impressions:
                    rows.append([row["query"], row["page"], int(impr), int(num(row["clicks"])), round(pos, 1)])
    except FileNotFoundError:
        print(f"File not found: {args.csv_path}", file=sys.stderr)
        return 2

    rows.sort(key=lambda r: -r[2])
    writer = csv.writer(sys.stdout)
    writer.writerow(["query", "page", "impressions", "clicks", "position"])
    writer.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
