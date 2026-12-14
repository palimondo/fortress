#!/usr/bin/env python3
"""monitor.py <distance tools> <tree> <scratch> <baseline sites> <sites out> <wall s> <rc> : the library
monitor's report, from the distance stage's table (<scratch>/sweep.txt) and errors.py's per-site list
(<scratch>/errors.tsv) of run.sh's sweep. Prints the report (library-monitor.txt) and writes the run's site
list to <sites out>.

The site list is the switch-over inventory's format (perf-probes/switchover-inventory/sites-b8fccfd90d.tsv):
hand kind, component, classify.py's class, errors.py's kind, location, message; its rows are percomp.py's (the
alphabetically first unit that printed the error, classify.py's class with cascades) and its hand kinds
handclass.py's, the first rule that matches, both copied from that folder unchanged.

The delta compares the run's sites with the baseline's as a multiset, by two keys: compare.py's exact key (the
file and the message with every span cut), and a loose key, the exact one with static arguments and numeral
types cut and a list of unmatched or missing declarations cut to its head, as the inventory's REPORT.md,
section 1.3, counted the move from climb batch 22 (523 stand, 100 gone, 82 new). The gone and new sites are
listed by the loose key, so that message drift alone lists nothing."""
import collections, os, re, sys

D, FH, SCRATCH, BASE, SITES_OUT, WALL, RC = sys.argv[1:8]
sys.path.insert(0, D)
import classify as C

KINDS = [   # handclass.py's, unchanged
 ("EXP",  lambda c, k, m: k == "export" or "are not matched by the declarations" in m or "does not define all declarations" in m),
 ("OVL",  lambda c, k, m: k in ("overloading", "other/overloading", "exclusion", "comprises", "abstract-method") or c in ("H1","H2","L1","M1","O1","D2")),
 ("ARR",  lambda c, k, m: c in ("V1","V2") or re.search(r"Ill-formed type: (Vector|Matrix|Array\d?)\b", m) is not None),
 ("MAY",  lambda c, k, m: c == "MB" or re.search(r"AnyMaybe|\bJust\[\\|declared return type is Just|Nothing\[\\", m.split(" - ")[0]) is not None),
 ("NUM",  lambda c, k, m: re.search(r"operator (LSHIFT|RSHIFT|BITXOR|BITAND|BITOR|MOD|REM|DIV|\^)\b|Ambiguous coercion|NaturalNumeral|RadixPointNumeral|IntLiteral", m.split(" - ")[0]) is not None),
 ("API",  lambda c, k, m: c == "NM" or re.search(r"^(No such method|.* has no getter called|.* has no setter called|Variable '.*' not found)", m) is not None),
 ("BND",  lambda c, k, m: re.search(r"does not satisfy the corresponding bound|is not applicable to an argument of type \(?[A-Z][A-Za-z0-9]?(, [A-Z][A-Za-z0-9]?)*\)?\.", m) is not None),
 ("DCL",  lambda c, k, m: c == "R3" or re.search(r"^(Function body has type|Right-hand side has type|Non-last expression in a block|Expression has type .* but assumed type)", m) is not None),
 ("INF",  lambda c, k, m: re.search(r"Could not determine all parameter types|typecase clause|Cannot infer|not inferred|Missing parameter type", m) is not None),
 ("GEN",  lambda c, k, m: c == "GF" or m.startswith("Filter expressions in generator clauses")),
 ("CAL",  lambda c, k, m: True),
]

def out(*f): print("\t".join(str(x) for x in f))

table = open(os.path.join(SCRATCH, "sweep.txt"), encoding="utf-8").read().splitlines() \
    if os.path.exists(os.path.join(SCRATCH, "sweep.txt")) else []
rows_of = lambda tag: [l.split("\t")[1:] for l in table if l.split("\t")[0] == tag]
targets = [os.path.basename(t)[:-4] for t in open(os.path.join(SCRATCH, "targets.txt")).read().split()]
others = [t for t in targets if t not in ("FortressLibrary", "ExecutableProbe")]
errs = os.path.join(SCRATCH, "errors.tsv")

out("#library-monitor", "report-only: it never turns a gate red (P-39's pattern); the distance stage's driver over "
    "FortressLibrary, the %d components outside the distance's fourteen and ExecutableProbe, %d targets in one JVM"
    % (len(others), len(targets)))
if not os.path.exists(errs) or not table:
    out("#total", "none: the sweep produced no site list (rc=%s); see %s" % (RC, os.path.join(SCRATCH, "sweep-run.txt")))
    for l in table:
        if l.split("\t")[0] in ("#total", "#shadow"): print(l)
    out("#seconds", WALL)
    sys.exit(0)

# percomp.py's rows, then handclass.py's kinds
C.set_source(FH)
rows, units = [], []
for l in open(errs, encoding="utf-8"):
    if l.startswith("#"): continue
    k, fam, sub, us, st, loc, msg = l.rstrip("\n").split("\t", 6)
    if k == "overloading": fam = fam + "|" + sub
    rows.append((k, fam if k in ("overloading", "return-type", "abstract-method") else "-", loc, msg))
    units.append(sorted(us.split("+"))[0].strip())
