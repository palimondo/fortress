#!/usr/bin/env python3
"""library-same.py <name>=<caches folder>,<caches folder> ...: are the class files of a library the same in two folders?

<name> is prelude or one, the compiled path's two libraries. A caches folder is one like default_repository/caches (the
prelude) or default_repository/caches-one (the one library). Its library is every jar of bytecode_cache/ named below. The
class files are compared, byte for byte, and not the jars, whose entries carry dates.

Prints a line for each class file that differs or stands on one side only, forty at most for a library, and for each jar
that is missing, then a count.
Exit 0 if every class file is the same and no jar is missing, else 1. library-build.sh uses it."""
import os
import sys
import zipfile

LIBRARY = {
    'prelude': ['AnyType', 'CompilerBuiltin', 'CompilerLibrary', 'CompilerAlgebra', 'CompilerSystem'],
    'one': ['AnyType', 'FortressBuiltin', 'FortressLibrary', 'RangeInternals', 'NativeArray', 'FlatString', 'String', 'List', 'Stream',
            'NatReflect', 'TypeProxy', 'Writer', 'CovariantCollection', 'OneShotFlag'],
}


def classes(folder, component):
    for name in ('fortress.%s.jar' % component, '%s.jar' % component):
        jar = os.path.join(folder, 'bytecode_cache', name)
        if os.path.isfile(jar):
            with zipfile.ZipFile(jar) as z:
                return {i.filename: z.read(i) for i in z.infolist() if not i.is_dir()}
    return None


def main(argv):
    if not argv or not all('=' in a and a.split('=')[0] in LIBRARY and a.count(',') == 1 for a in argv):
        sys.exit(__doc__.splitlines()[0])
    bad = 0
    for a in argv:
        name, folders = a.split('=', 1)
        seen = differ = 0
        for c in LIBRARY[name]:
            first, second = (classes(f, c) for f in folders.split(','))
            for f, got in zip(folders.split(','), (first, second)):
                if got is None:
                    bad += 1
                    print('NO JAR\t%s\t%s\tin %s' % (name, c, f))
            if first is None or second is None:
                continue
            for k in sorted(set(first) | set(second)):
                seen += 1
                if first.get(k) != second.get(k):
                    differ += 1
                    if differ <= 40:
                        print('%s\t%s\t%s\t%s' % ('LIBRARY DIFFERS' if k in first and k in second else 'ONLY IN THE FIRST' if k in first else 'ONLY IN THE SECOND', name, c, k))
        print('library %s: %d class files compared, %d differ' % (name, seen, differ))
        bad += differ
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
