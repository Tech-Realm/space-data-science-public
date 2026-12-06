#!/usr/bin/env python3
"""usage: cohorts.py events.csv"""
import csv, sys, collections
ev = collections.defaultdict(set)
for r in csv.DictReader(open(sys.argv[1])):
    y, m = map(int, r["date"][:7].split("-")); ev[r["user_id"]].add(y * 12 + m - 1)
coh = collections.defaultdict(lambda: collections.Counter())
for u, ms in ev.items():
    c = min(ms)
    for m in ms: coh[c][m - c] += 1
span = max(max(v) for v in coh.values()) + 1
print("| cohort | users | " + " | ".join("M%d" % i for i in range(span)) + " |")
for c in sorted(coh):
    n = coh[c][0]
    print("| %d-%02d | %d | " % (c // 12, c % 12 + 1, n) + " | ".join("%d%%" % round(coh[c][i] * 100 / n) if i in coh[c] else "" for i in range(span)) + " |")
