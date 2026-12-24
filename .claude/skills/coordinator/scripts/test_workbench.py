#!/usr/bin/env python3
"""test_workbench.py: the tests of workbench.py and touched.py, on invented transcripts in a temporary folder.

  python3 test_workbench.py          the tests
  python3 test_workbench.py BASE     also the numbers of earlier studies, made again from the base in the folder BASE:
                                     run it at each change of the script, since the harness changes its form without a word
"""
import glob
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import touched  # noqa: E402
import workbench as w  # noqa: E402

failed = []
CLOUD, CLEARED = '11111111-1111-5111-8111-111111111111', '22222222-2222-4222-8222-222222222222'


def check(name, got, wanted):
    if got != wanted:
        failed.append(name)
    print('%s  %s%s' % ('PASS' if got == wanted else 'FAIL', name, '' if got == wanted else '\n      got    %r\n      wanted %r' % (got, wanted)))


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

FIRST_CONTEXT = [
    said(1, at(0), 'Good morning.'),
    answer(2, at(0, 5), [use('Bash', {'command': 'cat docs/plan.md', 'description': 'Read the plan'}, 'c1')], 'm1', 'tool_use'),
    result(3, at(0, 9), 'c1', '- F-12 **A fact.** It says something.\nand P-3 is only named'),
    queue(at(1), 'enqueue', 'One more thing.'),
    queue(at(2), 'enqueue', 'And another.'),
    answer(4, at(3), [text('The plan is read.')], 'm2', usage=(2, 200, 1100, 60)),
    said(5, at(3, 2), 'One more thing.\nAnd another.'),                     # two that waited, joined
    answer(6, at(4), [text('Looking.'), use('Bash', {'command': 'false', 'description': 'Try it'}, 'c2')], 'm3', 'tool_use', (2, 300, 1300, 70)),
    result(7, at(4, 3), 'c2', 'no such thing', error=True),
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
    {'type': 'system', 'uuid': uid(20), 'timestamp': at(60), 'subtype': 'compact_boundary', 'compactMetadata': {'trigger': 'manual'}},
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


def main():
    with tempfile.TemporaryDirectory() as root:
        project = os.path.join(root, 'projects', w.PROJECT)
        one = '%s/%s.jsonl' % (project, CLOUD)
        store(one + '.parts/000.jsonl', FIRST_CONTEXT[:9])
        store(one + '.parts/001.jsonl', FIRST_CONTEXT[9:])
        store('%s/33333333-3333-4333-8333-333333333333.jsonl' % project, [dict(said(90, at(5), 'A headless prompt'), origin=None)])
        w.LIVE, w.BACKUP, w.START, w.branch = os.path.join(root, 'live'), root, '2021-01-01', lambda ref: []
        w.say = lambda text: None

        found = w.load('2021-01-02')
        talk = [r for c in found for r in c if r['kind'] in ('curator', 'coordinator')]
        mine = [(r['text'], r['ts'][11:19], r['read'][11:19]) for r in talk if r['kind'] == 'curator']
        check('each message stands at its time of sending, the joined ones apart', mine, [
            ('Good morning.', '10:00:00', '10:00:00'), ('One more thing.', '10:01:00', '10:03:02'), ('And another.', '10:02:00', '10:03:02'),
            ('Stop that.', '10:04:01', '10:04:30'), ('Sent before it was read.', '10:08:20', '10:09:00'), ('Is this the old name?', '10:40:17', '10:50:00')])
        check('two that came in one record have its id and their place in it', [r['id'] for r in talk if r['text'] in ('One more thing.', 'And another.')],
              [uid(5)[:13] + '.1', uid(5)[:13] + '.2'])
        check('a comment on a page has the harness\'s own id', [(r['id'], r['thread']) for r in talk if r.get('via') == 'page'], [(x, '99999999-9999') for x in ('77777777-aaaa', '88888888-aaaa')])
        check('nobody else\'s words pass as a message', [r['text'] for r in talk if 'headless' in r['text'] or 'An answer to it' in r['text'] or 'notification' in r['text']], [])
        check('a turn that a notice started says so', [r['text'] for r in talk if r.get('after') == 'notice'], ['The probe is done.'])
        calls = [r for c in found for r in c if r['kind'] == 'call']
        check('a call: what came back, how long, whether it failed', [(r.get('entries'), r.get('cites'), r['took'], r.get('failed')) for r in calls],
              [('F-12=37', 'P-3', 4.0, None), (None, None, 3.0, 'failed'), (None, None, 2455.0, None)])
        shown = w.view(found)
        check('a line of a message that looks like the script\'s gets a space', ' § stopped.' in shown.split('\n'), True)
        check('the plain text names no model and no size of the context', [x for x in ('test-1', 'context +', 'high') if x in shown], [])
        check('the reply "." is left out of the text', '\n.\n' in shown, False)
        state = w.state_at(found, next(r for r in talk if r['text'] == '§ stopped.'))
        check('the state at a text is that of its answer', (state['full'], state['spent'], state['messages'], state['model']), (2002, 1008, 4, 'test-1'))
        check('the same at a time', w.state_at(found, '2021-01-02T10:05:30')['full'], 2002)
        total = w.sums(found, '2021-01-02', '2021-01-02')['all']
        check('an answer counts once', (total['answers'], total['calls'], total['written']), (7, 3, 1300))

        w.write(root)
        base = root + '/workbench'
        names = sorted(os.listdir(base + '/conversation'))
        check('a file is named by its start, its session and the record that opened it', names, ['2021-01-02T10-00.11111111-1111.%s%s' % (uid(1)[:13], x) for x in ('.jsonl', '.md')])
        check('the page for GitHub: a link reaches each message, a line stays a line, the work is folded, no fence stays open', [x in open(base + '/conversation/' + names[1]).read() for x in (
            '### <a id="%s"></a>curator 10:00:00Z' % uid(1)[:13], '\n\nGood morning.  \n\n', '<details><summary><a id=')] + [w.marked('a <b> `<c>`\n```\n<d>')], [True] * 3 + ['a &lt;b> `<c>`\n```\n<d>\n```'])
        frozen = [open(base + '/conversation/' + n).read() for n in names]
        # the session goes on: a compaction, then a /clear in a transcript of its own, which the cloud session's then takes in
        store(one + '.parts/001.jsonl', FIRST_CONTEXT[9:] + SECOND_CONTEXT)
        w.write(root)
        store('%s/%s.jsonl' % (project, CLEARED), THIRD_CONTEXT)
        w.write(root)
        before = sorted(os.listdir(base + '/conversation'))
        store(one + '.parts/001.jsonl', FIRST_CONTEXT[9:] + SECOND_CONTEXT + [dict(reversed(list(r.items()))) for r in THIRD_CONTEXT])
        w.write(root)
        check('a finished context keeps its text and its rows', [open(base + '/conversation/' + n).read() for n in names], frozen)
        check('a /clear opens a third context, and its copy adds none', (len(before), sorted(os.listdir(base + '/conversation'))), (6, before))
        stored = [json.dumps(w.between(w.load('2021-01-02', base=base), '2021-01-02')[n]) for n in (0, -1)]
        check('the base gives the rows that the transcripts give', stored, [json.dumps(w.between(w.load('2021-01-02', base=False), '2021-01-02')[n]) for n in (0, -1)])
        opening = w.load('2021-01-02', base=base)[1][0]
        check('a compaction keeps the id of its summary, not the words', (opening['summary'], 'A summary' in json.dumps(opening)), (uid(21)[:13], False))
        check('the sessions are listed with their transcripts', json.load(open(base + '/sessions.json'))['sessions'], {CLOUD: sorted([CLOUD, CLEARED])})

        check('every ID in the files of the base is twelve digits of a uuid in the transcript', sorted(
            x for f in glob.glob(base + '/*/*.jsonl') for r in map(json.loads, open(f)) for x in (r['id'], r['context'], r.get('block') or r['id'], r.get('answer') or r['id'], r.get('summary') or r['id'])
            if not re.fullmatch(w.ID, x) or x.partition('.')[0].encode() not in b''.join(open(t, 'rb').read() for t in glob.glob(project + '/**/*.jsonl', recursive=True))), [])
        check('eight digits, all twelve and the whole uuid find the same row', len({json.dumps(w.locate(x, base)[1]) for x in (uid(1)[:8], uid(1)[:13], uid(1))}), 1)
        shared, told = w.share(uid(1)[:8])
        check('a share counts its times from the context\'s opening', [x for x in shared.split('\n') if x.startswith('§ curator')][:2],
              ['§ curator %s +0s typed' % uid(1)[:13], '§ curator %s.1 +1m00s typed' % uid(5)[:13]])
        check('and shows no date', '2021' in shared, False)
        try:
            w.share(uid(30)[:13])
            check('a context that has not ended is not shared', 'shared', 'refused')
        except SystemExit as e:
            check('a context that has not ended is not shared', 'has not ended' in str(e), True)

        marks = root + '/marks.jsonl'
        good = dict(id='t.1', kind='case', made='2021-01-03T10:00Z', at=[dict(ref=uid(1)[:13], ts='2021-01-02T10:00:00Z', words='morning')], by='a reader', brief='none')
        store(marks, [good, dict(good, id='t.2', at=[dict(ref=uid(1)[:13], words='evening')], over='t.1'), dict(good, id='t.3', at=[dict(ref=uid(99)[:13])]),
                      {x: y for x, y in dict(good, id='t.4').items() if x != 'made'}, dict(good, id='t.1')])
        n, faults = w.check([marks], base)
        check('the marks\' check finds each fault', (n, len(faults), [any(x in f for f in faults) for x in ('do not stand', 'does not resolve', 'no made', 'twice')]), (5, 5, [True] * 4))

        class Forgets(dict):        # as in a run that no longer reads the finished context
            def setdefault(self, key, value):
                return value
        for name, seen in (('read together', {}), ('one of them in a finished context', Forgets())):
            store(one + '.parts/002.jsonl', [dict(said(70, at(85), 'A twin of another record.'), uuid=uid(2)[:13] + '-4ddd-8ccc-000000000000')])
            w.WHOLE = seen
            try:
                w.write(root)
                check('two records with one ID stop the script, ' + name, 'went on', 'stopped')
            except SystemExit as e:
                check('two records with one ID stop the script, ' + name, 'share' in str(e), True)
        os.remove(one + '.parts/002.jsonl')
        w.WHOLE = {}

        store(one + '.parts/001.jsonl', [dict(r, type='speech') if r.get('uuid') == uid(12) else r for r in FIRST_CONTEXT[9:]])
        with open(one + '.parts/001.jsonl', 'a') as f:
            f.write('{"type":"user", cut off\n')
        opening = w.load('2021-01-02', base=False)[0][0]
        check('what cannot be read is counted', (opening['unparsed'], opening['left'].get('unknown type: speech')), (1, 1))

        store('%s/%s/subagents/agent-a1.jsonl' % (project, CLOUD), [
            dict(said(40, at(1), 'The brief.'), isSidechain=True, origin=None), dict(answer(41, at(2), [use('Bash', {'command': 'ls'}, 'w1')], 'w1', 'tool_use'), isSidechain=True),
            dict(answer(42, at(2, 1), [text('More.')], 'w1', 'tool_use'), isSidechain=True), dict(answer(43, at(3), [text('The report.')], 'w2'), isSidechain=True)])
        w.LIVE = project
        row = w.workers('2021-01-02')[0]
        check('a worker\'s sums', (row['id'], row['answers'], row['calls'], row['written'], row['output']), ('a1', 2, 1, 200, 100))
        check('its brief and its report', list(w.brief_and_report('a1')), [('a1', 'The brief.', 'The report.')])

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

    if len(sys.argv) > 1:
        base = sys.argv[1]
        for line in w.__doc__.split('\n'):
            m = re.match(r'  workbench\.py(.*?)(?: {4,}.*)?$', line)
            words = shlex.split(m.group(1)) if m else None
            if m and not {'--check', '--write'} & set(words):
                more = [] if {'--raw', '--brief', '--inside', '--file-at'} & set(words) else ['--base', base]
                got = subprocess.run([sys.executable, HERE + '/workbench.py'] + words + more, capture_output=True, text=True)
                check('the example "workbench.py%s"' % m.group(1), (got.returncode, bool(got.stdout), 'Traceback' in got.stderr), (0, True, False))
        span = [r for r in w.between(w.load('2026-10-28T05:56', '2026-11-16T13:36', base=base), '2026-10-28T05:56', '2026-11-16T13:36') if r['kind'] == 'curator' and r['via'] != 'page']
        check('postmortem-2026-11-16-light-boot: 605 messages, counted by record', len({r['id'].split('.')[0] for r in span}), 605)
        got = subprocess.run([sys.executable, HERE + '/workbench.py', '0393d7bb', '--base', base], capture_output=True, text=True)
        check('a message sent before the context that it was read in opened is found by its ID', got.stdout.startswith('§ curator 0393d7bb'), True)
        people = w.workers('2026-09-01', 'now', base)
        for run, wanted in (('wf_603242ca-111', 7720668), ('wf_f747fd3e-9e4', 6883532)):
            check('process-engineering/labor.md: the tokens of ' + run, sum(r['written'] + r['input'] for r in people if r.get('run') == run), wanted)
        copies = [r for r in people if r['type'] == 'copy' and '2026-12-22T08:01' <= r['start'] < '2026-12-24T06:45']
        check('reviews/copy-practice-2026-12-24.md: the copies, their answers, their work', (len(copies), sum(r['answers'] for r in copies),
              round(sum(r['last'] + r['output_last'] - r['first'] for r in copies) / 1000)), (46, 329, 2171))
    for words in (['--grep', 'x', '--at', 'now'], ['2021-01-02', '--grep', 'x', '--calls', 'Bash'], ['--at', 'now', '--sum'], ['--by', 'tool'], ['--last', '2', '--first', '2']):
        got = subprocess.run([sys.executable, HERE + '/workbench.py'] + words, capture_output=True, text=True)
        check('options that cancel each other are refused: ' + ' '.join(words), (got.returncode, got.stdout), (2, ''))
    print('%d failed' % len(failed) if failed else 'all passed')
    return bool(failed)


if __name__ == '__main__':
    sys.exit(main())
