"""test_marks.py: instruction.py, marker.py and marks.py on an invented conversation, without a model. Run it after each change of one."""
import json
import os
import re
import subprocess
import sys
import tempfile

from test_reading import ident, record

HERE = os.path.dirname(os.path.abspath(__file__))
TALK = [('user', 'Please raise the time limit in the settings file. When will the tests run?'),
        ('assistant', "I've raised it in `b.json`. The tests can run:\n1. **Tonight,** with the whole set\n2. **Tomorrow,** once the slow one is mended"),
        ('user', "That's not the file I meant. Undo it, and always ask me before you touch a second one.\n\n2"),
        ('assistant', "You're right, I took the wrong file. I'm undoing it, and I'll tell you when it's done."),
        ('assistant', 'CALL Undo the change'),
        ('assistant', 'The change in `b.json` is undone, and the limit is raised in `a.json`.\n\nA dry run goes through all steps and writes nothing. It took 12 minutes.\n\nShall I mend the slow test now?'),
        ('user', "Yes. But 12 minutes can't be right."),
        ('assistant', 'The slow test is being mended. Two questions will come to you later.')]
A = [['P', 1, 'request', 'Please raise the ... the settings file', 'The curator wants the time limit raised.', 'time limit', 1, '-', ''],
     ['P', 1, 'question', 'When will the tests run?', 'The curator asks when the tests run.', 'test run', 2, '-', ''],
     ['P', 2, 'inform+executionPositive', "I've raised it in `b.json`", 'The limit is raised in b.json.', 'time limit', 1, 1, 'raise the time limit'],
     ['P', 2, 'suggest', '1. **Tonight,** with the whole set', 'The tests could run tonight.', 'test run', 2, 1, 'When will the tests run?'],
     ['P', 2, 'suggest', '2. **Tomorrow,** once ... is mended', 'The tests could run tomorrow.', 'test run', 2, 1, 'When will the tests run?'],
     ['P', 3, 'reject', "That's not the file I meant.", 'The wrong file was changed.', 'time limit', 1, 2, "I've raised it in b.json"],
     ['P', 3, 'request', 'Undo it', 'The curator wants the change undone.', 'time limit', 1, 2, "I've raised it in b.json"],
     ['P', 3, 'request', 'always ask me ... a second one', 'The curator wants to be asked before a second file.', 'time limit', 1, 2, "I've raised it in b.json"],
     ['P', 3, 'answer', '2', 'The curator chooses tomorrow.', 'test run', 2, 2, '2. Tomorrow, once the slow one']]
B_ = [['P', 4, 'retract', 'I took the wrong file', 'The coordinator took the wrong file.', 'time limit', 1, 3, "That's not the file I meant", ['retracts', 2, "I've raised it in b.json"]],
      ['P', 4, 'accept', "I'm undoing it", 'The coordinator is undoing the change.', 'time limit', 1, 3, 'Undo it'],
      ['P', 4, 'promise', "I'll tell you when it's done", 'The coordinator will tell when it is done.', 'time limit', 1, 3, 'Undo it'],
      ['P', 6, 'inform+executionPositive', 'The change in `b.json` ... in `a.json`', 'The change is undone and the limit raised.', 'time limit', 1, 3, 'Undo it'],
      ['P', 6, 'offer', 'Shall I mend the slow test now?', 'The coordinator asks to mend the slow test.', 'test run', 2, 3, '2'],
      ['D', 6, 'dry run', 'A dry run goes ... writes nothing']]
C = [['P', 7, 'answer', 'Yes.', 'The slow test may be mended.', 'test run', 2, 6, 'Shall I mend the slow test now?'],
     ['P', 7, 'reject', "But 12 minutes can't be right", 'The curator doubts the 12 minutes.', 'dry run', 3, 6, 'It took 12 minutes'],
     ['P', 8, 'accept', 'The slow test is being mended', 'The mending has begun.', 'test run', 2, 7, 'Yes.'],
     ['P', 8, 'promise', 'Two questions will come to you later', 'Two questions are put off.', 'open questions', 4, '-', '']]
E = [['E', 1, 'time limit', 'a', 'b'], ['E', 2, 'test run', 'a', 'b'], ['E', 3, 'dry run', 'a', 'b'], ['E', 4, 'open questions', 'a', 'b']]
said = lambda *L: '\n'.join(json.dumps(x) for x in L)


