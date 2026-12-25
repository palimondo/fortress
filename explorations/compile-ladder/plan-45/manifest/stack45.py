# Puts the finished patches of climb batch 45's run 2 on the batch's base, one commit for each on the one before, so that
# each rung starts on a tree that holds the pieces beneath its own, as the probe session merged, built and tested them.
#   python3 -B stack45.py [--without M,A] [--with K] [--base <commit>] [--push]       the flags of the other three commands
# It reads stack45.tsv, works on git's objects alone, and changes no file of the tree but $OUT45/stack45.json ($OUT45 is
# tmp/ by default), from which gen45.py takes each rung's start and the commits that the record's text names in {braces}.
# It checks, and exits 1 if one does not hold:
#   - each patch goes on without a stop, and the pieces of the run are one chain;
#   - what a build reads is, file by file, the tree that the probe session tested: nothing else of the base differs;
#   - for each rung alone: what git says where that piece is left out, which the gather may have to do.
# --push puts the last commit on origin as wip/climb-batch-45b-stack: the workers' trees start from its commits.
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lists45 import R, chosen
ROOT = os.environ.get('FORTRESS_HOME') or os.path.abspath(os.path.join(HERE, '../../../..'))
BRANCH = 'wip/climb-batch-45b-stack'
FOOT = '\n\nCo-Authored-By: Claude <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB'
# What a rung does not bring: the reports of the probes, which stand on the base already, and that session's own papers.
LEFT = ('explorations/perf-probes/', 'explorations/coordinator/PROBE-')
BUILT = ['ProjectFortress', 'Library', 'SpecData', 'bin', 'build.xml', 'default_repository/configuration']
argv = sys.argv[1:]
bad = []


def git(*args, env=None, inp=None, ok=(0,)):
    r = subprocess.run(['git', '-C', ROOT] + list(args), capture_output=True, input=inp, env=dict(os.environ, **(env or {})))
    if r.returncode not in ok:
        sys.exit('git %s: %s' % (' '.join(args[:3]), r.stderr.decode().strip()[-400:]))
    return r.returncode, r.stdout.decode('utf-8', 'surrogateescape')


def commit(tree, message, *parents):
    return git('commit-tree', tree, *[x for p in parents for x in ('-p', p)], '-m', message)[1].strip()


def bare(c, memo={}):
    """The commit without the files of LEFT."""
    if c not in memo:
        fd, index = tempfile.mkstemp() ; os.close(fd) ; os.remove(index)
        env = {'GIT_INDEX_FILE': index}
        git('read-tree', c, env=env)
        names = [n for n in git('ls-files', '-z', env=env)[1].split('\0') if n.startswith(LEFT)]
        git('update-index', '-z', '--force-remove', '--stdin', env=env, inp='\0'.join(names).encode('utf-8', 'surrogateescape'))
        memo[c] = commit(git('write-tree', env=env)[1].strip(), 'x')
        os.remove(index)
    return memo[c]


def join(onto, before, after):
    """The tree of `onto` with the change from `before` to `after`, and the files where git stops."""
    rc, out = git('merge-tree', '--write-tree', '--name-only', '--no-messages', '--merge-base=' + bare(before), onto, bare(after), ok=(0, 1))
    lines = [l for l in out.split('\n') if l]
    return lines[0], sorted(set(lines[1:])) if rc else []


same = lambda a, b: git('diff', '--name-only', a, b, '--', *BUILT)[1].split('\n')[:-1]
rows, without = [], {}
for l in open(os.path.join(HERE, 'stack45.tsv'), encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if l.startswith('#') or f[0] == 'rung':
        continue
    if f[0].startswith('without '):
        without[f[0][8:]] = f[2:4]
    else:
        rows.append(f)
IDS = chosen(argv)
rows = [r for r in rows if r[0] in IDS]
if [r[0] for r in rows] != [r for r in IDS if R[r].get('finished')]:
    sys.exit('stack45.tsv and the finished rungs of the run differ, or stand in another order: %s, %s' % ([r[0] for r in rows], IDS))
base = git('rev-parse', '--verify', (argv[argv.index('--base') + 1] if '--base' in argv else 'HEAD') + '^{commit}')[1].strip()
out = {'base': base, 'rungs': {}, 'without': {}}
at, chain, beneath = base, True, []
for i, (rid, name, before, after) in enumerate(rows):
    if i and before != rows[i - 1][3]:
        chain = False
    tree, stops = join(at, before, after)
    if stops:
        bad.append('%s stops on the pieces before it, at %s' % (rid, ', '.join(stops)))
    own = commit(tree, 'Beneath the rungs of climb batch 45b: %s, as the probe session merged it (%s)' % (R[rid]['blurb'].split(';')[0].split(':')[0], name) + FOOT, at)
    out['rungs'][rid] = {'start': at, 'commit': own, 'beneath': list(beneath)}
    print('%s  starts at %s, its patch is %s, %d files' % (rid, at[:12], own[:12], len(git('diff', '--name-only', at, own)[1].split('\n')) - 1))
    beneath.append(rid)
    at = own
out['last'] = at
if rows:
    if chain and not bad:
        d = same(at, rows[-1][3])
        print('what a build reads is the tree that the probe session tested, %s: %s' % (rows[-1][3][:12], 'yes' if not d else 'NO, %d files differ: %s' % (len(d), ', '.join(d[:6]))))
        bad += ['the base holds other code than the trial merge: ' + ', '.join(d[:6])] if d else []
    elif not bad:
        bad.append('a piece in the middle is left out, so this is no tree that the probe session has tested')
for x in [r[0] for r in rows]:
    w, stops = base, []
    for rid, name, before, after in rows:
        if rid != x:
            tree, s = join(w, before, after)
            stops += ['%s at %s' % (rid, ', '.join(os.path.basename(f) for f in s))] if s else []
            w = commit(tree, 'x', w)
    line = 'without %s: ' % x + ('the others go on without a stop' if not stops else 'git stops, ' + '; '.join(stops))
    if x in without:
        tree, s = join(at, *without[x])
        if s:
            bad.append('without %s: the prepared tree does not go on, at %s' % (x, ', '.join(s)))
        out['without'][x] = commit(tree, 'Climb batch 45b without %s' % x + FOOT, at)
        line += '. Prepared: %s' % out['without'][x][:12]
        d = same(out['without'][x], without[x][1])
        if d:
            bad.append('without %s: the prepared tree differs from the merge of the others: %s' % (x, ', '.join(d[:6])))
    print(line)
path = os.path.join(os.environ.get('OUT45', os.path.join(ROOT, 'tmp')), 'stack45.json')
os.makedirs(os.path.dirname(path), exist_ok=True)
json.dump(dict(out, bad=bad), open(path, 'w'), indent=1)
for b in bad:
    print('BAD ', b)
print('the base %s, the last commit %s, written to %s; problems %d' % (base[:12], at[:12], os.path.relpath(path, ROOT), len(bad)))
if '--push' in argv and not bad:
    tips = ['%s:refs/heads/%s' % (at, BRANCH)] + ['%s:refs/heads/%s-without-%s' % (c, BRANCH, x.lower()) for x, c in out['without'].items()]
    print(git('push', 'origin', *tips)[1] or 'pushed ' + ' '.join(tips))
sys.exit(1 if bad else 0)
