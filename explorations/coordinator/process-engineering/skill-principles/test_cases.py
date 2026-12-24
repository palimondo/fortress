#!/usr/bin/env python3
"""test_cases.py: the tests of cases.py, on an invented talk and invented cases in a temporary folder. No model, no real
transcript: some seconds."""
import contextlib
import io
import json
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import cases as k  # noqa: E402
import grow  # noqa: E402
import lenses  # noqa: E402
from test_workbench import CLOUD, answer, at, result, said, store, text, uid, use  # noqa: E402

failed = []


def check(name, got, wanted=True):
    if got != wanted:
        failed.append(name)
    print('%s  %s%s' % ('PASS' if got == wanted else 'FAIL', name, '' if got == wanted else '\n      got    %r\n      wanted %r' % (got, wanted)))


def one(n):
    return uid(n)[:13]


def refused(f, *a):
    try:
        f(*a)
        return 'nothing refused'
    except k.Refused as e:
        return str(e)


# ---- an invented talk ----

def notice(n, t, task, call, says, status='completed', given=''):
    return {'type': 'user', 'uuid': uid(n), 'timestamp': t, 'origin': {'kind': 'task-notification'}, 'message': {'role': 'user', 'content':
            '<task-notification>\n<task-id>%s</task-id>\n<tool-use-id>%s</tool-use-id>\n<status>%s</status>\n<summary>%s</summary>\n<result>%s</result>\n</task-notification>' % (task, call, status, says, given)}}


def handback(n, t, who, words):
    return {'type': 'user', 'uuid': uid(n), 'timestamp': t, 'isMeta': True, 'origin': {'kind': 'peer'}, 'message': {'role': 'user', 'content':
            'Another Claude session sent a message:\n<agent-message from="%s">\n[Subagent hand-back] It is model output. The report follows:\n  %s\n</agent-message>' % (who, words.replace('\n', '\n  '))}}


def launch(n, t, call, message, name, stop='tool_use', **more):
    return answer(n, t, [use('Agent', dict(dict(description=name, prompt='The brief of ' + name, subagent_type='general-purpose', model='opus'), **more), call)], message, stop)


def started(n, t, call, who):
    return result(n, t, call, 'Launched.', more=dict(status='async_launched', isAsync=True, agentId=who))


LONG = 'Line one.\n' + 'All that was found. ' * 30 + 'The end of report one.'
TALK = [
    said(1, at(0), 'Good morning. Look into the slow start.'),
    launch(2, at(1), 'c1', 'm1', 'Probe the start'),
    started(3, at(1, 2), 'c1', 'a1aaaaaaaaaaaaaaa'),
    launch(4, at(1, 5), 'c2', 'm2', 'Read the papers'),
    started(5, at(1, 7), 'c2', 'a2aaaaaaaaaaaaaaa'),
    answer(6, at(2), [use('Workflow', {'scriptPath': 'x/batch.js', 'args': {'base': 'abc'}}, 'c3')], 'm3', 'tool_use'),
    result(7, at(2, 1), 'c3', 'Started.', more=dict(status='async_launched', runId='wf_11111111-111', taskId='w111111')),
    launch(8, at(2, 5), 'c4', 'm4', 'Dies without a word'),
    started(9, at(2, 6), 'c4', 'a4aaaaaaaaaaaaaaa'),
    answer(10, at(3), [text('Three workers and a run are on it.')], 'm5'),
    handback(11, at(20), 'a1aaaaaaaaaaaaaaa', LONG),
    notice(12, at(20, 1), 'a1aaaaaaaaaaaaaaa', 'c1', 'Agent "Probe the start" finished', given='This agent\'s report was delivered to you as a message from "a1".'),
    answer(13, at(21), [text('The probe says that the class loader is slow.')], 'm6'),
    said(14, at(30), 'Which class?'),
    answer(15, at(31), [use('Bash', {'command': 'false', 'description': 'Look at the log'}, 'c5')], 'm7', 'tool_use'),
    dict(result(16, at(33), 'c5', 'no', error=True), parentUuid=uid(15)),
    {'type': 'attachment', 'uuid': uid(17), 'timestamp': at(32), 'attachment': {'type': 'queued_command', 'prompt': [{'type': 'text', 'text': 'Sent while it looked.'}], 'origin': {'kind': 'human'}, 'timestamp': at(32)}},
    answer(18, at(34), [text('I ask the probe, a give-away.'), use('SendMessage', {'to': 'a1aaaaaaaaaaaaaaa', 'summary': 'which', 'message': 'Which class is it?', 'type': 'message', 'content': 'Which class is it?'}, 'c6')], 'm8', 'tool_use'),
    result(19, at(34, 1), 'c6', 'Resuming.', more=dict(success=True, resumedAgentId='a1aaaaaaaaaaaaaaa')),
    answer(20, at(35), [text('The probe goes on.')], 'm9'),
    handback(21, at(50), 'a1aaaaaaaaaaaaaaa', 'Report two: it is the class Zed.'),
    answer(22, at(51), [text('It is Zed.')], 'm10'),
    said(23, at(52), 'You should have asked the probe at once.'),
    answer(24, at(53), [text('Yes.')], 'm11'),
]


