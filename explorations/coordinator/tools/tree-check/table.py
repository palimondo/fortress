#!/usr/bin/env python3
"""table.py <out-folder of run.sh>: the tables of what the tree check answers, in Markdown, from the folder's L.tsv files.

The first table has a line for each rule and kind, with the nodes that were asked and, after a stroke, those that break
the rule, by library and stage. The second has a line for each rule, kind and writer of the nodes that break a rule. The
last lines say where the counts and the check's list of unrefused kinds (TreeCheck.OPEN) differ."""
import collections, os, re, sys

out = sys.argv[1]
libraries = [l for l in ("prelude", "one") if os.path.exists(f"{out}/{l}.tsv")]
stages = ("CHECKED", "DESUGARED")
asked, broken = collections.Counter(), collections.Counter()
written, example, heads, opened = collections.Counter(), {}, {}, set()
for lib in libraries:
    for line in open(f"{out}/{lib}.tsv", encoding="utf-8"):
        c = line.rstrip("\n").split("\t")
        if c[0] == "#programs":
            heads[lib] = ", ".join([c[1] + " programs"] + c[2:])
        elif c[0] == "#open":
            opened.add(c[1])
        else:
            stage, rule, kind, writer, holds, breaks, _, ex = c
            asked[rule, kind, lib, stage] += int(holds) + int(breaks)
            broken[rule, kind, lib, stage] += int(breaks)
            if int(breaks):
                written[rule, kind, writer, lib, stage] += int(breaks)
                example.setdefault((rule, kind, writer), ex.split(" || ")[0])

rules = ("GONE", "TYPED", "SOLVED", "BOUND", "NORMAL", "INSTANCE", "ARGUED", "CLOSED", "CHOSEN", "FITS")
order = lambda k: (rules.index(k[0]),) + tuple(k[1:])
columns = [(l, s) for l in libraries for s in stages]
heading = " | ".join(f"{l}, {s.lower()}" for l, s in columns)


def cell(n, b):
    return "" if not n else f"{n} / **{b}**" if b else str(n)


def code(text, width):
    text = re.sub(r"/\S*?/(?=(?:ProjectFortress|Library|explorations)/)", "", re.sub(r"\s+", " ", text))
    return "`" + (text if len(text) <= width else text[:width] + "...").replace("|", "\\|").replace("`", "'") + "`"


for l in libraries:
    print(f"- {l}: {heads[l]}")
print(f"\n| rule | kind | {heading} |\n|---|---|" + "---|" * len(columns))
for rule, kind in sorted({k[:2] for k in asked}, key=order):
    print(f"| {rule} | {kind} | " + " | ".join(cell(asked[rule, kind, l, s], broken[rule, kind, l, s]) for l, s in columns) + " |")
print(f"\n| rule | kind | written by | {heading} | first example |\n|---|---|---|" + "---|" * (len(columns) + 1))
for key in sorted({k[:3] for k in written}, key=order):
    print("| " + " | ".join(key) + " | " + " | ".join(str(written[key + c] or "") for c in columns) + f" | {code(example[key], 150)} |")
found = {f"{s} {r} {k}" for (r, k, l, s), n in broken.items() if n}
print("\nBroken and refused: " + (", ".join(sorted(found - opened)) or "none"))
print("Listed as open and not found broken: " + (", ".join(sorted(opened - found)) or "none"))
