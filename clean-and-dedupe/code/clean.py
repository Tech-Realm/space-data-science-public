#!/usr/bin/env python3
"""usage: clean.py in.csv out.csv --key email [--key name]"""
import argparse, csv, re
ap = argparse.ArgumentParser(); ap.add_argument("inp"); ap.add_argument("out"); ap.add_argument("--key", action="append", required=True); a = ap.parse_args()
rows = list(csv.DictReader(open(a.inp))); seen = set(); out = []
for r in rows:
    r = {k: " ".join((v or "").split()) for k, v in r.items()}
    if "email" in r: r["email"] = r["email"].lower()
    if "name" in r: r["name"] = r["name"].title()
    if "phone" in r: r["phone"] = re.sub(r"[^0-9+]", "", r["phone"])
    k = tuple(r[c].lower() for c in a.key)
    if k in seen: continue
    seen.add(k); out.append(r)
w = csv.DictWriter(open(a.out, "w", newline=""), fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(out)
print("in %d out %d dropped %d" % (len(rows), len(out), len(rows) - len(out)))
