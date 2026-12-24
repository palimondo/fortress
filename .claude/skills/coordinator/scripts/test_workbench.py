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
import lenses  # noqa: E402
import touched  # noqa: E402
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
    return sorted((c for c in (rows_of(lines, *name.split('.')) for name, lines in lenses.fresh_parts(None, project)) if c), key=lambda c: c[0]['ts'])


def tree(folder):
    return {os.path.relpath(p, folder): open(p, 'rb').read() for p in glob.glob(folder + '/**', recursive=True) + [folder + '/.gitignore'] if os.path.isfile(p)}


def quiet(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        f(*a, **k)
    for x in (w.everything, w.rows, w.raw_details):
        x.cache_clear()
    return out.getvalue()


def main():
    first_files = lenses.first_files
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
        quiet(lenses.write, root)
        name = '%s.start' % CLOUD
        check('a part is named by its transcript and by how it opened', sorted(os.listdir(base + '/conversation')), [name + '.jsonl', name + '.md'])
        first, stat = lenses.lines('%s/conversation/%s.jsonl' % (base, name)), os.stat('%s/conversation/%s.jsonl' % (base, name))
        check('its first line is the record that opened it, its date the time of the last', (first[0]['uuid'], stat.st_mtime), (uid(1), conversation.seconds(at(51))))
        check('a line has the transcript\'s fields, and one of ours', sorted({x for r in first for x in r} - set(FIRST_CONTEXT[1]) - {'attachment', 'toolUseResult', 'parentUuid'}), ['workbench'])
        kept = json.dumps(first)
        check('what the harness wrote, results, commands and thinking are gone', [x for x in ('cat docs/plan.md', 'A fact', 'no such thing', 'It holds', 'hidden thought', 'm1') if x in kept], [])
        check('the tokens stand once for each answer', len([r for r in first if 'usage' in r.get('message', {})]), 7)
        more = w.sums(w.load('2021-01-02', base=base), '2021-01-02', '2021-01-02', base=base)['all']
        check('the sums, with what only the raw records tell', (more['answers'], more['calls'], more['written'], more['failed'], more['characters'], more['seconds']),
              (7, 3, 1300, 1, len(FIRST_CONTEXT[3]['message']['content'][0]['content']) + len('no such thing') + len(COMMENTS), 2462.0))
        check('the page for GitHub: a link reaches each message, a line stays a line, the work is folded, no fence stays open', [x in open('%s/conversation/%s.md' % (base, name)).read() for x in (
            '### <a id="%s"></a>curator 10:00:00Z' % uid(1)[:13], '\n\nGood morning.  \n\n', '<details><summary><a id=')] + [w.marked('a <b> `<c>`\n```\n<d>')], [True] * 3 + ['a &lt;b> `<c>`\n```\n<d>\n```'])
        check('files: what the call touched, and the entries that came back', [{x: y for x, y in r.items() if x != 'timestamp'} for r in lenses.lines('%s/files/%s.jsonl' % (base, name))[1:]],
              [dict(id=uid(2)[:13], file='docs/plan.md', how='read'), dict(id=uid(2)[:13], file=lenses.RECORD['F'], how='read', part='part', entries=['F-12'], **version(lenses.RECORD['F']))])
        check('commits: the hash that a message names, whole, and none that git does not know', lenses.lines('%s/commits/%s.jsonl' % (base, name))[1:], [dict(id=uid(4)[:13], hash=HEAD[:10], commit=HEAD)])
        check('from a commit to its place in the conversation', w.show_commit(HEAD[:12], base).split('\n')[-1][:46], '§ coordinator %s 2021-01-02 10:03:0' % uid(4)[:13])
        before = tree(base)
        quiet(lenses.write, root)
        check('a second pass changes nothing', tree(base) == before, True)
        for p in glob.glob(base + '/conversation/*'):
            os.remove(p)
        quiet(lenses.write, root)
        check('the conversation deleted comes back the same, byte for byte', tree(base) == before, True)

        # the session goes on: a compaction, then a /clear in a transcript of its own, which the cloud session's then takes in
        store(one + '.parts/001.jsonl', FIRST_CONTEXT[10:] + SECOND_CONTEXT[:3])
        store(one + '.parts/002.jsonl', SECOND_CONTEXT[3:])
        quiet(lenses.write, root)
        store('%s/%s.jsonl' % (project, CLEARED), THIRD_CONTEXT)
        quiet(lenses.write, root)
        names = sorted(x for x in os.listdir(base + '/conversation') if x.endswith('.jsonl'))
        second, third = '%s.comp-%s' % (CLOUD, uid(20)[:13]), '%s.clear-%s' % (CLOUD, uid(30)[:13])
        check('a /clear opens a part, first under its own transcript', names, sorted([name + '.jsonl', second + '.jsonl', third.replace(CLOUD, CLEARED) + '.jsonl']))
        store(one + '.parts/002.jsonl', SECOND_CONTEXT[3:] + [dict(reversed(list(r.items()))) for r in THIRD_CONTEXT])
        quiet(lenses.write, root)
        names = sorted(x[:-6] for x in os.listdir(base + '/conversation') if x.endswith('.jsonl'))
        check('then under the session\'s, once', names, sorted([name, second, third]))
        check('a part that has ended keeps its bytes', {x: y for x, y in tree(base).items() if name in x} == {x: y for x, y in before.items() if name in x}, True)
        lines = lenses.lines('%s/conversation/%s.jsonl' % (base, second))
        check('a part that crosses the border of two pieces is whole', [r['uuid'] for r in lines], [uid(20), uid(22), uid(23)])
        check('a compaction is an event, and its summary is not kept', (lines[0]['compactMetadata'], lines[0]['logicalParentUuid'], 'A summary' in json.dumps(lines)), (dict(trigger='manual', preTokens=9), uid(18), False))
        check('the parts are listed in their order', [x.split()[-1] for x in w.listing(lenses.chronology(base)).strip().split('\n')], [name, second, third])
        check('each part leads to the one before it, by the transcript\'s word or by its place', [p.after for p in lenses.chronology(base)], ['', uid(18)[:13], '(%s)' % uid(23)[:13]])
        # the platform gives back a shortened transcript: the backup keeps the longer one aside, and the two overlap
        shutil.move(one + '.parts', '%s/%s.until-2021-01-02T11-05.jsonl.parts' % (project, CLOUD))
        store(one, SECOND_CONTEXT + THIRD_CONTEXT + [said(33, at(73), 'After the rebuild.')])
        quiet(lenses.write, root)
        lines = lenses.lines('%s/conversation/%s.jsonl' % (base, third))
        check('a part that crosses from a copy kept aside into the next is whole', [r['uuid'] for r in lines], [uid(30), uid(31), uid(32), uid(33)])
        after = tree(base)
        for p in glob.glob(base + '/conversation/*'):
            os.remove(p)
        quiet(lenses.write, root)
        check('all at once gives the same bytes as step by step', [x for x in set(after) | set(tree(base)) if after.get(x) != tree(base).get(x)], [])

        same = lambda c: [{x: y for x, y in r.items()} for r in c]
        check('a raw transcript and the files give the same rows, state and sums', [same(c) for c in raw_rows(projects)], [same(c) for c in w.load('2021-01-02', base=base)])
        check('eight digits, all twelve and the whole uuid find the same row', len({json.dumps(w.locate(x, base)[1]) for x in (uid(1)[:8], uid(1)[:13], uid(1))}), 1)
        shared, _ = w.share(uid(1)[:8], base)
        check('a share counts its times from the context\'s opening', [x for x in shared.split('\n') if x.startswith('§ curator')][:2],
              ['§ curator %s +0s typed' % uid(1)[:13], '§ curator %s.1 +1m00s typed' % uid(5)[:13]])
        check('and shows no date', '2021' in shared, False)
        check('a context that has not ended is not shared', refused(w.share, uid(31)[:13], base), 'has not ended')

        # ---- a lens: put, joined, stale, removed
        before, by = tree(base), 'Sonnet at medium, prompt.md@abc1234'
        good = [dict(id=uid(1)[:13], kind='case', words='morning', about=[uid(22)[:13]]), dict(id=uid(4)[:13], to=uid(9)[:13], kind='stretch'), dict(id=uid(22)[:13], kind='case')]
        bad = [dict(id=uid(1)[:13], words='evening'), dict(id=uid(99)[:13]), dict(id=uid(5)[:13] + '.3'), dict(id=uid(9)[:13], to=uid(4)[:13]), dict(id=uid(1)[:13], to=uid(22)[:13]), dict(id=uid(1)[:13], about=['99999999-0000']), dict(kind='x')]
        faults = lenses.check(base, good + bad)[0]
        check('the check finds each fault', (len(faults), [any(x in f for f in faults) for x in ('do not stand', 'no record has the ID ' + uid(99)[:13], '.3', 'is no stretch', 'about names', 'no line with an ID')]), (7, [True] * 6))
        check('one fault, and nothing is written', (len(lenses.put(base, 'failures', good + bad[:1], by)[0]), tree(base) == before), (1, True))
        check('a script\'s lens, an odd name, an open part and an unknown ground are refused', [len(lenses.put(base, *x)[0]) for x in (
            ('files', good, by), ('My lens', good, by), ('failures', [dict(id=uid(31)[:13])], by), ('failures', good, by, ('kinds',)))], [1, 1, 1, 1])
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

        # ---- a worker
        store('%s/%s/subagents/agent-a1.jsonl' % (project, CLOUD), [
            dict(said(40, at(61), 'The brief.'), isSidechain=True, origin=None), dict(answer(41, at(62), [use('Bash', {'command': 'ls'}, 'w1')], 'w1', 'tool_use'), isSidechain=True),
            dict(answer(42, at(62, 1), [text('More.')], 'w1', 'tool_use'), isSidechain=True), dict(answer(43, at(63), [text('The report.')], 'w2'), isSidechain=True)])
        quiet(lenses.write, root)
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
        lenses.first_files = first_files
        real(sys.argv[1])
    print('%d failed' % len(failed) if failed else 'all passed')
    return bool(failed)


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
        m = re.match(r'  workbench\.py(.*?)(?: {4,}.*)?$', line)
        words = shlex.split(m.group(1).replace(' [PART...]', '').replace('[', '').replace(']', '')) if m else None
        if m and not {'--check', '--put', '--write'} & set(words):
            more = [] if {'--raw', '--brief', '--inside', '--file-at'} & set(words) else ['--base', base]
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
    case = w.load('2026-12-23T19:07', '2026-12-23T19:07', base=base)[0]
    check('the case of the equals sign, 23 December, 19:07: the rule, and that it had landed', [w.near(case, '2026-12-23T19:07:00.000Z', x, base=base)['stood'] for x in ('P-165', 'Q-715')], ['in the context', 'the index led to it'])

    named = [x for p in parts for x in lenses.named_commits(rows_of(lenses.lines(p.path), p.of, p.part))]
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
