"""Compare two builds of the one library, file by file, and jars entry by entry.

Usage: python3 -I compare-library-builds.py FIRST_CACHES SECOND_CACHES
It reports each file of the second folder that differs from the first's. For a jar it compares the
classes inside and, apart, the dates that the jar stores for them; for a checked tree (.tfs) it says
whether the two are the same text once the source positions are taken out.
Run on 2026-12-23 on climb batch 42d's gate: tmp/gate-batch-42d/onelib-jars (testFast's onelibrary
track) and tmp/gate-batch-42d/suite-compiled/one/root/pristine (step 7). Its output then is in
compare-library-builds.txt beside it.
"""
import os, re, sys, zipfile

A, B = sys.argv[1:3]
POS = re.compile(rb'@(?:"[^"]*":)?[0-9:~]+')
same = 0
for root, _, files in os.walk(B):
    for f in sorted(files):
        b = os.path.join(root, f)
        rel = os.path.relpath(b, B)
        a = os.path.join(A, rel)
        if not os.path.exists(a):
            print('ONLY IN SECOND', rel)
            continue
        da, db = open(a, 'rb').read(), open(b, 'rb').read()
        if da == db:
            same += 1
            continue
        if zipfile.is_zipfile(a) and zipfile.is_zipfile(b):
            za, zb = zipfile.ZipFile(a), zipfile.ZipFile(b)
            na, nb = za.namelist(), zb.namelist()
            classes = [n for n in nb if n in set(na) and za.read(n) != zb.read(n)]
            dates = sum(1 for n in nb if n in set(na)
                        and za.getinfo(n).date_time != zb.getinfo(n).date_time)
            print('JAR ', rel, 'entries', len(na), len(nb), 'same order', na == nb,
                  'entries whose content differs', len(classes), 'whose date differs', dates)
        else:
            lines = sum(1 for x, y in zip(da.split(b'\n'), db.split(b'\n')) if x != y)
            print('FILE', rel, 'bytes', len(da), len(db), 'lines that differ', lines,
                  'same without source positions', POS.sub(b'@', da) == POS.sub(b'@', db))
print('SAME BYTE FOR BYTE', same)
