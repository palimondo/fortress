#!/usr/bin/env python3
"""test_workbench.py: the tests of the workbench's scripts, on invented transcripts in a temporary folder.

  python3 test_workbench.py          the tests
  python3 test_workbench.py BASE     also the numbers of earlier studies, made again from the folder BASE, and the filter
                                     against the raw transcripts beside it, about two minutes: run it at each change of
                                     a script, since the harness changes its form without a word
"""
import contextlib
import glob
import io
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import conversation  # noqa: E402
import entries  # noqa: E402
import grow  # noqa: E402
import lenses  # noqa: E402
import screens  # noqa: E402
import touched  # noqa: E402
import trail  # noqa: E402
import transcripts  # noqa: E402
import week  # noqa: E402
import workbench as w  # noqa: E402
from rows import rows_of  # noqa: E402

failed = []
CLOUD, CLEARED = '11111111-1111-5111-8111-111111111111', '22222222-2222-4222-8222-222222222222'


def check(name, got, wanted):
    if got != wanted:
        failed.append(name)
    print('%s  %s%s' % ('PASS' if got == wanted else 'FAIL', name, '' if got == wanted else ('\n      got    %r' % (got,))[:1500] + ('\n      wanted %r' % (wanted,))[:1500]))


# ---- invented records ----

def uid(n):
    return '%08x-aaaa-4bbb-8ccc-%012x' % (n, n)