classes = C.with_cascades(rows)
by_code = collections.OrderedDict((code, []) for code, _ in KINDS)
for u, c, r in zip(units, classes, rows):
    u = u.replace("component ", "")
    for code, f in KINDS:
        if f(c, r[0], r[3]):
            by_code[code].append((code, u, c, r[0], r[2], r[3])); break
now = [s for code in by_code for s in by_code[code]]
with open(SITES_OUT, "w", encoding="utf-8") as o:
    for s in now: o.write("\t".join(s) + "\n")

# the per-component counts: errors by the stage's first unit, api errors to each api's first failing stage
# (the #total row's list, or an api's own #unit row), crash rows by the component they name
errors = collections.Counter(s[1] for s in now)
api = collections.Counter()
for t in rows_of("#total"):
    for a, n in re.findall(r"(\w+) errors=(\d+)", t[0]): api[a] = max(api[a], int(n))
for u, n in rows_of("#unit"):
    if u.startswith("api "): api[u[4:]] = max(api[u[4:]], int(n))
crash = collections.Counter()
for r in rows_of("#crash"):
    if r[0] == "decl":
        m = re.search(r"(\w+)\.fs[si]", r[1]); name = m.group(1) if m else r[1]
    elif r[0] == "stage" and len(r[1].split()) > 1: name = r[1].split()[1]
    else: name = re.sub(r"\.fs[si]$", "", os.path.basename(r[1].split()[0] if r[1].split() else r[1]))
    crash[name] += 1
stopped = [t for t in rows_of("#total") if t and t[0].startswith("none:") and "stopped with errors" in t[0]]
nc = sum(1 for t in others if errors[t])
out("#total", "%d distinct component errors in %d of %d components; %d api errors in %d apis; %d crash rows"
    % (sum(errors[t] for t in others), nc, len(others), sum(api.values()), sum(1 for a in api if api[a]),
       sum(crash.values())) + ("; FortressLibrary %d" % errors["FortressLibrary"] if errors["FortressLibrary"] else ""))
if stopped:
    out("#stopped", re.sub(r";? \d+ api\(s\) with errors.*", "", stopped[0][0][len("none: "):]))
for t in sorted(set(others) | set(errors) | set(api) | set(crash), key=lambda t: (-errors[t], t)):
    halt = [m for m in re.findall(r"(\w+)\.fss rc=", stopped[0][0]) if m == t] if stopped else []
    out("#component", t, "errors %d" % errors[t], "api %d" % api[t], "crash %d" % crash[t],
        *(["stopped before the checker"] if halt else []))

# the delta
def exact(s):
    k = re.sub(r"[\w.]+\.fs[si]:\d+(:\d+)?(-\d+)?(:\d+)?(\.\d+)?", "SPAN", s[5])
    return (s[4].split(":")[0], re.sub(r"\s+", " ", k).strip())
def loose(s):
    f, k = exact(s)
    k = re.sub(r"(Unmatched|Missing) declarations: .*", r"\1 declarations: ...", k)
    while True:
        k2 = re.sub(r"\[\\[^\[\]]*?\\\]", "[..]", k)
        if k2 == k: break
        k = k2
    k = re.sub(r"\b(IntLiteral|NaturalNumeral|RadixPointNumeral|FloatLiteral)\b(\[\.\.\])?", "NUMERAL", k)
    return (f, k)
base = [tuple(l.rstrip("\n").split("\t", 5)) for l in open(BASE, encoding="utf-8") if l.strip()]
def move(key):
    a = collections.Counter(key(s) for s in base); b = collections.Counter(key(s) for s in now)
    return a, b, sum((a & b).values()), sum((a - b).values()), sum((b - a).values())
_, _, ke, ge, ne = move(exact)
la, lb, kl, gl, nl = move(loose)
rel = os.path.relpath(os.path.abspath(BASE), os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..")))
out("#delta", "against %s (%d sites): by the loose key %d stand, %d gone, %d new; by the exact key %d stand, %d gone, %d new"
    % (rel, len(base), kl, gl, nl, ke, ge, ne))
gone = la - lb; new = lb - la
moved = collections.defaultdict(lambda: [0, 0, 0, 0])
for s in base: moved[s[1]][0] += 1
for s in now: moved[s[1]][1] += 1
lines = []
seen = collections.Counter()
for s in base:
    k = loose(s); seen[k] += 1
    if seen[k] > lb[k]: moved[s[1]][2] += 1; lines.append(("#gone", s))
seen = collections.Counter()
for s in now:
    k = loose(s); seen[k] += 1
    if seen[k] > la[k]: moved[s[1]][3] += 1; lines.append(("#new", s))
for u in sorted(moved):
    w, n, g, a = moved[u]
    if g or a or w != n: out("#delta-component", u, "was %d" % w, "now %d" % n, "gone %d" % g, "new %d" % a)
for tag, s in lines:
    m = s[5] if len(s[5]) <= 240 else s[5][:237] + "..."
    out(tag, s[1], s[0], s[4], m)
for l in table:
    if l.split("\t")[0] in ("#crash", "#machine", "#shadow"): print(l)
fl = [r[1] for r in rows_of("#seconds")]
out("#seconds", "%s wall, the shadows' compile included; the JVM %s, FortressLibrary %s" % (
    WALL, (rows_of("#seconds") or [["?"]])[0][0], fl[0].replace("FortressLibrary ", "") if fl else "?"))
