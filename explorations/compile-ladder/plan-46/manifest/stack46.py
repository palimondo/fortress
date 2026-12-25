# Puts the finished pieces of climb batch 46 on the batch's base, one commit for each on the one before, so that each rung
# starts on a tree that holds the pieces beneath its own, as the probe session merged them.
#   python3 -B stack46.py [--only E,J,P] [--without F] [--base <commit>] [--push]       the flags of the other three commands
# It reads stack46.tsv, works on git's objects alone, and changes no file of the tree but $OUT46/stack46.json ($OUT46 is
# tmp/ by default), from which gen46.py takes each rung's start and the commits that the record's text names in {braces}.
# Piece 6 (G) is no rung: the base holds it already ("Before the launch"), and this script checks that.
# It checks, and exits 1 if one does not hold:
#   - each patch goes on without a stop, but for the two files where the base has moved on (settled, below);
#   - what a build reads is, file by file, the tree of the probe session's last commit, and for each rung that of its piece.
# --push puts the last commit on origin as wip/climb-batch-46-stack: the workers' trees start from its commits.
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lists46 import R, chosen
ROOT = os.environ.get('FORTRESS_HOME') or os.path.abspath(os.path.join(HERE, '../../../..'))
BRANCH = 'wip/climb-batch-46-stack'
FOOT = '\n\nCo-Authored-By: Claude <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB'
# What a rung does not bring: the reports of the probes, which the base holds, and that session's own papers.
LEFT = ('explorations/perf-probes/', 'explorations/coordinator/PROBE-')
BUILT = ['ProjectFortress', 'Library', 'SpecData', 'bin', 'build.xml', 'default_repository/configuration']
KNOWN = 'explorations/coordinator/tools/link-check/known.tsv'
ROLES = 'explorations/coordinator/batch-roles/'
argv = sys.argv[1:]
bad = []


def git(*args, env=None, inp=None, ok=(0,)):
    r = subprocess.run(['git', '-C', ROOT] + list(args), capture_output=True, input=inp, env=dict(os.environ, **(env or {})))
    if r.returncode not in ok:
        sys.exit('git %s: %s' % (' '.join(args[:3]), r.stderr.decode().strip()[-400:]))
    return r.returncode, r.stdout.decode('utf-8', 'surrogateescape')


def commit(tree, message, *parents):
    return git('commit-tree', tree, *[x for p in parents for x in ('-p', p)], '-m', message)[1].strip()


def edited(tree, change):
    """The tree with change(env) done to an index of it."""
    fd, index = tempfile.mkstemp() ; os.close(fd) ; os.remove(index)
    env = {'GIT_INDEX_FILE': index}
    git('read-tree', tree, env=env)
    change(env)
    t = git('write-tree', env=env)[1].strip()
    os.remove(index)
    return t


def bare(c, memo={}):
    """The commit without the files of LEFT."""
    if c not in memo:
        def out(env):
            names = [n for n in git('ls-files', '-z', env=env)[1].split('\0') if n.startswith(LEFT)]
            git('update-index', '-z', '--force-remove', '--stdin', env=env, inp='\0'.join(names).encode('utf-8', 'surrogateescape'))
        memo[c] = commit(edited(c, out), 'x')
    return memo[c]


def text(c, path):
    return git('cat-file', 'blob', '%s:%s' % (c, path))[1]


def settled(path, onto, before, after):
    """The text of a file at which git stops and one answer is known, else None.
    known.tsv: a piece takes out the lines of the rows that it closes; the base's other lines stay as the class check wrote them.
    A role's file: the base has the words of the last mend, and no sentence on stages-fit.sh, which piece 8 deletes."""
    if path == KNOWN:
        gone = {l.split('\t')[0] for l in text(before, path).split('\n') if l.startswith('R-')} - {l.split('\t')[0] for l in text(after, path).split('\n')}
        return '\n'.join(l for l in text(onto, path).split('\n') if l.split('\t')[0] not in gone)
    if path.startswith(ROLES) and 'stages-fit' not in text(onto, path):
        return text(onto, path)
    return None


