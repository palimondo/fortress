#!/usr/bin/env python3
"""test_judge.py: the check of judge.py beside it, on made-up driver results for programs of the tree's
ProjectFortress/tests/; it runs no Fortress. Prints one line per check and exits 1 if any fails.
    python3 -B explorations/coordinator/tools/suite-compiled/test_judge.py"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
bad = 0


def say(ok, what):
    global bad
    bad += 0 if ok else 1
    print(('ok   ' if ok else 'BAD  ') + what)


def results(work, lib, rows):
    """rows: (program, crc, rrc, compile output, run output), as the driver writes them."""
    d = os.path.join(work, lib)
    os.makedirs(os.path.join(d, 'raw', 'tests'), exist_ok=True)
    with open(os.path.join(d, 'results.tsv'), 'w') as f:
        for prog, crc, rrc, comp, run in rows:
            corpus, base = prog.split('/')
            f.write('\t'.join([corpus, base, base[:-4], crc, rrc, '1', '1']) + '\n')
            open(os.path.join(d, 'raw', corpus, base + '.compile'), 'w').write(comp)
            if run is not None:
                open(os.path.join(d, 'raw', corpus, base + '.run'), 'w').write(run)


def judge(work, listed, cands, renames=()):
    lst = os.path.join(work, 'list.tsv')
    with open(lst, 'w') as f:
        f.write('# head\n#program\tlibrary\n' + ''.join('%s\t%s\n' % x for x in listed))
    open(os.path.join(work, 'candidates.txt'), 'w').write(''.join(c + '\n' for c in cands))
    open(os.path.join(work, 'renames.tsv'), 'w').write(''.join('%s\t%s\n' % r for r in renames))
    out = os.path.join(work, 'out')
    r = subprocess.run([sys.executable, '-B', os.path.join(HERE, 'judge.py'), lst, work, out],
                       capture_output=True, text=True)
    return r.returncode, r.stdout, open(os.path.join(out, 'list.tsv')).read()


with tempfile.TemporaryDirectory() as w:
    results(w, 'one', [('tests/fib.fss', '0', '0', '', ''),
                       ('tests/XXXGenericMethodBesidePlainAtTraitWalk.fss', '0', '0', '', 'done\n'),
                       ('tests/NonValueBelowValueTypeWalk.fss', '1', '', 'X.fss:3:1:\n non-value subtype of value type Stamp\n', None),
                       ('tests/fmTest1.fss', '0', '1', '', 'Exception in thread "main" java.lang.Error: boom\n')])
    results(w, 'prelude', [('tests/AsExprSimple.fss', '0', '0', '', 'assert FAIL: 1 =/= 2\n'),
                           ('tests/ampersand.fss', '0', '124', '', ''),
                           ('tests/QuickCheckTest.fss', '0', '0', '', 'shrinking after a failure\n'),
                           ('tests/NonValueBelowValueTypeWalk.fss', '0', '0', '', ''),
                           ('tests/fmTest1.fss', '0', '0', '', '')])
    listed = [('tests/fib.fss', 'one'), ('tests/XXXGenericMethodBesidePlainAtTraitWalk.fss', 'one'), ('tests/AsExprSimple.fss', 'prelude'),
              ('tests/ampersand.fss', 'prelude'), ('tests/QuickCheckTest.fss', 'prelude'), ('tests/GS0.fss', 'one'),
              ('tests/NoSuchProgramAnyMore.fss', 'prelude')]
    cands = ['tests/NonValueBelowValueTypeWalk.fss', 'tests/fmTest1.fss']
    rc, out, lst = judge(w, listed, cands)
    lines = out.splitlines()
    say(rc == 1, 'a listed program that fails is red: exit %d' % rc)
    say('LISTED\t7\tPASS 3\tFAIL 3\tLEAVES 0\tGONE 1' in lines, 'the counts: fib, XXXGenericMethodBesidePlainAtTraitWalk (the prefix not turned round) and QuickCheckTest (its "fail" excused) pass')
    say(any(l.startswith('FAIL\tprelude\ttests/AsExprSimple.fss\tfail or FAIL') for l in lines), 'FAIL in the output fails the program')
    say('MISSING\tone\ttests/GS0.fss\tno result: its driver stopped; it stays on the list' in lines, 'a listed program with no result is MISSING, and its line says that it stays on the list')
    say('FAIL\tprelude\ttests/ampersand.fss\trun timed out; it stays on the list' in lines, 'one that met a time limit is red, and its line says that it stays on the list')
    say(any(l.startswith('GONE\tprelude\ttests/NoSuchProgramAnyMore.fss') for l in lines), 'a listed file no longer in the tree is GONE')
    say('JOINS\tone\ttests/NonValueBelowValueTypeWalk.fss' in lines, 'a refusal-keyed candidate refused at compile as its keys name joins under one; compiled clean under the prelude it fails')
    say('JOINS\tprelude\ttests/fmTest1.fss' in lines, 'a candidate that passes only under the prelude joins under the prelude')
    want = ('# head\n#program\tlibrary\ntests/GS0.fss\tone\ntests/NonValueBelowValueTypeWalk.fss\tone\ntests/QuickCheckTest.fss\tprelude\n'
            'tests/XXXGenericMethodBesidePlainAtTraitWalk.fss\tone\ntests/ampersand.fss\tprelude\ntests/fib.fss\tone\ntests/fmTest1.fss\tprelude\n')
    say(lst == want, 'the new list keeps the head, the programs with no result and those that met a time limit, drops the failing and gone ones, adds the joins, sorted')
    rc, out, lst = judge(w, [('tests/fib.fss', 'one')], [])
    say(rc == 0 and out.splitlines()[:2] == ['LISTED\t1\tPASS 1\tFAIL 0\tLEAVES 0\tGONE 0', 'CANDIDATES\t0\tJOINS 0'], 'all listed pass: exit 0, %r' % out[:80])

# A listed program that the batch renamed, its old file gone (run.sh's renames.tsv): judged under its new name, which
# runs as a candidate does, never a candidate of its own; one that fails leaves the list with a LEAVES line
# and is not red, since a rename is most often the promotion of an XXX walk test that the rung's fix made pass
# under walk (climb batch 38b's tests/XXXOverrideKeepsOtherOverloadsWalk.fss left the list as GONE, with no line of its
# failure: reviews/batch-38b-review.md, Part 1, finding 3).
with tempfile.TemporaryDirectory() as w:
    keep, dispatch, abstract1 = 'tests/OverrideKeepsOtherOverloadsWalk.fss', 'tests/DispatchGenericMethodBesidePlain.fss', 'tests/GenericMethodBesideAbstract1.fss'
    cerr = 'Exception in thread "main" com.sun.fortress.exceptions.CompilerError: Can\'t compile an override\n'
    results(w, 'one', [(keep, '1', '', cerr, None), (dispatch, '0', '0', '', ''), (abstract1, '1', '', cerr, None)])
    results(w, 'prelude', [(keep, '1', '', cerr, None), (dispatch, '0', '0', '', ''), (abstract1, '0', '0', '', '')])
    renames = [('tests/XXXOverrideKeepsOtherOverloadsWalk.fss', keep), ('tests/XXXDispatchGenericMethodBesidePlain.fss', dispatch),
               ('tests/XXXgenericMethod1.fss', abstract1), ('tests/NoSuchProgramAnyMore.fss', 'tests/NorThisOne.fss')]
    listed = [('tests/XXXOverrideKeepsOtherOverloadsWalk.fss', 'prelude'), ('tests/XXXDispatchGenericMethodBesidePlain.fss', 'prelude'),
              ('tests/XXXgenericMethod1.fss', 'one'), ('tests/NoSuchProgramAnyMore.fss', 'prelude')]
    rc, out, lst = judge(w, listed, [keep, dispatch, abstract1], renames)
    lines = out.splitlines()
    say(rc == 0, 'renamed listed programs that fail are not red: exit %d' % rc)
    say('LISTED\t4\tPASS 1\tFAIL 0\tLEAVES 2\tGONE 1' in lines and 'CANDIDATES\t0\tJOINS 0' in lines, 'the counts: the three renamed judged under their new names, none a candidate, the unmapped one GONE: %r' % lines[:2])
    say('RENAMED\tprelude\ttests/XXXOverrideKeepsOtherOverloadsWalk.fss\t%s\tjudged under its new name' % keep in lines
        and any(l.startswith('LEAVES\tprelude\t%s\tcompile exit 1' % keep) and l.endswith('; renamed from tests/XXXOverrideKeepsOtherOverloadsWalk.fss') for l in lines)
        and not any(l.startswith('FAIL') or l.startswith('GONE\tprelude\ttests/XXXOverride') for l in lines),
        'a renamed program that fails prints RENAMED and LEAVES under its new name, not FAIL or GONE')
    say(any(l.startswith('RENAMED\tone\ttests/XXXgenericMethod1.fss\t%s' % abstract1) for l in lines)
        and any(l.startswith('LEAVES\tone\t%s\tcompile exit 1' % abstract1) for l in lines), 'one listed under the one library and one under the prelude both print LEAVES under the new name')
    say('RENAMED\tprelude\ttests/XXXDispatchGenericMethodBesidePlain.fss\t%s\tpasses as listed under its new name; kept under one' % dispatch in lines,
        'a renamed program that passes as listed stays, under the one library where it passes there')
    say(any(l.startswith('GONE\tprelude\ttests/NoSuchProgramAnyMore.fss') for l in lines), 'a rename whose new file is not in the tree leaves the listed program GONE')
    say(not any(l.startswith('JOINS') for l in lines), 'no renamed program joins as a candidate')
    say(lst == '# head\n#program\tlibrary\n%s\tone\n' % dispatch, 'the new list holds the passing renamed program under its new name alone: %r' % lst)
    abstract2 = 'tests/GenericMethodBesideAbstract2.fss'
    rc, out, lst = judge(w, [('tests/XXXgenericMethod2.fss', 'one')], [abstract2], [('tests/XXXgenericMethod2.fss', abstract2)])
    say(rc == 1 and any(l.startswith('MISSING\tone\t%s\tno result' % abstract2) for l in out.splitlines()), 'a renamed program with no result, its driver stopped, is MISSING and red: exit %d' % rc)
    # A rename that is no promotion: the file got the name of its family, and a failure under it is one as any other.
    rc, out, lst = judge(w, [('tests/OverrideOne.fss', 'prelude')], [keep], [('tests/OverrideOne.fss', keep)])
    say(rc == 1 and any(l.startswith('FAIL\tprelude\t%s\tcompile exit 1' % keep) for l in out.splitlines()) and 'LEAVES\t' not in out,
        'a program renamed without a promotion that fails is red: exit %d' % rc)

with tempfile.TemporaryDirectory() as w:
    # The batch's own programs run last. A driver that stopped before one leaves no result of it: red, since nobody has seen
    # what it does (the study of the workflow of 2026-12-23, defect 4).
    results(w, 'one', [('tests/fib.fss', '0', '0', '', '')])
    results(w, 'prelude', [('tests/fmTest1.fss', '0', '1', '', 'boom\n')])
    rc, out, lst = judge(w, [('tests/fib.fss', 'one')], ['tests/fmTest1.fss'])
    say(rc == 1 and any(l.startswith('MISSING\tone\ttests/fmTest1.fss') for l in out.splitlines()), 'a program of the batch with no result under one library is MISSING and red: exit %d' % rc)

with tempfile.TemporaryDirectory() as w:
    # Exit 137 long before the limit is the system's kill, not a program that takes too long (the study, defect 5).
    row = 'tests\t%s\tX\t%s\t%s\t%s\t%s\n'
    results(w, 'one', [(f, '0', '0', '', '') for f in ('tests/fib.fss', 'tests/fmTest1.fss', 'tests/ampersand.fss')])
    results(w, 'prelude', [])
    open(os.path.join(w, 'one', 'results.tsv'), 'w').write(row % ('fib.fss', '137', '', '31', '') + row % ('fmTest1.fss', '137', '', '125', '') + row % ('ampersand.fss', '0', '137', '20', '4'))
    rc, out, lst = judge(w, [('tests/fib.fss', 'one'), ('tests/fmTest1.fss', 'one'), ('tests/ampersand.fss', 'one')], [])
    say(rc == 1 and 'MISSING\tone\ttests/fib.fss\tno verdict: the system killed its compile' in out and 'MISSING\tone\ttests/ampersand.fss\tno verdict: the system killed its run' in out
        and 'FAIL\tone\ttests/fmTest1.fss\tcompile timed out' in out, 'a compile or a run that the system killed has no verdict; one that timeout had to kill has timed out: %r' % out)

print('%d problem(s)' % bad)
sys.exit(1 if bad else 0)
