#!/usr/bin/env python3
"""disasm.py <run-output> <method> [--list] [--full N]: HotSpot's own machine code of a method, read for range checks.

The run printed the method's compiled code with -XX:+UnlockDiagnosticVMOptions -XX:CompileCommand=print,*.<method>
on a JDK without the hsdis library, so each nmethod is a [MachCode] block of hex words with HotSpot's comments.
This script turns each C2 block of <method> into bytes, disassembles it with objdump (-b binary -m i386:x86-64),
and finds the loops: a backward jump and its target.  For each innermost loop that holds a floating-point
multiply (the product's inner loop: the main loop, and the pre- and post-loops that C2 splits off it) it
prints the instruction count, the mulsd count (the unrolling), and each unsigned compare-and-branch out of the
loop (cmp ..., jae/jbe/ja/jb forward out of the loop: the form of a range check; the loop's own exit test is
signed, jl/jge).  --list prints the nmethods found; --full N prints the Nth nmethod's whole listing; --osr includes the
on-stack-replacement compiles, which C2 makes in the middle of a first long loop and the normal compiles replace."""
import re, subprocess, sys, tempfile, os

def blocks(path, method):
    out = []; cur = None; head = None
    for line in open(path, errors='replace'):
        if line.startswith('Compiled method'):
            head = line.strip(); continue
        if line.startswith('[MachCode]'):
            cur = {'head': head, 'bytes': {}, 'name': None, 'cls': ''}
            m = re.search(r'\s(\S+)::(\S+) (?:@ \d+ )?\(\d+ bytes\)', head or '')
            if m: cur['cls'] = m.group(1); cur['name'] = m.group(2)
            continue
        if cur is None: continue
        if line.startswith('[/MachCode]'):
            if cur['name'] == method and '(c2)' in (cur['head'] or ''): out.append(cur)
            cur = None; continue
        m = re.match(r"\s*# \{method\} \{0x[0-9a-f]+\} '([^']+)' '([^']+)' in '(.*)'", line)
        if m and cur['name'] is None: cur['name'] = m.group(1); cur['cls'] = m.group(3); continue
        m = re.match(r'\s*0x([0-9a-f]+):\s+((?:[0-9a-f]{2,4}[ |]*)+)$', line)
        if m:
            addr = int(m.group(1), 16); hx = re.sub(r'[ |]', '', m.group(2))
            if hx: cur['bytes'][addr] = bytes.fromhex(hx)
    return out

def listing(b):
    addrs = sorted(b['bytes']); base = addrs[0]; buf = bytearray()
    for a in addrs:
        if a - base > len(buf): buf.extend(b'\x90' * (a - base - len(buf)))
        buf[a - base:a - base + len(b['bytes'][a])] = b['bytes'][a]
    with tempfile.NamedTemporaryFile(suffix='.bin', delete=False) as f: f.write(bytes(buf)); p = f.name
    txt = subprocess.run(['objdump', '-D', '-b', 'binary', '-m', 'i386:x86-64', '-M', 'intel', '--adjust-vma=%d' % base, p],
                         capture_output=True, text=True).stdout
    os.unlink(p)
    ins = []
    for line in txt.splitlines():
        m = re.match(r'\s*([0-9a-f]+):\s+(?:[0-9a-f]{2} )+\s*(.*)$', line)
        if m and m.group(2).strip(): ins.append((int(m.group(1), 16), m.group(2).strip()))
    return ins

JCC = re.compile(r'^(j[a-z]+)\s+0x([0-9a-f]+)')
def loops(ins):
    res = []
    for i, (a, t) in enumerate(ins):
        m = JCC.match(t)
        if m and int(m.group(2), 16) <= a and m.group(1) != 'jmp' or (m and m.group(1) == 'jmp' and int(m.group(2), 16) <= a):
            res.append((int(m.group(2), 16), a))
    inner = [l for l in res if not any(o != l and l[0] <= o[0] and o[1] <= l[1] for o in res)]
    return inner

def describe(ins, lo, hi):
    body = [(a, t) for a, t in ins if lo <= a <= hi]
    mul = sum(1 for a, t in body if t.startswith(('vmulsd', 'mulsd', 'vmulpd', 'vfmadd')))
    checks = []
    for k, (a, t) in enumerate(body):
        m = JCC.match(t)
        if m and m.group(1) in ('jae', 'jbe', 'ja', 'jb', 'jnb', 'jna') and not (lo <= int(m.group(2), 16) <= hi):
            prev = body[k - 1][1] if k else '?'
            checks.append('%s ; %s' % (prev, t))
    return len(body), mul, checks

path, method = sys.argv[1], sys.argv[2]
bs = blocks(path, method)
if '--list' in sys.argv:
    for i, b in enumerate(bs): print(i, b['head'][:60], '...', b['cls'][-60:])
    sys.exit(0)
if '--full' in sys.argv:
    b = bs[int(sys.argv[sys.argv.index('--full') + 1])]
    for a, t in listing(b): print('%x: %s' % (a, t))
    sys.exit(0)
want_osr = '--osr' in sys.argv
for i, b in enumerate(bs):
    osr = bool(re.search(r' @ \d+ \(\d+ bytes\)', b['head']))
    if osr and not want_osr: continue
    ins = listing(b)
    sizes = re.findall(r'FRR64,(\d+),(\d+)⟧,(\d+)', b['cls']) or re.findall(r'FRR64,b0,b1,(\d+),(\d+),(\d+)⟧', b['cls'])
    allu = sum(1 for a, t in ins if JCC.match(t) and JCC.match(t).group(1) in ('jae', 'jbe', 'ja', 'jb'))
    print('nmethod %d: %s%s, %s, %d instructions, %d unsigned compare-and-branch in all' % (i, method, ' (OSR)' if osr else '',
          'sizes ' + ','.join(sizes[0]) if sizes else 'shared by all sizes', len(ins), allu))
    for lo, hi in loops(ins):
        n, mul, checks = describe(ins, lo, hi)
        if mul == 0: continue
        print('  loop: %d instructions, %d multiplies, %d unsigned compare-and-exit%s' % (n, mul, len(checks), ':' if checks else ''))
        for c in checks: print('      ' + c)
