#!/usr/bin/env python3
# expand.py <short folder> <out folder>: copies the short form with the two notations that walk refuses written
# out, so that walk can run the rest of the short form as it stands:
#   E^n, E^(size) and E^(r⨯c), the vector and matrix types (ledger R-24), as Vector⟦E,n⟧ and Matrix⟦E,r,c⟧;
#   θ[:] -= e, an update through the whole-array subscript, which is no Vector (ledger R-54), as θ[:] := θ - e.
# Everything else in the short form is left as written: the fields without types, the local functions' parameters
# without types, the row lift without its size, the functions without return types.
import re, sys, os
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for name in sorted(os.listdir(src)):
    if not name.endswith(('.fss', '.fsi')):
        continue
    s = open(os.path.join(src, name), encoding='utf-8').read()
    s = re.sub(r'(RR64|ZZ32)\^\(([^()⨯]+)⨯([^()⨯]+)\)', r'Matrix⟦\1,\2,\3⟧', s)
    s = re.sub(r'(RR64|ZZ32)\^\(([^()]+)\)', r'Vector⟦\1,\2⟧', s)
    s = re.sub(r"(RR64|ZZ32)\^([A-Za-z][A-Za-z0-9']*)", r'Vector⟦\1,\2⟧', s)
    s = s.replace('θ[:] -= ', 'θ[:] := θ - ')
    open(os.path.join(out, name), 'w', encoding='utf-8').write(s)
