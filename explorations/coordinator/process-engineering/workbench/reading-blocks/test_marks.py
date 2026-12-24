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
# a second talk, for what the scripts make of the marks: 9 to 23
OWED = [('user', 'One use for the index is my letters. Can it find a name? Build me a hook that counts my calls.'),
        ('assistant', 'It can find a name. First I write down what you want, then I build the index, and at the end you get one page with the questions that only you can answer. The notes are saved.'),
        ('assistant', 'What you want is written down.'),
        ('assistant', 'Shall I read the old letters tonight? Shall I mend the printer? Shall I paint the door? Shall I order paper?'),
        ('user', 'Yes, mend the printer. The letters wait until I am back. No paint.'),
        ('assistant', 'May I order ink? Shall I read the old letters this evening?'),
        ('user', 'Go ahead with the ink'),
        ('assistant', 'The hook counts your calls now.'),
        ('user', 'Good, the hook is right.'),
        ('assistant', 'The printer is mended.'),
        ('user', 'It still jams. And I never said that the letters are mine.'),
        ('assistant', 'You never said it. I wrote that down by myself.'),
        ('assistant', 'The name is found.'),
        ('assistant', 'A hook is on the shelf.'),
        ('user', 'Not that hook, thank you.')]
TALK += OWED
said = lambda *L: '\n'.join(json.dumps(x) for x in L)


