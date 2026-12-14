# compare.py <rows A> <rows B> [<diff out>]: percomp.py's rows of two sweeps, by component: the sites of each, and those
# kept, gone and new by an exact key (file and message with every span cut); with <diff out>, each gone and new site
import re, sys, collections
def load(p):
    rows = []
    for l in open(p, encoding="utf-8"):
        u, c, k, loc, msg = l.rstrip("\n").split("\t", 4)
        u = u.replace("component ", "")
        f = loc.split(":")[0]
        key = re.sub(r"[\w.]+\.fs[si]:\d+(:\d+)?(-\d+)?(:\d+)?(\.\d+)?", "SPAN", msg)
        key = re.sub(r"\s+", " ", key).strip()
        rows.append((u, c, k, f, key, loc, msg))
    return rows
a, b = load(sys.argv[1]), load(sys.argv[2])
ka = collections.Counter((r[3], r[4]) for r in a); kb = collections.Counter((r[3], r[4]) for r in b)
comp = sorted(set(r[0] for r in a) | set(r[0] for r in b))
print("%-24s %6s %6s %6s %6s %6s" % ("component", "cb22", "today", "kept", "gone", "new"))
T = collections.Counter()
for u in comp:
    ra = [r for r in a if r[0] == u]; rb = [r for r in b if r[0] == u]
    ca = collections.Counter((r[3], r[4]) for r in ra); cb = collections.Counter((r[3], r[4]) for r in rb)
    kept = sum((ca & cb).values()); gone = sum((ca - cb).values()); new = sum((cb - ca).values())
    T.update(cb22=len(ra), today=len(rb), kept=kept, gone=gone, new=new)
    print("%-24s %6d %6d %6d %6d %6d" % (u, len(ra), len(rb), kept, gone, new))
print("%-24s %6d %6d %6d %6d %6d" % ("TOTAL", T["cb22"], T["today"], T["kept"], T["gone"], T["new"]))
if len(sys.argv) > 3:
    with open(sys.argv[3], "w", encoding="utf-8") as o:
        for r in a:
            if kb[(r[3], r[4])] == 0: o.write("GONE\t" + "\t".join([r[0], r[1], r[5], r[6]]) + "\n")
        for r in b:
            if ka[(r[3], r[4])] == 0: o.write("NEW\t" + "\t".join([r[0], r[1], r[5], r[6]]) + "\n")