def join(onto, before, after):
    """The tree of `onto` with the change from `before` to `after`, the files that settled() answered, and those where git stops."""
    rc, out = git('merge-tree', '--write-tree', '--name-only', '--no-messages', '--merge-base=' + bare(before), onto, bare(after), ok=(0, 1))
    lines = [l for l in out.split('\n') if l]
    tree, stops, by = lines[0], sorted(set(lines[1:])) if rc else [], []
    for p in list(stops):
        t = settled(p, onto, before, after)
        if t is not None:
            blob = git('hash-object', '-w', '--stdin', inp=t.encode('utf-8', 'surrogateescape'))[1].strip()
            tree = edited(tree, lambda env: git('update-index', '--cacheinfo', '100644,%s,%s' % (blob, p), env=env))
            stops.remove(p) ; by.append(os.path.basename(p))
    return tree, by, stops


same = lambda a, b: git('diff', '--name-only', a, b, '--', *BUILT)[1].split('\n')[:-1]
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, 'stack46.tsv'), encoding='utf-8') if not l.startswith(('#', 'rung\t'))]
IDS = chosen(argv)
if [r[0] for r in rows if r[0] in IDS] != IDS:
    sys.exit('stack46.tsv and the rungs of the run differ, or stand in another order: %s, %s' % ([r[0] for r in rows], IDS))
base = git('rev-parse', '--verify', (argv[argv.index('--base') + 1] if '--base' in argv else 'HEAD') + '^{commit}')[1].strip()
if git('cat-file', '-e', base + ':explorations/coordinator/tools/class-check.py', ok=(0, 128, 1))[0]:
    bad.append('the base does not hold piece 6, the class check in the gate')
out = {'base': base, 'rungs': {}}
at, beneath = base, []
for i, (rid, name, piece, built) in enumerate(rows):
    if rid not in IDS:
        continue
    piece = git('rev-parse', piece)[1].strip()
    tree, by, stops = join(at, piece + '^', piece)
    if stops:
        bad.append('%s stops on the pieces before it, at %s' % (rid, ', '.join(stops)))
    own = commit(tree, 'Beneath the rungs of climb batch 46: %s, as the probe session merged it (%s)' % (R[rid]['title'], name) + FOOT, at)
    d = same(own, piece)
    whole = not [r for r in rows[:i] if r[0] not in IDS and r[0] != 'G']
    if d and whole:
        bad.append('%s: what a build reads is not the tree of the probe session\'s %s: %s' % (rid, piece[:12], ', '.join(d[:6])))
    out['rungs'][rid] = {'start': at, 'commit': own, 'beneath': list(beneath), 'files': len(git('diff', '--name-only', at, own)[1].split('\n')) - 1}
    print('%s  starts at %s, its patch is %s, %d files%s; the tree %s%s' % (rid, at[:12], own[:12], out['rungs'][rid]['files'],
          ', settled: ' + ', '.join(by) if by else '', 'is that of ' + piece[:12] if not d else 'is no tree of the probe session', '' if built == 'yes' else ', which nobody has built'))
    beneath.append(rid)
    at = own
out['last'] = at
if IDS != [r[0] for r in rows if r[0] != 'G'][:len(IDS)] and [r[0] for r in rows if r[0] not in IDS and r[0] != 'G'] != ['F']:
    bad.append('the run is neither the first pieces of the stack nor all of them without F: no such tree was tried')
path = os.path.join(os.environ.get('OUT46', os.path.join(ROOT, 'tmp')), 'stack46.json')
os.makedirs(os.path.dirname(path), exist_ok=True)
json.dump(dict(out, bad=bad), open(path, 'w'), indent=1)
for b in bad:
    print('BAD ', b)
print('the base %s, the last commit %s, written to %s; problems %d' % (base[:12], at[:12], os.path.relpath(path, ROOT), len(bad)))
if '--push' in argv and not bad:
    print(git('push', 'origin', '%s:refs/heads/%s' % (at, BRANCH))[1] or 'pushed %s to %s' % (at[:12], BRANCH))
sys.exit(1 if bad else 0)
