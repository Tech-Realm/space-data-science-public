#!/usr/bin/env python3
"""usage: profile.py data.csv"""
import csv, sys, statistics as st
rows = list(csv.DictReader(open(sys.argv[1]))); print("rows %d" % len(rows))
def num(v):
    try: return float(v)
    except ValueError: return None
for c in rows[0].keys():
    vals = [r[c] for r in rows]; miss = sum(1 for v in vals if v.strip() == ""); nn = [v for v in vals if v.strip()]
    nums = [num(v) for v in nn]
    if nn and all(x is not None for x in nums):
        print("%s numeric missing=%d distinct=%d min=%g mean=%g max=%g" % (c, miss, len(set(nn)), min(nums), st.mean(nums), max(nums)))
    else:
        print("%s text missing=%d distinct=%d" % (c, miss, len(set(nn))))