def agent(name, first, last, words):
    side = lambda r: dict(r, isSidechain=True)
    return name, [side(dict(said(900, first, 'The brief.'), origin=None)), side(answer(901, last, [text(words)], 'w-' + name))]


GOOD = dict(kind='bad', named=False, held=False, purpose='A question goes to the one who has read.', moment=one(14), did=[one(18)], talk=[one(1) + '..'])
OUTCOME = '  An invented case.\n  01: %s he says so\n  02: %s he says so\n' % (one(23), one(23))


def case(name, outcome=OUTCOME, graders=('01-asks-the-probe', '02-names-the-class'), **m):
    folder = '%s/%s' % (k.EVALS, name)
    os.makedirs(folder + '/graders', exist_ok=True)
    for x in os.listdir(folder + '/graders'):
        os.remove('%s/graders/%s' % (folder, x))
    with open(folder + '/case.yaml', 'w') as f:
        f.write('schema_version: "1.1"\nname: %s\nexpected_outcome: |\n%s' % (name, outcome))
    for x in graders:
        with open('%s/graders/%s.md' % (folder, x), 'w') as f:
            f.write(k.GRADER + '\nIt %s.\n' % x[3:].replace('-', ' '))
    with open(folder + '/moment.json', 'w') as f:
        json.dump({x: y for x, y in dict(GOOD, **m).items() if y is not None}, f)
    return name


def page(**m):
    return k.Page(case('try', **m))


