#!/usr/bin/env python3
"""sums.py OUT ... - what count-compile.sh wrote, summed: steps (tree nodes walked) of the library's interfaces and
of the programs, the programs' steps by cause, their events, and the checker's CPU seconds beside the JVM's."""
import collections, os, sys
LIBRARY = {'AnyType', 'CompilerAlgebra', 'CompilerBuiltin', 'CompilerLibrary', 'CompilerSystem', 'Executable', 'FortressLibrary',
           'FortressBuiltin', 'FlatString', 'String', 'Stream', 'com.sun.fortress.nativeHelpers'}
for f in sys.argv[1:]:
    steps, cause, event, cpu, programs = (collections.Counter() for _ in range(5))
    for line in open(f, errors='replace'):
        p = line.rstrip('\n').split('\t')
        if line.startswith('@@PHASE'):
            q = line.split() ; cpu['library' if q[1] in LIBRARY else 'programs'] += int(q[q.index('cpu-ms') + 1])
        elif line.startswith('@@CAUSE'):
            unit = p[1].split('/')[0] ; n = int(p[4].split()[1])
            if unit in LIBRARY: steps['library'] += n
            else: steps['programs'] += n ; programs[unit] += n ; cause[p[2]] += n
        elif line.startswith('@@EVENT') and p[1].split('/')[0] not in LIBRARY and p[1].endswith('/typecheck'): event[p[2]] += int(p[3])
    print('==', f) ; print('  steps', dict(steps), ' checker CPU ms', dict(cpu), open(f + '.time').read().split('\n')[0] if os.path.exists(f + '.time') else '')
    if programs:
        v = sorted(programs.values()) ; print('  programs %d: median %d, mean %d, most %d' % (len(v), v[len(v) // 2], sum(v) // len(v), v[-1]))
    for k, n in cause.most_common(6): print('  %-55s %12d' % (k, n))
    for k in sorted(event): print('    %-60s %10d' % (k, event[k]))
