#!/usr/bin/env python3
"""usage: forecast.py series.csv [--alpha 0.5] [--window 3] [--holdout 3] [--ahead 3]"""
import argparse, csv
ap = argparse.ArgumentParser(); ap.add_argument("csv"); ap.add_argument("--alpha", type=float, default=0.5)
ap.add_argument("--window", type=int, default=3); ap.add_argument("--holdout", type=int, default=3); ap.add_argument("--ahead", type=int, default=3); a = ap.parse_args()
y = [float(r["value"]) for r in csv.DictReader(open(a.csv))]
def ses(s):
    l = s[0]
    for v in s[1:]: l = a.alpha * v + (1 - a.alpha) * l
    return l
def ma(s): return sum(s[-a.window:]) / min(a.window, len(s))
def mae(f):
    e = [abs(y[i] - f(y[:i])) for i in range(len(y) - a.holdout, len(y))]; return sum(e) / len(e)
scores = {"naive": mae(lambda s: s[-1]), "moving_average": mae(ma), "ses": mae(ses)}
for k, v in scores.items(): print("mae %s %.3f" % (k, v))
best = min(scores, key=scores.get); f = {"naive": lambda s: s[-1], "moving_average": ma, "ses": ses}[best](y)
print("best %s forecast %s" % (best, ", ".join("%.2f" % f for _ in range(a.ahead))))
