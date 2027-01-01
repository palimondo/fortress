# Tries arc.py on an invented arc over episodes, messages and commits that exist: python3 test_arc.py, some seconds, exits 1 on a fault.
import os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); tmp = tempfile.mkdtemp(prefix='arc-test-'); os.makedirs(tmp + '/boot'); p = tmp + '/boot/arc.yaml'; faults = []
def arc(*a): r = subprocess.run([sys.executable, HERE + '/arc.py', *a], capture_output=True, text=True, env={**os.environ, 'ARCS': tmp}); return r.stdout + r.stderr, r.returncode
def check(name, ok, got=''):
    print('PASS ' if ok else 'FAIL ', name, '' if ok else '\n' + str(got)[:1500])
    if not ok: faults.append(name)
GOOD = '''arc: The boot note, the small text that carries a session over a compaction, found its form at the third try
when: 2026-09-20 to 2026-10-13
began:
  what: A summary replaces the talk at a compaction, and what it leaves out is lost to the session that goes on.
  from: 86956080-1d45.1
steps:
  a-shared-file:
    when: 2026-09-20
    what: The boot note and the held list in one file of a post-mortem
    trouble: The state of a session was lost at each compaction.
    before: Nobody had written it down before.
    start: nothing was known
    done: The coordinator put both into the folder where it was working that day.
    form: home of its own
    came: Nobody measured it.
    held: nobody looked
    after: The sources say nothing of the days after it.
    commits: 050ae4f4c0
  files-of-their-own:
    when: 2026-10-10 to 2026-10-13
    what: A file of its own for each of the two
    trouble: The state of the work stood in five places.
    before: That a thing has one home had been said in September.
    start: from what was known
    done: The two were moved beside the other texts of the record, and the hook that fires after a compaction was pointed to them.
    form: home of its own, step that runs by itself
    came: The next start went by the new places.
    held: held
    after: Both files were still in use in December.
    episodes: 10-10-boot-note-and-held-list
    from: d3ad4aff-37d2.5,6
known:
  one-home:
    state: works
    what: A text that a hook names is read at the next start.
    shown: The start after the move went by the new places.
    form: step that runs by itself
    today: explorations/coordinator/process-engineering/workbench/arcs/arc.py "# Across the arcs"
    steps: files-of-their-own
  rewritten-whole:
    state: nobody looked
    what: Whether a note that is written anew each time loses less than one that is patched.
    episodes: 10-10-boot-note-and-held-list
silent: What the note lost in September.
'''
open(p, 'w').write(GOOD); open(tmp + '/boot/subject.yaml', 'w').write("title: the boot note\nwords: 'boot note'\nfile: explorations/coordinator/BOOT.md\n")
out, code = arc('--check'); s = open(p).read(); check('a sound arc is written in the one form and called sound', code == 0 and 'sound' in out and max(map(len, s.split('\n'))) < 80, out)
check('it is heard in full sentences, without what it rests on', all(x in arc('boot')[0] for x in ('### 20 September: The boot note', '### Nobody looked', '(Home of its own. Nobody looked. Its start: nothing was known.)')) and '050ae4f4c0' not in arc('boot')[0], arc('boot')[0])
check('the end alone', arc('boot', 'end')[0].startswith('## What we know now') and 'What was tried' not in arc('boot', 'end')[0])
out = arc('boot', 'files-of-their-own')[0]; check('a step leads down to its episode and to each point of its messages, in a sentence', 'Episode 10-10-boot-note-and-held-list: Boot note' in out and len(re.findall(r'^Message d3ad4aff-37d2\.[56]: \w', out, re.M)) == 2, out)
check('a point leads down to its steps', 'Steps: files-of-their-own (A file of its own' in arc('boot', 'one-home')[0])
out = arc('--steps')[0]; check('the steps by their form, with how they went', 'home of its own (2): held 1, nobody looked 1' in out and 'how they started: from what was known 1, found out once more 0, nothing was known 1' in out, out)
check('   and only those with two words', arc('--steps', 'home of its own', 'held')[0].count('\n') == 2 and 'no such word' in arc('--steps', 'rule')[0], arc('--steps', 'home of its own', 'held')[0])
out = arc('--points', 'nobody looked')[0]; check('what nobody looked at, the steps too', 'nobody looked: 2' in out and 'a-shared-file, a step' in out, out)
me = 'explorations/coordinator/process-engineering/workbench/arcs/arc.py'
check('   and with the file in which a remedy stands today', 'Today: ' + me in arc('boot', 'one-home')[0] and '(Today: %s)' % me in arc('--points', 'works')[0] and '#' not in arc('boot', 'end')[0].replace('## What we know now', '').replace('### ', ''), arc('boot', 'one-home')[0])
out = arc('--unused', 'boot')[0]; check('the episodes that it leaves out', '10-24-boot-skipped-again' in out, out); check('   and not the one that it names', '10-10-boot-note-and-held-list' not in out and arc('--unused', 'boot', p)[0] == out, out)
for what, n in ((me, 1), (os.path.dirname(me), 1), (os.path.dirname(me) + '/', 1), (os.path.dirname(me)[:-1], 0), ('10-10-boot-note-and-held-list', 2), ('d3ad4aff-37d2.5', 2), ('86956080-1d45', 3), ('050ae4f4c0', 3), ('d3ad4aff-37d2.1', 0), ('08-21-wall-of-text', 0)):
    out = arc('--of', what)[0]; check('what belongs to %s: %d parts' % (what, n), len(re.findall(r'^boot ', out, re.M)) == n, out)