def at(minute, second=0):
    return '2021-01-02T%02d:%02d:%02d.000Z' % (10 + minute // 60, minute % 60, second)


def said(n, t, text, blocks=False, **more):
    """A message that a person typed. blocks: in the form of the harness since December, with its keys in another order."""
    return dict({'type': 'user', 'uuid': uid(n), 'timestamp': t, 'origin': {'kind': 'human'}, 'promptSource': 'sdk',
                 'message': {'role': 'user', 'content': [{'text': text, 'type': 'text'}] if blocks else text}}, **more)


def answer(n, t, blocks, message, stop='end_turn', usage=(2, 100, 1000, 50)):
    return {'type': 'assistant', 'uuid': uid(n), 'timestamp': t, 'effort': 'high', 'message': {
        'id': message, 'model': 'claude-test-1', 'stop_reason': stop, 'content': blocks,
        'usage': dict(zip(('input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens', 'output_tokens'), usage))}}


def text(x):
    return {'type': 'text', 'text': x}


def use(name, i, call):
    return {'type': 'tool_use', 'id': call, 'name': name, 'input': i}


def result(n, t, call, content, error=False, more=None):
    return {'type': 'user', 'uuid': uid(n), 'timestamp': t, 'toolUseResult': more or {}, 'message': {
        'role': 'user', 'content': [{'type': 'tool_result', 'tool_use_id': call, 'content': content, 'is_error': error}]}}


def queue(t, operation, content=None):
    return dict({'type': 'queue-operation', 'operation': operation, 'timestamp': t}, **(dict(content=content) if content else {}))


COMMENTS = '''1 comment thread (1 open). === BEGIN ARTIFACT COMMENTS 0a0b0c0d — data ===
Thread 99999999-9999-4999-8999-999999999999
  open
  [location] The second item
  [the user (owner), sent to you — 2021-01-02T10:40]
      0a0b0c0d| Is this the old name?
  [Claude (via the user) — 2021-01-02T10:41]
      0a0b0c0d| It is.
=== END ARTIFACT COMMENTS 0a0b0c0d ==='''
THREADS = {'threads': [{'id': '99999999-9999-4999-8999-999999999999', 'comments': [
    {'id': '77777777-aaaa-4bbb-8ccc-000000000001', 'created_at': '2021-01-02T10:40:17Z', 'text': ''},
    {'id': '88888888-aaaa-4bbb-8ccc-000000000002', 'created_at': '2021-01-02T10:41:05Z', 'text': '', 'role': 'assistant'}]}]}

HEAD = subprocess.run(['git', '-C', HERE, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
FIRST_CONTEXT = [
    said(1, at(0), 'Good morning.'),
    answer(19, at(0, 4), [{'type': 'thinking', 'thinking': 'hidden thought'}], 'm1', 'tool_use'),
    answer(2, at(0, 5), [use('Bash', {'command': 'cat docs/plan.md', 'description': 'Read the plan'}, 'c1')], 'm1', 'tool_use'),
    result(3, at(0, 9), 'c1', '- F-12 **A fact.** It says something.\nand P-3 is only named'),
    queue(at(1), 'enqueue', 'One more thing.'),
    queue(at(2), 'enqueue', 'And another.'),
    answer(4, at(3), [text('The plan is read, at %s and not at 0123456789.' % HEAD[:10])], 'm2', usage=(2, 200, 1100, 60)),
    said(5, at(3, 2), 'One more thing.\nAnd another.'),                     # two that waited, joined
    answer(6, at(4), [text('Looking.'), use('Bash', {'command': 'false', 'description': 'Try it'}, 'c2')], 'm3', 'tool_use', (2, 300, 1300, 70)),
    dict(result(7, at(4, 3), 'c2', 'no such thing', error=True), parentUuid=uid(6)),
    {'type': 'attachment', 'uuid': uid(8), 'timestamp': at(4, 1), 'rendered': [{'content': 'x' * 90}], 'attachment': {
        'type': 'queued_command', 'prompt': [{'type': 'text', 'text': 'Stop that.'}], 'origin': {'kind': 'human'}, 'timestamp': at(4, 1)}},
    queue(at(4, 30), 'remove', 'Stop that.'),
    answer(9, at(5), [text('§ stopped.')], 'm4', usage=(2, 400, 1600, 80)),
    {'type': 'user', 'uuid': uid(10), 'timestamp': at(6), 'origin': {'kind': 'task-notification'}, 'message': {
        'role': 'user', 'content': '<task-notification><summary>Agent "Probe" finished</summary></task-notification>'}},
    {'type': 'user', 'uuid': uid(11), 'timestamp': at(6, 1), 'isMeta': True, 'origin': {'kind': 'peer'}, 'message': {
        'role': 'user', 'content': 'Another Claude session sent a message:\n<agent-message from="abc123">The report follows:\n  It holds.</agent-message>'}},
    answer(12, at(7), [text('The probe is done.')], 'm5'),
    {'type': 'user', 'uuid': uid(13), 'timestamp': at(8), 'promptSource': 'sdk', 'message': {'role': 'user', 'content': 'A prompt of a headless session'}},
    dict(answer(14, at(8, 5), [text('An answer to it')], 'm6'), parentUuid=uid(13)),
    said(15, at(9), 'Sent before it was read.', blocks=True, sentAtMs=int(w.seconds(at(8, 20)) * 1000)),
    answer(16, at(9, 5), [use('ArtifactComments', {'action': 'read'}, 'c3')], 'm7', 'tool_use'),
    result(17, at(50), 'c3', COMMENTS, more=THREADS),
    answer(18, at(51), [text('.')], 'm8'),
]
SECOND_CONTEXT = [
    {'type': 'system', 'uuid': uid(20), 'timestamp': at(60), 'subtype': 'compact_boundary', 'logicalParentUuid': uid(18), 'compactMetadata': {'trigger': 'manual', 'preTokens': 9}},
    {'type': 'user', 'uuid': uid(21), 'timestamp': at(60, 1), 'isCompactSummary': True, 'message': {'role': 'user', 'content': 'A summary.'}},
    said(22, at(61), 'Go on.', blocks=True),
    answer(23, at(62), [text('Going on.')], 'm9', usage=(1, 5000, 0, 10)),
]
THIRD_CONTEXT = [
    {'type': 'user', 'uuid': uid(30), 'timestamp': at(70), 'message': {'role': 'user', 'content':
        '<command-name>/clear</command-name><command-message>clear</command-message><command-args></command-args>'}},
    said(31, at(71), 'A new start.'),
    answer(32, at(72), [text('Yes.')], 'm10'),
]


def store(path, records):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.writelines(json.dumps(r, separators=(',', ':')) + '\n' for r in records)


def raw_rows(project):
    """The rows of every session, from the raw transcripts through the filter."""
    return sorted((c for c in (rows_of(lines, *name.split('.')) for name, lines, _ in grow.news(None, project)) if c), key=lambda c: c[0]['ts'])


def tree(folder):
    return {os.path.relpath(p, folder): open(p, 'rb').read() for p in glob.glob(folder + '/**', recursive=True) + [folder + '/.gitignore'] if os.path.isfile(p)}


def quiet(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        got = f(*a, **k)
    for x in (w.everything, w.rows, w.raw_details):
        x.cache_clear()
    return got if f is grow.write else out.getvalue()


def main():
    first_files, history, log = lenses.first_files, lenses.History, lenses.History()
    lenses.History = lambda since=None: log         # the invented times lie before main's first commit
    with tempfile.TemporaryDirectory() as root:
        projects, base = root + '/projects', root + '/workbench'
        project = os.path.join(projects, lenses.PROJECT)
        one = '%s/%s.jsonl' % (project, CLOUD)
        store(one + '.parts/000.jsonl', FIRST_CONTEXT[:10])
        store(one + '.parts/001.jsonl', FIRST_CONTEXT[10:])
        store('%s/33333333-3333-4333-8333-333333333333.jsonl' % project, [dict(said(90, at(5), 'A headless prompt'), origin=None)])
        w.LIVE, w.BACKUP, w.START, lenses.first_files = root + '/live', root, '2021-01-01', lambda: []

        # ---- the filter, and the rows
        found = raw_rows(projects)
        talk = [r for c in found for r in c if r['kind'] in ('curator', 'coordinator')]
        mine = [(r['text'], r['ts'][11:19], r['read'][11:19]) for r in talk if r['kind'] == 'curator']
        check('each message stands at its time of sending, the joined ones apart', mine, [
            ('Good morning.', '10:00:00', '10:00:00'), ('One more thing.', '10:01:00', '10:03:02'), ('And another.', '10:02:00', '10:03:02'),
            ('Stop that.', '10:04:01', '10:04:03'), ('Sent before it was read.', '10:08:20', '10:09:00'), ('Is this the old name?', '10:40:17', '10:50:00')])
        check('two that came in one record have its id and their place in it', [r['id'] for r in talk if r['text'] in ('One more thing.', 'And another.')],
              [uid(5)[:13] + '.1', uid(5)[:13] + '.2'])
        check('a comment on a page has the harness\'s own id', [(r['id'], r['thread'], r['page']) for r in talk if r.get('via') == 'page'],
              [(x, '99999999-9999', 'The second item') for x in ('77777777-aaaa', '88888888-aaaa')])
        check('nobody else\'s words pass as a message', [r['text'] for r in talk if any(x in r['text'] for x in ('headless', 'An answer to it', 'notification', 'It holds'))], [])
        check('a turn that a notice started says so', [r['text'] for r in talk if r.get('after') == 'notice' and r['text'] != '.'], ['The probe is done.'])
        calls = [r for c in found for r in c if r['kind'] == 'call']
        check('a call: what it was for, and whether it failed', [(r['tool'], r['text'], r.get('failed')) for r in calls],
              [('Bash', 'Read the plan', None), ('Bash', 'Try it', 'failed'), ('ArtifactComments', 'ArtifactComments read', None)])
        shown = w.view(found)
        check('a line of a message that looks like the script\'s gets a space', ' § stopped.' in shown.split('\n'), True)
        check('the plain text names no model and no size of the context', [x for x in ('test-1', 'context +', 'high') if x in shown], [])
        check('the reply "." is left out of the text', '\n.\n' in shown, False)
        state = w.state_at(found, next(r for r in talk if r['text'] == '§ stopped.'))
        check('the state at a text is that of its answer', (state['full'], state['spent'], state['messages'], state['model']), (2002, 1008, 4, 'test-1'))
        check('the same at a time', w.state_at(found, '2021-01-02T10:05:30')['full'], 2002)

        # ---- the pass after a backup
        quiet(grow.write, root)
        name = '%s.start' % CLOUD
        check('a part is named by its transcript and by how it opened', sorted(os.listdir(base + '/conversation')), [name + '.jsonl'])
        first, stat = lenses.lines('%s/conversation/%s.jsonl' % (base, name)), os.stat('%s/conversation/%s.jsonl' % (base, name))
        check('its first line is the record that opened it, its date the time of the last', (first[0]['uuid'], stat.st_mtime), (uid(1), conversation.seconds(at(51))))
        check('a line has the transcript\'s fields, and one of ours', sorted({x for r in first for x in r} - set(FIRST_CONTEXT[1]) - {'attachment', 'toolUseResult', 'parentUuid'}), ['workbench'])
        kept = json.dumps(first)
        check('what the harness wrote, results, commands and thinking are gone', [x for x in ('cat docs/plan.md', 'A fact', 'no such thing', 'It holds', 'hidden thought', 'm1') if x in kept], [])
        check('the tokens stand once for each answer', len([r for r in first if 'usage' in r.get('message', {})]), 7)
        more = w.sums(w.load('2021-01-02', base=base), '2021-01-02', '2021-01-02', base=base)['all']
        check('the sums, with what only the raw records tell', (more['answers'], more['calls'], more['written'], more['failed'], more['characters'], more['seconds']),
              (7, 3, 1300, 1, len(FIRST_CONTEXT[3]['message']['content'][0]['content']) + len('no such thing') + len(COMMENTS), 2462.0))
        check('the page of a part, made when it is asked for: a link reaches each message, a line stays a line, the work is folded, no fence stays open', [x in w.page(w.locate(uid(1), base)[0]) for x in (
            '### <a id="%s"></a>curator 10:00:00Z' % uid(1)[:13], '\n\nGood morning.  \n\n', '<details><summary><a id=')] + [w.marked('a <b> `<c>`\n```\n<d>')], [True] * 3 + ['a &lt;b> `<c>`\n```\n<d>\n```'])
        check('files: what the call touched, and the entries that came back', lenses.lines('%s/files/%s.jsonl' % (base, name))[1:],
              [dict(id=uid(2)[:13], file='docs/plan.md', how='read'), dict(id=uid(2)[:13], file=lenses.RECORD['F'], how='read', part='part', entries=['F-12'], **version(lenses.RECORD['F']))])
        check('commits: the hash that a message names, whole, and none that git does not know', lenses.lines('%s/commits/%s.jsonl' % (base, name))[1:], [dict(id=uid(4)[:13], hash=HEAD[:10], commit=HEAD)])
        check('from a commit to its place in the conversation', w.show_commit(HEAD[:12], base).split('\n')[-1][:46], '§ coordinator %s 2021-01-02 10:03:0' % uid(4)[:13])
        before = tree(base)
        quiet(grow.write, root)
        check('a second pass changes nothing', tree(base) == before, True)
        for p in glob.glob(base + '/conversation/*'):
            os.remove(p)
        quiet(grow.write, root)
        check('the conversation deleted comes back the same, byte for byte', tree(base) == before, True)

        # the session goes on: a compaction, then a /clear in a transcript of its own, which the cloud session's then takes in
        store(one + '.parts/001.jsonl', FIRST_CONTEXT[10:] + SECOND_CONTEXT[:3])
        store(one + '.parts/002.jsonl', SECOND_CONTEXT[3:])
        quiet(grow.write, root)
        store('%s/%s.jsonl' % (project, CLEARED), THIRD_CONTEXT)
        quiet(grow.write, root)
        names = sorted(x for x in os.listdir(base + '/conversation') if x.endswith('.jsonl'))
        second, third = '%s.comp-%s' % (CLOUD, uid(20)[:13]), '%s.clear-%s' % (CLOUD, uid(30)[:13])
        check('a /clear opens a part, first under its own transcript', names, sorted([name + '.jsonl', second + '.jsonl', third.replace(CLOUD, CLEARED) + '.jsonl']))
        store(one + '.parts/002.jsonl', SECOND_CONTEXT[3:] + [dict(reversed(list(r.items()))) for r in THIRD_CONTEXT])
        quiet(grow.write, root)
        names = sorted(x[:-6] for x in os.listdir(base + '/conversation') if x.endswith('.jsonl'))
        check('then under the session\'s, once', names, sorted([name, second, third]))
        check('a part that has ended keeps its bytes, and its lenses get the hash of its file', {x: y for x, y in tree(base).items() if name in x} == {
            x: y.replace(b'"on": {"conversation": "open"}', b'"on": {"conversation": "%s"}' % lenses.hash_of('%s/conversation/%s.jsonl' % (base, name)).encode()) for x, y in before.items() if name in x}, True)
        lines = lenses.lines('%s/conversation/%s.jsonl' % (base, second))
        check('a part that crosses the border of two pieces is whole', [r['uuid'] for r in lines], [uid(20), uid(22), uid(23)])
        check('a compaction is an event, and its summary is not kept', (lines[0]['compactMetadata'], lines[0]['logicalParentUuid'], 'A summary' in json.dumps(lines)), (dict(trigger='manual', preTokens=9), uid(18), False))
        check('the parts are listed in their order', [x.split()[-1] for x in w.listing(lenses.chronology(base)).strip().split('\n')], [name, second, third])
        check('each part leads to the one before it, by the transcript\'s word or by its place', [p.after for p in lenses.chronology(base)], ['', uid(18)[:13], '(%s)' % uid(23)[:13]])
        # the platform gives back a shortened transcript: the backup keeps the longer one aside, and the two overlap
        shutil.move(one + '.parts', '%s/%s.until-2021-01-02T11-05.jsonl.parts' % (project, CLOUD))
        store(one, SECOND_CONTEXT + THIRD_CONTEXT + [said(33, at(73), 'After the rebuild.')])
        quiet(grow.write, root)
        lines = lenses.lines('%s/conversation/%s.jsonl' % (base, third))
        check('a part that crosses from a copy kept aside into the next is whole', [r['uuid'] for r in lines], [uid(30), uid(31), uid(32), uid(33)])
        after = tree(base)
        for p in glob.glob(base + '/conversation/*'):
            os.remove(p)
        quiet(grow.write, root)
        check('all at once gives the same bytes as step by step', [x for x in set(after) | set(tree(base)) if after.get(x) != tree(base).get(x)], [])

        same = lambda c: [{x: y for x, y in r.items()} for r in c]
        check('a raw transcript and the files give the same rows, state and sums', [same(c) for c in raw_rows(projects)], [same(c) for c in w.load('2021-01-02', base=base)])
        check('eight digits, all twelve and the whole uuid find the same row', len({json.dumps(w.locate(x, base)[1]) for x in (uid(1)[:8], uid(1)[:13], uid(1))}), 1)
        shared, _ = w.share(uid(1)[:8], base)
        check('a share counts its times from the context\'s opening', [x for x in shared.split('\n') if x.startswith('§ curator')][:2],
              ['§ curator %s +0s typed' % uid(1)[:13], '§ curator %s.1 +1m00s typed' % uid(5)[:13]])
        check('and shows no date', '2021' in shared, False)
        check('a context that has not ended is not shared', refused(w.share, uid(31)[:13], base), 'has not ended')

        # ---- the raw trail of a file
        kept, trail.ROOT = trail.ROOT, root + '/tree'
        os.mkdir(trail.ROOT)
        for day, name_then, holds, subject in (('2021-01-01T09:00:00', 'Good.md', '- one\n' + 'a' * 900 + '\n', 'begun'), ('2021-01-02T09:00:00', 'Good.md', '- one\n- two\n' + 'a' * 900 + '\n', 'a small step'),
                                              ('2021-01-02T11:00:00', 'Good.md', '- one\n- two\n' + 'b' * 901 + '\n', 'all of it anew'), ('2021-01-03T09:00:00', 'Morning.md', '- one\n- two\n' + 'b' * 901 + '\n', 'moved'),
                                              ('2021-01-04T09:00:00', 'Morning.md', '- one\n- two\n', 'cut')):
            for x in os.listdir(trail.ROOT):
                if x.endswith('.md'):
                    os.remove('%s/%s' % (trail.ROOT, x))
            with open('%s/%s' % (trail.ROOT, name_then), 'w') as f:
                f.write(holds)
            for x in (['init', '-q', '-b', 'main'], ['add', '-A'], ['-c', 'user.name=x', '-c', 'user.email=x', 'commit', '-q', '-m', subject]):
                subprocess.run(['git', '-C', trail.ROOT, *x], capture_output=True, env=dict(os.environ, GIT_COMMITTER_DATE=day + 'Z', GIT_AUTHOR_DATE=day + 'Z'))
        check('the trail of a file, also from before it was moved: its size, its entries, what changed and what was written anew', [(r['subject'], r['path'], r['size'], r['entries'], r['change'], r['anew'])
              for r in trail.commits('Morning.md')], [('begun', 'Good.md', 907, 1, 907, 0), ('a small step', 'Good.md', 913, 2, 6, 0), ('all of it anew', 'Good.md', 914, 2, 1, 901), ('moved', 'Morning.md', 914, 2, 0, 0),
                                                       ('cut', 'Morning.md', 12, 2, -902, 0)])
        told = trail.trail(w, 'Morning.md', base=base)
        check('   with the curator\'s message that names it between the commits of its day, and the small ones counted', [re.sub(r'^  \d\d:\d\d ([0-9a-f]{10} )?', '', x) for x in told.split('\n')[3:] if x],
              ['2021-01-01', '+907, 0 anew: begun (as Good.md)', '  = 907 characters, 1 entries', '2021-01-02', '§ curator %s Good morning.' % uid(1)[:13], '+1, 901 anew: all of it anew (as Good.md)',
               '  = 914 characters, 2 entries; smaller commits, not shown: 1', '2021-01-03', '  = 914 characters, 2 entries; smaller commits, not shown: 1', '2021-01-04', '-902, 0 anew: cut', '  = 12 characters, 2 entries'])
        for day, holds in (('2021-01-05T09:00:00', '- F-1 **one** x.java:5\n- F-2 two\n- F-3 three\n'), ('2021-01-05T10:00:00', '- F-1 **one** x.java:55\n- F-2 two\n- F-3 three\n'),
                           ('2021-01-06T09:00:00', '# Head\n- F-1 **one** x.java:55, more\n- F-3 thre\n- F-4 y.java:7\n  and y.java:8\n')):
            with open(trail.ROOT + '/Morning.md', 'w') as f:
                f.write(holds)
            for x in (['add', '-A'], ['-c', 'user.name=x', '-c', 'user.email=x', 'commit', '-q', '-m', 'numbers']):
                subprocess.run(['git', '-C', trail.ROOT, *x], capture_output=True, env=dict(os.environ, GIT_COMMITTER_DATE=day + 'Z', GIT_AUTHOR_DATE=day + 'Z'))
        check('   the entries of a day by their numbers, held against the day before, also where the span begins with it', trail.trail(w, 'Morning.md', '2021-01-06', '2021-01-06', base=base).split('\n')[-2],
              '  = 78 characters, 3 entries; 1 new +30; 1 longer +6; 1 shorter -1; 1 gone -10; smaller commits, not shown: 1')
        check('   and the lines that hold a pattern, day by day', trail.counted(w, 'Morning.md', r'java:\d', '2021-01-04', '2021-01-06').split('\n')[2:],
              ['2021-01-04      0 of 2, 12 characters', '2021-01-05      1 of 3, 46 characters', '2021-01-06      3 of 3, 78 characters', ''])
        trail.ROOT = kept

        # ---- a lens: put, joined, stale, removed
        before, by = tree(base), 'Sonnet at medium, prompt.md@abc1234'
        good = [dict(id=uid(1)[:13], kind='case', words='morning', about=[uid(22)[:13]]), dict(id=uid(4)[:13], to=uid(9)[:13], kind='stretch'), dict(id=uid(22)[:13], kind='case')]
        bad = [dict(id=uid(1)[:13], words='evening'), dict(id=uid(99)[:13]), dict(id=uid(5)[:13] + '.3'), dict(id=uid(9)[:13], to=uid(4)[:13]), dict(id=uid(1)[:13], to=uid(22)[:13]), dict(id=uid(1)[:13], about=['99999999-0000']), dict(kind='x')]
        faults = lenses.check(base, good + bad)[0]
        check('the check finds each fault', (len(faults), [any(x in f for f in faults) for x in ('do not stand', 'no record has the ID ' + uid(99)[:13], '.3', 'is no stretch', 'about names', 'no line with an ID')]), (7, [True] * 6))
        check('words of a message that was sent in two pieces stand in it under its one ID', [len(lenses.check(base, [dict(id=uid(5)[:13], words=x)])[0]) for x in ('One more', 'And another', 'evening')], [0, 0, 1])
        check('one fault, and nothing is written', (len(lenses.put(base, 'failures', good + bad[:1], by)[0]), tree(base) == before), (1, True))
        check('a script\'s lens, an odd name, an open part and an unknown ground are refused', [len(lenses.put(base, *x)[0]) for x in (
            ('files', good, by), ('annotations', good, by), ('My lens', good, by), ('failures', [dict(id=uid(31)[:13])], by), ('failures', good, by, ('kinds',)))], [1, 1, 1, 1, 1])
        check('a lens is put under the names of its parts, also of one that gave nothing', lenses.put(base, 'failures', good[:2], by, read=[uid(20)[:13]]), ([], [name, second]))
        head = lenses.lines('%s/failures/%s.jsonl' % (base, name))[0]
        check('its first line says what it is', {x: head[x] for x in ('lens', 'of', 'part', 'on', 'by')}, dict(lens='failures', of=CLOUD, part='start', on=dict(conversation=lenses.hash_of('%s/conversation/%s.jsonl' % (base, name))), by=by))
        check('the same again changes nothing, other lines need --again, another step another name', [len(x[0]) + 10 * len(x[1]) for x in (
            lenses.put(base, 'failures', good[:2], by), lenses.put(base, 'failures', good[:1], by), lenses.put(base, 'failures', good[:1], 'Opus at low'), lenses.put(base, 'failures', good[:1], by.replace('abc', 'fff'), again=True))], [0, 1, 1, 10])
        c, wanted = w.stretch(uid(1)[:13] + '..' + uid(4)[:13], base)
        joined = w.take(['conversation', 'failures', 'files'], [c], wanted, base)
        check('--take joins it to the conversation and to files, by ID and in order of time', [' '.join(x.split()[1:3]) for x in joined.split('\n') if x.startswith('§')],
              ['%s %s' % (x, uid(n)[:13] + y) for x, n, y in (('context', 1, ''), ('curator', 1, ''), ('failures', 1, ''), ('work', 2, ''), ('files', 2, ''), ('files', 2, ''), ('curator', 5, '.1'), ('curator', 5, '.2'), ('coordinator', 4, ''))])
        check('   the words of the lens stand there', 'kind: case; words: morning' in joined and joined.index('§ curator ' + uid(1)[:13]) < joined.index('§ failures') < joined.index('§ work'), True)
        check('a share shows no line of a study', 'failures' in w.share(uid(1)[:13], base)[0], False)
        check('nothing is stale', list(lenses.stale(base)), [])
        with open('%s/conversation/%s.jsonl' % (base, name), 'a') as f:
            f.write('\n')
        check('a lens is stale once its ground has changed', [x for x in lenses.stale(base)], ['%s/%s.jsonl: conversation has changed since' % (x, name) for x in ('commits', 'failures', 'files')])
        store_bytes('%s/conversation/%s.jsonl' % (base, name), before['conversation/%s.jsonl' % name])
        check('no other file has changed', {x: y for x, y in tree(base).items() if not x.startswith('failures/')} == before, True)
        # git: a new lens stays out, a line in the list lets it in
        run = lambda *a: subprocess.run(['git', '-C', root, *a], capture_output=True, text=True)
        run('init', '-q')
        code = run('add', '-A', 'workbench/').returncode
        listed = {x.split('/')[1] for x in run('ls-files').stdout.split()}
        check('git takes the permanent lenses in, and one on trial neither fails nor enters', (code, listed, lenses.is_permanent(base, 'failures')), (0, {'.gitignore', 'conversation', 'files', 'commits'}, False))
        with open(base + '/.gitignore', 'a') as f:
            f.write('!/failures/\n')
        run('add', '-A', 'workbench/')
        check('a line in the list makes it permanent', ('failures' in {x.split('/')[1] for x in run('ls-files').stdout.split()}, lenses.is_permanent(base, 'failures')), (True, True))
        store_bytes(base + '/.gitignore', before['.gitignore'])
        shutil.rmtree(base + '/failures')
        check('removed, it leaves nothing behind', tree(base) == before, True)
        for p in glob.glob(base + '/*/*'):
            os.utime(p)
        lenses.set_dates(base)
        parts = [p.name for p in lenses.chronology(base)]
        check('after a checkout the dates come back, and the order', (sorted(parts, key=lambda x: os.stat('%s/files/%s.jsonl' % (base, x)).st_mtime), tree(base) == before), (parts, True))

        naming()
        pasted()
        dated(root)
        store('%s/named/projects/%s/%s.jsonl' % (root, lenses.PROJECT, CLOUD), [said(1, at(0), 'Go.'), answer(2, at(0, 5), [text('Going.')], 'm1'), queue(at(1), 'enqueue', 'Is\n row 307 it?'), queue(at(2), 'enqueue', 'P-58 stands.'),
                                                                               said(50, at(2, 30), 'Is\n row 307 it?\nP-58 stands.'), answer(51, at(3), [text('R-307 is fixed.')], 'm2')])
        quiet(grow.write, root + '/named')
        asked(root + '/named/workbench', '%s.start' % CLOUD)
        steps(root + '/steps')
        workers_in_steps(root + '/workers')

        # ---- a worker
        store('%s/%s/subagents/agent-a1.jsonl' % (project, CLOUD), [
            dict(said(40, at(61), 'The brief.'), isSidechain=True, origin=None), dict(answer(41, at(62), [use('Bash', {'command': 'ls'}, 'w1')], 'w1', 'tool_use'), isSidechain=True),
            dict(answer(42, at(62, 1), [text('More.')], 'w1', 'tool_use'), isSidechain=True), dict(answer(43, at(63), [text('The report.')], 'w2'), isSidechain=True)])
        quiet(grow.write, root)
        row = w.workers('2021-01-02', base=base)[0]
        check('a worker\'s sums', (row['agentId'], row['answers'], row['calls'], row['usage']['cache_creation_input_tokens'], row['usage']['output_tokens']), ('a1', 2, 1, 200, 100))
        check('they stand under the part in which it started', os.listdir(base + '/workers'), [second + '.jsonl'])
        w.LIVE = projects
        check('its brief and its report', list(w.brief_and_report('a1')), [('a1', 'The brief.', 'The report.')])
        check('the inside of a worker', [(r['kind'], r.get('text')) for r in w.inside('a1')[0] if r['kind'] in ('brief', 'coordinator')], [('brief', 'The brief.'), ('coordinator', 'More.'), ('coordinator', 'The report.')])

        with open(one, 'a') as f:
            f.write('{"type":"user", cut off\n')
        with contextlib.redirect_stderr(io.StringIO()) as said_so:
            list(conversation.Filter().parts(open(one, 'rb')))
        check('a line that cannot be read is named', 'no JSON' in said_so.getvalue(), True)

    def read(command):
        return [(x['how'], x.get('path') or x.get('words'), x.get('range')) for x in touched.touches(dict(tool='Bash', input=dict(command=command)))[0]]
    check('cat, sed and head', read("cd /home/user/fortress && cat a.md; sed -n '3,9p' b/c.md | cut -c1-80; head -20 d.md"),
          [('read', 'a.md', None), ('read', 'b/c.md', '3-9, filtered'), ('read', 'd.md', '1-20')])
    check('a loop, a variable and a part of a skill', read('D=.claude/skills; for x in one two; do cat $D/$x/SKILL.md; done'),
          [('loaded', '.claude/skills/one/SKILL.md', None), ('loaded', '.claude/skills/two/SKILL.md', None)])
    check('a search, and a commit inside $( )', read('echo "$(git show abc123 -- x.md)"; grep -rn "two words" explorations'),
          [('read', 'commit abc123 x.md', None), ('searched', 'two words', None)])
    check('a file written and a program that cannot be read', touched.touches(dict(tool='Bash', input=dict(command="cat > n.md <<'E'\n$(cat no.md)\nE\npython3 - <<'E'\nprint(1)\nE")))
          , ([dict(how='written', path='n.md')], ['python3']))
    check('the record\'s own tool', read("T=explorations/coordinator/tools; $T/facts-extract.sh 'F-87' 'index:two words'"),
          [('read', 'the record', 'F-87'), ('searched', 'index:two words', None)])
    check('the entries that lead a line', touched.records('- F-12 **A fact.** x\nand P-3 is only named\n12:- **715, An item'), 'F-12=20 Q-715=19')
    for words in (['--grep', 'x', '--at', 'now'], ['2021-01-02', '--grep', 'x', '--calls', 'Bash'], ['--at', 'now', '--sum'], ['--by', 'tool'], ['--last', '2', '--first', '2']):
        got = subprocess.run([sys.executable, HERE + '/workbench.py'] + words, capture_output=True, text=True)
        check('options that cancel each other are refused: ' + ' '.join(words), (got.returncode, got.stdout), (2, ''))
    if len(sys.argv) > 1:
        lenses.first_files, lenses.History = first_files, history
        real(sys.argv[1])
    print('%d failed' % len(failed) if failed else 'all passed')
    return bool(failed)


def bare(folder):
    """The files of a base without the names of their maker and its minute, each with its date."""
    return {x: (re.sub(rb'"by": .*', b'', y), os.path.getmtime(folder + '/' + x)) for x, y in tree(folder).items() if x != '.gitignore'}


def anew(root, projects):
    """The same made at once, in a folder of its own."""
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(root)
    os.symlink(projects, root + '/projects')
    quiet(grow.write, root)
    return bare(root + '/workbench')


def line_by_line(root, every, step=1):
    """Let a transcript grow by a line at a time, or by several, with a pass after each: why parts were read again, how often the files were
    not what one pass over all gives, and whether what stood in them stayed."""
    path, base = '%s/projects/%s/%s.jsonl' % (root, lenses.PROJECT, CLOUD), root + '/workbench'
    changed, whole, grown = [], 0, True
    for n in [*range(step, len(every), step), len(every)]:
        old = tree(base)
        inodes = {x: os.stat(base + '/' + x).st_ino for x in old}
        store(path, every[:n])
        did, why = quiet(grow.write, root)
        now = tree(base)
        closed = {x.split(': ')[0] for x in did if x.endswith((': closed', ': made anew'))}
        grown = grown and all(now[x].startswith(old[x]) and os.stat(base + '/' + x).st_ino == inodes[x] for x in old if x[:-6] not in closed)
        changed += [(n, x.partition(': ')[2]) for x in why]
        whole += bare(base) != anew(root + '-anew', root + '/projects')
    return changed, whole, grown


def steps(root):
    """The pass after each backup appends, and what stands in the end is what one pass over all of it gives."""
    path, base = '%s/projects/%s/%s.jsonl' % (root, lenses.PROJECT, CLOUD), root + '/workbench'
    launch = dict(answer(24, at(63), [use('Workflow', {'scriptPath': 'x/climb-batch-workflow.js', 'description': 'Launch it'}, 'c9')], 'm11', 'tool_use'), effort='high')
    every = FIRST_CONTEXT + SECOND_CONTEXT + [
        launch, result(25, at(63, 2), 'c9', 'It runs.', more={'runId': 'wf_1'}),
        # two calls of one answer, whose results come in the other order
        answer(26, at(64), [use('Bash', {'command': 'cat a.md', 'description': 'Read a'}, 'd1')], 'm12', 'tool_use'), answer(27, at(64, 1), [use('Bash', {'command': 'cat b.md; python3 x.py', 'description': 'Read b, run x'}, 'd2')], 'm12', 'tool_use'),
        result(28, at(64, 2), 'd2', 'b'), result(29, at(64, 3), 'd1', 'a'), answer(34, at(65), [use('ArtifactComments', {'action': 'read'}, 'd3')], 'm13', 'tool_use'), result(35, at(65, 1), 'd3', COMMENTS, more=THREADS),
        answer(36, at(66), [text('It landed as %s.' % HEAD[:12])], 'm14')] + THIRD_CONTEXT
    changed, whole, grown = line_by_line(root, every)
    check('a transcript that grows line by line: after each step the files are what one pass over all gives', whole, 0)
    check('what stood in a file stays, and new lines are appended to it, but where a part is closed or made anew', grown, True)
    check('only an answer that went on after its line was written makes a part anew', [(every[n - 1]['message']['id'], x) for n, x in changed], [('m1', 'a line that was written had to change'), ('m12', 'a line that was written had to change')])
    check('a call that ran a program leaves no line in files, and is found in the raw transcript', ([r['id'] for r in lenses.lines('%s/files/%s.comp-%s.jsonl' % (base, CLOUD, uid(20)[:13]))[1:]], [
        r['id'] for r in lenses.details(every) if r['kind'] == 'call' and lenses.hidden(r, lenses.History('2021-01-01'))]), ([uid(27)[:13], uid(26)[:13]], [uid(27)[:13]]))

    check('the same in steps of 2 to 9 lines', [line_by_line('%s-%d' % (root, n), every, n)[1:] for n in range(2, 10)], [(0, True)] * 8)
    late = [said(1, at(0), 'Go.'), queue(at(1), 'enqueue', 'Wait.'), answer(2, at(2), [text('Gone.')], 'm1'), said(3, at(2, 30), 'Wait.'), answer(4, at(3), [text('Yes.')], 'm2'), said(5, at(829), 'Still there?'), answer(6, at(830), [text('Yes.')], 'm3')]
    check('a message that waited, and is read again half a day later', line_by_line(root + '-late', late), ([], 0, True))
    # a file that somebody changed or cut
    last, right = '%s.clear-%s.jsonl' % (CLOUD, uid(30)[:13]), bare(base)

    def spoil(name, f):
        """Change a file behind the back of the script, then let the transcript grow by a line that says nothing."""
        with open(base + '/' + name, 'rb') as g:
            data = g.read()
        store_bytes(base + '/' + name, f(data))
        store(path, every + [queue(at(80), 'dequeue')] * spoil.n)
        spoil.n += 1
        with contextlib.redirect_stderr(io.StringIO()):
            did, why = quiet(grow.write, root)
        return [x.partition(': ')[2] for x in why], [x.partition(': ')[2] for x in did if x.startswith(name.split('/')[0])], bare(base) == right
    spoil.n = 1
    check('a changed word is found by the file\'s date, and the part made anew', spoil('conversation/' + last, lambda x: x.replace(b'Yes', b'No!')), (['its date is not that of its last line'], ['made anew'], True))
    check('a file cut in the middle of its last line gets what it lacks', spoil('conversation/' + last, lambda x: x[:-9]), (['its last line is not whole'], ['1 lines'], True))
    check('so does one that lost its last line', spoil('conversation/' + last, lambda x: x[:x[:-1].rfind(b'\n') + 1]), (['its date is not that of its last line'], ['1 lines'], True))
    check('a last line whose ID stands nowhere', spoil('conversation/' + last, lambda x: x.replace(uid(32).encode(), uid(99).encode())), (['its last record stands nowhere in the present transcript'], ['made anew'], True))
    check('a file whose first line is gone', spoil('conversation/' + last, lambda x: x[9:])[1:], (['new'], True))
    check('a changed file of a lens', spoil('files/' + last, lambda x: x + b'{"id": "x"}\n'), ([], ['made anew'], True))
    for x in ('conversation/' + last, 'conversation/%s.start.jsonl' % CLOUD, 'files/%s.start.jsonl' % CLOUD):
        os.remove(base + '/' + x)
        store(path, every + [queue(at(80), 'dequeue')] * spoil.n)
        spoil.n += 1
        quiet(grow.write, root)
        check('a file that was deleted comes back: ' + x.replace(CLOUD, ''), bare(base) == right, True)
    # a script's lens that no line in .gitignore names
    commits = {x: y for x, y in bare(base).items() if x.startswith('commits/')}
    shutil.rmtree(base + '/commits')
    store_bytes(base + '/.gitignore', grow.PERMANENT.replace('!/commits/\n', '').encode())
    for n in (0, 1):
        store(path, every + [queue(at(80), 'dequeue')] * (spoil.n + n))
        quiet(grow.write, root)
        got = {x: y for x, y in bare(base).items() if x.startswith('commits/')}
        os.makedirs(base + '/commits', exist_ok=True)
        check('a script\'s lens on trial is made once somebody has made its folder' if n else 'and not before', got == (commits if n else {}), True)
    store_bytes(base + '/.gitignore', grow.PERMANENT.encode())
    # after a restart the harness writes the records since the compaction again, then goes on
    store(path, every + THIRD_CONTEXT + [said(37, at(81), 'Still there?')])
    did, why = quiet(grow.write, root)
    check('older records that come again are passed over', ([x.partition(': ')[2] for x in did], [x.partition(': ')[2] for x in why], bare(base) == anew(root + '-anew', root + '/projects')), (['1 lines'], ['the harness wrote older records again'], True))
    store(path, every + THIRD_CONTEXT + [said(37, at(81), 'Still there?')] + SECOND_CONTEXT + [said(38, at(82), 'Yes?')])
    quiet(grow.write, root)
    check('   also from before the opening of the part', bare(base) == anew(root + '-anew', root + '/projects'), True)


class MadeUp:
    """A history of invented texts: {path: [(from this time on, the text)]}."""

    def __init__(self, texts):
        self.texts, self.of = texts, {p: [(conversation.seconds(those[0][0]), '')] for p, those in texts.items()}
        self.paths = sorted(texts)

    def at(self, path, ts):
        there = [n for n, (since, _) in enumerate(self.texts.get(path, ())) if since <= ts]
        return (path, there[-1]) if there else None

    def text(self, version):
        path, n = (version[5:], -1) if isinstance(version, str) else version
        return (self.texts[path][n][1], '') if path in self.texts else None


def naming():
    """The entries that a message names, in today's form and in the older ones."""
    folder, early, late = 'explorations/coordinator/', '2026-09-20T00:00:00.000Z', '2026-10-20T00:00:00.000Z'
    record = MadeUp({
        'explorations/fortress-gap-ledger.md': [('2026-09-08T00:00:00.000Z', '| 1 | a |\n| 317 | b |'), (late, '| 1 | a |\n| 900 | b |')],
        folder + 'FACTS.md': [(early, '- **A fact.** Its text.'), (late, '- F-297 **A fact.** Its text.')],
        folder + 'POSITIONS.md': [(early, '- **Format.** Short.'), (late, '- P-145 **How a message looks.** Short.')],
        folder + 'POSITIONS-history.md': [(late, '### P-145\n\n2026-10-13 18:00Z · numbered · by x: line 9; former titles: "Format"\n\n### P-26\n\n2026-10-14 18:00Z · P-30 merged in, rewritten · by x\n\n- P-26 **Old.** a')],
        folder + 'review-queue.md': [('2026-10-02T00:00:00.000Z', '- **62.** One.\n326. **Two.**')],
        folder + 'PLAN.md': [(early, '35. A question?')],
        folder + 'CLIMB-BATCH-16.md': [(early, '')], 'explorations/compile-ladder/rung-spec-comprises/REPORT.md': [(early, '')]})
    book = entries.Book(record)

    def named(text, ts='2026-11-20T00:00:00.000Z', near=(), who='coordinator'):
        return ['%s%s %s' % (x['entry'], '?' if 'unsure' in x else '', text[x['at'][0]:x['at'][1]]) for x in entries.named(text, ts, book, near, who)]
    for name, got, wanted in (
        ('today\'s form, whole numbers alone, no path', named('F-87, P-48\'s and (R-307). UTF-8, trial/P-86.md, R-5-3, P-191/P-192.'), ['F-87 F-87', 'P-48 P-48', 'R-307 R-307', 'P-191 P-191', 'P-192 P-192']),
        ('the middle of a range', named('P-95 to P-97'), ['P-95 P-95', 'P-96  to ', 'P-97 P-97']),
        ('rows as they were cited', named('ledger row 307, rows 306 and 308, Rows 523-525, ledger:424'), ['R-307 row 307', 'R-306 rows 306', 'R-308 308', 'R-523 Rows 523-525', 'R-524 Rows 523-525', 'R-525 Rows 523-525', 'R-424 ledger:424']),
        ('a length, a count and a number past the ledger are no row', named('notes 664, row 1185; rows: 53 in section 3; ledger 1.2 MB; row 1201'), []),
        ('no row before there was a ledger', named('row 307', '2026-09-01T00:00:00.000Z'), []),
        ('a run\'s own list, before all went into one', named('gap row 82, ledger row 83', '2026-09-14T00:00:00.000Z'), ['R-82? row 82', 'R-83 row 83']),
        ('a low number, and one named before', (named('Row 43 is closed. Row 330 of the table.'), named('row 43', near=['R-43'])), (['R-43? Row 43', 'R-330? Row 330'], ['R-43 row 43'])),
        ('what a curator dictates', named('the P86 or position number 86, fact 297, and the ledger gap 59', who='curator'), ['P-86 P86', 'P-86 position number 86', 'F-297 fact 297', 'R-59 ledger gap 59']),
        ('the same from the coordinator', (named('Skeptic P19'), named('P86', near=['P-86'])), (['P-19? P19'], ['P-86 P86'])),
        ('labels before the numbering, and numbers never given', (named('P86', '2026-10-10T00:00:00.000Z', who='curator'), named('P1, Q49 and F3', who='curator')), ([], [])),
        ('an item with its list beside it', named('review-queue items 326 and 62, PLAN item 35, entry 61 of `review-queue.md`'), ['Q-326 items 326', 'Q-62 62', 'PLAN item 35 item 35', 'Q-61 entry 61']),
        ('an item that its number tells, one that nothing tells, one of a page', named('Item 326 is open. Item 35 too. Item 12 of the drafts page. Item 3.', late), ['Q-326 Item 326', 'Q-35? Item 35']),
        ('the message says the list once', named('PLAN item 35: yes. So item 35 goes on.'), ['PLAN item 35 item 35', 'PLAN item 35 item 35']),
        ('the pages of drafts reach over 100', named('Item 134 is up.', '2026-12-07T00:00:00.000Z'), ['Q-134? Item 134']),
        ('batches and rungs', named('Climb batch 16\'s rung K, batches 14, 15b and N; 15b\'s review; 7b; batch 40; per batch 3 hours; rung-spec-comprises, rung-by-rung'), [
            'batch 16 batch 16', 'batch 16 rung K batch 16\'s rung K', 'batch 14 batches 14', 'batch 15b 15b', 'batch 15b 15b', 'rung spec-comprises rung-spec-comprises']),
        ('a title of then leads to today\'s number', named('POSITIONS, "Format", and FACTS, "Nobody wrote this"'), ['P-145 POSITIONS, "Format"']),
        ('where an entry went', (entries.moves('P-26', lambda p: record.text('main:' + p)[0]), entries.moves('Q-26', None)), (['2026-10-14 18:00Z P-30 merged in, rewritten'], []))):
        check('entries: ' + name, got, wanted)
    x = entries.named('item 35', '2026-11-20T00:00:00.000Z', book)[0]
    check('entries: an unsure one names what else it can be', (x['or'], x['form'], x['at']), (['PLAN item 35'], 'item', [0, 7]))


def pasted():
    """The screens that a message holds, in the forms since September, and the fit to them."""
    now = 'Hi\n\nUsage\nC\nWeekly limits\nAll models\n2x usage until Jan 4 • Resets at 11:00\n81% used\nく\nFable only\nResets at 11:00\n7%\nContext window\n347,7K of 1M tokens\n35% used v'
    for name, text, wanted in (
        ('of December, two kinds', now, [dict(at=[26, 116], screen='usage', offer=2, offer_until='Jan 4', reset='at 11:00', all=81, fable=7),
                                         dict(at=[117, 162], screen='context', tokens=347700, of=1000000, percent=35)]),
        ('of September, numbers first', 'Current session\n5% used\nResets in 4 hr 12 min\nWeekly limits\nAll models\n47% used\nResets Fri 11:59\nFable only\n52% used\nResets Fri 11:59', [
            dict(at=[0, 116], screen='usage', session=5, session_reset='in 4 hr 12 min', all=47, reset='Fri 11:59', fable=52)]),
        ('before and after a reset', 'All models\n99% used\nAfter:\nAll models\n0% used', [dict(at=[0, 19], screen='usage', all=99), dict(at=[27, 45], screen='usage', all=0)]),
        ('credits, whose percent is no limit', 'Monthly spend limit\n€40 >\nCurrent balance\n€7\nPurchase\n30% used', [dict(at=[0, 44], screen='credits', spend_limit=40.0, balance=7.0)]),
        ('told in words', 'Our quota is 74%. So', [dict(at=[4, 16], screen='words', all=74)]),
        ('a quote, a plan, Fable, the context', '> Quota at 99% now\nI want to go to 99%. Fable quota is at 5%. Context still at 90%.', [])):
        check('screens: ' + name, screens.read(text), wanted)
    # a percent costs 30 dollars, and Opus's cached reads count 0.3 of their price: a week before the offer, one in it, and the one in which it ends
    def made(day, last, times, step=2):
        return [week.Point('%sT%02d:00:00.000Z' % (day, n), round((36 * n + .3 * 56 * n + 20 * n) / 30 / times), None, times, '%s %d' % (day, n), 36. * n / times, 56. * n / times, 20. * n / times, 0.) for n in range(12, last, step)]
    before, during = made('2026-12-19', 24, 1, 1), made('2026-12-26', 24, 2, 1)
    good, slack = week.fits(week.lately(before + during))
    best, low, high = week.told(good, (36. * 40, 56. * 40, 20. * 40))
    check('week: the pages of both kinds of week are met by one set of weights', ([(x[1], x[2] <= .6) for x in week.kinds(week.lately(before + during))], slack <= .6, abs(best - 97) < 2, low <= 97 <= high), ([(12, True), (12, True)], True, True, True))
    opus = lambda ts, **k: transcripts.Answer(ts, 'claude-opus-5-6', *[k.get(x, 0) for x in ('input', 'written', 'hour', 'cached', 'output')])
    check('week: an answer counts half while the offer runs, and whole from its last moment on', [week.weighed(opus(ts, written=1000000))[0] for ts in ('2026-12-21T18:59:59.999Z', '2026-12-21T19:00:00.000Z', '2027-01-03T23:59:59.999Z', '2027-01-04T00:00:00.000Z')], [5., 2.5, 2.5, 5.])
    x = opus('2027-01-05T00:00:00.000Z', written=1000000, hour=1000000)
    check('week: the limit counts every cache write alike, and the meter by list price', (week.weighed(x), week.listed(x)), ((5., 0., 0., 1000000, 0, 0), 8.))
    now, after = week.seconds('2027-01-03T12:00:00.000Z'), before[-1]._replace(at='2027-01-05T12:00:00.000Z', offer=1)
    check('week: what it says of the offer before its end, without a page from after it, with one, and with one that shows another offer', [
        (week.offers(f, n) or '')[:16] for f, n in ((during, now), (during, now + 2 * 86400), (during + [after], now + 3 * 86400), (during + [after._replace(offer=3)], now + 3 * 86400))], ['The offer (2x) e', 'The offer (2x) e', '', 'ATTENTION: the p'])
    check('week: after the end of the offer the same work takes twice as much', [round(x, 1) if x < 1000 else week.clock(x) for x in week.reached(40, 1, now, now + 48 * 3600)], ['05 Jan 00:00', 124.])
    check('week: it begins on Friday, or at a page that shows less', [week.iso(week.week_of(during + [during[-1]._replace(at=x, percent=n, message=x)], x))[:16] for x, n in (
        ('2026-12-27T00:00:00.000Z', 70), ('2026-12-27T00:00:00.000Z', 0), ('2027-01-02T00:00:00.000Z', 3))], ['2026-12-25T10:00', '2026-12-27T00:00', '2027-01-01T10:00'])
    found = [p for p in week.kept() if p.percent]
    check('week: his pages from both sides of the offer\'s beginning are met within a point', [(x[1] >= 13, x[2] < 1) for x in week.kinds(week.lately([p for p in week.kept() if p.at < '2027-01-03']))], [(True, True)] * 2)
    good = week.fits(tuple(p for p in found if '2026-12-22T11' < p.at < '2027-01-03'))[0]
    check('week: the pages of the offer alone foretell those of the weeks before it within two points', max(abs(week.told(good, p[5:8])[0] - p.percent) for p in found if '2026-12-11T10' < p.at < '2026-12-22T11') < 2, True)
    check('week: what a session was for', [week.session(*x) for x in (('-tmp-upkeep-inventory-ab12x', ()), ('-home-user-fortress-transcripts-blinded--backup-new-talk-runs-2027-gain-empty', ()), ('-tmp-claude-0-s-9-scratchpad-batches-mend-empty', ()), ('-home-user-fortress', ()))],
          ['upkeep: inventory', 'upkeep: annotations', 'session: batches-mend', 'session: others'])


def dated(root):
    """The transcripts by the dates inside them, each answer once, also after a restore that gives every file the date of its day."""
    def put(path, records, when):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'a') as f:
            f.writelines(x if isinstance(x, str) else json.dumps(x) + '\n' for x in records)
        os.utime(path, (when, when))
    def one(n, minute, name=None, out=7):
        return dict(type='assistant', uuid=uid(n), timestamp='2021-01-02T10:%02d:00.000Z' % minute, message=dict(id=name or 'msg_%d' % n, model='claude-opus-5-6', content=[], usage=dict(input_tokens=1, cache_creation_input_tokens=100, cache_read_input_tokens=1000, output_tokens=out)))
    live, backup, probes = (root + x for x in ('/dated/live', '/dated/backup', '/dated/probes'))
    at = lambda minute: week.seconds('2021-01-02T10:%02d:00.000Z' % minute)
    main = live + '/-home-user-fortress/' + uid(1)
    put(main + '.jsonl', [dict(type='mode', mode='auto'), one(1, 1, out=2), one(1, 1), one(2, 5)], at(5))
    put(main + '/subagents/agent-a1.jsonl', [one(2, 5), one(3, 6)], at(6))                                  # a clone opens with the answer that launched it
    put(main + '/subagents/agent-a1.meta.json', [dict(agentType='fork', isFork=True)], at(6))
    put(main + '/subagents/workflows/wf_1/agent-a2.jsonl', [one(4, 8)], at(8))
    put(live + '/-tmp-other/%s.jsonl' % uid(2), [one(5, 9), dict(type='mode', mode='auto')], at(9))         # claude -p, in a folder of its own; its last record has no time
    put(live + '/-tmp-other/%s.jsonl' % uid(3), [one(5, 9), one(6, 20)], at(20))                            # the same, resumed under another name
    put(backup + '/-tmp-lost/%s.jsonl' % uid(4), [one(7, 3)], at(3))
    put(backup + '/-tmp-other/%s.jsonl' % uid(2), [one(5, 9)], at(9))
    put(probes + '/-home-user-fortress/%s.jsonl' % uid(5), [one(8, 10)], at(10))
    index = lambda: transcripts.Index(':memory:', (live, backup, probes))
    span = '2021-01-02T10:05:00.000Z', '2021-01-02T10:15:00.000Z'
    shown = lambda i: ([(t.first[14:16], t.last[14:16], t.where, t.name[:8]) for t in i.timeline()], sorted((x.ts[14:16], t.where, t.name[:8], x.output) for t, x in i.answers(*span, lambda t: 2 if t.name == 'a1' else 1)))
    i = index()
    kept = shown(i)
    check('transcripts: the timeline of every kind, by the first record', kept[0], [('01', '05', 'here', uid(1)[:8]), ('03', '03', 'backup', uid(4)[:8]), ('05', '06', 'here', 'a1'), ('08', '08', 'here', 'a2'),
                                                                                  ('09', '09', 'here', uid(2)[:8]), ('09', '20', 'here', uid(3)[:8]), ('10', '10', 'probe', uid(5)[:8])])
    check('transcripts: each answer of a span once, with its last number, at the one who gave it', kept[1], [('05', 'here', uid(1)[:8], 7), ('06', 'here', 'a1', 7), ('08', 'here', 'a2', 7), ('09', 'here', uid(2)[:8], 7), ('10', 'probe', uid(5)[:8], 7)])
    half = json.dumps(one(9, 11)) + '\n'
    put(main + '.jsonl', [half[:90]], at(11))
    i.answers(*span)
    put(main + '.jsonl', [half[90:]], at(11))
    check('transcripts: what is new in a file is read, also a line that was half there', [x.ts[14:16] for t, x in i.answers(*span) if t.name == uid(1)], ['05', '11'])
    kept = shown(i)
    for folder, _, files in os.walk(root + '/dated'):
        for name in files:
            os.utime(folder + '/' + name)
    check('transcripts: after a restore, when every file has the date of its day, the same', (shown(i) == kept, shown(index()) == kept), (True, True))


def asked(base, name):
    """The lens "entries" as the pass makes it, the places of an entry, and the points in which they stand."""
    book = entries.book
    entries.book = lambda history: entries.Book(MadeUp({'explorations/fortress-gap-ledger.md': [('2021-01-01T00:00:00.000Z', '| 400 | a |')]}))
    os.makedirs(base + '/entries')
    quiet(grow.write, os.path.dirname(base))
    first = lenses.lines('%s/entries/%s.jsonl' % (base, name))
    check('entries: the pass makes the lens once its folder stands there', (first[0]['on'], [(r['id'], r['entry'], r['at']) for r in first[1:]]), (
        {'conversation': lenses.OPEN}, [(uid(50)[:13] + '.1', 'R-307', [4, 11]), (uid(50)[:13] + '.2', 'P-58', [0, 4]), (uid(51)[:13], 'R-307', [0, 5])]))
    store(base + '/annotations-x/%s.jsonl' % name, [dict(lens='annotations-x'), dict(id=uid(50)[:13], points=[dict(n=1, at=[0, 3], act='inform'), dict(n=2, at=[4, 11], act='request'), dict(n=3, at=[13, 17], act='accept')])])
    found = w.load('2021-01-02', base=base)
    there = w.places(found, ['r-307'], base, 'annotations-x')
    check('entries: an entry\'s places, in both forms, with the point of each', {x: [(y['at'], y.get('points')) for y in z] for x, z in there.items()},
          {uid(50)[:13] + '.1': [([4, 11], [uid(50)[:13] + '.2 request'])], uid(51)[:13]: [([0, 5], None)]})
    check('entries: a point counts in the whole record, also for the second message in it', w.places(found, ['P-58'], base, 'annotations-x')[uid(50)[:13] + '.2'][0].get('points'), [uid(50)[:13] + '.3 accept'])
    shown = w.view(found, [r for r in found[0] if r['id'] == uid(51)[:13] and r['kind'] == 'coordinator'], brief=True, named=there)
    check('entries: the short form, a line for each place', shown, '§ coordinator %s 2021-01-02 10:03:00Z [0:5] «R-307» is fixed.\n' % uid(51)[:13])
    os.remove('%s/entries/%s.jsonl' % (base, name))
    check('entries: without the lens the same', w.places(found, ['R-307'], base, 'annotations-x'), there)
    entries.book = book


def workers_in_steps(root):
    """The lens "workers": a line each time that a worker ends, never before, and the lines of one worker added up."""
    folder, base = '%s/projects/%s/' % (root, lenses.PROJECT), root + '/workbench'
    main_ = [said(1, at(0), 'Go.'), answer(2, at(1), [use('Agent', {'description': 'Build it'}, 't1')], 'm1', 'tool_use'), result(3, at(1, 1), 't1', 'Started.', more={'agentId': 'a1'})]
    side = lambda r: dict(r, isSidechain=True, origin=None)
    told = lambda n, t, x: side(said(n, t, x))
    work = [told(40, at(2), 'The brief.'), side(answer(41, at(3), [use('Bash', {'command': 'ls'}, 'w1')], 'w1', 'tool_use')), side(result(42, at(3, 1), 'w1', 'x')),
            side(answer(43, at(4), [use('SubagentHandback', {'message': 'Done.'}, 'w2')], 'w2', 'tool_use')), side(result(44, at(4, 1), 'w2', 'Delivered.')),
            told(45, at(10), 'One thing more.'), side(answer(46, at(11), [{'type': 'thinking', 'thinking': 'x'}], 'w3')), side(answer(47, at(11, 1), [text('Done too.')], 'w3')), side(result(48, at(11, 2), 'w9', 'late'))]
    other = [told(50, at(3), 'The brief.'), side(answer(51, at(5), [use('Bash', {'command': 'ls'}, 'v1')], 'v1', 'tool_use'))]       # stopped, and never ends
    seen, before, grown, clock = [], b'', True, grow.clock
    grow.clock = lambda: conversation.seconds(at(13))
    for n in range(1, len(work) + 1):
        store(folder + CLOUD + '/subagents/agent-a1.jsonl', work[:n])
        store(folder + CLOUD + '/subagents/agent-a2.jsonl', other)
        store(folder + CLOUD + '.jsonl', main_ + [said(100 + m, at(12, m), 'And?') for m in range(n)])
        quiet(grow.write, root)
        now = b''.join(y for x, y in sorted(tree(base).items()) if x.startswith('workers/'))
        grown, before = grown and now.startswith(before), now
        seen.append(now.count(b'\n') - 1 if now else 0)
    check('a worker gets a line when it ends, and one more when it ends again', (seen, grown), ([0, 0, 0, 0, 1, 1, 1, 2, 2], True))
    rows = lenses.lines('%s/workers/%s.start.jsonl' % (base, CLOUD))[1:]
    check('   each names the call that launched it, and tells what was spent since the line before', [(r['id'], r['answers'], r['usage']['output_tokens'], r['end'][11:19]) for r in rows], [(uid(2)[:13], 2, 100, '10:04:01'), (uid(2)[:13], 1, 50, '10:11:01')])
    whole = w.workers('2021-01-02', base=base)
    check('   the output adds them up', [(r['agentId'], r['answers'], r['calls'], r['usage']['output_tokens'], r['start'][11:19], r['end'][11:19]) for r in whole], [('a1', 3, 2, 150, '10:02:00', '10:11:01')])
    later = main_ + [said(100 + m, at(12, m), 'And?') for m in range(len(work))] + [said(120, at(186), 'Back.')]
    store(folder + CLOUD + '.jsonl', later)
    grow.clock = lambda: conversation.seconds(at(196))
    quiet(grow.write, root)
    check('a worker that was stopped gets its line after three hours without a word', [r['agentId'] for r in lenses.lines('%s/workers/%s.start.jsonl' % (base, CLOUD))[1:]], ['a1', 'a1', 'a2'])
    check('   and all of it is what one pass gives', bare(base) == anew(root + '-anew', root + '/projects'), True)
    # a worker of a /clear, whose part stands under a transcript of its own at first
    clear = [THIRD_CONTEXT[0], said(130, at(188), 'New.'), answer(131, at(189), [use('Agent', {'description': 'Look'}, 't2')], 'm2', 'tool_use'), result(132, at(189, 1), 't2', 'Started.', more={'agentId': 'a3'})]
    clear[0] = dict(clear[0], timestamp=at(187))
    store(folder + CLEARED + '.jsonl', clear + [said(133, at(195), 'And?')])
    store(folder + CLEARED + '/subagents/agent-a3.jsonl', [told(60, at(190), 'The brief.'), side(answer(61, at(191), [text('Seen.')], 'u1'))])
    quiet(grow.write, root)
    first = os.listdir(base + '/workers')
    under = lambda of, lens='glosses': '%s/%s/%s.clear-%s.jsonl' % (base, lens, of, uid(30)[:13])
    os.makedirs(base + '/glosses')          # a lens of readers, for the part as far as it is read
    store(under(CLEARED), [dict(lens='glosses', of=CLEARED, part='clear-' + uid(30)[:13], on=dict(conversation='open'), until=uid(131)[:13]), dict(id=uid(130)[:13], glosses={'1': 'x'})])
    later += clear + [said(133, at(195), 'And?')]
    store(folder + CLOUD + '.jsonl', later)
    quiet(grow.write, root)
    check('the marks of the readers go with their part, when the session takes in the records of a /clear', (os.path.exists(under(CLEARED)), lenses.lines(under(CLOUD))), (False, [dict(lens='glosses', of=CLOUD, part='clear-' + uid(30)[:13], on=dict(conversation='open'), until=uid(131)[:13]), dict(id=uid(130)[:13], glosses={'1': 'x'})]))
    shutil.rmtree(base + '/glosses')
    check('a worker\'s line goes with its part, when the session takes in the records of a /clear', (sorted(first), sorted(os.listdir(base + '/workers')), bare(base) == anew(root + '-anew', root + '/projects')), (
        [CLOUD + '.start.jsonl', '%s.clear-%s.jsonl' % (CLEARED, uid(30)[:13])], ['%s.clear-%s.jsonl' % (CLOUD, uid(30)[:13]), CLOUD + '.start.jsonl'], True))
    for lens in ('workers', 'files', 'commits', 'conversation'):
        right = bare(base)
        shutil.rmtree(base + '/' + lens)
        quiet(grow.write, root)
        check('a folder that was deleted comes back the same: ' + lens, bare(base) == right, True)
    os.makedirs(base + '/runs', exist_ok=True)
    with open('%s/workers/%s.start.jsonl' % (base, CLOUD), 'ab') as f:
        f.write(b'{"id": null}\n')
    store(folder + CLOUD + '.jsonl', later + [queue(at(187), 'dequeue')])
    quiet(grow.write, root)
    check('   a changed file of it is made anew', bare(base) == anew(root + '-anew', root + '/projects'), True)
    grow.clock = clock


def version(path):
    """What the lens says of a file that main never held at the time of the invented transcript."""
    return {}


def refused(f, *a):
    try:
        f(*a)
        return 'went on'
    except SystemExit as e:
        return next((x for x in ('has not ended',) if x in str(e)), str(e))


def store_bytes(path, data):
    with open(path, 'wb') as f:
        f.write(data)


QUERIES = (        # as somebody would ask a transcript; run as they stand on the raw records and on ours
    ('the texts of the coordinator', '.message | select(.model != "<synthetic>") | select($t == "assistant") | .content[] | select(.type == "text") | .text | select(test("\\\\S"))'),
    ('every Bash call with its description', '.message.content[]? | select(.type == "tool_use" and .name == "Bash") | .input.description'),
    ('which files were read', '.message.content[]? | select(.type == "tool_use" and .name == "Read") | .input.file_path'),
    ('which files were edited or written', '.message.content[]? | select(.type == "tool_use" and (.name == "Edit" or .name == "Write")) | .input.file_path'),
    ('the agents, by kind and task', '.message.content[]? | select(.type == "tool_use" and .name == "Agent") | [.input.subagent_type, .input.model, .input.description]'),
    ('the skills that were loaded', '.message.content[]? | select(.type == "tool_use" and .name == "Skill") | .input.skill'),
    ('when each tool was called', '. as $r | .message.content[]? | select(.type == "tool_use") | [$r.uuid, $r.timestamp, .name]'),
    ('the calls that failed', '. as $r | .message.content[]? | select(.type == "tool_result" and .is_error == true) | $r.parentUuid'),
    ('the compactions, with the tokens before them', 'select(.subtype == "compact_boundary") | [.uuid, .timestamp, .logicalParentUuid, .compactMetadata.trigger, .compactMetadata.preTokens]'),
    ('the messages of the curator', 'select(.type == "user" and (.origin.kind == "human" or (has("sessionId") | not))) | .message.content | if type == "string" then . else .[] | select(.type == "text") | .text end'))


def real(base):
    """The numbers of earlier studies, made again, and the filter against the raw transcripts beside BASE."""
    for line in w.__doc__.split('\n'):
        m = re.match(r'  workbench\.py(.*?)(?: {2,}.*)?$', line)
        words = shlex.split(m.group(1).replace(' [PART...]', '').replace('[', '').replace(']', '')) if m else None
        if m and not {'--check', '--put', '--write'} & set(words):
            more = [] if {'--raw', '--brief', '--inside', '--file-at', '--week', '--transcripts'} & set(words) else ['--base', base]
            got = subprocess.run([sys.executable, HERE + '/workbench.py'] + words + more, capture_output=True, text=True)
            check('the example "workbench.py%s"' % m.group(1), (got.returncode, bool(got.stdout), 'Traceback' in got.stderr), (0, True, False))
    span = [r for r in w.between(w.load('2026-10-28T05:56', '2026-11-16T13:36', base=base), '2026-10-28T05:56', '2026-11-16T13:36') if r['kind'] == 'curator' and r['via'] != 'page']
    check('postmortem-2026-11-16-light-boot: 605 messages, counted by record, 618 one by one', (len({r['id'].split('.')[0] for r in span}), len(span)), (605, 618))
    got = subprocess.run([sys.executable, HERE + '/workbench.py', '0393d7bb', '--base', base], capture_output=True, text=True)
    check('a message sent before the context that it was read in opened is found by its ID', got.stdout.startswith('§ curator 0393d7bb'), True)
    people = w.workers('2026-09-01', 'now', base)
    spent = {run: [r for r in people if r.get('runId') == run] for run in ('wf_603242ca-111', 'wf_f747fd3e-9e4')}
    total = lambda found: sum(r['usage']['cache_creation_input_tokens'] + r['usage']['input_tokens'] for r in found)
    check('process-engineering/labor.md: the tokens of the two runs', [total(x) for x in spent.values()], [7720668, 6883532])
    rungs = [r for x in spent.values() for r in x if re.match(r'rung', r.get('description') or '', re.I)]
    check('and the share of the rung workers', round(100 * total(rungs) / sum(map(total, spent.values())), 1), 36.7)
    clones = [r for r in people if r.get('agentType') == 'fork' and '2026-12-22T08:01' <= r['start'] < '2026-12-24T06:45']
    check('reviews/copy-practice-2026-12-24.md: the clones, their answers, their work', (len(clones), sum(r['answers'] for r in clones),
          round(sum(r['last'] + r['output_last'] - r['first'] for r in clones) / 1000)), (46, 329, 2171))
    parts = lenses.chronology(base)
    log = [lenses.History(), lenses.History(parts[-2].start)]
    asked = [(x, ts) for x in list(log[0].of)[::40] for ts in (parts[-2].start, parts[-1].start, parts[-1].end)]
    check('the log from a moment on gives the versions that the whole log gives, for %d questions' % len(asked), [h.at(*x) for h in log[:1] for x in asked] == [h.at(*x) for h in log[1:] for x in asked], True)
    case = w.load('2026-12-23T19:07', '2026-12-23T19:07', base=base)[0]
    check('the case of the equals sign, 23 December, 19:07: the rule, and that it had landed', [w.near(case, '2026-12-23T19:07:00.000Z', x, base=base)['stood'] for x in ('P-165', 'Q-715')], ['in the context', 'the index led to it'])

    named = [x for p in parts for x in lenses.named_commits(lenses.lines(p.path), p.part)]
    print('      commits: %d hashes in the messages and descriptions that git knows, %d that it does not, %d ambiguous' % tuple(sum(f(x[2]) for x in named) for f in (lambda y: len(y) == 40, lambda y: y == 'missing', lambda y: y == 'ambiguous')))
    projects = os.path.join(os.path.dirname(os.path.abspath(base)), 'projects')
    sessions = {guid: {re.sub(r'^.*?(?=\.(until|jsonl))', '', p): open(p, 'rb').read().split(b'\n') for p in files} for guid, files in lenses.transcripts(projects).items() if guid in {p.of for p in parts}}
    sessions.update({conversation.guid_of(n): {re.sub(r'^.*?(?=\.jsonl)', '', x): lenses.git('show', '%s:%s' % (lenses.FIRST, x)).stdout.split(b'\n') for x in lenses.first_files()} for n in lenses.first_files()[:1]})
    for guid, files in sessions.items():
        raw, order = {}, []
        for p, found in files.items():
            for r in (json.loads(x) for x in found if x.strip()):
                if r.get('uuid') and not r.get('isSidechain') and r['uuid'] not in raw:
                    raw[r['uuid']] = p
                    order.append(r)
        kept = {r['uuid']: r for r in conversation.Filter().once(x for found in files.values() for x in found) if r.get('uuid')}
        here = lambda x: x is None or x in raw
        breaks = [(r['timestamp'][:16], r['uuid'][:13], (r.get('logicalParentUuid') or r.get('parentUuid'))[:13]) for r in order if not here(r.get('logicalParentUuid') or r.get('parentUuid'))]
        joined = [r for r in kept.values() if (r.get('logicalParentUuid') or r.get('parentUuid')) in raw and (r.get('logicalParentUuid') or r.get('parentUuid')) not in kept]
        print('      %s: %d records in %d files, %d left after the join; %d name a parent that stands in no raw file: %s' % (guid[:13], len(order), len(files), len(kept), len(breaks), breaks[:12]))
        check('the join breaks no chain of parents in %s' % guid[:13], len(joined), 0)
        ours = {r['uuid'] for p in parts if p.of == guid for r in lenses.lines(p.path) if 'uuid' in r}
        check('   every record of ours stands in the raw files, once', (len(ours - set(raw)), len(ours) == sum('uuid' in r for p in parts if p.of == guid for r in lenses.lines(p.path))), (0, True))
        links = [(p, lenses.lines(p.path)[0]) for p in parts if p.of == guid and p.part != 'start']
        lost = [p.part for p, r in links if ((r.get('workbench') or {}).get('after') or r.get('logicalParentUuid')) not in raw]
        check('   each of the %d parts after the first leads to a record before it, %d as we found it' % (len(links), sum('after' in (r.get('workbench') or {}) for _, r in links)), lost, [])
        words = {r['uuid'] for r in kept.values() if r['type'] == 'user' and conversation.origin(r) == 'human' or r['type'] == 'assistant' and r['message'].get('model') != '<synthetic>' and any(
            b['type'] == 'tool_use' or b['type'] == 'text' and b['text'].strip() for b in r['message'].get('content') or [])}
        late = {r['uuid'] for r in order[-400:]}        # what came since the files were made
        check('   and no message, text or call is missing', len(words - ours - late), 0)
        for p in parts:
            held = {raw[r['uuid']] for r in lenses.lines(p.path) if r.get('uuid') in raw} if p.of == guid else ()
            if len(held) > 1:
                print('      crosses from file to file and is whole: %s in %s' % (p.name, ' and '.join(x for x in files if x in held)))
    if shutil.which('jq'):
        p = next(p for p in parts if p.part == 'comp-641893c5-415f')
        following = next(q for q in parts if q.of == p.of and q.start > p.start)
        with tempfile.TemporaryDirectory() as folder:
            with open(folder + '/raw.jsonl', 'w') as f:
                f.writelines(json.dumps(r, ensure_ascii=False) + '\n' for r in lenses.records(p, following, projects))
            for name, query in QUERIES:
                got = [sorted(subprocess.run(['jq', '-c', '.type as $t | ' + query, x], capture_output=True, text=True).stdout.split('\n')) for x in (folder + '/raw.jsonl', p.path)]
                check('jq on %s, raw and ours: %s, %d lines' % (p.part, name, len(got[1]) - 1), got[0] == got[1], True)
            got = [subprocess.run(['jq', '-s', '[.[] | select(.message.usage) | .message] | if .[0].id then group_by(.id) | map(last) else . end | [length, (map(.usage.cache_creation_input_tokens // 0) | add), (map(.usage.output_tokens) | add)]', '-c', x],
                                  capture_output=True, text=True).stdout for x in (folder + '/raw.jsonl', p.path)]
            check('   the answers, and the tokens written: %s' % got[1].strip(), got[0], got[1])


if __name__ == '__main__':
    sys.exit(main())
