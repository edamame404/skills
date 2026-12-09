#!/usr/bin/env python3
"""Find queries where two or more URLs split impressions.

Input: a CSV of Search Console query x page data covering 3-6 months:
query, page, clicks, impressions, position. Extra columns are ignored.

Output (stdout, CSV): query, page, impressions, share_pct, clicks, avg_position, note.
Only queries with 2+ URLs each holding at least the share threshold are listed.
A query is marked "likely fine" when one URL sits in the top 3 and takes most
clicks; the audit rules say not to flag those. Branded queries and different
intents still need a human look: the script can't see intent.

Usage:
  python3 cannibalization.py query_page.csv
  python3 cannibalization.py query_page.csv --min-share 15 --brand "acme,acme app"
"""
import argparse
import csv
import sys
from collections import defaultdict

# Each URL must hold at least this share of the query's impressions to count as
# a real split. 15% is an unsourced practitioner heuristic; tune per site.
MIN_SHARE_PCT = 15.0
# Below this many impressions per query, splits are noise.
MIN_QUERY_IMPRESSIONS = 50
# "Most clicks" for the top-3 exception.
DOMINANT_CLICK_SHARE = 0.7


def num(value: str) -> float:
    try:
        return float(value or 0)
    except ValueError:
        return 0.0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv_path")
    parser.add_argument("--min-share", type=float, default=MIN_SHARE_PCT)
    parser.add_argument("--min-impressions", type=float, default=MIN_QUERY_IMPRESSIONS)
    parser.add_argument("--brand", default="", help="comma-separated brand terms; matching queries are skipped")
    args = parser.parse_args()
    brands = [b.strip().lower() for b in args.brand.split(",") if b.strip()]

    data = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0, 0.0]))  # query -> page -> [clicks, impressions, pos*impr]
    try:
        with open(args.csv_path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            missing = {"query", "page", "clicks", "impressions", "position"} - {c.strip().lower() for c in (reader.fieldnames or [])}
            if missing:
                print(f"Missing columns: {', '.join(sorted(missing))}.", file=sys.stderr)
                return 2
            for row in reader:
                row = {k.strip().lower(): v for k, v in row.items()}
                q = row["query"].strip().lower()
                if any(b in q for b in brands):
                    continue
                impressions = num(row["impressions"])
                cell = data[q][row["page"]]
                cell[0] += num(row["clicks"])
                cell[1] += impressions
                cell[2] += num(row["position"]) * impressions
    except FileNotFoundError:
        print(f"File not found: {args.csv_path}", file=sys.stderr)
        return 2

    writer = csv.writer(sys.stdout)
    writer.writerow(["query", "page", "impressions", "share_pct", "clicks", "avg_position", "note"])
    for query, pages in sorted(data.items()):
        total_impr = sum(p[1] for p in pages.values())
        if total_impr < args.min_impressions:
            continue
        splitting = {u: p for u, p in pages.items() if p[1] / total_impr * 100 >= args.min_share}
        if len(splitting) < 2:
            continue
        total_clicks = sum(p[0] for p in pages.values())
        note = "check"
        for p in pages.values():
            avg_pos = p[2] / p[1] if p[1] else 99
            if avg_pos <= 3 and total_clicks and p[0] / total_clicks >= DOMINANT_CLICK_SHARE:
                note = "likely fine: one URL in top 3 takes most clicks"
        for url, (c, impr, posw) in sorted(splitting.items(), key=lambda kv: -kv[1][1]):
            writer.writerow([query, url, int(impr), round(impr / total_impr * 100, 1), int(c), round(posw / impr, 1) if impr else "", note])
    return 0


if __name__ == "__main__":
    sys.exit(main())