subprocess.run([sys.executable, HERE + '/arc.py', '--stamp', p, '2026-12-20T10:00', 'a test'], env={**os.environ, 'ARCS': tmp}, check=True)
s = open(p).read(); old = subprocess.run(['git', '-C', HERE, 'rev-list', '-1', '--before=2026-12-31T20:00:00Z', 'main'], capture_output=True, text=True).stdout.strip(); open(p, 'w').write(re.sub(r'base: \w+', 'base: ' + old, s))
check('a remedy whose words have left their file', 'one-home: these words do not stand in' not in arc('--stale', 'boot')[0])
kept = open(p).read(); open(p, 'w').write(kept.replace('Across', 'Beyond')); check('   is named', 'one-home: these words do not stand in %s: "# Beyond the arcs"' % me in ' '.join(arc('--stale', 'boot')[0].split()), arc('--stale', 'boot')[0]); open(p, 'w').write(kept)
out = arc('--stale', 'boot')[0]; check('what has come since: new episodes, messages, commits on the file', all(x in out for x in ('new episodes that speak of it: ', "messages of the curator's on it since 2026-12-20T10:00", 'commits on explorations/coordinator/BOOT.md: from ')), out)
check('the stamp stands in the file, which is still sound', 'made:' in s and arc('--check')[1] == 0, arc('--check')[0])
check('without an argument: each arc, and what has outdated it', arc()[0].startswith('boot  The boot note') and 'new episodes' in arc()[0], arc()[0])
for name, a, b, want in (('a form that is in no list', 'form: home of its own\n', 'form: a sentence\n', 'form is one of'), ('a step without what it led to', '    came: Nobody measured it.\n', '', 'came is missing'), ('an episode that is not there', 'episodes: 10-10-boot-note-and-held-list\nsilent', 'episodes: 10-10-gone\nsilent', 'no such episode: 10-10-gone'),
                         ('a message without its point', 'd3ad4aff-37d2.5,6', 'd3ad4aff-37d2', 'name the point'), ('steps out of their order', 'when: 2026-10-10 to', 'when: 2026-09-10 to', 'stands after a later step'), ('a point that names no such step', 'steps: files-of-their-own', 'steps: gone', 'no such step'),
                         ('what works, and nothing shows it', '    shown: The start after the move went by the new places.\n', '', 'what shows it is missing'), ('a remedy that does not say where it stands', '    today: %s "# Across the arcs"\n' % me, '', 'where that stands today'), ('   or says it without a path', me + ' "#', 'in the hook "#', 'today has the path'), ('a part that leads down to nothing', '    commits: 050ae4f4c0\n', '', 'leads down to nothing'), ('a part that rests on a report alone', '    commits: 050ae4f4c0\n', '    docs: coordinator/INDEX.md\n', 'rests on reports alone'),
                         ('a sentence that says we', 'Nobody measured it.', 'We measured it.', 'speaks to or for somebody'), ('a field that is not known', 'silent:', 'notes:', 'a field that no arc has'), ('two parts of one name', '  one-home:', '  a-shared-file:', 'two parts have the name')):
    assert a in GOOD, name; open(p, 'w').write(GOOD.replace(a, b)); out, code = arc('--check'); check('found: ' + name, code == 1 and want in out, out)
shutil.rmtree(tmp); print('%d faults' % len(faults) if faults else 'All right.'); sys.exit(bool(faults))
