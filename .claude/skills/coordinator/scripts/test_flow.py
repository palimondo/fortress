#!/usr/bin/env python3
"""test_flow.py: the tests of the index of what passed from hand to hand, and of the questions that go along the chain (flow.py, trace_flow.py), on invented
transcripts and a small repository in a temporary folder.

  python3 test_flow.py           the tests, some seconds
  python3 test_flow.py --known   also the answers that were found by hand in the week of 28 December 2026, asked from the real index
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import conversation  # noqa: E402
import flow  # noqa: E402
import lenses  # noqa: E402
import trace_flow  # noqa: E402

failed = []
CLOUD, HEADLESS = '11111111-1111-5111-8111-111111111111', '33333333-3333-4333-8333-333333333333'
WORKER, READER, CLONE, RUNG, LATER = 'a1111111111111111', 'a2222222222222222', 'a3333333333333333', 'a4444444444444444', 'a5555555555555555'
RULE, NEWER = 'Where the brief and the skill differ, the brief holds.', 'Where they differ, the brief of the rung holds over the skill.'
LISTED = 'List each open gap beside your section, and say why it stays.'
FINDING = 'Of the nine lanterns that were counted in the cellar, seven had lost their wick.'


def check(name, got, wanted=True):
    if isinstance(got, (list, tuple)) and isinstance(wanted, (list, tuple)) and got != wanted and len(str(got)) > 1500:       # only what differs
        flat = lambda x: [z for y in x for z in (y if isinstance(y, list) else [y])]
        got, wanted = [x for x in flat(got) if x not in flat(wanted)], [x for x in flat(wanted) if x not in flat(got)]
    if got != wanted:
        failed.append(name)
    print('%s  %s%s' % ('PASS' if got == wanted else 'FAIL', name, '' if got == wanted else ('\n      got    %r' % (got,))[:1500] + ('\n      wanted %r' % (wanted,))[:1500]))


def uid(n):
    return '%08x-aaaa-4bbb-8ccc-%012x' % (n, n)


def rec(n):
    return uid(n)[:13]


def at(minute, second=0):
    return '2026-10-02T%02d:%02d:%02d.000Z' % (10 + minute // 60, minute % 60, second)


def said(n, t, text, **more):
    return dict({'type': 'user', 'uuid': uid(n), 'timestamp': t, 'origin': {'kind': 'human'}, 'message': {'role': 'user', 'content': text}}, **more)


def answer(n, t, *blocks, stop='tool_use'):
    return {'type': 'assistant', 'uuid': uid(n), 'timestamp': t, 'effort': 'high', 'cwd': '/home/user/fortress', 'message': {'id': 'm%d' % n, 'model': 'claude-opus-9', 'stop_reason': stop, 'content': list(blocks), 'usage': {'output_tokens': 5}}}


def text(x):
    return {'type': 'text', 'text': x}


def use(call, name, **i):
    return {'type': 'tool_use', 'id': call, 'name': name, 'input': i}


def result(n, t, call, content, more=None, error=False, by=None):
    return dict({'type': 'user', 'uuid': uid(n), 'timestamp': t, 'toolUseResult': more or {}, 'message': {'role': 'user', 'content': [
        {'type': 'tool_result', 'tool_use_id': call, 'content': content, 'is_error': error}]}}, **({'sourceToolAssistantUUID': uid(by)} if by else {}))


def git(repo, *args, when=None):
    env = dict(os.environ, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t', **(dict(GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when) if when else {}))
    return subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True, env=env, check=True).stdout.strip()


def commit(repo, when, message, **files):
    for name, data in files.items():
        path = repo + '/' + name.replace('__', '/') + '.md'
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            f.write(data)
    git(repo, 'add', '-A')
    git(repo, 'commit', '-q', '-m', message, when=when)
    return git(repo, 'rev-parse', 'HEAD')


def world(repo):
    """The transcripts: the curator asks, a worker writes a rule and commits it, a second worker words it anew, a run's rung reads it,
    a clone reports, and the coordinator tells the curator."""
    first = commit(repo, at(6, 30), 'The rule of the brief', explorations__rule='# Rules\n\n' + RULE + '\n', **{'explorations__batch-1': LISTED + '\n'})
    second = commit(repo, at(26, 30), 'The rule in other words', explorations__rule='# Rules\n\n' + NEWER + '\n', **{'explorations__batch-2': 'Build it.\n' + LISTED + '\n'})
    third = commit(repo, at(56, 30), 'The rule goes', explorations__rule='# Rules\n\nNothing.\n', **{'explorations__batch-3': 'Build it well.\n'})
    main = [
        said(1, at(0), 'Tell the workers which text wins.'),
        answer(2, at(1), use('c1', 'Agent', description='Write the rule', prompt='Write a rule for workers.\n\nSay which text wins.')),
        result(3, at(1, 5), 'c1', 'Async agent launched', dict(status='async_launched', agentId=WORKER)),
        {'type': 'user', 'uuid': uid(4), 'timestamp': at(8), 'isMeta': True, 'origin': {'kind': 'peer', 'from': WORKER, 'handback': True}, 'message': {'role': 'user', 'content': '<agent-message from="%s">\n  The rule is in explorations/rule.md. It is short and plain now.</agent-message>' % WORKER}},
        answer(5, at(9), text('The rule is written.'), stop='end_turn'),
        said(6, at(20), 'Go.'),
        answer(7, at(21), use('c2', 'Agent', description='Word the rule anew', prompt='The rule in explorations/rule.md is unclear. Word it anew.')),
        result(8, at(28), 'c2', 'Done: it is worded anew, and it is on main.', dict(status='completed', agentId=READER)),
        answer(9, at(30), use('c3', 'Workflow', scriptPath='/home/user/fortress/run.js')),
        result(10, at(30, 5), 'c3', 'Workflow launched', dict(status='async_launched', runId='wf_1', taskId='w1')),
        {'type': 'user', 'uuid': uid(11), 'timestamp': at(40), 'origin': {'kind': 'task-notification'}, 'message': {'role': 'user', 'content': '<task-notification>\n<task-id>w1</task-id>\n<tool-use-id>c3</tool-use-id>\n<status>completed</status>\n<result>{"rungs": 1}</result>'}},
        {'type': 'user', 'uuid': uid(12), 'timestamp': at(41), 'origin': {'kind': 'task-notification'}, 'message': {'role': 'user', 'content': '<task-notification>\n<task-id>b9</task-id>\n<tool-use-id>c99</tool-use-id>\n<status>completed</status>\nA shell command ended.'}},
        answer(13, at(42), use('c4', 'Bash', command='claude -p < /tmp/ask.txt', description='Ask a headless reader')),
        result(14, at(44), 'c4', 'It answered something of no weight'),
        answer(15, at(45), use('c5', 'Agent', description='Look into the cellar', subagent_type='fork', prompt='You are a clone. Look into the cellar.')),
        result(16, at(45, 1), 'c5', 'Fork started', dict(status='async_launched', agentId=CLONE)),
        answer(17, at(55), text('Seven of nine lanterns in the cellar had lost their wick, says the clone.'), stop='end_turn'),
        answer(18, at(56), use('c6', 'Bash', command='git commit -m "The rule goes" -- explorations/rule.md', description='Drop the rule')),
        result(19, at(56, 40), 'c6', '[main %s] The rule goes\n 1 file changed' % third[:10], by=18),
    ]
    agents = {WORKER: (dict(agentType='general-purpose', description='Write the rule', toolUseId='c1', model='opus'), [
        {'type': 'user', 'uuid': uid(101), 'timestamp': at(1, 10), 'message': {'role': 'user', 'content': 'Write a rule for workers.\n\nSay which text wins.'}},
        answer(102, at(2), use('w1', 'Read', file_path='/home/user/fortress/explorations/old.md')),
        result(103, at(2, 5), 'w1', '     1\tThe brief is the only authority, whatever the skill says.', dict(file=dict(startLine=1, numLines=1, totalLines=1)), by=102),
        answer(112, at(3), use('w6', 'Bash', command='make > tmp/build.log; cp x tmp/draft.txt', description='Build it')),
        result(113, at(3, 5), 'w6', '', by=112),
        answer(114, at(4), use('w7', 'Read', file_path='/home/user/fortress/tmp/build.log')),
        result(115, at(4, 5), 'w7', '     1\tAll is built.', dict(file=dict(startLine=1, numLines=1, totalLines=1)), by=114),
        answer(104, at(6), use('w2', 'Write', file_path='/home/user/fortress/explorations/rule.md', content='# Rules\n\n' + RULE + '\n')),
        result(105, at(6, 5), 'w2', 'File created', by=104),
        answer(110, at(6, 10), use('w5', 'Write', file_path='/home/user/fortress/explorations/batch-1.md', content=LISTED + '\n')),
        result(111, at(6, 12), 'w5', 'File created', by=110),
        answer(106, at(6, 20), use('w3', 'Bash', command="git add explorations/rule.md && git commit -q -m 'The rule of the brief' -- explorations/rule.md", description='Commit it')),
        result(107, at(6, 40), 'w3', '', by=106),
        answer(108, at(7), use('w4', 'SubagentHandback', message='The rule is in explorations/rule.md. It is short and plain now.')),
        result(109, at(7, 5), 'w4', 'Handed back', by=108)]),
        READER: (dict(agentType='general-purpose', description='Word the rule anew', toolUseId='c2', model='opus'), [
            {'type': 'attachment', 'uuid': uid(200), 'timestamp': at(20), 'attachment': {'type': 'queued_command', 'prompt': 'Go.', 'origin': {'kind': 'unclassified'}, 'timestamp': at(20), 'forwardedIntent': {'lineage': uid(6)}}},
            {'type': 'user', 'uuid': uid(201), 'timestamp': at(21, 5), 'message': {'role': 'user', 'content': 'The rule in explorations/rule.md is unclear. Word it anew.'}},
            answer(208, at(21, 30), use('r9', 'Read', file_path='/home/user/fortress/tmp/draft.txt')),
            result(209, at(21, 35), 'r9', '     1\tA draft.', dict(file=dict(startLine=1, numLines=1, totalLines=1)), by=208),
            answer(202, at(22), use('r1', 'Bash', command='cat explorations/rule.md', description='Read the rule')),
            result(203, at(22, 5), 'r1', '# Rules\n\n**Where the brief** and the `skill` differ,\nthe brief holds.', by=202),
            answer(204, at(26), use('r2', 'Bash', command="python3 - <<'EOF'\np='explorations/rule.md'\ns=open(p).read()\nopen(p,'w').write(s.replace('x', '%s'))\nEOF\ngit commit -q -m 'The rule in other words' -- explorations/rule.md && git log -1 --format=%%h" % NEWER, description='Word it anew')),
            result(205, at(26, 40), 'r2', second[:9], by=204),
            {'type': 'attachment', 'uuid': uid(207), 'timestamp': at(26, 50), 'attachment': {'type': 'queued_command', 'prompt': 'Say when it is on main.', 'origin': {'kind': 'coordinator'}}},
            answer(206, at(27), text('Done: it is worded anew, and it is on main.'), stop='end_turn')]),
        CLONE: (dict(agentType='fork', description='Look into the cellar', toolUseId='c5'), [
            dict(answer(15, at(45), use('c5', 'Agent', description='Look into the cellar', subagent_type='fork', prompt='You are a clone. Look into the cellar.'))),
            {'type': 'user', 'uuid': uid(301), 'timestamp': at(45, 2), 'message': {'role': 'user', 'content': [{'type': 'tool_result', 'tool_use_id': 'c5', 'content': 'Fork started'}, {'type': 'text', 'text': '<fork-boilerplate>You are a worker fork.</fork-boilerplate>'}]}},
            answer(302, at(50), text(FINDING), stop='end_turn')])}
    run = {RUNG: (dict(agentType='workflow-subagent', description='rung:A', workflowPhase='Rung'), [
        {'type': 'user', 'uuid': uid(401), 'timestamp': at(31), 'message': {'role': 'user', 'content': '[Workflow harness — computed task] It follows:\n  # Rung A\n  \n  %s\n  Do your part.' % NEWER}},
        answer(402, at(32), use('g1', 'Read', file_path='/home/user/fortress/explorations/rule.md')),
        result(403, at(32, 5), 'g1', '     1\t# Rules\n     2\t\n     3\t' + NEWER, dict(file=dict(startLine=1, numLines=3, totalLines=3)), by=402),
        answer(404, at(39), use('g2', 'StructuredOutput', landed=True, notes='The rung is built as the rule says.')),
        result(405, at(39, 5), 'g2', 'ok', by=404)])}
    headless = [{'type': 'user', 'uuid': uid(501), 'timestamp': at(43), 'promptSource': 'sdk', 'message': {'role': 'user', 'content': 'Read this sentence and say what it means.'}},
                answer(502, at(43, 30), text('It means nothing of weight to anybody.'), stop='end_turn')]
    return main, agents, run, headless, (first, second, third)


def store(path, records):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(''.join(json.dumps(r, separators=(',', ':')) + '\n' for r in records))


def lay(root, main, agents, run, headless, until='9'):
    """Write the transcripts as they stood at a moment."""
    cut = lambda records: [r for r in records if r['timestamp'] <= until]
    home = root + '/projects/-home-user-fortress/'
    store(home + CLOUD + '.jsonl', cut(main))
    for folder, those in (('', agents), ('workflows/wf_1/', run)):
        for name, (meta, records) in those.items():
            if cut(records):
                store('%s%s/subagents/%sagent-%s.jsonl' % (home, CLOUD, folder, name), cut(records))
                with open('%s%s/subagents/%sagent-%s.meta.json' % (home, CLOUD, folder, name), 'w') as f:
                    json.dump(meta, f)
    if cut(headless):
        store(root + '/projects/-tmp-reader/' + HEADLESS + '.jsonl', cut(headless))
    shutil.rmtree(root + '/workbench/conversation', ignore_errors=True)
    conversation.main(root + '/workbench/conversation', home + CLOUD + '.jsonl')


def joints(index):
    """What the index says of each joint, without its own numbers."""
    return [dict(agent=a, id=flow.rec_of(rec), ts=ts, how=flow.JOINTS[how], file=file, tree=tree, version=version, part=part, who=who, commit=h, **json.loads(more or '{}')) for a, rec, ts, how, file, tree, version, part, who, h, more in index.rows(
        'select a.name, rec, ts, how, file, tree, version, part, who, c.hash, more from joints j join records r on r.n = record join agents a on a.n = agent left join paths p on p.n = path left join commits c on c.n = j.hash')]


def indexed(index):
    return sorted(map(repr, joints(index))), sorted(index.rows(
        'select a.name, r.rec, r.ts, p.how, b.hash from places p join records r on r.n = p.record join blocks b on b.n = p.block join agents a on a.n = r.agent')), sorted(index.rows(
        'select a.name, a.kind, r.rec, a.start, a.end from agents a left join records r on r.n = a.launch'))


def main():
    root = tempfile.mkdtemp()
    repo = root + '/repo'
    os.makedirs(repo)
    git(repo, 'init', '-q', '-b', 'main')
    here, lenses.HERE = lenses.HERE, repo
    try:
        *told, (first, second, third) = world(repo)
        lay(root + '/a', *told)
        index = flow.Index(root + '/a/workbench', first=None)
        index.build(2)
        found = joints(index)
        kinds = lambda name, how: [r for r in found if r['agent'] == name and r['how'] == how]
        launch = lambda name: flow.rec_of(index.one('select rec from records r join agents a on a.launch = r.n where a.name = ?', name))
        check('a worker, a run and a clone name the record that launched them', [launch(x) for x in (WORKER, READER, RUNG, CLONE)], [rec(2), rec(7), rec(9), rec(15)])
        check('a message of the curator\'s that the harness copied to a worker is no task', ([r['about'] for r in kinds(READER, 'forwarded')], [r['id'] for r in kinds(READER, 'told')]), ([rec(6)], [rec(201), rec(207)]))
        check('a file that a worker read stands with its place', (kinds(READER, 'read')[-1]['file'], kinds(READER, 'read')[-1]['id']), ('explorations/rule.md', rec(202)))
        check('a commit that git printed nothing about is found by its time and title', [(r['commit'], r.get('sure')) for r in kinds(WORKER, 'committed')], [(first, 'by time and title')])
        check('a commit whose hash came back is recorded', [(r['commit'], r.get('sure')) for r in kinds(READER, 'committed') + kinds(CLOUD, 'committed')], [(second, None), (third, None)])
        check('a file that a program names is told apart', [r['how'] for r in found if r['id'] == rec(204) and r['file']], ['named'])
        check('a report reaches the coordinator, a run\'s result too, and the end of a shell command is none', sorted((r['id'], r['who']) for r in found if r['how'] == 'got'), sorted([(rec(4), WORKER), (rec(8), READER), (rec(11), 'wf_1')]))
        check('a clone\'s task is told, not typed by it', [r['how'] for r in found if r['agent'] == CLONE], ['told', 'returned'])
        check('a log that only its reader wrote is left out, and a scratch file of another agent\'s is not', [r['file'] for r in found if r['how'] == 'read' and 'tmp/' in r['file']], ['tmp/draft.txt'])
        check('no text that a tool printed is indexed', index.one("select count(*) from words where words match '\"whatever the skill says\"'"), 0)

        ask = lambda command, what: '\n'.join(trace_flow.ask(command, what, root + '/a/workbench', grow=False))
        said_of = ask('origin', RULE)
        check('a sentence: who typed it, whatever marks and breaks it got', WORKER in said_of.split('\n')[1] and rec(104) in said_of, True)
        check('... on whose order, up to the curator', rec(2) in said_of and rec(1) in said_of and 'Tell the workers which text wins.' in said_of)
        check('... what the commits did: it came in, was worded anew, and went', [x for x in (first, second, third) if x[:10] not in said_of], [])
        check('... its later wording has a part of its own', '"%s"' % NEWER in said_of)
        check('... with the brief of a run that took it over', 'told to ' + RUNG in said_of)
        check('... and that he was never told', 'to the curator: never' in said_of)
        check('from the later wording up to the older one', rec(104) in ask('origin', NEWER) and 'took those out' in ask('origin', NEWER))
        check('a line that the next file of its kind did not take over', '. %s not taken over from batch-2.md into explorations/batch-3.md' % third[:10] in ask('origin', LISTED))
        check('words that nobody wrote', 'no transcript holds these words' in ask('origin', 'a purple giraffe sings about dispatch'))
        check('a line of a file on main', '§ "Nothing."' in ask('down', 'explorations/rule.md:3') or ask('down', 'explorations/rule.md:3'), True)
        told_of = ask('up', 'Seven of nine lanterns in the cellar had lost their wick, says the clone.')
        check('from the coordinator\'s own words up to nobody\'s report, since none came', 'first typed by the coordinator' in told_of)
        check('a message that came while an agent worked stands above what it wrote next', 'Say when it is on main.' in ask('up', rec(206)) and 'Say when' not in ask('origin', NEWER))
        whole = ask('agent', READER)
        check('an agent: its launch, what it had, wrote and committed', all(x in whole for x in (rec(7), 'explorations/rule.md', second[:10], rec(8))))
        check('... and what went on', FINDING.split()[0] not in ask('agent', WORKER) and 'received by the coordinator' in ask('agent', WORKER))
        check('a run: a line for each agent, and who got the result', RUNG in ask('agent', 'wf_1') and rec(11) in ask('agent', 'wf_1'))
        check('a file: its writers and its readers', all(x in ask('touched', 'explorations/rule.md') for x in (WORKER, READER, first[:10], second[:10], third[:10])))
        check('a commit: its maker, and who read that version', 'by ' + WORKER in ask('touched', first[:10]) and '1 agents: ' + READER in ask('touched', first[:10]))
        check('a headless session is tied to the call that ran, and that is inferred', rec(13) in ask('up', HEADLESS) and 'inferred by time' in ask('up', HEADLESS))
        check('one step down from the curator\'s message', rec(2) in ask('down', rec(1)) and rec(7) not in ask('down', rec(1)))
        check('who read a sentence follows from the version and the lines that came', READER + ' worker' in ask('down', RULE) and RUNG in ask('down', NEWER) and RUNG not in ask('down', RULE))
        check('one step down from a launch', WORKER in ask('down', rec(2)))

        whole = indexed(index)
        for moment in range(0, 60):
            lay(root + '/b', *told, until=at(moment, 59))
            if moment == 0:
                grown = flow.Index(root + '/b/workbench', first=None)
                grown.build(1)
            else:
                grown.grow()
        check('grown minute by minute, the index says the same as at once', indexed(grown), whole)
        check('a pass without news finds none', grown.grow(), 0)
        t = trace_flow.Trace(grown)
        path, place = t.place_of(t.record(rec(204)[:8]))
        with open(path) as f:
            f.seek(place)
            check('a worker\'s record is found in its raw transcript', json.loads(f.readline())['uuid'], uid(204))
        home = root + '/b/projects/-home-user-fortress/' + CLOUD
        os.makedirs(home + '.jsonl.parts')
        with open(home + '.jsonl') as f:
            some = f.readlines()
        os.remove(home + '.jsonl')
        for n, those in enumerate((some[:9], some[9:])):
            with open('%s.jsonl.parts/%03d.jsonl' % (home, n), 'w') as f:
                f.writelines(those)
        grown.grow()
        check('a transcript that the backup cut in pieces gives nothing twice', indexed(grown)[:2], whole[:2])
        check('... and its texts are found in the pieces', trace_flow.Trace(grown).texts(t.record(rec(5))), 'The rule is written.')
        with lenses.Lock(root + '/b/workbench'):
            check('while the backup works, a question is answered from what is there', 'The backup is at work' in '\n'.join(trace_flow.ask('origin', RULE, root + '/b/workbench')))
    finally:
        lenses.HERE = here
        shutil.rmtree(root)
    if '--known' in sys.argv:
        known()
    print('\n%d failed%s' % (len(failed), ': ' + ', '.join(failed) if failed else ''))
    sys.exit(bool(failed))


# The answers of the hand searches: the question, and what has to stand in the answer.
KNOWN = [
    ('origin', 'It is the whole of what is asked', ['ca2a297c-d6f6', 'a97ab1ee45703a9e3', '8dd2a483-174a', '256df07e50', '9fabda24-00df', 'ac7a3651bcab55185', 'e26f6a9bd4', 'af119126ac']),
    ('origin', 'Where they differ from the fortress-repo skill, they hold', ['764af7ac-84b3', 'aaa2dacc2aafa7d42', '0b12e824-bfa3', 'e020159857', 'c30fc9a2-fc46', 'e26f6a9bd4']),
    ('origin', 'Each open row that cites a file you edited, beyond your section\'s, and why it stays', ['a1c8bb1ad966d86a7', '6bd65e9026', '64b86bac61 not taken over from CLIMB-BATCH-42.md', 'a1a922aaa333f8942']),
    ('origin', 'none takes an open row beyond its section\'s, whatever file it edits', ['b81a4e33d7', '5991b438-7bbc', 'a1a922aaa333f8942', '1895a7a9-cc4e']),
    ('touched', '3240bf5a4e', ['ae87bf1258bf6df64', 'd8e05df4-d86c']),
    ('touched', 'b81a4e33d7', ['a1a922aaa333f8942', '1895a7a9-cc4e']),
    ('up', 'In 35 the case had failed in the same way before, so the repair only stopped short.', ['38a4ed77-a949', '992f6963-b927', 'a76739debc8cd0156', 'c503d060-dbf7', '222a5dbd-cd74', 'e366a411-8ce1']),
]


def known():
    for command, what, wanted in KNOWN:
        began = time.time()
        said_of = '\n'.join(trace_flow.ask(command, what))
        check('--%s %s, in %.1f s' % (command, what, time.time() - began), [x for x in wanted if x not in said_of], [])


if __name__ == '__main__':
    main()
