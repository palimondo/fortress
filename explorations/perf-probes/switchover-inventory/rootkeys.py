# rootkeys.py <sites>: distinct root keys per component, from handclass.py's sites file: errors that name the same missing member, the same callee or the same
# declared type are counted once, as one fix would clear them (an estimate of the fix sites, read from the text)
import re, sys, collections
rows = [(f[0], f[1], f[4], f[5]) for f in (l.rstrip("\n").split("\t", 5) for l in open(sys.argv[1], encoding="utf-8"))]
def key(code, m):
    h = m.split(" - ")[0]
    h = re.sub(r"\S+\.fs[si]:\S+", "", h)
    for pat in [r"No such method [^ ]*?\.([^ .]+)\.", r"has no getter called (\S+)", r"Variable '([^']+)' not found",
                r"Could not check call to (?:function|operator) (\S+)", r"Could not check method invocation \S*?\.([^.\s]+)$",
                r"Could not check method invocation .*\.([^.\s]+)\s*$", r"declared return type is ([^.,]+)", r"declared type is ([^.,]+)",
                r"Ill-formed type: (\w+)", r"Ill-formed call of (.+?):", r"bound (\w+)", r"assumed type is (\S+)", r"ascripted type is (\S+)"]:
        mm = re.search(pat, h)
        if mm: return code + ":" + re.sub(r"\[\\.*", "", mm.group(1))
    if code in ("EXP",): return "EXP"
    return code + ":" + re.sub(r"\[\\[^]]*\\\]", "", h)[:60]
per = collections.defaultdict(set); n = collections.Counter(); kinds = collections.defaultdict(collections.Counter)
for code, u, loc, m in rows:
    k = key(code, m); per[u].add(k); n[u] += 1
for u in sorted(per, key=lambda u: -n[u]):
    print("%-22s errors %3d  root keys %3d" % (u, n[u], len(per[u])))
print("%-22s errors %3d  root keys %3d" % ("TOTAL", sum(n.values()), sum(len(v) for v in per.values())))
