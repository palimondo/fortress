# handclass.py <rows> [<sites out>]: the switch-over inventory's hand kinds over classify.py's rows (percomp.py's
# rows file: unit, class, kind, location, message), the first rule that matches naming the kind; prints a table by
# component and writes one line a site (hand kind, component, classify.py's class, errors.py's kind, location, message)
import re, sys, collections
KINDS = [
 ("EXP",  "export: the component against its api",
   lambda c, k, m: k == "export" or "are not matched by the declarations" in m or "does not define all declarations" in m),
 ("OVL",  "overloading, exclusion, comprises and abstract-method rules",
   lambda c, k, m: k in ("overloading", "other/overloading", "exclusion", "comprises", "abstract-method") or c in ("H1","H2","L1","M1","O1","D2")),
 ("ARR",  "the array family's element bounds (Number, MultiplicativeRing)",
   lambda c, k, m: c in ("V1","V2") or re.search(r"Ill-formed type: (Vector|Matrix|Array\d?)\b", m) is not None),
 ("MAY",  "Maybe, Just and Nothing typed apart",
   lambda c, k, m: c == "MB" or re.search(r"AnyMaybe|\bJust\[\\|declared return type is Just|Nothing\[\\", m.split(" - ")[0]) is not None),
 ("NUM",  "integer widths, shifts, bit operators and numerals",
   lambda c, k, m: re.search(r"operator (LSHIFT|RSHIFT|BITXOR|BITAND|BITOR|MOD|REM|DIV|\^)\b|Ambiguous coercion|NaturalNumeral|RadixPointNumeral|IntLiteral", m.split(" - ")[0]) is not None),
 ("API",  "a member that the declared type does not declare (names the api does not declare)",
   lambda c, k, m: c == "NM" or re.search(r"^(No such method|.* has no getter called|.* has no setter called|Variable '.*' not found)", m) is not None),
 ("BND",  "a type parameter without the bound its use needs",
   lambda c, k, m: re.search(r"does not satisfy the corresponding bound|is not applicable to an argument of type \(?[A-Z][A-Za-z0-9]?(, [A-Z][A-Za-z0-9]?)*\)?\.", m) is not None),
 ("DCL",  "a declared type that the body does not meet (return, variable, block)",
   lambda c, k, m: c == "R3" or re.search(r"^(Function body has type|Right-hand side has type|Non-last expression in a block|Expression has type .* but assumed type)", m) is not None),
 ("INF",  "the checker's inference limits (function expressions, typecase, untyped parameters)",
   lambda c, k, m: re.search(r"Could not determine all parameter types|typecase clause|Cannot infer|not inferred|Missing parameter type", m) is not None),
 ("GEN",  "a generator filter that failed on the error inside it",
   lambda c, k, m: c == "GF" or m.startswith("Filter expressions in generator clauses")),
 ("CAL",  "other calls refused at their argument types (one-off library slips)",
   lambda c, k, m: True),
]
rows = [l.rstrip("\n").split("\t", 4) for l in open(sys.argv[1], encoding="utf-8")]
by = collections.defaultdict(collections.Counter); tot = collections.Counter(); ex = collections.defaultdict(list)
for u, c, k, loc, m in rows:
    u = u.replace("component ", "")
    for code, name, f in KINDS:
        if f(c, k, m):
            by[u][code] += 1; tot[code] += 1; ex[code].append((u, c, k, loc, m)); break
order = [k[0] for k in KINDS]
print("%-22s %5s  %s" % ("component", "all", "  ".join("%4s" % k for k in order)))
for u in sorted(by, key=lambda u: -sum(by[u].values())):
    print("%-22s %5d  %s" % (u, sum(by[u].values()), "  ".join("%4s" % (by[u][k] or ".") for k in order)))
print("%-22s %5d  %s" % ("TOTAL", sum(tot.values()), "  ".join("%4d" % tot[k] for k in order)))
for code, name, f in KINDS: print("# %s %d %s" % (code, tot[code], name))
if len(sys.argv) > 2:
    with open(sys.argv[2], "w", encoding="utf-8") as o:
        for code in order:
            for u, c, k, loc, m in ex[code]: o.write("\t".join([code, u, c, k, loc, m]) + "\n")