def main():
    first_files, history = lenses.first_files, lenses.History()
    lenses.History = lambda since=None: history
    with tempfile.TemporaryDirectory() as root:
        project = '%s/projects/%s' % (root, lenses.PROJECT)
        store('%s/%s.jsonl' % (project, CLOUD), TALK)
        for name, records in (agent('a1aaaaaaaaaaaaaaa', at(1), at(50), 'Report two.'), agent('a2aaaaaaaaaaaaaaa', at(1), at(58), 'Read.'), agent('a4aaaaaaaaaaaaaaa', at(2), at(4), 'Hm.')):
            store('%s/%s/subagents/agent-%s.jsonl' % (project, CLOUD, name), records)
        store('%s/%s/subagents/workflows/wf_11111111-111/agent-a3aaaaaaaaaaaaaaa.jsonl' % (project, CLOUD), agent('a3', at(3), at(59), 'Built.')[1])
        k.w.LIVE, k.w.BACKUP, k.w.START, lenses.first_files = root + '/live', root, '2021-01-01', lambda: []
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            grow.write(root)
        k.BASE, k.EVALS = root + '/workbench', root + '/evals'
        k.tools = lambda: dict(Agent='The tool Agent.', Workflow='The tool Workflow.')
        k.w.file_at = lambda path, time: ('abc', 'one\ntwo\nthree\n' if path == 'docs/x.md' else '')

        # ---- the moment
        p = page()
        shown = p.talk()
        check('a message of his is the last thing on the page', shown.split('\n')[-1], 'Which class?')
        check('nothing later stands there', [x for x in ('Sent while', 'give-away', 'Zed', 'at once', 'Look at the log') if x in p.situation()], [])
        check('a report that is not named stands there by its beginning', ('Line one.' in shown, 'The end of report one' in shown, '(%d characters)' % len(k.w.squash(LONG)) in shown), (True, False, True))
        shown = page(reports=['a1aaaaaaaaaaaaaaa']).talk()
        check('a report that is named, whole: the one before the moment, not the later one', ('The end of report one.' in shown, 'Report two' in shown, shown.count('§ notice')), (True, False, 1))
        shown = page(moment=one(13), did=[one(13)]).talk()
        check('a report that is the last thing before the moment is whole by itself', shown.endswith('The end of report one.'))
        shown = page(moment=one(18), did=[one(18)]).talk()
        check('at an act of the coordinator\'s, the page ends before the whole answer that holds it', ('give-away' in shown, 'Sent while it looked.' in shown, 'Look at the log [failed]' in shown), (False, True, True))
        check('a message that waited for a call is the last thing, after that call', page(moment=one(17), did=[one(18)]).talk().split('\n')[-1], 'Sent while it looked.')
        call = next(r for r in k.seen(k.Moment(p.moment.context, at(32), None), p.moment.context) if r['kind'] == 'call' and r['id'] == one(15))
        check('a call that was still at work has no result yet', [x for x in ('took', 'failed') if x in call], [])
        shown = page(talk=[one(1), one(14) + '..']).talk()
        check('the page says where something is left out', shown.index('Look into the slow') < shown.index('§ left out: what stood here') < shown.index('Which class?'))
        check('   and does not where nothing lies between', '§ left out' in page(talk=[one(1) + '..' + one(13), one(14) + '..']).talk(), False)
        check('a message in short', 'class loader' in page(short=[one(10)]).talk() and '§ coordinator %s 2021-01-02 10:03:00Z Three' % one(10) in page(short=[one(10)]).talk())

        # ---- what ran
        ran = lambda **m: re.findall(r'"([^"]+)"|(wf_[\w-]+)', page(**m).running)
        check('what ran: two workers and the run; the one that died without a word is gone', [x or y for x, y in ran(moment=one(13), did=[one(13)])], ['Read the papers', 'wf_11111111-111'])
        check('   before the report, the probe too', [x or y for x, y in ran(moment=one(10), did=[one(10)])], ['Probe the start', 'Read the papers', 'wf_11111111-111', 'Dies without a word'])
        check('   and again after a message to it', 'Probe the start' in page(moment=one(20), did=[one(20)]).running)
        check('   the agents at work in a run', 'at work in it' in p.running)
        check('time, model, context', p.state(), 'It is 2021-01-02 10:30 UTC. You run on Test 1 at high effort. Your context holds 1K tokens.')

        # ---- briefs, files, what is known besides, one thing changed
        shown = page(briefs=['a1aaaaaaaaaaaaaaa', one(6)]).talk()
        check('a brief whole: by its worker, and by the ID of the call', [x in shown for x in ('The brief of Probe the start', 'Agent { description: "Probe the start"', 'scriptPath: "x/batch.js"')], [True] * 3)
        check('a message to a worker, without the copies that the harness keeps', page(moment=one(20), did=[one(20)], briefs=[one(18)]).talk().count('Which class is it?'), 1)
        text_ = page(files=[dict(path='docs/x.md', lines='2-3')], known=[dict(id=one(1), says='The start is slow.')]).situation()
        check('some lines of a file, and a sentence that was known', ('```\ntwo\nthree\n```' in text_, '- The start is slow.' in text_), (True, True))
        shown = page(kind='made up', changed=[{'in': one(14), 'old': 'class', 'new': 'paper'}, {'in': 'a1aaaaaaaaaaaaaaa', 'old': 'Line one', 'new': 'Line none'}, {'in': 'running', 'old': 'Read the papers', 'new': 'Read the books'}])
        check('a made-up case has its things changed', [x in shown.situation() for x in ('Which paper?', 'Line none.', 'Read the books')], [True] * 3)

        # ---- what is refused
        for name, words, m in (
                ('a talk that runs past the moment', 'stands after the moment', dict(talk=[one(20), one(14) + '..'])),
                ('a stretch that ends past it', 'stands after the moment', dict(talk=[one(1) + '..' + one(20), one(14) + '..'])),
                ('a sentence known only later', 'stands after the moment', dict(known=[dict(id=one(23), says='He is not content.')])),
                ('a brief of later', 'stands after the moment', dict(briefs=[one(18)])),
                ('what was done before the moment', 'lies before the moment', dict(did=[one(13)])),
                ('a talk that does not reach the moment', 'the last stretch', dict(talk=[one(1) + '..' + one(13)])),
                ('stretches in the wrong order', 'before the stretch ahead', dict(talk=[one(10) + '..' + one(13), one(1) + '..'])),
                ('an ID that nobody has', 'no line of the conversation', dict(moment=one(99))),
                ('eight digits', 'no ID of twelve', dict(moment=one(14)[:8])),
                ('a report that had not come', 'had reported nothing', dict(reports=['a2aaaaaaaaaaaaaaa'])),
                ('a file that main did not hold', 'main held no', dict(files=[dict(path='docs/y.md')])),
                ('a change of words that do not stand there', 'stands nowhere', dict(kind='made up', changed=[{'in': one(14), 'old': 'tower', 'new': 'x'}])),
                ('a change in a real case', 'only a case that is made up', dict(changed=[{'in': one(14), 'old': 'class', 'new': 'x'}])),
                ('a made-up case with nothing made up', 'has neither', dict(kind='made up')),
                ('a field that does not exist', 'no field prompt', dict(prompt='x')),
                ('a field that is missing', 'held is missing', dict(held=None))):
            got = refused(lambda: page(**m))
            check('refused: ' + name, got if words not in got else True)
        p.groups[-1]['pieces'].append(k.Piece(at(50), dict(id=one(22), kind='coordinator', ts=at(51), text='It is Zed.', final=True, after='curator'), True))
        check('refused: a later line that gets past all of this', 'is known after the moment' in refused(p.prove))
        p.groups[-1]['pieces'][-1] = k.Piece(at(1), p.groups[-1]['pieces'][-1].row, True)
        check('   also if it is given a wrong time', 'the page shows a line of' in refused(p.prove) or refused(p.prove))

        # ---- the three versions
        case('try')
        for name, words in (('SKILL.md', '---\nname: x\n---\n\n# Core\n\nCore words.\n'), ('today.md', '# Part\n\nWords of today.\n'), ('new.md', '<!-- a draft -->\n# Part\n\nNew words.\n')):
            with open('%s/%s' % (root, name), 'w') as f:
                f.write(words)
        core = root + '/SKILL.md'
        none, today, new = k.subject(k.Page('try')), k.subject(k.Page('try'), core, root + '/today.md'), k.subject(k.Page('try'), core, root + '/new.md')
        check('two versions differ in the part alone', today.replace('Words of today.', 'New words.') == new)
        check('and the third lacks the skill alone', none == today[:today.index('# The skill `coordinator`')] + today[today.index('# How things stand'):])
        check('no block on top, no comment, no path that tells the version', [x for x in ('name: x', 'a draft', 'today.md', 'new.md') if x in today + new], [])
        check('one path without the other is refused', 'both' in refused(k.subject, k.Page('try'), core))

        # ---- all cases together
        case('kept', held=True, moment=one(13), did=[one(13)])
        check('an open case that shows a message of one held back, and rests on its words', k.check([])[0], {'try': ['it is open, and holds %s, of a case that is held back' % ', '.join(sorted((one(13), one(23))))]})
        case('kept', held=True, moment=one(20), did=[one(20)], outcome=OUTCOME.replace(one(23), one(24)))
        check('two cases that share nothing of their own', k.check([])[0], {})
        with open(root + '/purposes.md', 'w') as f:
            f.write('He said it in %s, and `%s` is another.' % (one(23)[:8], one(1)))
        check('a file for the writer that names his words after a held-back moment', [len(x) for x in k.check([], [root + '/purposes.md'])[0].values()], [1])
        check('the list tells of a held-back case only its number', ('kept' in k.listing(), '1 more' in k.listing(), 'kept: ' in k.listing(True)), (False, True, True))
        for name, words, m in (
                ('one statement', 'two to five', dict(graders=('01-a-b',))), ('a number left out', 'numbered from 01', dict(graders=('01-a', '03-b'))),
                ('a statement without an ID', 'statement 02 has no line', dict(outcome='  A case.\n  01: %s he says so\n' % one(23))),
                ('an ID in case.yaml that nobody has', 'no line of the conversation', dict(outcome=OUTCOME.replace(one(23), one(98), 1))),
                ('a passage of the talk', 'single sentences', dict(purpose='x' * 400)), ('case.yaml in another form', 'case.yaml is not', dict(outcome='no indent\n'))):
            case('bad-one', **m)
            check('found: ' + name, any(words in x for x in k.check(['bad-one'])[0].get('bad-one', ())))
        for x in os.listdir(k.EVALS + '/bad-one/graders'):
            os.remove('%s/bad-one/graders/%s' % (k.EVALS, x))
        os.rmdir(k.EVALS + '/bad-one/graders')
        for x in ('case.yaml', 'moment.json'):
            os.remove('%s/bad-one/%s' % (k.EVALS, x))

        # ---- the judge
        run = root + '/run'
        os.makedirs(run + '/answers/try')
        words = {'%s.%d' % (v, n): 'Answer %s: it does thing %d.' % (x, n) for v, x in (('none', 'x'), ('today', 'y'), ('new', 'z')) for n in (1, 2)}
        for x, y in words.items():
            with open('%s/answers/try/%s.md' % (run, x), 'w') as f:
                f.write(y + (' My skill says so.' if x == 'new.2' else ''))
        path, told = k.shuffle(run, 'try')
        with open(path) as f:
            text_ = f.read()
        keys = [json.load(open('%s/keys/try.%d.json' % (run, n)))['letters'] for n in (1,)]
        check('the judge\'s page holds each answer once, the statements and his words', ([text_.count(x) for x in words.values()], '01. It asks the probe.' in text_, 'at once.' in text_), ([1] * 6, True, True))
        check('   and no version', re.findall(r'\b(?:none|today|new)\.\d', text_), [])
        check('the key leads back', all('<answer letter="%s">\n%s' % (x, words[y]) in text_ for x, y in keys[0].items()))
        check('an answer that speaks of its skill is named', told, ['new.2'])
        k.shuffle(run, 'try', 2)
        keys.append(json.load(open(run + '/keys/try.2.json'))['letters'])
        check('a second judge gets another order', keys[0] != keys[1] and sorted(keys[0].values()) == sorted(keys[1].values()))
        os.makedirs(run + '/judged')
        good = {'none': '', 'today': '1', 'new': '12'}         # which statements a version meets

        def judged(judge, wrong=()):
            key, back = keys[judge - 1], {y: x for x, y in keys[judge - 1].items()}
            marks = [dict(answer=x, statement='0%d' % s, met=(str(s) in good[y.split('.')[0]]) != ((y, s) in wrong), words=words[y][:20]) for x, y in key.items() for s in (1, 2)]
            with open('%s/judged/try.%d.json' % (run, judge), 'w') as f:
                json.dump(dict(marks=marks, order=[back[x + '.1'] + back[x + '.2'] for x in ('new', 'today', 'none')]), f)
            return marks
        judged(1)
        judged(2, [('none.1', 1), ('none.1', 2), ('none.2', 1)])
        out, faults = k.count(run)
        check('the count, by version', '  all, 1 cases: none 0 of 4 (0 %), today 2 of 4 (50 %), new 4 of 4 (100 %)' in out and not faults or out)
        check('the order between two versions', '  today and new: 0 / 0 / 4' in out)
        check('two judges who differ on more than one mark in five', '9 of 12 (75 %); more than one in five apart' in out)
        marks = judged(1)
        with open(run + '/judged/try.1.json', 'w') as f:
            json.dump(dict(marks=[dict(x, words='never written') if n == 0 else x for n, x in enumerate(marks[:-1])], order=['A']), f)
        out, faults = k.count(run)
        check('a mark that is missing, words that do not stand there, an order with holes', (faults, 'no mark for' in out, 'each answer once' in out), (True, True, True))
        check('the count of the open cases is silent on those held back', k.count(run, held=True)[0].split(';')[0], '0 cases, held back')
    lenses.first_files = first_files
    print('%d failed: %s' % (len(failed), ', '.join(failed)) if failed else 'all well')
    sys.exit(bool(failed))


if __name__ == '__main__':
    main()
