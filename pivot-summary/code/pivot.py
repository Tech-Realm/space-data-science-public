#!/usr/bin/env python3
"""usage: pivot.py data.csv --rows region --value amount [--cols month] [--agg sum|count|mean]"""
import argparse, csv, collections
ap = argparse.ArgumentParser(); ap.add_argument("csv"); ap.add_argument("--rows", required=True); ap.add_argument("--cols")
ap.add_argument("--value", required=True); ap.add_argument("--agg", default="sum", choices=["sum", "count", "mean"]); a = ap.parse_args()
cell = collections.defaultdict(list)
for r in csv.DictReader(open(a.csv)): cell[(r[a.rows], r[a.cols] if a.cols else "value")].append(float(r[a.value]))
f = {"sum": sum, "count": len, "mean": lambda v: sum(v) / len(v)}[a.agg]
R = sorted({k[0] for k in cell}); C = sorted({k[1] for k in cell})
print("| %s | %s |" % (a.rows, " | ".join(C))); print("|---|" + "---:|" * len(C))
for r in R: print("| %s | %s |" % (r, " | ".join(("%g" % f(cell[(r, c)])) if (r, c) in cell else "" for c in C)))
