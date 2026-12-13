#!/usr/bin/env python3
# Pool the PASS lines of one or more ReadBit runs: the warm-up curve of the
# first run, and per variant the median ns per element over rounds >= SKIP of
# all runs, its p10-p90, each run's median, and the overhead against the plain
# variant of the same pattern.
import sys, statistics
SKIP = 10
runs = []
for path in sys.argv[1:]:
    d = {}
    for line in open(path):
        p = line.split()
        if p and p[0] == "PASS":
            d.setdefault(p[1], []).append((int(p[2]), float(p[3])))
    runs.append((path, d))
order = list(runs[0][1].keys())
print("warm-up curve, run 1, ns/element, rounds 0-11:")
for v in order:
    print("  %-18s %s" % (v, " ".join("%.3f" % x for r, x in runs[0][1][v][:12])))
def q(xs, f):
    xs = sorted(xs); return xs[min(len(xs) - 1, int(f * len(xs)))]
med = {}
print("\nsteady (rounds >= %d, %d runs pooled):" % (SKIP, len(runs)))
print("  %-18s %5s %8s %17s %s" % ("variant", "n", "median", "p10-p90", "per-run medians"))
for v in order:
    allx = [x for _, d in runs for r, x in d[v] if r >= SKIP]
    per = [statistics.median([x for r, x in d[v] if r >= SKIP]) for _, d in runs]
    med[v] = statistics.median(allx)
    print("  %-18s %5d %8.3f %8.3f-%-8.3f %s" % (v, len(allx), med[v], q(allx, .1), q(allx, .9), " ".join("%.3f" % m for m in per)))
print("\noverhead against the plain variant of the pattern:")
for v in order:
    pat, kind = v.split("-", 1)
    if kind == "plain": continue
    b = med[pat + "-plain"]
    print("  %-18s %+7.3f ns  %+7.1f %%" % (v, med[v] - b, 100 * (med[v] - b) / b))