def owed(B, K, Q):
    """"A line stays open until a commit or your own word closes it." The marks are set by hand here; the question is what the scripts make of them."""
    n, text, L = __import__('collections').Counter(), {t.id: t for t in B.texts()}, []
    i = lambda k, m: '%s.%d' % (ident(k), m)

    def point(k, act, words, *to, **more):
        n[k] += 1
        a = text[ident(k)].text.index(words)
        L.append(dict(id=i(k, n[k]), at=[a, a + len(words)], act=act, more=more.pop('more', []), says='the reader says so', subject=more.pop('subject', 'x'), to=[dict(seek=t) if ' ' in t else dict(id=t) for t in to], **more))
    done = [__import__('instruction').DONE]
    point(9, 'inform', 'One use for the index is my letters.')
    point(9, 'question', 'Can it find a name?')
    point(9, 'request', 'Build me a hook that counts my calls.')
    point(10, 'answer', 'It can find a name.', i(9, 2))
    point(10, 'promise', 'First I write down what you want', i(9, 3))
    point(10, 'promise', 'then I build the index', i(9, 3))
    point(10, 'promise', 'you get one page with the questions that only you can answer', i(9, 3))
    point(10, 'inform', 'The notes are saved.', more=done)
    point(11, 'inform', 'What you want is written down.', i(10, 2), more=done)
    for words in ('Shall I read the old letters tonight?', 'Shall I mend the printer?', 'Shall I paint the door?', 'Shall I order paper?'):
        point(12, 'offer', words)
    point(13, 'accept', 'Yes, mend the printer.', i(12, 2))
    point(13, 'inform', 'The letters wait until I am back.', i(12, 1), more=['deferred'])
    point(13, 'reject', 'No paint.', i(12, 3))
    point(14, 'offer', 'May I order ink?')
    point(14, 'offer', 'Shall I read the old letters this evening?', restates=[dict(id=i(12, 1))])
    point(15, 'accept', 'Go ahead with the ink', i(14, 1))
    point(16, 'inform', 'The hook counts your calls now.', i(9, 3), more=done)
    point(17, 'accept', 'the hook is right.', i(16, 1))
    point(18, 'inform', 'The printer is mended.', i(12, 2), more=done)
    point(19, 'reject', 'It still jams.', i(18, 1))
    point(19, 'reject', 'I never said that the letters are mine.')
    point(20, 'retract', 'I wrote that down by myself.', i(19, 2))
    point(21, 'inform', 'The name is found.', 'can it find a name', more=done)
    K.keep('marks-hand', L, 'by hand', 'conversation')
    state = lambda M: {p['id']: (s, by) for s, by, p, _ in M.owed()}

    def with_(k, m, **fields):          # the same marks, with one point changed
        K.keep('marks-hand', [dict(p, **fields) if p['id'] == i(k, m) else p for p in L], 'by hand', 'conversation')
        return Q.Marks('hand')
    M = Q.Marks('hand')
    now = state(M)
    # the curator's yes to what says that it is done closes, and nothing that the coordinator says does
    assert now[i(9, 3)] == ('closed', i(17, 1)) and now[i(9, 2)] == ('answered', i(10, 1)), now
    assert [k for k, v in now.items() if v[0] in Q.CLOSED] == [i(9, 3)], now
    # a step that is done finishes itself, and no other step of the same wish; that the wish is done finishes none
    assert now[i(10, 2)] == ('said to be done', i(11, 1)) and now[i(10, 3)] == now[i(10, 4)] == ('open', ''), now
    assert ('for the same wish there was said to be done', i(16, 1)) in M.hints(M.points[i(10, 4)])
    # finished work without a tie changes nothing, and one found by a search is a hint alone
    assert i(10, 5) not in {by for _, by in now.values()} and ('perhaps, by a search for its words', i(21, 1)) in M.hints(M.points[i(9, 2)]) and now[i(9, 2)][1] != i(21, 1)
    # a correction that was admitted stays on the list
    assert now[i(19, 2)] == ('admitted', i(20, 1)), now
    # what is done about an offer is done about the yes to it, and a fault opens it again
    assert now[i(13, 1)] == ('open again', i(19, 1)) and now[i(15, 1)] == ('open', ''), now
    # a yes with a condition or a doubt closes nothing; a yes to words closes no request; a later fault opens what was closed
    assert state(with_(17, 1, more=['conditional']))[i(9, 3)] == state(with_(17, 1, more=['uncertain']))[i(9, 3)] == ('said to be done', i(16, 1))
    assert state(with_(16, 1, act='answer', more=[]))[i(9, 3)] == ('words only', i(16, 1))
    assert state(with_(19, 1, to=[dict(id=i(16, 1))]))[i(9, 3)] == ('open again', i(19, 1))
    # a yes that reaches a point only over a repetition closes nothing, nor does a point that takes another's place
    again = state(with_(9, 2, act='request', restates=[]))
    assert again[i(9, 2)][0] == 'words only'
    K.keep('marks-hand', [dict(p, restates=[dict(id=i(9, 2))]) if p['id'] == i(9, 3) else dict(p, act='request') if p['id'] == i(9, 2) else p for p in L], 'by hand', 'conversation')
    M = Q.Marks('hand')
    assert state(M)[i(9, 2)] == ('said to be done', i(16, 1)) and i(9, 3) not in state(M), state(M)
    M = with_(19, 1, replaces=[dict(id=i(9, 2))])
    assert state(M)[i(9, 2)][0] == 'answered' and ('perhaps replaced', i(19, 1)) in M.hints(M.points[i(9, 2)])
    # a tie to words that no point holds leads to none, also where the message has one point alone
    M = with_(22, 1)
    K.keep('marks-hand', L + [dict(id=i(22, 1), at=[0, 23], act='answer', more=[], says='x', subject='x', to=[dict(id=ident(17), at=[0, 4])])], 'by hand', 'conversation')
    assert Q.Marks('hand').points[i(22, 1)]['to'] == [dict(id=ident(17), at=[0, 4])]
    # words of the curator's that no point holds are shown
    assert Q.Marks('hand').loose(3) == [] and [(i_, text[i_].text[slice(*at)]) for i_, at in M.loose(3)] == [], M.loose(3)
    K.keep('marks-hand', [p for p in L if p['id'] != i(13, 2)], 'by hand', 'conversation', [ident(13)])
    M = Q.Marks('hand')
    assert [(i_, text[i_].text[slice(*at)]) for i_, at in M.loose()] == [(ident(13), 'The letters wait until I am back')], M.loose()
    assert '"The letters wait until I am back' in shown(Q, 'hand', '--context', 'letters') and '"The letters wait until I am back' in shown(Q, 'hand', '--owed')
    # so are sentences of the coordinator's that sound like a promise, in the texts that were read
    assert [(i_, text[i_].text[slice(*at)]) for i_, at in M.unheld()] == [], M.unheld()
    K.keep('marks-hand', [p for p in L if B.bare(p['id']) != ident(10)], 'by hand', 'conversation', [ident(10)])
    assert [text[i_].text[slice(*at)][:28] for i_, at in Q.Marks('hand').unheld()] == ['First I write down what you '], Q.Marks('hand').unheld()
    # an offer that the curator only asked about still waits for them, and one that they refused doesn't
    M = with_(9, 1)
    assert [p['id'] for p in M.for_curator() if p['act'] == 'offer'] == [i(12, 1), i(12, 4), i(14, 2)], [p['id'] for p in M.for_curator()]
    # a commit closes what its message names
    named, Q.named = Q.named, lambda: {i(10, 4): ('0a1b2c3d4e', '2026-01-01T10:30:00.000Z')}
    M = with_(9, 1)
    assert state(M)[i(10, 4)] == ('closed', '0a1b2c3d4e') and state(M)[i(10, 3)] == ('open', '')
    Q.named = named

    # a yes: each offer around it with its fate, none left out
    covered, others = M.yes(M.points[i(13, 1)])
    fate = {q['id']: (f, by) for f, by, q in others}
    assert [q['id'] for q in covered] == [i(12, 2)] and fate[i(12, 1)] == ('put off', i(13, 2)) and fate[i(12, 3)] == ('refused', i(13, 3)) and fate[i(12, 4)] == ('untouched', ''), fate
    fate = {q['id']: (f, by) for f, by, q in M.yes(M.points[i(15, 1)])[1]}
    assert fate[i(14, 2)] == ('put off, if it is the same offer as ' + i(12, 1), i(13, 2)) and fate[i(12, 2)][0] == 'covered', fate
    out = shown(Q, 'hand', '--yes', ident(13))
    assert 'covers: %s' % i(12, 2) in out and '"Shall I mend the printer?"' in out and 'beside it, untouched: %s' % i(12, 4) in out and 'the reader says so' not in out, out
    # what a worker gets: the curator's own words, a yes with what it answers, and nothing told in other words
    out = shown(Q, 'hand', '--context', 'letters|printer')
    assert '"One use for the index is my letters."' in out and '.1 accept to %s: "Shall I mend the printer?"' % i(12, 2) in out and 'the reader says so' not in out and 'Shall I paint' not in out, out
    assert '%s 01-01 10:09' % ident(9) in out and len(shown(Q, 'hand', '--context', 'e', '--length', '700')) < 900
    out = shown(Q, 'hand', '--owed')
    assert out.index('Nobody has said') < out.index('"you get one page with') < out.index('The coordinator says that') < out.index(' "First I write down') and 'by %s 01-01 10:11, "What you want is written down."' % i(11, 1) in out and i(9, 3) + ' ' not in out.split('== It waits')[0].replace('closed', ''), out
    assert 'closed | ' + i(9, 3) in shown(Q, 'hand', '--owed', '--closed')
    # the way back goes on over words from before, by a search
    chain, end = M.back(M.points[i(21, 1)])
    assert [p['id'] for p in chain] == [i(21, 1), i(9, 2)] and chain[1]['searched'] == 'can it find a name', chain


