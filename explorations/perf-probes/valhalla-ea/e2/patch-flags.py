#!/usr/bin/env python3
"""E2's leave-one-out check: patch a class file by bytes to version 72.65535, clear ACC_SUPER (read as ACC_IDENTITY
at that version) and set ACC_STRICT_INIT on its instance fields, leaving the code untouched, so that the JVM's
verdict on a constructor that writes its fields after super() shows. Usage: patch-flags.py IN.class OUT.class"""
import sys, struct
b = bytearray(open(sys.argv[1], 'rb').read())
struct.pack_into('>HH', b, 4, 0xFFFF, 72)
n = struct.unpack_from('>H', b, 8)[0]; p = 10; i = 1
size = {7: 2, 9: 4, 10: 4, 11: 4, 8: 2, 3: 4, 4: 4, 12: 4, 15: 3, 16: 2, 17: 4, 18: 4, 19: 2, 20: 2}
while i < n:                                    # skip the constant pool
    t = b[p]
    if t == 1: p += 3 + struct.unpack_from('>H', b, p + 1)[0]
    elif t in (5, 6): p += 9; i += 1
    else: p += 1 + size[t]
    i += 1
f = struct.unpack_from('>H', b, p)[0]; struct.pack_into('>H', b, p, f & ~0x20); print('class flags', hex(f), '->', hex(f & ~0x20))
p += 6; ni = struct.unpack_from('>H', b, p)[0]; p += 2 + 2 * ni
nf = struct.unpack_from('>H', b, p)[0]; p += 2
for _ in range(nf):
    ff = struct.unpack_from('>H', b, p)[0]
    if not ff & 0x8:
        struct.pack_into('>H', b, p, ff | 0x800); print('field flags', hex(ff), '->', hex(ff | 0x800))
    na = struct.unpack_from('>H', b, p + 6)[0]; p += 8
    for _ in range(na): p += 6 + struct.unpack_from('>I', b, p + 2)[0]
open(sys.argv[2], 'wb').write(b)
