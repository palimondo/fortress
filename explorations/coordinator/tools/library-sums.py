#!/usr/bin/env python3
"""library-sums.py write <file> <name>=<caches folder>... : a sum for each class file of a compiled library
library-sums.py compare <file> <name>=<caches folder>... : the same library, compiled elsewhere, against such a file

A gate compiles the library once, incrementally, and keeps these sums with its commit in the batch's folder
(climb-batch-<N>/gate/library-sums.tsv). The base build of the next batch compiles the same code from nothing. So the two
have to agree in every class file. If they do not, the incremental build kept something wrong, or the compiler gives two
results for one source; both are defects, and no batch starts on that base until the cause is known (P-211).

A caches folder is one like default_repository/caches (the prelude) or default_repository/caches-one (the one library);
its library is every jar of bytecode_cache/ that is named below. The class files are compared and not the jars, whose
entries carry dates.

write prints what it wrote. compare prints a line for each class file that differs or stands on one side only, then the
counts; exit 1 if there is one, or if the file names a library that is not given or has no jar."""
import hashlib
import os
import subprocess
import sys
import zipfile

LIBRARY = {
    'prelude': ['AnyType', 'CompilerBuiltin', 'CompilerLibrary', 'CompilerAlgebra', 'CompilerSystem'],
    'one': ['AnyType', 'FortressBuiltin', 'FortressLibrary', 'RangeInternals', 'NativeArray', 'FlatString', 'String', 'List', 'Stream',
            'NatReflect', 'TypeProxy', 'Writer', 'CovariantCollection', 'OneShotFlag'],
}


def sums(name, folder):
    out = {}
    for c in LIBRARY[name]:
        jars = [p for p in (os.path.join(folder, 'bytecode_cache', n) for n in ('fortress.%s.jar' % c, '%s.jar' % c)) if os.path.isfile(p)]
        if not jars:
            print('NO JAR\t%s\t%s\tin %s' % (name, c, folder))
            continue
        with zipfile.ZipFile(jars[0]) as z:
            for i in z.infolist():
                if not i.is_dir():
                    out[(name, c, i.filename)] = hashlib.sha256(z.read(i)).hexdigest()[:12]
    return out


def main(argv):
    if len(argv) < 3 or argv[0] not in ('write', 'compare') or not all('=' in a and a.split('=')[0] in LIBRARY for a in argv[2:]):
        sys.exit(__doc__.splitlines()[0])
    now = {}
    given = [a.split('=', 1) for a in argv[2:]]
    for name, folder in given:
        now.update(sums(name, folder))
    if argv[0] == 'write':
        commit = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        with open(argv[1], 'w', encoding='utf-8') as f:
            f.write('# the class files of the compiled library: library, component, class file, the first 12 digits of its SHA-256; compiled at %s\n' % commit)
            f.writelines('%s\t%s\t%s\t%s\n' % (k + (v,)) for k, v in sorted(now.items()))
        print('library sums: %d class files (%s)' % (len(now), ', '.join('%s %d' % (n, sum(k[0] == n for k in now)) for n, _ in given)))
        return 0 if all(any(k[0] == n and k[1] == c for k in now) for n, _ in given for c in LIBRARY[n]) else 1
    then = {}
    for l in open(argv[1], encoding='utf-8'):
        if l.startswith('#'):
            print(l.strip())
        elif l.strip():
            a = l.rstrip('\n').split('\t')
            then[tuple(a[:3])] = a[3]
    names = {n for n, _ in given}
    left = sorted({k[0] for k in then} - names)
    bad = 0
    for k in sorted(set(then) | set(now)):
        if k[0] in names and then.get(k) != now.get(k):
            bad += 1
            print('%s\t%s\t%s\t%s' % (('DIFFERS' if k in then and k in now else 'ONLY THERE' if k in then else 'ONLY HERE',) + k))
    print('library sums: %d class files compared, %d differ%s' % (sum(k[0] in names for k in now), bad, '; not compared: ' + ', '.join(left) if left else ''))
    return 1 if bad or left or not now else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
