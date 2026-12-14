# exposure.py <ProjectFortress dir>: the compiled corpora's programs that name the prelude's spellings, by kind, comments
# stripped, each marked unnamed where no .test of its folder names it (a .test's tests= key, else its own name)
import os, re, sys, collections
root = sys.argv[1]
dirs = ["compiler_tests", "other_compiler_tests", "parser_tests", "library_tests", "one_library_tests", "not_working_compiler_tests"]
OPS = re.compile(r"BOXPLUS|BOXMINUS|BOXDOT|BOXCROSS|BOXTIMES|DOTPLUS|DOTMINUS|DOTCROSS|DOTTIMES|[⊞⊟⊡⊠∔∸⨰⨱]")
def strip_comments(t):
    # Fortress comments (* ... *), nested; and line comments (*) ...
    out, i, depth = [], 0, 0
    while i < len(t):
        if t.startswith("(*)", i) and depth == 0:
            j = t.find("\n", i); i = len(t) if j < 0 else j; continue
        if t.startswith("(*", i): depth += 1; i += 2; continue
        if t.startswith("*)", i) and depth: depth -= 1; i += 2; continue
        if depth == 0: out.append(t[i])
        elif t[i] == "\n": out.append("\n")
        i += 1
    return "".join(out)
kinds = collections.OrderedDict((k, collections.defaultdict(list)) for k in
    ["reversed-ops", "import CompilerSystem", "import CompilerBuiltin/Library/Algebra", "binds shift", "calls shift", "prelude-only types", "Character or bare Nothing"])
named = {}
for d in dirs:
    p = os.path.join(root, d); runs = {}
    for f in sorted(os.listdir(p)):
        if f.endswith(".test"):
            txt = open(os.path.join(p, f), encoding="utf-8", errors="replace").read()
            m = re.search(r"^tests\s*=\s*(.*)$", txt, re.M)
            for n in (m.group(1).split() if m else [f[:-5]]): runs.setdefault(n, []).append(f)
    for f in sorted(os.listdir(p)):
        if not f.endswith(".fss") and not f.endswith(".fsi"): continue
        t = strip_comments(open(os.path.join(p, f), encoding="utf-8", errors="replace").read())
        name = f[:-4]; run = "run" if name in runs else "unnamed"
        hits = []
        if OPS.search(t): hits.append(("reversed-ops", len([l for l in t.split("\n") if OPS.search(l)])))
        if re.search(r"^\s*import\b[^\n]*\bCompilerSystem\b", t, re.M): hits.append(("import CompilerSystem", 1))
        if re.search(r"^\s*import\b[^\n]*\bCompiler(Builtin|Library|Algebra)\b", t, re.M): hits.append(("import CompilerBuiltin/Library/Algebra", 1))
        if re.search(r"\bshift\s*(\[\\[^\n]*\\\])?\s*\([^)]*\)\s*:|\bshift\s*:\s*\w|\b(var\s+)?shift\s*=[^=]|\bshift\s*:=", t): hits.append(("binds shift", 1))
        elif re.search(r"\bshift\b", t): hits.append(("calls shift", 1))
        if re.search(r"\b(ZZ32Vector|StringVector|JavaString)\b", t): hits.append(("prelude-only types", 1))
        if re.search(r"\bCharacter\b|\bNothing\b(?!\s*\[\\)", t): hits.append(("Character or bare Nothing", 1))
        for k, n in hits: kinds[k][d].append((name, run, n))
for k, by in kinds.items():
    tot = sum(len(v) for v in by.values()); ran = sum(1 for v in by.values() for x in v if x[1] == "run")
    print("%-40s files=%d named-by-a-.test=%d  %s" % (k, tot, ran, "; ".join("%s %d" % (d, len(v)) for d, v in by.items())))
    for d, v in by.items():
        print("    %s: %s" % (d, ", ".join("%s%s%s" % (n, "" if r == "run" else "(unnamed)", "" if c == 1 and k != "reversed-ops" else "[%d]" % c) for n, r, c in v)))