def newest(K, Q, R):
    """The program that reads part after part: all steps, the proof, a stop where a known line is closed, and nothing twice."""
    import newest as N
    folder, asked = os.environ['READING_TEST'] + '/newest', []
    os.makedirs(folder)
    with open(folder + '/known.json', 'w') as f:
        json.dump(dict(known=[dict(id=ident(9), words='a hook that counts my calls', what='the hook', gaps='')]), f)
    a = dict(out=folder, name='n', **{'from': '2026-01-01'}, part=1000, size=100000, lanes=2, known=os.path.relpath(folder + '/known.json', HERE), dollars=dict.fromkeys(('read', 'cut', 'extras', 'claims', 'again', 'topics'), 1), minutes=1,
             steps=[['read', 'middle', 'low'], ['cut', 'small', 'low'], ['extras', 'small', 'low'], ['claims', 'small', 'low'], ['again', 'middle', 'low'], ['topics', 'large', 'low']])
    K.names(a, ['small=x', 'middle=y', 'large=z'])
    # an ended context of the invented talk
    one = N.W.everything()[0]
    N.W.everything = lambda base=None: ([one[0]._replace(open=False)] + one[1:], N.W_held)
    N.W_held = {}
    lines = {t.id: t for t in N.B.texts()}

    def turn(self, job, text, session, again=False):
        asked.append(job.label)
        rows = {r['id'][:13]: r['n'] for r in job.check.rows}
        return said(*[['N', n] for i, n in rows.items() if i in lines and lines[i].who == 'curator' and i not in (ident(9), ident(17))], ['P', rows[ident(9)], 'request', 'Build me a hook that counts my calls.', 'The curator wants a hook.', 'hook', 1, '-', ''], ['P', rows[ident(9)], 'question', 'One use for ... find a name?', 'x', 'x', 1, '-', ''],
                    ['P', rows[ident(16)], 'inform+executionPositive', 'The hook counts your calls now.', 'x', 'hook', 1, rows[ident(9)], 'a hook that counts'], ['P', rows[ident(17)], yes[0], 'the hook is right', 'x', 'hook', 1, rows[ident(16)], 'The hook counts'], ['E', 1, 'x', 'x', 'x'], ['Z']), True

    def call(self, label, role, text, session, again=False):
        asked.append(label)
        n = len(re.findall(r'^\d+\. ', text, re.M))
        return said(['Z']) if label.startswith('again') else said(['the work', 'all', list(range(1, n + 1))]) if label.startswith('topics') else said(*[[k, 'ab'] if label.startswith('cut') else [k] for k in range(1, n + 1)]), True
    was, R.Reading.turn, K.Sessions.call, N.Newest.quotes, yes = (R.Reading.turn, K.Sessions.call), turn, call, lambda self, contexts: None, ['question']
    run = N.Newest(a)
    run.run()
    assert [x.split(':')[0] for x in asked] == ['read', 'cut', 'extras', 'again', 'topics'] and run.proof(run.is_read(run.parts()))[0], asked
    run.locked.close()
    again = N.Newest(a)
    again.run()                                     # nothing is left to do
    assert len(asked) == 5, asked
    again.locked.close()
    yes[0] = 'accept'                               # now the curator says that the hook will do, and the list of known lines says that it won't
    a['size'] = 90000                               # the steps are done anew
    for x in os.listdir(folder + '/part-1/talk/sessions'):          # else the answer to the same question would do
        os.remove(folder + '/part-1/talk/sessions/' + x)
    for _ in range(2):                              # the same command doesn't go past it either
        run = N.Newest(dict(a, out=folder))
        try:
            run.run()
            assert 0, 'it went on past a proof that failed'
        except SystemExit as stop:
            assert 'No other part is started' in str(stop), stop
        run.locked.close()
    assert asked[5].startswith('read') and 'CLOSED WRONGLY' in open(folder + '/proof-part-1.txt').read(), asked
    R.Reading.turn, K.Sessions.call = was


