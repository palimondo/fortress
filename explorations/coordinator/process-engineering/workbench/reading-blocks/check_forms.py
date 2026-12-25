#!/usr/bin/env python3
"""check_forms.py: whether the marks say the same in two forms, so that no change of the stored form loses anything. Run it after each one.

  check_forms.py ONE OTHER [SCRIPT.py...]     ONE and OTHER are tags of marks.py: annotations, annotations-NAME for a lens on trial, or
                                              the steps' own files, as long as they are there (READING_BASE says where):
                                              talk+extras-talk.small+claims-talk.small+again-talk.middle+topics-talk.large
  check_forms.py ONE                          only the keys

It asks both forms three things, and ends with 1 if an answer differs:
  the queries   those of marks.py below, each answer line by line
  the keys      proof-keys.json and known.json: what somebody who had read the talk of seven days wrote down before a script ran on it.
                For each thing: on the list, only counted, closed, or in no mark
  the studies   scripts that build a text for a reader from the marks. Each SCRIPT writes context.md beside itself, or on the standard
                output; it runs in a copy, with either form behind its own marks.py. A context.md that lies beside SCRIPT is compared too:
                it can differ because more of the talk is marked since. Those of the first three studies are in studies/
"""
import collections
import contextlib
import difflib
import functools
import io
import json
import os
import re
import runpy
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../../../../../.claude/skills/coordinator/scripts/annotate')
ASKS = ['--owed', '--owed --whole --all', '--owed --waits', '--yes', '--offers', '--unanswered', '--topics', '--all', '--all --gloss', '--kind standing,deferred', '--about gate', '--topic gate',
        '--back 326598a5', '--back 161718e8', '--context getter|setter --in 2026-12-17', '--context transaction|atomic --length 30000', '--context workbench --in 2026-12-24',
        '--owed --in 2026-12-08', '--owed --commits --in 2026-12-17']


def differ(what, one, two):
    """Says whether two texts are the same, and else the first lines that differ. Gives 1 or 0."""
    lines = [x for x in difflib.unified_diff(one.split('\n'), two.split('\n'), lineterm='', n=0) if not x.startswith(('---', '+++', '@@'))] if one != two else []
    print('%s: %s' % (what, 'the same, %d lines' % (one.count('\n') + 1) if one == two else 'DIFFERS in %d lines\n%s' % (len(lines), '\n'.join('    ' + x[:220] for x in lines[:6]))), flush=True)
    return int(one != two)


def answer(Q, tag, ask):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        Q.main(tag, *ask)
    return out.getvalue().partition('\n' + Q.UNMARKED)[0]          # which talk is unmarked is no matter of the form


# ---- the keys ----

def keys(Q, tag):
    """A line for each thing of the keys."""
    import blocks as B
    with open(HERE + '/proof-keys.json') as f, open(HERE + '/known.json') as g:
        days, known = json.load(f)['days'], json.load(g)['known']
    M, out = Q.Marks(tag), []
    waits, owed = {p['id'] for p in M.for_curator()}, {i: s for s, _, p, again in M.owed() for i in (p['id'], *again)}
    days['19 and 24 December'] = {'in': None, 'things': [dict(n=k['gaps'], places=[[k['id'], k['words']]], what=k['what'], **{'is': 'owed'}) for k in known]}

    def printed(text):          # the IDs of a list, whole or as ".3" below the line of its message
        ids, now = set(re.findall(r'[0-9a-f]{8}-[0-9a-f]{4}\.\d+', text)), ''
        for x in text.split('\n'):
            m = re.match(r'([0-9a-f]{8}-[0-9a-f]{4}) .*things', x)
            now = m[1] if m else now if re.match(r'  \.|     ', x) else ''
            ids |= {'%s.%s' % (now, n) for n in re.findall(r'^  \.(\d+) ', x) if now}
        return ids
    for day, x in days.items():
        front, all_ = (printed(answer(Q, tag, ['--owed', '--whole', *more, '--in', *x['in']])) if x['in'] else set() for more in ((), ('--all',)))
        n = collections.Counter()
        for t in x['things']:
            mine = []
            for i, words in t['places']:
                i = next((j for j in M.text if j.startswith(i[:8])), i)
                at = B.place(M.text[i].text, words) if words else [0, len(M.text[i].text)]
                mine += [p['id'] for p in M.by[i] if at and B.over(p['at'], at) >= (0.4 * min(at[1] - at[0], p['at'][1] - p['at'][0]) if words else 1)]
            state = 'CLOSED' if any(owed.get(i) in Q.CLOSED for i in mine) else 'on the list' if (set(mine) & front if x['in'] else any(i in waits or i in owed for i in mine)) else 'only counted' if set(mine) & all_ else 'in no list' if mine else 'in no mark'
            n[t['is'], state] += 1
            out.append('  %s %s %s: %s, %s' % (day, t['n'], t['is'], state, t['what'][:110]))
        out.append('%s: %s' % (day, '; '.join('%s: %s' % (k, ', '.join('%d %s' % (m, s) for (j, s), m in sorted(n.items()) if j == k)) for k in dict.fromkeys(j for j, _ in n))))
    return '\n'.join(out)


