# percomp.py <distance tools dir> <errors.tsv> <library tree> [<rows out>]: errors.py's per-site list (the sweep's
# <scratch>/errors.tsv) classified by that tools dir's classify.py, as table.py passes the rows; a table by unit (the
# alphabetically first unit that printed the error, as table.py's #unit), and with <rows out> one line a site:
# unit, class, kind, location, message
import sys, os, collections
D = sys.argv[1]; sys.path.insert(0, D)
import classify as C
C.set_source(sys.argv[3])
rows, units = [], []
for l in open(sys.argv[2], encoding="utf-8"):
    if l.startswith("#"): continue
    k, fam, sub, us, st, loc, msg = l.rstrip("\n").split("\t", 6)
    if k == "overloading": fam = fam + "|" + sub
    rows.append((k, fam if k in ("overloading", "return-type", "abstract-method") else "-", loc, msg))
    units.append(sorted(us.split("+"))[0].strip())
cl = C.with_cascades(rows)
by = collections.defaultdict(collections.Counter)
for u, c in zip(units, cl): by[u][c] += 1
tot = collections.Counter(cl)
order = [c for c, _, _ in C.RULES] + ["GF", "OT"]
for u in sorted(by, key=lambda u: -sum(by[u].values())):
    print("%-38s %4d  %s" % (u, sum(by[u].values()), " ".join("%s=%d" % (c, by[u][c]) for c in order if by[u][c])))
print("%-38s %4d  %s" % ("TOTAL", len(cl), " ".join("%s=%d" % (c, tot[c]) for c in order if tot[c])))
if len(sys.argv) > 4:
    with open(sys.argv[4], "w", encoding="utf-8") as o:
        for u, c, r in zip(units, cl, rows): o.write("\t".join([u, c, r[0], r[2], r[3]]) + "\n")
