#!/usr/bin/env python3
# jarcmp.py [--flip REL]... DIR_A DIR_B : compare every jar under DIR_A with the jar of the same relative path under
# DIR_B, entry by entry: the set of entry names, then each entry's bytes (zip timestamps and order ignored).
# A loose .class file (the native wrappers' cache) is compared as a one-entry jar.
# In a caches folder the jars are those that the names of bytecode_cache/ lead to. The jars of analyzed_cache/, where the
# code lies, and the links of a linked program's NAME.parts are left out: they are the same jars, and the hash in a jar's
# own name holds the stamp of the build that made it (repository/Fingerprint.java), so two builds never share one.
# Prints one line per jar and a total; exits 1 on any difference.
#
# --flip REL, the negative control in place: DIR_B's jar (or loose class) at the relative path REL is read with one bit
# flipped in its first class entry's last byte, as negctl.py flips it in a copy; nothing on disk changes. So the
# control runs on the comparison itself, and shows that the jar at REL is among those compared, at the same path on
# both sides, and that a change of one bit in it turns the result. After the total, one line for each REL:
# "FLIP caught REL" when that jar then differs, "FLIP NOT-CAUGHT REL" when it does not, "FLIP MISSING REL" when it is
# not under both folders; then "FLIPS n, caught m". Exits 2 when a flip is not caught or missing.
import sys, os, zipfile, hashlib
args = sys.argv[1:]; flips = []
while args[:1] == ['--flip'] and len(args) > 1:
    flips.append(os.path.normpath(args[1])); args = args[2:]
if len(args) != 2:
    sys.exit('usage: jarcmp.py [--flip REL]... DIR_A DIR_B')
a, b = args
def jars(d):
    out = {}
    for root, dirs, files in os.walk(d):
        if 'bytecode_cache' in dirs and 'analyzed_cache' in dirs: dirs.remove('analyzed_cache')
        if os.path.basename(root) == 'bytecode_cache': dirs[:] = [x for x in dirs if not x.endswith('.parts')]
        for f in files:
            if f.endswith('.jar') or f.endswith('.class'):
                p = os.path.join(root, f); out[os.path.relpath(p, d)] = p
    return out
def flip(data):
    return data[:-1] + bytes([data[-1] ^ 1])
def entries(p, flipped=False):
    # flipped: flip one bit in the first class entry, in jar order, as negctl.py does
    if p.endswith('.class'):
        data = open(p,'rb').read()
        return {os.path.basename(p): hashlib.sha256(flip(data) if flipped else data).hexdigest()}
    out = {}; todo = flipped
    with zipfile.ZipFile(p) as z:
        for i in z.infolist():
            if i.is_dir(): continue
            data = z.read(i.filename)
            if todo and i.filename.endswith('.class'):
                data = flip(data); todo = False
            out[i.filename] = hashlib.sha256(data).hexdigest()
    return out
ja, jb = jars(a), jars(b)
bad = 0; tot_e = 0; tot_cls = 0; differing = set()
for name in sorted(set(ja) | set(jb)):
    if name not in ja or name not in jb:
        print(f"ONLY-IN-{'A' if name in ja else 'B'} {name}"); bad += 1; continue
    ea, eb = entries(ja[name]), entries(jb[name], name in flips)
    only = sorted(set(ea) ^ set(eb))
    diff = sorted(k for k in set(ea) & set(eb) if ea[k] != eb[k])
    ncls = sum(1 for k in ea if k.endswith('.class'))
    tot_e += len(ea); tot_cls += ncls
    status = 'same' if not only and not diff else 'DIFFER'
    print(f"{status} {name}: {len(ea)} entries ({ncls} classes), {len(diff)} differ, {len(only)} in one only")
    for k in diff[:20]: print(f"   differs: {k}")
    for k in only[:20]: print(f"   in one only: {k}")
    if status != 'same': bad += 1; differing.add(name)
print(f"TOTAL jars {len(set(ja)|set(jb))}, entries {tot_e}, classes {tot_cls}, jars differing {bad}")
caught = 0
for r in flips:
    if r not in ja or r not in jb: print(f"FLIP MISSING {r}")
    elif r in differing: print(f"FLIP caught {r}"); caught += 1
    else: print(f"FLIP NOT-CAUGHT {r}")
if flips:
    print(f"FLIPS {len(flips)}, caught {caught}")
    if caught < len(flips): sys.exit(2)
sys.exit(1 if bad else 0)