def shown(Q, *what):
    import contextlib
    import io
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        Q.main(*what)
    return out.getvalue()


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
    assert state[i(1, 1)] == ('open again', i(3, 1)) and state[i(1, 2)] == ('answered', i(2, 3)), state         # their choice among the ways that answered it is a yes to one, no word that the answer will do
    assert state[i(3, 2)] == ('said to be done', i(6, 1)) and state[i(4, 2)] == state[i(4, 3)] == ('open', '') and state[i(3, 1)] == ('admitted', i(4, 1)), state           # the promises on it have to be seen to by themselves
    assert state[i(3, 4)][0] == 'open' and state[i(7, 1)][0] == 'taken on' and state[i(3, 3)][0] == 'open' and state[i(7, 2)][0] == 'open' and not {s for s, _ in state.values()} & set(Q.CLOSED), state
    covered, others = M.yes(M.points[i(7, 1)])
    assert [q['id'] for q in covered] == [i(6, 2)] and not others

    # the same words read again keep their numbers, and what the script had made too
    before = {k: (p['at'], p['act']) for k, p in M.points.items()}
    K.write([(whole, got)], 't', 'test')
    assert before == {k: (p['at'], p['act']) for k, p in Q.Marks('t').points.items()}

    # a point that holds two things is cut, and what led to it leads to the piece that it named; the pieces keep their numbers when all is written again
    asked = []
    def cutter(self, label, role, text, session, again=False):
        asked.append(text)
        return said(*[[n, 'a', ['b', 'request', 'The curator wants a yes from nobody.']] if 'Yes, mend' in x else [n, 'ab'] for n, x in enumerate(re.findall(r'^\d+\. .*$', text, re.M), 1)]), True
    first, K.Sessions.call = K.Sessions.call, cutter
    os.makedirs(os.environ['READING_TEST'] + '/run', exist_ok=True)
    b = dict(out=os.environ['READING_TEST'] + '/run', name='', lanes=1, stretches=['00000009..0000000f'], readings={'c': dict(reader='middle', effort='low', cut='stretch')})
    K.names(b, ['small=x', 'middle=y', 'large=z'])
    late = R.Share('00000009..0000000f')
    line = {r['id'][:8]: r['n'] for r in late.rows}
    n9, n12, n13, n15 = (line['%08x' % k] for k in (9, 12, 13, 15))
    got = K.Form().sort(late, [['answer', said(['P', n9, 'question', 'Can it find a name?', 'x', 'x', 1, '-', ''], ['P', n12, 'offer', 'Shall I mend the printer?', 'x', 'x', 1, '-', ''], ['P', n13, 'accept', 'Yes, mend the printer. The letters wait until I am back.', 'The curator says yes.', 'x', 1, n12, 'mend the printer'],
        ['P', n15, 'inform', 'Go ahead with', 'x', 'x', 1, n13, 'the letters wait', ['to', n13, '']], ['E', 1, 'x', 'x', 'x'], ['Z'])]])
    K.write([(late, got)], 'c', 'test')
    for _ in range(2):
        K.over(b, 'cut', 'c', 'small', 'low')
        M = Q.Marks('c')
        assert [(p['id'], p['act'], M.words(p)) for p in M.points.values() if p['id'].startswith(ident(13))] == [(i(13, 1), 'accept', 'Yes, mend the printer.'), (i(13, 2), 'request', 'The letters wait until I am back.')], list(M.points.values())
        assert [t['id'] for t in M.points[i(15, 1)]['to']] == [i(13, 2), ident(13)] and M.points[i(13, 2)]['to'][0]['id'] == i(12, 1), M.points[i(15, 1)]
        K.write([(late, got)], 'c', 'test')
        assert [p['id'] for p in Q.Marks('c').points.values() if p['id'].startswith(ident(13))] == [i(13, 1)]
    assert len(asked) == 1, len(asked)
    K.Sessions.call = first

    # the sentence of a point: never, or only where its words can't be understood alone; the later goes then get the words
    assert K.Form().RULES_KEY == K.Form(says='always').RULES_KEY and '- says:' in K.Form().task
    never, needed = K.Form(says='never'), K.Form(says='needed')
    assert '"P", line, act, words, subject, episode, to, passage' in never.task and '- says' not in never.task and '"says"' not in never.task and 'mend what' not in never.task
    assert '"undo it first", "The curator wants' in needed.task and '"I took the wrong file", "", "settings file"' in needed.task and '%' not in re.sub(r'\d+ ?%', '', (never.task + needed.task) % ('', ''))
    B1 = [['P', n9, 'question', 'Can it find a name?', 'search', 1, '-', ''], ['P', n12, 'offer', 'Shall I mend the printer?', 'printer', 1, '-', ''], ['P', n13, 'accept', 'Yes, mend the printer. The letters wait until I am back.', 'printer', 1, n12, 'mend the printer', ['to', n9, '']]]
    N1 = [x[:4] + ['The curator says yes.' if x[1] == n13 else ''] + x[4:] for x in B1]
    end = [['E', 1, 'x', 'x', 'x'], ['Z']]
    assert len(K.Form().sort(late, [['answer', said(*N1, *end)]])['wrong']) == 2 and len(never.sort(late, [['answer', said(*N1, *end)]])['wrong']) == 3
    for says, form, lines, piece in (('never', never, B1, ['b', 'request']), ('needed', needed, N1, ['b', 'request', ''])):
        got = form.sort(late, [['answer', said(*lines, *end)]])
        assert not got['wrong'] and len(got['good']) == 4, got['wrong']
        K.write([(late, got)], says, 'test')
        asked, c = [], dict(b, says=says)
        def later(self, label, role, text, session, again=False):
            asked.append(text)
            return said(*[[n, 'a', piece] for n, _ in enumerate(re.findall(r'^\d+\. .*$', text, re.M), 1)]) if label.startswith('cut') else said(['Z']) if label.startswith('again') else said(['all', 'all', [1, 2]]), True
        K.Sessions.call = later
        for go in ('cut', 'again', 'topics'):
            assert not K.over(c, go, says, 'small', 'low')
        assert len(asked) == 3 and ('one plain sentence' in asked[0]) == (says == 'needed'), asked
        assert '1. curator, question: (search) "Can it find a name?"\n' in asked[1] and ('accept: (printer) "Yes, mend the printer."' + ' = The curator says yes.' * (says == 'needed') + '\n') in asked[1], asked[1]
        assert '4. curator, request: (printer) "The letters wait until I am back."\n' in asked[1] and '1. search (Can it find a name?)' in asked[2], asked[1:]
        assert ('The curator says yes.' if says == 'needed' else 'accept: Yes, mend the printer.') in shown(Q, says, '--kind', 'accept', '--says')
    K.Sessions.call = first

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
        assert 0, text[:300]
    K.Sessions.call = answer
    K.over(a, 'extras', 't', 'large', 'low')
    K.over(a, 'topics', 't', 'large', 'low')
    M = Q.Marks('t+extras-t.large+topics-t.large')
    assert M.points[i(3, 3)]['more'] == ['standing'] and M.points[i(3, 3)]['topic'] == ['the work', 'the time limit'], M.points[i(3, 3)]

    owed(B, K, Q)

    newest(K, Q, R)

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