def inside():
    import blocks as B
    import instruction as I
    import marker as K
    import marks as Q
    import reader as R
    with open(HERE + '/SCHEME.md') as f:
        scheme = f.read()
    for x in (*I.ACTS, *I.MEANT, *I.ACROSS, I.DONE, *I.LINKS[1:], *I.CLAIMS):
        assert re.search(r'\*\*%s\*\*' % x, scheme), x + ' is not in SCHEME.md'

    whole = R.Share('00000001..00000008')
    assert [[r['n'] for r in s.own] for s in K.pieces(whole, 'turn')] == [[1, 2], [3, 4, 5, 6], [7, 8]] and len(K.pieces(whole, 300)) > 1 and len(K.pieces(whole, 'stretch')) == 1

    # everything in one answer
    form = K.Form()
    assert '"P", line, act, words, says, subject, episode, to, passage' in form.prompt(whole) and 'conditional' not in form.prompt(whole) and '%' not in re.sub(r'\d+ ?%', '', form.task % '')
    assert 'conditional' in K.Form(all=True).task and 'episode' not in K.Form(to=False).task.replace('episodes', '')[:3000]
    got = form.sort(whole, [['answer', said(*A, *B_, *C, *E, ['P', 7, 'promise', 'no such words here', 'x', 'x', 1, 1, ''], ['P', 8, 'inform', 'being mended', 'x', 'x', 1, 1, 'the settings', ['retracts', 2, 'x']], ['Z'])]])
    assert got['ended'] and not got['unread'] and not got['uncovered'] and len(got['wrong']) == 2, got['wrong']
    K.write([(whole, got)], 't', 'test')
    M = Q.Marks('t')
    i = lambda n, k: '%s.%d' % (ident(n), k)
    act = {k: p['act'] for k, p in M.points.items()}
    assert act[i(3, 4)] == 'accept' and M.points[i(3, 4)]['was'] == 'answer' and M.points[i(3, 4)]['to'][0]['id'] == i(2, 3), M.points[i(3, 4)]
    assert M.points[i(4, 1)]['retracts'][0]['id'] == i(2, 1) and M.points[i(7, 1)]['act'] == 'accept', M.points[i(4, 1)]
    made = [p for p in M.points.values() if p.get('made')]
    assert len(made) == 1 and M.words(made[0]) == 'It took 12 minutes.' and M.points[i(7, 2)]['to'][0]['id'] == made[0]['id'], made
    assert [e['id'] for e in M.episodes.values()] == [i(1, 1), i(1, 2), i(7, 2), i(8, 3)] and M.points[i(6, 2)]['episode'] == i(1, 2), M.episodes
    assert M.names[0]['name'] == 'dry run'
    state = {p['id']: (s, by) for s, by, p, _ in M.owed()}
    assert state[i(1, 1)] == ('open again', i(3, 1)) and state[i(1, 2)] == ('closed', i(3, 4)), state         # their choice among the ways that answered it
    for p in (p for p in M.points.values() if p['id'] == i(3, 3)):
        p['more'] = ['standing']
    M.memo.clear()
    assert M.state(M.points[i(1, 1)]) == ('said to be done', i(6, 1))           # rejected, and then done by way of "Undo it"; a rule doesn't hold it open
    assert state[i(3, 2)][0] == state[i(4, 2)][0] == state[i(4, 3)][0] == 'said to be done' and state[i(3, 1)][0] == 'answered', state           # admitted, and so not closed
    assert state[i(3, 4)][0] == 'open' and state[i(7, 1)][0] == 'taken on' and state[i(3, 3)][0] == 'open' and state[i(7, 2)][0] == 'open', state
    covered, again, near = M.yes(M.points[i(7, 1)])
    assert [q['id'] for q in covered] == [i(6, 2)] and not again and not near

    # the same words read again keep their numbers, and what the script had made too
    before = {k: (p['at'], p['act']) for k, p in M.points.items()}
    K.write([(whole, got)], 't', 'test')
    assert before == {k: (p['at'], p['act']) for k, p in Q.Marks('t').points.items()}

    # a turn at a time: the ground and the points that wait are shown, and nothing before the turn may be marked
    asked, answers = [], [said(*A[:5], *E[:2], ['Z']), said(*A[5:], *B_, ['Z']), said(*C[:3], ['P', 7, 'reject', "But 12 minutes can't be right", 'The curator doubts the 12 minutes.', 'dry run', 3, 'B1', ''], ['P', 1, 'inform', 'Please raise', 'x', 'x', 1, '-', ''], E[2], ['Z'])]
    R.Reading.turn = lambda self, job, text, session, again=False: (asked.append(text), (answers.pop(0) if answers else said(['Z']), True))[1]
    out = os.environ['READING_TEST'] + '/run'
    a = dict(out=out, name='', lanes=1, stretches=['00000001..00000008'], readings={'5': dict(reader='middle', effort='low', cut='turn'), '7': dict(reader='small', effort='low', cut='turn', to=False), '8': dict(reader='middle', effort='low', cut='stretch', checks='7')})
    K.names(a, ['small=x', 'middle=y', 'large=z'])
    K.Run(a, '5').go()
    assert len(asked) == 3 and '<waiting>' not in asked[0] and 'B1 curator, request, said to be done: The curator wants the time limit raised.' in asked[1] and 'B1 curator, request, open again: ' in asked[2], asked[1:]
    assert '1. time limit' in asked[2] and 'coordinator, offer, no word yet: The coordinator asks to mend' in asked[2] and 'Mark the lines from §7 on' in asked[2], asked[2]
    M = Q.Marks('5')
    assert M.points[i(6, 2)]['episode'] == i(1, 2) and not any(p['subject'] == 'x' for p in M.points.values()), M.points[i(6, 2)]
    assert state[i(1, 1)] == {p['id']: (s, by) for s, by, p, _ in M.owed()}[i(1, 1)]

    # without the places, and then checked by another reader; one lane, since the invented answers come in a fixed order
    answers += [said(*[x[:6] for x in L], ['Z']) for L in (A[:5], A[5:] + B_[:5], C)]
    K.Run(a, '7').go()
    assert 'to' not in Q.Marks('7').points[i(3, 2)]
    asked.clear()
    answers.append(said(['P', 1, 'request', '#1', '', '', 1, '-', ''], ['P', 2, 'inform+executionPositive', '#3', '', '', 1, 1, 'raise the time limit'], A[1], *E[:2], ['Z']))
    K.Run(a, '8').go()
    assert '#3 §2 inform+executionPositive' in asked[0], asked[0][-3000:]
    assert Q.Marks('8').points[i(2, 1)]['says'] == 'The limit is raised in b.json.'

    # the later goes
    def answer(self, label, role, text, session, again=False):
        asked.append(text)
        if 'Hold it against every name' in text:
            n = int(re.search(r'(\d+)\. curator, request: "always ask', text)[1])
            return said(*[[k, 'standing'] if k == n else [k] for k in range(1, len(re.findall(r'^\d+\. ', text, re.M)) + 1)]), True
        if 'wide topic' in text:
            return said(['the work', 'the time limit', [1]], ['the work', 'tests', list(range(2, len(re.findall(r'^\d+\. ', text, re.M)) + 1))]), True
        n = int(re.search(r'(\d+)\. curator, accept', text)[1])
        return said(*[[k, 'settled', 'a'] if k == n else [k, '-'] for k in range(1, len(re.findall(r'^\d+\. ', text, re.M)) + 1)]), True
    K.Sessions.call = answer
    K.over(a, 'extras', 't', 'large', 'low')
    K.over(a, 'topics', 't', 'large', 'low')
    K.over(a, 'closings', 't', 'large', 'low')
    M = Q.Marks('t+extras-t.large+closings-t.large')
    assert M.points[i(3, 3)]['more'] == ['standing'] and M.state(M.points[i(3, 4)])[0] == 'said to be done', (M.points[i(3, 3)], M.state(M.points[i(3, 4)]))

    # two readings side by side, and joined
    import pilot as P
    text = P.agree(a, 't', '5')
    assert '17 of them in common' in text and re.search(r'accept +\d and +\d, both +\d: 1.00', text), text
    P.join(a, '7', '5', '7and5')
    J = Q.Marks('7and5')
    assert len([p for p in J.points.values() if not p.get('made')]) == 18 and J.points[i(3, 2)]['to'][0]['id'] == i(2, 1), J.points[i(3, 2)]
    print('all well')


if __name__ == '__main__':
    if sys.argv[1:] == ['inside']:
        sys.path.insert(0, HERE)
        import blocks
        blocks.W.BACKUP, blocks.W.LIVE = os.environ['READING_TEST'], os.environ['READING_TEST'] + '/none'
        inside()
    else:
        with tempfile.TemporaryDirectory() as d:
            guid, raw = 'aaaaaaaa-0000-4000-8000-000000000000', d + '/projects/-home-user-fortress'
            os.makedirs(d + '/workbench/conversation')
            os.makedirs(raw)
            lines = [record(n, kind, text, n) for n, (kind, text) in enumerate(TALK, 1)]
            for path in (d + '/workbench/conversation/%s.start.jsonl' % guid, '%s/%s.jsonl' % (raw, guid)):
                with open(path, 'w') as f:
                    f.writelines(json.dumps(x, separators=(',', ':')) + '\n' for x in lines)
            sys.exit(subprocess.run([sys.executable, __file__, 'inside'], env=dict(os.environ, READING_TEST=d, READING_BASE=d + '/workbench')).returncode)