# ---- the studies ----

def through(script, tag):
    """What a study's script writes, with one form of the marks behind it."""
    import annotations as A
    with tempfile.TemporaryDirectory() as d:
        for x in os.listdir(os.path.dirname(os.path.abspath(script))):
            if os.path.isfile(os.path.join(os.path.dirname(os.path.abspath(script)), x)) and x != 'context.md':
                shutil.copy(os.path.join(os.path.dirname(os.path.abspath(script)), x), d)
        done = subprocess.run([sys.executable, os.path.abspath(__file__), '--behind', tag, d + '/' + os.path.basename(script)], capture_output=True, text=True, env=dict(os.environ, PYTHONHASHSEED='0', ANNOTATE=A.B.HERE))       # a script may go through a set
        if done.returncode:
            sys.exit('%s with %s: %s' % (script, tag, done.stderr[-1500:]))
        path = d + '/context.md'
        if os.path.exists(path):
            with open(path) as f:
                return f.read()
        return done.stdout


def behind(tag, script):
    """Runs a script whose marks.py asks blocks.stored() for the steps' files: with a stored form it gets the same points out of that."""
    import annotations as A
    name, load = A.name_of(tag), functools.lru_cache(None)(lambda name, part: (A.load(name, part), A.glosses(name, part)))
    parts = {p.name: p for p in A.W.everything()[0]}
    steps = A.B.stored
    own = {x: sys.modules.pop(x) for x in ('annotations', 'blocks', 'instruction', 'workbench', 'lenses', 'grow', 'conversation', 'rows', 'touched') if x in sys.modules}         # the script brings its own
    sys.path[:] = [x for x in sys.path if '/scripts' not in x and x != HERE]
    was = sys.meta_path[:]

    def stored(lens, part, base=None):
        (points, episodes, names, read), glosses = load(name, parts[part.name])
        if lens.startswith('marks-'):
            if not read:
                return None
            return [dict(p, **({'says': glosses[i]} if i in glosses else {})) for i, p in points.items()] + [dict(id=i, act='none' if x == 'none' else 'unread') for i, x in read.items() if x in ('none', 'unread')]
        return list(episodes.values()) if lens.startswith('episodes-') else names if lens.startswith('names-') else () if '-' in lens else steps(lens, part)

    class Way:
        """Puts the stored form behind blocks.py as soon as the script has loaded its own."""
        def find_spec(self, module, path=None, target=None):
            if module == 'blocks':
                import importlib.util
                sys.meta_path.remove(self)
                spec = importlib.util.find_spec('blocks')
                run = spec.loader.exec_module

                def exec_module(m):
                    run(m)
                    m.stored = stored
                spec.loader.exec_module = exec_module
                return spec
    if name is not None:
        sys.meta_path.insert(0, Way())
    sys.argv = [script]
    runpy.run_path(script, run_name='__main__')
    del own, was


def main(one, other=None, *scripts):
    import marks as Q
    real = Q.Marks
    Q.Marks = functools.lru_cache(None)(lambda tag, parts=None: real(tag, parts))
    if other is None:
        return print(keys(Q, one))
    bad = sum(differ('marks.py ' + x, answer(Q, one, x.split()), answer(Q, other, x.split())) for x in ASKS)
    first = keys(Q, one)
    bad += differ('the keys of seven days', first, keys(Q, other))
    print('\n'.join('  ' + x for x in first.split('\n') if not x.startswith('  ')))
    for script in scripts:
        a = through(script, one)
        bad += differ(script, a, through(script, other))
        beside = os.path.join(os.path.dirname(os.path.abspath(script)), 'context.md')
        if os.path.exists(beside):
            with open(beside) as f:
                differ('  and the context.md beside it', f.read(), a)
    print('NOTHING DIFFERS' if not bad else '%d ANSWERS DIFFER' % bad)
    sys.exit(bool(bad))


if __name__ == '__main__':
    if sys.argv[1:2] == ['--behind']:
        behind(*sys.argv[2:])
    elif len(sys.argv) > 1:
        main(*sys.argv[1:])
    else:
        print(__doc__)
