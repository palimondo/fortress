"""collect.py <caches> <clean> <keep>: what a program added to the caches goes to <keep>/added, what it changed to
<keep>/changed, and the caches are the clean copy's again."""
import os, shutil, sys
c, clean, keep = sys.argv[1:]
def scan(d):
    return {os.path.relpath(os.path.join(r, f), d): os.stat(os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs}
a, b = scan(c), scan(clean)
for p, s in a.items():
    if p in b and (int(s.st_mtime * 1000), s.st_size) == (int(b[p].st_mtime * 1000), b[p].st_size): continue
    k = os.path.join(keep, 'changed' if p in b else 'added', p); os.makedirs(os.path.dirname(k), exist_ok=True)
    shutil.move(os.path.join(c, p), k)
    if p in b: shutil.copy2(os.path.join(clean, p), os.path.join(c, p))
