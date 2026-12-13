"""Recompute the main counts of the review from the extraction table.

Usage (Python 3, standard library only), from the repository folder:

    python scripts/reproduce_counts.py

The output corresponds to Tables 2, 3 and 4 of the paper.
"""
import csv
from collections import Counter
from pathlib import Path

TABLE = Path(__file__).resolve().parent.parent / "data" / "4_extraction" / "extraction_table.csv"

with open(TABLE, encoding="utf-8") as f:
    studies = [row for row in csv.DictReader(f) if row["eligible"] == "YES"]

print(f"Included studies: {len(studies)}\n")


def show(title, counter):
    print(title)
    for key, n in counter.most_common():
        print(f"  {key:<40} {n:>4}  ({100 * n / len(studies):.0f}%)")
    print()


show("By search route", Counter(s["search"] for s in studies))
show("By paradigm of the proposed method", Counter(s["paradigm"] for s in studies))
show("By evaluation split", Counter(s["split_category"] for s in studies))
show("Time-aware evaluation", Counter(s["time_aware"] for s in studies))

print("Validity appraisal by domain (Low / Some concerns / High / Unclear / Not applicable)")
levels = ["Low", "Some concerns", "High", "Unclear", "Not applicable"]
for domain in ["D1", "D2", "D3", "D4", "D5", "D6"]:
    c = Counter(s[domain] for s in studies)
    print(f"  {domain}: " + " / ".join(str(c[level]) for level in levels))
c = Counter(s["appraisal_overall"] for s in studies)
print("  Overall: " + " / ".join(str(c[level]) for level in levels[:4]))
