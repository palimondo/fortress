# Puts mends into the pieces that they belong to, and makes the pieces above them again.
#   python3 -B restack46.py M=<commit>[,<commit>...] [C=<commit>...] [M@<commit>] [--write]
# A mend is a commit that was made on the tree of all ten pieces, origin/probe/together-45b's 58288664f0, or on another
# such mend. All mends are named in each call: the script starts from the probe session's commits in stack46.tsv, works on
# git's objects alone, joins each mend with the commit of its
# piece, and keeps one commit for a piece. Where git stops at a file that no piece above changes, the file's text is that of
# all ten with the mends. Otherwise the mend needs a hand: M@<commit> names a commit on M's own one of stack46.tsv, which has
# the mends of M= in the form that they have there.
# It checks that the last tree is the one of all ten with all mends, file by file: a mend moved down changes nothing above.
# --write puts the new commits into stack46.tsv, with "no" under "built" from the first mended piece on, and pushes the last
# commit as wip/together-46, so that they stay.
import os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from known46 import KNOWN, by_rows
ROOT = os.environ.get('FORTRESS_HOME') or os.path.abspath(os.path.join(HERE, '../../../..'))
TSV = os.path.join(HERE, 'stack46.tsv')
argv = sys.argv[1:]
mends = {a.split('=')[0]: a.split('=')[1].split(',') for a in argv if '=' in a}
hand = dict(a.split('@') for a in argv if '@' in a)


def git(*args, ok=(0,)):
    r = subprocess.run(['git', '-C', ROOT] + list(args), capture_output=True, text=True, errors='surrogateescape')
    if r.returncode not in ok:
        sys.exit('git %s: %s' % (' '.join(args[:3]), r.stderr.strip()[-400:]))
    return r.returncode, r.stdout


def put(tree, path, text=None, blob=None):
    """The tree with that text, or that blob, at the path."""
    env = dict(os.environ, GIT_INDEX_FILE=os.path.join(tempfile.mkdtemp(), 'index'))
    run = lambda *a, **k: subprocess.run(['git', '-C', ROOT] + list(a), env=env, capture_output=True, text=True, check=True, **k).stdout.strip()
    run('read-tree', tree)
    run('update-index', '--cacheinfo', '100644,%s,%s' % (blob or run('hash-object', '-w', '--stdin', input=text), path))
    return run('write-tree')


def join(onto, c):
    rc, out = git('merge-tree', '--write-tree', '--name-only', '--no-messages', '--merge-base=' + c + '^', onto, c, ok=(0, 1))
    lines = [l for l in out.split('\n') if l]
    tree, stops = lines[0], sorted(set(lines[1:])) if rc else []
    if KNOWN in stops:
        tree = put(tree, KNOWN, by_rows(*[git('show', x + ':' + KNOWN)[1] for x in (onto, c + '^', c)]))
        stops.remove(KNOWN)
    return tree, stops


def settle(tree, stops, rid):
    """The tree with the text of all ten with the mends, at each stop that no piece above changes, and the other stops."""
    ids = [r[0] for r in rows]
    left = []
    for f in stops:
        if git('diff', '--quiet', OLD[rid], rows[-1][2], '--', f, ok=(0, 1))[0]:
            left.append(f)
            continue
        tree = put(tree, f, blob=git('rev-parse', want + ':' + f)[1].strip())
        print('%s  %s: the text of all ten with the mends' % (rid, os.path.basename(f)))
    return tree, left


def commit(tree, parent, message):
    return git('commit-tree', tree, '-p', parent, '-m', message)[1].strip()


text = open(TSV, encoding='utf-8').read()
rows = [l.split('\t') for l in text.split('\n') if l and not l.startswith(('#', 'rung\t'))]
if any(m not in [r[0] for r in rows] for m in mends):
    sys.exit('no such piece: %s' % list(mends))
OLD = {r[0]: r[2] for r in rows}
# One date for all that this makes, so that the same mends give the same commits.
os.environ['GIT_AUTHOR_DATE'] = os.environ['GIT_COMMITTER_DATE'] = git('log', '-1', '--format=%cI', rows[-1][2])[1].strip()
at, bad, moved, new = git('rev-parse', rows[0][2] + '^')[1].strip(), [], False, {}
want = git('rev-parse', rows[-1][2])[1].strip()
for r in rows:
    for m in mends.get(r[0], []):
        tree, stops = join(want, m)
        bad += ['%s and %s, both on the whole: git stops at %s' % (r[0], m, ', '.join(stops))] if stops else []
        want = commit(tree, want, 'x')
for rid, name, piece, last, built in rows:
    piece = git('rev-parse', piece)[1].strip()
    here = mends.get(rid, [])
    if not moved and not here:
        at = piece
        continue
    moved = True
    tree, stops = join(at, piece)
    tree, stops = settle(tree, stops, rid)
    bad += ['%s stops on the pieces beneath it, at %s' % (rid, ', '.join(stops))] if stops else []
    words = git('log', '-1', '--format=%B', piece)[1].rstrip('\n')
    top = commit(tree, at, 'x')
    for m in [hand[rid]] if rid in hand else here:
        tree, stops = join(top, m)
        bad += ['the mend %s stops in %s, at %s' % (m, rid, ', '.join(stops))] if stops else []
        top = commit(tree, at, 'x')
    if here:
        body, foot = re.split(r'\n\n(?=Co-Authored-By: )', words + '\n\n', maxsplit=1) if 'Co-Authored-By: ' in words else (words, '')
        words = body.rstrip('\n') + '\n\nWith the mends made before climb batch 46:\n' + '\n'.join('- ' + git('log', '-1', '--format=%s (%h)', m)[1].strip() for m in here) + ('\n\n' + foot.strip('\n') if foot else '')
    at = commit(tree, at, words)
    new[rid] = at
    print('%s  %s -> %s%s' % (rid, piece[:12], at[:12], ', with ' + ', '.join(m[:12] for m in here) if here else ''))
d = git('diff', '--name-only', at, want, '--', ':(top)', ':(top,exclude)explorations/perf-probes')[1].split('\n')[:-1]
bad += ['the last tree is not that of all ten with the mends: ' + ', '.join(d[:8])] if d else []
for b in bad:
    print('BAD ', b)
print('the last commit %s, problems %d' % (at[:12], len(bad)))
if '--write' in argv and not bad and new:
    out = []
    for l in text.split('\n'):
        f = l.split('\t')
        out.append('\t'.join(f[:3] + [new.get(f[0], git('rev-parse', f[2])[1].strip())[:10], 'no' if f[0] in new and f[3] != new[f[0]][:10] else f[4]]) if len(f) == 5 and f[0] != 'rung' else l)
    open(TSV, 'w', encoding='utf-8').write('\n'.join(out))
    git('push', '-f', 'origin', at + ':refs/heads/wip/together-46')
    print('written into stack46.tsv, and pushed as wip/together-46')
sys.exit(1 if bad else 0)
