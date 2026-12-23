#!/usr/bin/env python3
"""step7-again.py <gate-work> <gate-out> <work> <program>...: single programs of the gate's step 7 again, after a repair.

A repair that changed test files alone runs again only what they reach (tests-reached.py beside this file). For a
program of ProjectFortress/tests/ that is also its compiled run. This runs step 7's own runner, ../suite-compiled/run.sh,
on a list of these programs alone, in <work>, a folder of its own, on copies of the clean libraries that the gate's step 7
left in <gate-work>/<library>/root/pristine, so that it compiles no library. Then it puts the verdicts into
<gate-out>/verdicts.tsv and <gate-out>/list.tsv, in the place of the gate's own for these programs: the list that the
commit stage lands is then the merged tree's.

Each program is named as in the list, tests/X.fss, or by its path from the tree's root. One on the list is judged under its library;
one that is not is tried under both, and joins the list where it passes, under the one library first, as a program that
the batch changed. One whose file is gone leaves the list. Run it from the tree's root, detached, with a log. It prints a
line for each program: PASS, JOINS, FAIL, GONE, or COUNTED for one off the list that fails, as step 7 counts it.
Exit 1 if a listed program fails, or a program has no verdict."""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.environ.get('STEP7_RUN') or os.path.join(HERE, '../suite-compiled/run.sh')
LIBS = ('one', 'prelude')


def rows(path):
    with open(path, encoding='utf-8') as f:
        return [l.rstrip('\n') for l in f]


def main(argv):
    if len(argv) < 4:
        sys.exit(__doc__.splitlines()[0])
    gate_work, gate_out, work = argv[:3]
    programs = [p[len('ProjectFortress/'):] if p.startswith('ProjectFortress/') else p for p in argv[3:]]
    listing = rows(os.path.join(gate_out, 'list.tsv'))
    listed = {l.split('\t')[0]: l.split('\t')[1] for l in listing if l.strip() and not l.startswith('#')}
    there = [p for p in programs if os.path.isfile(os.path.join('ProjectFortress', p))]
    got = {}
    if there:
        shutil.rmtree(work, ignore_errors=True)
        for lib in LIBS:
            clean = os.path.join(gate_work, lib, 'root/pristine')
            if os.path.isdir(clean):
                for name in ('pristine', 'ladder-caches'):
                    to = os.path.join(work, lib, 'root', name)
                    os.makedirs(os.path.dirname(to), exist_ok=True)
                    subprocess.run(['cp', '-a', clean, to], check=True)
        os.makedirs(work, exist_ok=True)
        small = os.path.join(work, 'list.tsv')
        with open(small, 'w', encoding='utf-8') as f:
            for p in there:
                for lib in ([listed[p]] if p in listed else LIBS):
                    f.write('%s\t%s\n' % (p, lib))
        subprocess.run([RUN, small, '-', work, os.path.join(work, 'out')])      # its own red is not this tool's: see below
        for l in rows(os.path.join(work, 'out/verdicts.tsv')):
            c = l.split('\t')
            if not l.startswith('#') and len(c) >= 4:
                got[(c[0], c[1])] = (c[3], c[4] if len(c) > 4 else '')
    red, verdicts = False, []
    for p in programs:
        if p not in there:
            print('GONE\t%s' % p)
            listed.pop(p, None)
            continue
        kind = 'listed' if p in listed else 'candidate'
        tried = {lib: got.get((p, lib), ('MISSING', 'no result')) for lib in ([listed[p]] if p in listed else LIBS)}
        verdicts += ['\t'.join((p, lib, kind) + tried[lib]) for lib in tried]
        passes = [lib for lib in tried if tried[lib][0] == 'PASS']
        if any(v == 'MISSING' for v, _ in tried.values()):
            red = True
            print('MISSING\t%s' % p)
        elif kind == 'listed':
            red = red or not passes
            print('%s\t%s\t%s\t%s' % ('PASS' if passes else 'FAIL', listed[p], p, tried[listed[p]][1]))
        elif passes:
            listed[p] = passes[0]
            print('JOINS\t%s\t%s' % (passes[0], p))
        else:
            print('COUNTED\t%s\t%s' % (p, '; '.join('%s: %s' % (lib, tried[lib][1]) for lib in tried)))
    old = [l for l in rows(os.path.join(gate_out, 'verdicts.tsv')) if l.split('\t')[0] not in programs]
    for name, lines in (('verdicts.tsv', old + verdicts), ('list.tsv', [l for l in listing if l.startswith('#') or not l.strip()] + ['%s\t%s' % kv for kv in sorted(listed.items())])):
        with open(os.path.join(gate_out, name + '.new'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n')
        os.replace(os.path.join(gate_out, name + '.new'), os.path.join(gate_out, name))
    return 1 if red else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
