# sized-scalar-decls.py <tree>: writes into <tree>/Library/FortressLibrary.fsi and .fss, before the last end, the planner's probe of
# R-1342 (CLIMB-BATCH-39.md, section 9): +, -, MIN and MAX between a Vector[\T,n\] or Matrix[\T,n,m\] and a T, each way round,
# answering the sized type, after the library's DOT at Vector and T. Restore the tree with git checkout after the run.
import sys
root = sys.argv[1]
B = {'+': 'MultiplicativeRing[\\T\\]', '-': 'MultiplicativeRing[\\T\\]', 'MIN': 'MultiplicativeRing[\\T\\], StandardMin[\\T\\]', 'MAX': 'MultiplicativeRing[\\T\\], StandardMax[\\T\\]'}
def decls(body):
    out = []
    for op, bnd in B.items():
        for rank, sp, ty in (('Vector', 'nat n', 'Vector[\\T,n\\]'), ('Matrix', 'nat n, nat m', 'Matrix[\\T,n,m\\]')):
            hdr = 'opr %s[\\T extends { Number, %s }, %s\\]' % (op, bnd, sp)
            a = '%s(x: %s, y: T): %s' % (hdr, ty, ty)
            b = '%s(y: T, x: %s): %s' % (hdr, ty, ty)
            if body:
                a += ' = cast[\\%s\\](x.map[\\T\\](fn (e: T): T => e %s y))' % (ty, op)
                b += ' = cast[\\%s\\](x.map[\\T\\](fn (e: T): T => y %s e))' % (ty, op)
            out += [a, b]
    return '\n'.join(out) + '\n'
for f, body in (('Library/FortressLibrary.fsi', False), ('Library/FortressLibrary.fss', True)):
    p = root + '/' + f
    t = open(p, encoding='utf-8').read()
    i = t.rstrip().rfind('\nend')
    t = t[:i+1] + '(*) PROBE: sized scalar extension at Vector and Matrix (R-1342)\n' + decls(body) + t[i+1:]
    open(p, 'w', encoding='utf-8').write(t)
print('ok')
