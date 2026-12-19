#!/usr/bin/env python3
# jarcmp.py DIR_A DIR_B : compare every jar under DIR_A with the jar of the same relative path under DIR_B,
# entry by entry: the set of entry names, then each entry's bytes (zip timestamps and order ignored).
# A loose .class file (the native wrappers' cache) is compared as a one-entry jar.
# Prints one line per jar and a total; exits 1 on any difference.
import sys, os, zipfile, hashlib
a, b = sys.argv[1], sys.argv[2]
def jars(d):
    out = {}
    for root, _, files in os.walk(d):
        for f in files:
            if f.endswith('.jar') or f.endswith('.class'):
                p = os.path.join(root, f); out[os.path.relpath(p, d)] = p
    return out
def entries(p):
    if p.endswith('.class'):
        return {os.path.basename(p): hashlib.sha256(open(p,'rb').read()).hexdigest()}
    with zipfile.ZipFile(p) as z:
        return {i.filename: hashlib.sha256(z.read(i.filename)).hexdigest() for i in z.infolist() if not i.is_dir()}
ja, jb = jars(a), jars(b)
bad = 0; tot_e = 0; tot_cls = 0
for name in sorted(set(ja) | set(jb)):
    if name not in ja or name not in jb:
        print(f"ONLY-IN-{'A' if name in ja else 'B'} {name}"); bad += 1; continue
    ea, eb = entries(ja[name]), entries(jb[name])
    only = sorted(set(ea) ^ set(eb))
    diff = sorted(k for k in set(ea) & set(eb) if ea[k] != eb[k])
    ncls = sum(1 for k in ea if k.endswith('.class'))
    tot_e += len(ea); tot_cls += ncls
    status = 'same' if not only and not diff else 'DIFFER'
    print(f"{status} {name}: {len(ea)} entries ({ncls} classes), {len(diff)} differ, {len(only)} in one only")
    for k in diff[:20]: print(f"   differs: {k}")
    for k in only[:20]: print(f"   in one only: {k}")
    if status != 'same': bad += 1
print(f"TOTAL jars {len(set(ja)|set(jb))}, entries {tot_e}, classes {tot_cls}, jars differing {bad}")
sys.exit(1 if bad else 0)
