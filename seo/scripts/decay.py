#!/usr/bin/env python3
"""Flag decaying pages by comparing two complete calendar months of clicks.

Input: a CSV exported from Search Console (or built from its API) with one row
per page per month: page, month (YYYY-MM), clicks. Extra columns are ignored.

Output (stdout, CSV): page, prior_clicks, current_clicks, clicks_lost, pct_change,
sorted by clicks lost, largest first.

Usage:
  python3 decay.py pages_by_month.csv --prior 2026-10 --current 2026-11
  python3 decay.py pages_by_month.csv            # uses the last two months in the file
"""
import argparse
import csv
import sys
from collections import defaultdict

# A page needs some traffic before a percentage drop means anything; below
# ~10 clicks a month, normal noise produces 20%+ swings.
MIN_PRIOR_CLICKS = 10
# Practitioner threshold for "worth a look"; tune per site. Not a Google rule.
MIN_DROP_PCT = 20.0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv_path")
    parser.add_argument("--prior", help="prior month, YYYY-MM")
    parser.add_argument("--current", help="current month, YYYY-MM (must be a complete month)")
    parser.add_argument("--min-prior-clicks", type=float, default=MIN_PRIOR_CLICKS)
    parser.add_argument("--min-drop-pct", type=float, default=MIN_DROP_PCT)
    args = parser.parse_args()

    clicks = defaultdict(lambda: defaultdict(float))
    try:
        with open(args.csv_path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            missing = {"page", "month", "clicks"} - {c.strip().lower() for c in (reader.fieldnames or [])}
            if missing:
                print(f"Missing columns: {', '.join(sorted(missing))}. Expected: page, month, clicks.", file=sys.stderr)
                return 2
            for row in reader:
                row = {k.strip().lower(): v for k, v in row.items()}
                try:
                    clicks[row["page"]][row["month"].strip()[:7]] += float(row["clicks"] or 0)
                except ValueError:
                    print(f"Skipping row with non-numeric clicks: {row}", file=sys.stderr)
    except FileNotFoundError:
        print(f"File not found: {args.csv_path}", file=sys.stderr)
        return 2

    months = sorted({m for page in clicks.values() for m in page})
    if len(months) < 2 and not (args.prior and args.current):
        print("Need at least two months of data.", file=sys.stderr)
        return 2
    prior = args.prior or months[-2]
    current = args.current or months[-1]
    print(f"Comparing {prior} (prior) with {current} (current). Both must be complete calendar months.", file=sys.stderr)

    rows = []
    for page, by_month in clicks.items():
        before, after = by_month.get(prior, 0.0), by_month.get(current, 0.0)
        if before <= args.min_prior_clicks:
            continue
        pct = (after - before) / before * 100
        if pct < -args.min_drop_pct:
            rows.append((page, before, after, before - after, round(pct, 1)))

    rows.sort(key=lambda r: r[3], reverse=True)
    writer = csv.writer(sys.stdout)
    writer.writerow(["page", "prior_clicks", "current_clicks", "clicks_lost", "pct_change"])
    writer.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
