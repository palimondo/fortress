# jar-methods.py <jar>: (python3 -I) one line per method of each class in the jar: "class name descriptor".
import sys, zipfile, struct
def methods(data):
    p = 10; n = struct.unpack('>H', data[8:10])[0]; cp = [None]*n; i = 1
    while i < n:
        t = data[p]
        if t == 1:
            l = struct.unpack('>H', data[p+1:p+3])[0]; cp[i] = data[p+3:p+3+l].decode('utf-8', 'replace'); p += 3+l
        elif t in (3, 4): p += 5
        elif t in (5, 6): p += 9; i += 1
        elif t in (7, 8, 16, 19, 20): cp[i] = ('ref', struct.unpack('>H', data[p+1:p+3])[0]); p += 3
        elif t in (9, 10, 11, 12, 17, 18): p += 5
        elif t == 15: p += 4
        else: raise ValueError(t)
        i += 1
    p += 6
    ni = struct.unpack('>H', data[p:p+2])[0]; p += 2 + 2*ni
    for _ in range(2):
        cnt = struct.unpack('>H', data[p:p+2])[0]; p += 2; out = []
        for _ in range(cnt):
            nm, ds = struct.unpack('>HH', data[p+2:p+6]); ac = struct.unpack('>H', data[p+6:p+8])[0]; p += 8
            for _ in range(ac):
                l = struct.unpack('>I', data[p+2:p+6])[0]; p += 6 + l
            out.append((cp[nm], cp[ds]))
        if _ == 0: pass
        last = out
    return last
z = zipfile.ZipFile(sys.argv[1])
for e in sorted(z.namelist()):
    if not e.endswith('.class'): continue
    for nm, ds in methods(z.read(e)):
        print(e, nm, ds)
