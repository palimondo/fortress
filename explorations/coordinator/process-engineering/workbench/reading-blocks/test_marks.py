"""test_marks.py: the programs of .claude/skills/coordinator/scripts/annotate/ on an invented conversation, without a model. Run it after each change of one."""
import contextlib
import functools
import io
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
OWED = [('user', 'One use for the register is my letters. Can it find a name? Build me a hook that counts my calls.'),
        ('assistant', 'It can find a name. First I write down what you want, then I build the register, and at the end you get one page with the questions that only you can answer. The notes are saved.'),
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
# a third talk, by itself, for what the lists put first, fold and leave out: 1 to 40. "between" is a text between two calls
LISTS = [('user', 'Order the seeds for spring. Is the shed dry? Mend the gate. Put the paint on the shopping list. Always lock the shed.'),
         ('assistant', "The gate is on the list for Saturday. The paint is on the list. I've recorded the rule about the shed."),
         ('user', 'I said it before: order the seeds. And is the shed dry or not?'),
         ('assistant', 'The seeds are ordered. The shed is dry. The roof of it comes back to you once the rain stops.'),
         ('between', "I'm looking for the ladder now. I'll bring you the bill when it comes."),
         ('assistant', 'CALL Look for the ladder'),
         ('assistant', 'The hedge has three ways:\n1. **Cut it low,** which it may not outlive\n2. **Cut one side,** and the other in autumn, for 40 crowns\n3. Leave it\n\nRecommendation: 2.\n\nThe fence is rotten as well, and the nails are here. Shall I paint the fence?\n\nThe wall is yours to decide.'),
         ('user', 'It sounds reasonable to go with 2. But I want to see the neighbours first, are they back at all?'),
         ('assistant', 'They come back on Sunday. The hedge goes into batch 7, with the birds left in peace: that is my own narrowing. The roots wait for item 12. Batch 7 waits for your go.'),
         ('user', 'About the fence and the nails, fine by me.'),
         ('assistant', 'May I burn the leaves? Shall I sweep the yard?'),
         ('user', 'Burn them. EXACTLY what I meant about the wall.'),
         ('assistant', 'The leaves are burnt. May I sweep the yard now? The broom could go to the shed.'),
         ('user', 'There is ash all over the path! Why did it take so long? And the yard, not today. The dog needs a new house, a red one. The cat too. A bowl as well. And a brush.'),
         ('assistant', 'It took long since the leaves were wet. The dog gets its house: I start on Monday.'),
         ('user', 'Wet is no reason. The birds are what I care about in the hedge.'),
         ('assistant', 'Dog, day one: the boards are here. Shall I open the hedge batch? The hedge is not begun.'),
         ('assistant', 'The first wall of the house stands.'),
         ('user', 'I said a red one, that was a slip, I meant a blue one. Never mind the cat. The shed needs a lamp.'),
         ('assistant', "Yes. I'm buying the lamp today."),
         ('assistant', 'The lamp is bought. The wires for it come next week.'),
         ('assistant', 'Shall I write the lamp into the book as a rule? Shall I clean the oven, and shall I fix the tap? Which colour for the door?'),
         ('user', 'Yes, write it down. Yes, the oven and the tap.'),
         ('assistant', 'The lamp stands in the book, on the list of rules. The oven is clean. It took 3 hours. The tap waits until the plumber comes. The door gets grey, as the book says.'),
         ('assistant', 'I could paint the roof in spring.'),
         ('assistant', 'Shall I paint the roof in spring, or now?'),
         ('user', 'Now. Should we air the beds and the attic?'),
         ('assistant', 'The beds: yes, tomorrow. The attic: no, it is full. The well waits until the frost is over.'),
         ('assistant', 'As I said, the well has to wait for the frost.'),
         ('assistant', 'The gate has two colours to choose from:\n1. **Green,** as before\n2. **Blue,** like the door'),
         ('assistant', 'Shall I sell the cart?'),
         ('user', 'Sell the cart, but not to Tom.'),
         ('assistant', 'The pump gets two pipes. I could stop the pump at noon. Do you want me to stop it then?'),
         ('user', 'No. Paint the stairs white. And the rail as well.'),
         ('assistant', 'The pump now runs on four pipes. The rail is painted after the stairs.'),
         ('assistant', 'Two brushes are worn out. They get replaced on Monday.\n\nThe stairs need two coats. The second one comes on Tuesday.'),
         ('user', 'You broke the vase by haste. Fix the script for the lamps.'),
         ('assistant', 'The haste is on the held list for later. The script now reads the restated PLAN and counts the lamps.'),
         ('assistant', 'The mats stay brown.\n\nThe rug goes to the hall, unless you object.'),
         ('assistant', 'The cellar is dry now, ' + ' '.join('and shelf %d of it is swept and stands where it stood before' % n for n in range(1, 21)) + '.')]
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
    point(9, 'inform', 'One use for the register is my letters.')
    point(9, 'question', 'Can it find a name?')
    point(9, 'request', 'Build me a hook that counts my calls.')
    point(10, 'answer', 'It can find a name.', i(9, 2))
    point(10, 'promise', 'First I write down what you want', i(9, 3))
    point(10, 'promise', 'then I build the register', i(9, 3))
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
    # what is said of a point that a later go took for the same is a hint: the wish stays as it is, and each keeps its own state
    again = state(with_(9, 2, act='request', restates=[]))
    assert again[i(9, 2)][0] == 'words only'
    K.keep('marks-hand', [dict(p, restates=[dict(id=i(9, 2))]) if p['id'] == i(9, 3) else dict(p, act='request') if p['id'] == i(9, 2) else p for p in L], 'by hand', 'conversation')
    M = Q.Marks('hand')
    assert state(M)[i(9, 2)] == ('words only', i(10, 1)) and state(M)[i(9, 3)] == ('closed', i(17, 1)), state(M)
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
    assert '"The letters wait until I am back' in shown(Q, 'hand', '--context', 'letters') and '"The letters wait until I am back' in shown(Q, 'hand', '--owed', '--loose')
    assert '1 pieces of your words' in shown(Q, 'hand', '--owed') and '"The letters wait' not in shown(Q, 'hand', '--owed')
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
    assert fate[i(14, 2)] == ('put again after it was put off, if it is the same offer as ' + i(12, 1), i(13, 2)) and fate[i(12, 2)][0] == 'covered', fate
    out = shown(Q, 'hand', '--yes', ident(13))
    assert 'covers: %s' % i(12, 2) in out and '"Shall I mend the printer?"' in out and 'beside it, untouched: %s' % i(12, 4) in out and 'the reader says so' not in out.replace('(gloss: the reader says so)', ''), out
    assert text[ident(13)].text in out and '   | ' + text[ident(12)].text in out, out           # the message and what it answers, whole
    # what a worker gets: the curator's own words, a yes with what it answers, and nothing told in other words
    out = shown(Q, 'hand', '--context', 'letters|printer')
    assert '"One use for the register is my letters."' in out and '.1 accept to %s: "Shall I mend the printer?"' % i(12, 2) in out and 'the reader says so' not in out.replace('(gloss: the reader says so)', '') and 'Shall I paint' not in out, out
    assert '%s 01-01 10:09' % ident(9) in out and len(shown(Q, 'hand', '--context', 'e', '--length', '700')) < 900
    out = shown(Q, 'hand', '--owed')
    assert out.index('You found fault') < out.index('It still jams.') < out.index('nobody says that it is done (') < out.index('"you get one page with') < out.index('nobody says where that went') < out.index('I never said that the letters') < out.index('It waits for you'), out
    assert '"First I write down' not in out and '1 the coordinator says are done: --said' in out and '1 it answered: --answered' in out and '1 are closed, by a commit or your own word: --closed' in out, out
    assert '\n%s 01-01 10:10 the coordinator, promise, said to be done: "First I write down what you want"' % i(10, 2) in shown(Q, 'hand', '--owed', '--said') and 'said to be done by %s 01-01 10:11, "What you want is written down."' % i(11, 1) in shown(Q, 'hand', '--owed', '--said')
    assert i(9, 3) + ' 01-01 10:09 you, request, closed: ' in shown(Q, 'hand', '--owed', '--closed') and 'Left out here' not in shown(Q, 'hand', '--owed', '--all')
    # the way back goes on over words from before, by a search
    chain, end = M.back(M.points[i(21, 1)])
    assert [p['id'] for p in chain] == [i(21, 1), i(9, 2)] and chain[1]['searched'] == 'can it find a name', chain


def lists():
    """What comes first, what hangs on another line, and what is left out with its count: the third talk, with its marks set by hand."""
    import blocks as B
    import instruction as I
    import marker as K
    import marks as Q
    n, text, L, done = __import__('collections').Counter(), {t.id: t for t in B.texts()}, [], [I.DONE]
    i = lambda k, m: '%s.%d' % (ident(k), m)

    def point(k, act, words, *to, **more):
        n[k] += 1
        a = text[ident(k)].text.index(words)
        L.append(dict(id=i(k, n[k]), at=[a, a + len(words)], act=act, more=more.pop('more', []), says=more.pop('says', ''), subject=more.pop('subject', 'x'), to=[t if isinstance(t, dict) else dict(id=t) for t in to], **more))
    point(1, 'request', 'Order the seeds for spring.')
    point(1, 'question', 'Is the shed dry?')
    point(1, 'request', 'Mend the gate.', says='The curator wants the garden gate mended.')
    point(1, 'request', 'Put the paint on the shopping list.')
    point(1, 'request', 'Always lock the shed.', more=['standing'])
    point(2, 'inform', 'The gate is on the list for Saturday.', i(1, 3), more=done)
    point(2, 'inform', 'The paint is on the list.', i(1, 4), more=done)
    point(2, 'inform', "I've recorded the rule about the shed.", i(1, 5), more=done)
    point(3, 'request', 'order the seeds.', restates=[dict(id=i(1, 1))])
    point(3, 'question', 'is the shed dry or not?', restates=[dict(id=i(1, 2))])
    point(4, 'inform', 'The seeds are ordered.', i(3, 1), more=done)
    point(4, 'answer', 'The shed is dry.', i(3, 2))
    point(4, 'promise', 'The roof of it comes back to you once the rain stops.', i(3, 2), more=['deferred'])
    point(5, 'promise', "I'm looking for the ladder now.")
    point(5, 'promise', "I'll bring you the bill when it comes.")
    point(7, 'suggest', '1. **Cut it low,** which it may not outlive', subject='hedge')
    point(7, 'suggest', 'Recommendation: 2.', subject='hedge')
    point(7, 'offer', 'Shall I paint the fence?', subject='fence')
    point(7, 'inform', 'The fence is rotten as well, and the nails are here.', made='script', subject='fence')
    point(7, 'inform', 'The wall is yours to decide.', made='script', subject='wall')
    point(8, 'accept', 'It sounds reasonable to go with 2.', i(7, 2), subject='hedge')
    point(8, 'question', 'are they back at all?', i(7, 2), subject='neighbours')
    point(9, 'answer', 'They come back on Sunday.', i(8, 2), subject='neighbours')
    point(9, 'decide', 'with the birds left in peace: that is my own narrowing.', i(8, 1), subject='birds')
    point(9, 'promise', 'The hedge goes into batch 7', i(8, 1), subject='hedge')
    point(9, 'promise', 'The roots wait for item 12.', i(8, 1), more=['deferred'], subject='roots')
    point(9, 'offer', 'Batch 7 waits for your go.', subject='batch')
    point(10, 'accept', 'About the fence and the nails, fine by me.', i(7, 4), subject='fence')
    point(11, 'offer', 'May I burn the leaves?', subject='leaves')
    point(11, 'offer', 'Shall I sweep the yard?', subject='yard')
    point(12, 'accept', 'Burn them.', i(11, 1), subject='leaves', says='The curator wants the leaves burnt.')
    point(12, 'accept', 'EXACTLY what I meant about the wall.', i(7, 5), more=['alloPositive'], subject='wall')
    point(13, 'inform', 'The leaves are burnt.', i(12, 1), more=done, subject='leaves')
    point(13, 'offer', 'May I sweep the yard now?', restates=[dict(id=i(11, 2))], subject='yard')
    point(13, 'suggest', 'The broom could go to the shed.', subject='broom')
    point(14, 'reject', 'There is ash all over the path!', i(13, 1), subject='leaves')
    point(14, 'question', 'Why did it take so long?', i(13, 1), subject='leaves')
    point(14, 'reject', 'And the yard, not today.', i(13, 2), more=['deferred'], subject='yard')
    point(14, 'request', 'The dog needs a new house, a red one.', subject='dog')
    point(14, 'request', 'The cat too.', subject='cat')
    point(14, 'request', 'A bowl as well.', subject='bowl')
    point(14, 'request', 'And a brush.', subject='brush')
    point(15, 'answer', 'It took long since the leaves were wet.', i(14, 2), subject='leaves')
    point(15, 'promise', 'The dog gets its house: I start on Monday.', i(14, 4), subject='dog')
    point(16, 'reject', 'Wet is no reason.', i(15, 1), subject='leaves')
    point(16, 'accept', 'The birds are what I care about in the hedge.', dict(how='page'), subject='birds')
    point(17, 'inform', 'Dog, day one: the boards are here.', i(15, 2), more=done, subject='dog')
    point(17, 'offer', 'Shall I open the hedge batch?', restates=[dict(id=i(9, 5))], subject='hedge')
    point(19, 'retract', 'that was a slip', retracts=[dict(id=i(14, 4))], subject='dog')
    point(19, 'retract', 'Never mind the cat.', retracts=[dict(id=i(14, 5))], subject='cat')
    point(19, 'request', 'The shed needs a lamp.', subject='lamp')
    point(20, 'promise', 'Yes.', i(19, 3), subject='lamp')
    point(20, 'promise', "I'm buying the lamp today.", i(19, 3), subject='lamp')
    point(21, 'inform', 'The lamp is bought.', i(19, 3), more=done, subject='lamp')
    point(21, 'promise', 'The wires for it come next week.', i(19, 3), subject='wires')
    point(22, 'offer', 'Shall I write the lamp into the book as a rule?', subject='lamp rule')
    point(22, 'offer', 'Shall I clean the oven', subject='oven')
    point(22, 'offer', 'shall I fix the tap?', subject='tap')
    point(22, 'question', 'Which colour for the door?', subject='door')
    point(23, 'accept', 'Yes, write it down.', i(22, 1), subject='lamp rule')
    point(23, 'accept', 'Yes, the oven and the tap.', i(22, 2), i(22, 3), subject='kitchen')
    point(24, 'inform', 'The lamp stands in the book, on the list of rules.', i(23, 1), more=done, subject='lamp rule')
    point(24, 'inform', 'The oven is clean.', i(22, 2), more=done, subject='oven')
    point(24, 'inform', 'It took 3 hours.', i(23, 2), subject='oven')
    point(24, 'promise', 'The tap waits until the plumber comes.', i(22, 3), more=['deferred'], subject='tap')
    point(24, 'decide', 'The door gets grey, as the book says.', i(22, 4), subject='door')
    point(25, 'suggest', 'I could paint the roof in spring.', more=['deferred'], subject='roof')
    point(26, 'offer', 'Shall I paint the roof in spring, or now?', restates=[dict(id=i(25, 1))], subject='roof')
    point(27, 'accept', 'Now.', i(26, 1), subject='roof')
    point(27, 'suggest', 'Should we air the beds and the attic?', subject='beds')
    point(28, 'promise', 'The beds: yes, tomorrow.', i(27, 2), subject='beds')
    point(28, 'reject', 'The attic: no, it is full.', i(27, 2), subject='attic')
    point(28, 'promise', 'The well waits until the frost is over.', more=['deferred'], subject='well')
    point(29, 'inform', 'As I said, the well has to wait for the frost.', more=['deferred'], restates=[dict(id=i(28, 3))], subject='well')
    point(30, 'suggest', '1. **Green,** as before', subject='gate colour')
    point(30, 'suggest', '2. **Blue,** like the door', subject='gate colour')
    point(31, 'offer', 'Shall I sell the cart?', subject='cart')
    point(32, 'request', 'Sell the cart, but not to Tom.', i(31, 1), subject='cart')
    point(33, 'decide', 'The pump gets two pipes.', subject='pump')
    point(33, 'offer', 'I could stop the pump at noon.', subject='pump stop')
    point(33, 'inform', 'Do you want me to stop it then?', made='script', subject='pump stop')
    point(34, 'reject', 'No.', i(33, 3), subject='pump stop')
    point(34, 'request', 'Paint the stairs white.', subject='stairs', episode=i(34, 2))
    point(34, 'request', 'And the rail as well.', subject='rail', episode=i(34, 2))
    point(35, 'inform', 'The pump now runs on four pipes.', more=done, replaces=[dict(id=i(33, 1))], subject='pump')
    point(35, 'promise', 'The rail is painted after the stairs.', i(34, 3), subject='rail', episode=i(34, 2))
    point(36, 'promise', 'They get replaced on Monday.', subject='brush')
    point(36, 'promise', 'The second one comes on Tuesday.', i(34, 2), subject='stairs', episode=i(34, 2))
    point(37, 'request', 'You broke the vase by haste.', subject='haste')
    point(37, 'request', 'Fix the script for the lamps.', subject='script')
    point(38, 'inform', 'The haste is on the held list for later.', i(37, 1), more=['deferred'], subject='haste')
    point(38, 'inform', 'The script now reads the restated PLAN and counts the lamps.', i(37, 2), more=done, subject='script')
    point(39, 'decide', 'The mats stay brown.', subject='mats')
    point(39, 'decide', 'The rug goes to the hall', subject='rug')
    point(40, 'decide', 'The cellar is dry now, and shelf 1 of it is swept', subject='cellar')
    K.keep('marks-hand', L, 'by hand', 'conversation')
    M = Q.Marks('hand')
    of = {i_: (s, by) for s, by, p, again in M.owed() for i_ in (p['id'], *again)}
    E = {x[2]['id']: (g, [y[2]['id'] for y in below]) for g, x, below in M.entries()}
    # a promise that leads to an offer hangs on the yes to it
    assert i(24, 4) in E[i(23, 2)][1], E
    # that a repetition is done says nothing of the first; a question is answered with its repetition
    assert of[i(1, 1)] == ('open', '') and of[i(3, 1)][0] == 'said to be done' and ('said to be done, if %s says the same' % i(3, 1), i(4, 1)) in M.hints(M.points[i(1, 1)]), of
    assert of[i(1, 2)] == of[i(3, 2)] == ('answered', i(4, 2)) and E[i(1, 1)][0] == 'asked' and E[i(3, 1)][0] == 'said', (of, E)
    # on a list is not done, unless a list or a rule was all that they wanted
    assert of[i(1, 3)] == ('written down', i(2, 1)) and of[i(1, 4)][0] == of[i(1, 5)][0] == 'said to be done' and E[i(1, 3)][0] == 'promised', of
    # an answered question stays in front while a promise on it is open; here all that is left is put off
    assert E[i(3, 2)] == ('later', [i(4, 3)]) and E[i(8, 1)] == ('promised', [i(9, 3), i(9, 4)]), E
    # a step between two calls is counted; a promise there that reaches further is shown
    assert E[i(5, 1)][0] == 'steps' and E[i(5, 2)][0] == 'promised', E
    # a fault opens finished work again and stands with it; an answer that they find wrong stays an answer, and the fault waits by itself
    assert E[i(12, 1)][0] == 'again' and i(14, 1) not in E and of[i(14, 2)][0] == 'answered' and E[i(16, 1)][0] == 'record', E
    # when all that was promised on a wish is said to be done, the wish isn't
    assert E[i(14, 4)] == ('perhaps', [i(15, 2)]), E
    # a yes to how they were understood asks for nothing, and one on a page is counted
    assert i(12, 2) not in of and E[i(16, 2)][0] == 'pages', E
    # their own word takes a thing back if it says so; a slip that they put right leaves it open, with a hint
    assert of[i(14, 5)] == ('taken back', i(19, 2)) and of[i(14, 4)][0] != 'taken back' and ('perhaps taken back', i(19, 1)) in M.hints(M.points[i(14, 4)]), of
    # what an offer wanted written down is done once it stands on a list; a yes in half of an answer is not refused by the other half
    assert of[i(23, 1)] == ('said to be done', i(24, 1)) and of[i(27, 2)] == ('taken on', i(28, 1)), of
    # of a wish that was said to be done, only what was promised with that word or after it is still in front
    out = shown(Q, 'hand', '--owed')
    assert '"The wires for it come next week."' in out and '"I\'m buying the lamp today."' not in out and 'and 1 small step, 1 earlier promise' in out, out
    # what the coordinator settled itself since doesn't wait for the curator; what they said yes to in other words isn't put off; nothing is told twice
    waits = {p['id']: (kind, again) for kind, p, again in M.asks()}
    assert waits[i(22, 4)][0] == 'settled alone' and i(25, 1) not in waits and out.count('the frost') == 1, (waits, out)
    # each offer that a yes covers, with what became of it
    out = shown(Q, 'hand', '--yes', ident(23))
    assert 'since then, said to be done by %s' % i(24, 2) in out and 'since then, put off by %s' % i(24, 4) in out, out
    out = shown(Q, 'hand', '--context', 'oven')
    assert 'The oven is clean. It took 3 hours.' in out and '; .3 says' in out and '.2 offers' not in out and '.2 says it is done' in out, out
    assert shown(Q, 'hand', '--owed').count('The haste is on the held list') == 1 and of[i(37, 2)][0] == 'said to be done', of[i(37, 2)]          # what put it off stands with it alone; PLAN named is not PLAN written into
    # the offers beside the yeses of one message come once
    out = shown(Q, 'hand', '--yes', ident(23))
    assert out.count('beside it, untouched: %s ' % i(17, 2)) == 1 and out.count('beside it, ') == 6 and 'covers: %s ' % i(22, 3) in out, out
    # what it settled and asks an objection to waits for the curator in front; what it settled without asking is counted
    assert 'the coordinator, settled, if you don\'t object: "The rug goes to the hall"' in shown(Q, 'hand', '--owed') and 'The mats stay brown' not in shown(Q, 'hand', '--owed') and 'The mats stay brown' in shown(Q, 'hand', '--owed', '--alone')
    # ways that nobody has chosen from wait for the curator as one choice; an order that goes back to an offer is perhaps the yes to it; a no to an ask that a script had to mark is a no
    assert waits[i(30, 1)][0] == 'a choice, 2 ways' and i(30, 2) in waits[i(30, 1)][1] and '%s 01-01 10:30 the coordinator, a choice, 2 ways: "1. **Green,** as before" / "2. **Blue,** like the door"' % i(30, 1) in shown(Q, 'hand', '--owed'), waits
    assert M.fate(M.points[i(31, 1)]) == ('perhaps covered, by an order that goes back to it', i(32, 1)) and waits[i(31, 1)][0] == 'offered' and '=== %s 01-01 10:32, the curator, whole:' % ident(32) in shown(Q, 'hand', '--yes', ident(32))
    assert i(34, 1) not in of and i(33, 2) not in waits and M.fate(M.points[i(33, 2)])[0] == 'refused', (of, waits)
    # the matter: what stands beside it in the same message on the same episode, and what no longer holds
    out = shown(Q, 'hand', '--context', 'stairs')
    assert '"Paint the stairs white. And the rail as well."' in out and '"The pump now runs on four pipes. The rail is painted after the stairs." .2 promises' in out, out
    assert '"The stairs need two coats. The second one comes on Tuesday." .2 promises (nobody says that it is done)' in out, out          # a line of the text whole, where it is short enough
    assert '"[Two brushes are worn out.] They get replaced on Monday."' in shown(Q, 'hand', '--owed'), shown(Q, 'hand', '--owed')          # what "they" are
    assert text[ident(40)].text in shown(Q, 'hand', '--context', 'cellar') and '"The cellar is dry now, and shelf 1 of it is swept"' in shown(Q, 'hand', '--context', 'cellar', '--length', '700')          # a long line whole if there is room
    out = shown(Q, 'hand', '--context', 'pump')
    assert '"The pump now runs on four pipes. The rail is painted after the stairs." .1 says it is done' in out and '.1 settled it alone (no word of the curator\'s on it; perhaps no longer so, %s)' % i(35, 1) in out, out
    # offers: a yes to other words of the text, and an ask that was put again
    assert M.fate(M.points[i(7, 3)]) == ('perhaps covered, the yes leads to other words of this text', i(10, 1)), M.fate(M.points[i(7, 3)])
    waits = {p['id']: (kind, again) for kind, p, again in M.asks()}
    assert waits[i(17, 2)] == ('offered', [i(9, 5)]) and i(9, 5) not in waits and waits[i(9, 2)][0] == 'settled alone' and waits[i(13, 3)][0] == 'passed over' and i(7, 1) not in waits, waits
    # the way that a yes names by its number, whole
    at = M.way(M.points[i(8, 1)])
    assert at[0] == ident(7) and text[at[0]].text[slice(*at[1])] == '2. **Cut one side,** and the other in autumn, for 40 crowns', at
    out = shown(Q, 'hand', '--yes', ident(8))
    assert 'for 40 crowns"' in out and '  ' + text[ident(8)].text in out and '   | The wall is yours to decide.' in out, out
    # the list: several things of one message below its line, with what became of the rest
    out = shown(Q, 'hand', '--owed')
    assert '%s 01-01 10:14 you, 2 things; of the others in this message: ' % ident(14) in out and '\n  .6 request: "A bowl as well."\n  .7 request: "And a brush."' in out, out
    assert "I'm looking for the ladder" not in out and '1 small steps, said between two calls: --steps' in out and "I'm looking for the ladder" in shown(Q, 'hand', '--owed', '--steps') and 'The leaves are burnt' in out, out
    # a long list is a line for each matter
    Q.LONG, was = 5, Q.LONG
    out = shown(Q, 'hand', '--owed')
    assert '%s stairs: 2 promised\n' % i(34, 2) in out, out
    assert ' matters, the latest first. --owed --matter ID opens one' in out and 'Shall I open the hedge batch?' not in out and '"And the rail as well."' in shown(Q, 'hand', '--owed', '--matter', i(34, 2)), out
    assert '"Shall I open the hedge batch?"' in shown(Q, 'hand', '--owed', '--waits') and '"And the rail as well."' not in shown(Q, 'hand', '--owed', '--waits') and '"And the rail as well."' in shown(Q, 'hand', '--owed', '--whole')
    Q.LONG = was
    J = [json.loads(x) for x in shown(Q, 'hand', '--owed', '--json').split('\n') if x]
    assert {x['group'] for x in J if x['id'] == i(9, 3)} == {'promised'} and [x['under'] for x in J if x['id'] == i(9, 3)] == [i(8, 1)]
    # a gloss stands behind words that say too little alone, or that are cut, and nowhere else
    out = shown(Q, 'hand', '--owed', '--whole')
    assert '"Burn them." (gloss: The curator wants the leaves burnt.)\n' in out and '"Mend the gate."\n' in out and out.count('The curator wants') == 1, out
    assert '"Mend t [...] te." (gloss: The curator wants the garden gate mended.)' in shown(Q, 'hand', '--owed', '--whole', '--words', '9')
    # a worker's context: both sides, each named, and what waits for the curator and holds the matter up
    out = shown(Q, 'hand', '--context', 'hedge')
    assert '.1 accept names this way, %s: "2. **Cut one side,**' % ident(7) in out and ".2 settled it alone (no word of the curator's on it)" in out and '.4 put off (nobody says that it is done)' in out and 'The roots wait for item 12.' in out and '%s 01-01 10:09, the coordinator, its own words and not the curator\'s' % ident(9) in out, out
    assert '"It sounds reasonable to go with 2. But I want to see the neighbours first, are they back at all?"' in out, out           # the doubt beside the yes
    assert 'It waits for the curator' in out and out.index('It waits for the curator') < out.index('"Shall I open the hedge batch?"') and 'Burn them' not in out, out
    assert len(shown(Q, 'hand', '--context', 'hedge', '--length', '900')) < 1100
    joined(Q, 'hand', 'hand', ['--owed', '--whole', '--all'], ['--yes'], ['--offers'], ['--context', 'hedge|lamp'], ['--all'], ['--unanswered'], ['--back', i(24, 1)])
    import annotations as A
    part = B.W.everything()[0][0]
    line = lambda k: [x for x in B.stored('annotations-hand', part) if x['id'] == ident(k)][0]
    assert line(23)['points'][1] == dict(n=2, at=[20, 46], act='accept', to=[i(22, 2), i(22, 3)], subject='kitchen') and line(23)['subject'] == 'lamp rule', line(23)
    assert [x['n'] for x in line(7)['points']] == [1, 2, 4, 3, 5]              # the order of the text; a number is a name and no place
    # a point that falls away takes its number with it; a number that is given again, or to other words, or that leads nowhere is told
    keep = lambda some: K.keep('marks-hand', some, 'by hand', 'conversation', [ident(k) for k in range(1, 41)])
    without = [p for p in L if p['id'] != i(14, 6)]
    keep(without)
    assert stores(A, 'hand', 'hand') is True and line(14)['gone'] == [6] and A.check('hand') == [], line(14)
    keep(L)
    assert stores(A, 'hand', 'hand') == i(14, 6) + ' had fallen away and is given again'
    keep([dict(p, at=[30, 40]) if p['id'] == i(39, 1) else p for p in without])
    assert stores(A, 'hand', 'hand') == i(39, 1) + ' stands now for other words'
    keep(without + [dict(without[0], at=[1, 5])])
    assert stores(A, 'hand', 'hand') == without[0]['id'] + ' stands twice'
    keep([p for p in without if p['id'] != i(9, 4)])
    assert stores(A, 'hand', 'hand') is True and A.check('hand') == []
    # a reader may search with a word that the talk doesn't have: the word falls away, and the rest leads to the text
    fewer = [p for p in without if p['id'] != i(9, 4)]
    keep([dict(p, to=[dict(seek='zymurgy, open the hedge batch')]) if p['id'] == i(39, 1) else p for p in fewer])
    assert stores(A, 'hand', 'hand') is True and line(39)['points'][0]['to'] == ['?, open the hedge batch'] and A.check('hand') == [], line(39)
    M = Q.Marks('annotations-hand')
    assert M.sought(M.points[i(39, 1)], 'zymurgy, open the hedge batch') is None and M.sought(M.points[i(39, 1)], ', open the hedge batch')
    # so does a word of a name that the reader gives; a name of which nothing is left falls away
    K.keep('names-hand', [dict(id=ident(24), at=[0, 34], name='zymurgy lamp rule'), dict(id=ident(24), at=[53, 71], name='zymurgy')], 'by hand', 'conversation')
    assert stores(A, 'hand', 'hand') is True and line(24)['names'] == [['lamp rule', 0, 34]] and A.check('hand') == [], line(24)
    keep([p for p in without if p['id'] not in (i(9, 4), i(22, 1))])
    assert stores(A, 'hand', 'hand') == '%s -> %s leads to no point' % (i(23, 1), i(22, 1)) and A.check('hand') == []                # and nothing is written
    print('the lists are well')


def newest(K, Q, R):
    """The program that reads part after part: all steps, the proof, a stop where a known line is closed, and nothing twice."""
    import annotate as N
    import annotations as A
    folder, asked = os.environ['READING_TEST'] + '/newest', []
    os.makedirs(folder)
    with open(folder + '/known.json', 'w') as f:
        json.dump(dict(known=[dict(id=ident(9), words='a hook that counts my calls', what='the hook', gaps='')]), f)
    a = dict(out=folder, name='n', **{'from': '2026-01-01'}, part=1000, size=100000, lanes=2, known=folder + '/known.json', dollars=dict.fromkeys(('read', 'cut', 'extras', 'claims', 'again', 'topics'), 1), minutes=1,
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
    assert [x.split(':')[0] for x in asked] == ['read', 'cut', 'extras', 'again', 'topics'] and run.proof(run.is_read(run.parts()))[0] and len(Q.Marks('annotations-n').points) == len(Q.Marks('ntalk').points) > 3, asked
    run.locked.close()
    again = N.Newest(a)
    again.run()                                     # nothing is left to do
    assert len(asked) == 5, asked
    again.locked.close()
    fresh = N.Newest(dict(a, out=folder + '-lost'))                 # the run's folder is gone: what is stored is not read again, and its topics are known
    assert fresh.parts() == [] and A.subjects('n')['hook'] == ['the work', 'all'] and run.parts(), A.subjects('n')
    fresh.save('plan.json', run.parts())            # and a part that somebody else has stored since the plan was made leaves the plan, but not the plan of the run that read it
    assert run.parts() and fresh.parts() == [] == fresh.load('plan.json', None), fresh.load('plan.json', None)
    fresh.state['contexts'][run.parts()[0][0]['id']] = {'read': 'x'}
    fresh.save('plan.json', run.parts())
    assert fresh.parts() == run.parts()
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


GROWS = [x for n in range(1, 13) for x in (('user', 'Wish %d is a new shelf for the hall, and it has to be blue. Question %d: when does it come?' % (n, n)),
                                           ('assistant', 'Shelf %d comes on Monday. I paint it blue tomorrow, and then I tell you how it looks in the hall.' % n))]


def grows():
    """The talk is read while it goes on: a stretch at a time, nothing twice, and what is stored stays as it is."""
    import annotations as A
    import blocks as B
    import marker as K
    import marks as Q
    import new_talk as N
    import reader as R
    W, whole = B.W, B.W.everything()[0][0]
    every, asked, broken = W.lines_of(whole), [], []

    def until(n, open_=True, late=()):
        """The talk as it stands after so many lines."""
        lines = every[:n] + list(late)
        W.everything = lambda base=None: ([whole._replace(open=open_, end=lines[-1]['timestamp'])], {whole.name: lines} if open_ else {})
        for x in (W.rows, B.texts, Q.interim, A.spoken):
            x.cache_clear()
        R._records.clear()

    def turn(self, job, text, session, again=False):
        asked.append(job.label)
        out, before = [], '-'
        for r in job.check.rows:
            w = r.get('text', '').split()
            if r['n'] >= job.check.first and w:
                out.append(['P', r['n'], 'request' if r['kind'] == 'curator' else 'promise', ' '.join(w[:4] + ['...'] + w[-4:]), 'The sentence on %s.' % w[1], 'shelf', 1, before, ''])
            before = r['n'] if r['kind'] == 'curator' else before
        return said(*out, ['E', 1, 'shelf', '', ''], ['Z']), True

    def call(self, label, role, text, session, again=False):
        asked.append(label)
        n = len(re.findall(r'^\d+\. ', text, re.M))
        bad = label.split(':')[0] in broken
        with open(self.out + '/log.tsv', 'a') as f:
            f.write('\t'.join(map(str, (W.iso(0), label, *role, session, 1, 0, 1, 1, 'failed: You have hit your limit' if bad else 'answered', 0 if bad else 0.01))) + '\n')
        if bad:
            return 'You have hit your limit', False
        return said(['Z']) if label.startswith('again') else said(['the work', 'shelves', list(range(1, n + 1))]) if label.startswith('topics') else said(*[[k, 'a', ['b', 'question', 'The curator asks when it comes.']] if label.startswith('cut') else [k] for k in range(1, n + 1)]), True
    was, R.Reading.turn, K.Sessions.call = (R.Reading.turn, K.Sessions.call), turn, call
    sys.modules['sessions'].time = type('T', (), dict(time=N.time.time, sleep=lambda n: None))      # the pause before a call is made again
    file = os.environ['READING_TEST'] + '/new-talk.json'
    with open(B.HERE + '/new-talk.json') as f:
        a = dict(json.load(f), on=True, size=900, lanes=2, **{'from': '2026-01-01'})

    def go(*what):
        asked.clear()
        with open(file, 'w') as f:
            json.dump(a, f)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            try:
                N.main('--settings', file, *what)
            except SystemExit as end:
                out.write(str(end))
        return out.getvalue()
    marks = lambda: {'%s.%d' % (x['id'], p['n']): dict(p, top=x['subject'], gloss=A.glosses('', whole).get('%s.%d' % (x['id'], p['n']))) for x in A.stored('annotations', whole) or () for p in x['points']}
    head = lambda: A.first_line('annotations', whole)
    until(4)
    assert 'it looks' not in go('--run') and not asked and not marks(), asked          # too little has gathered
    until(14)
    go('--run')
    first, reads = marks(), [x for x in asked if x.startswith('read')]
    assert len(reads) == 2 and head()['on'] == {'conversation': 'open'} and head()['known'] == ident(14) and len(first) > 12, (asked, head())
    assert max(int(i.split('-')[0], 16) for i in first) == int(head()['until'].split('-')[0], 16) == 12, (head(), list(first))
    answer = shown(Q, '--kind', 'request')
    assert Q.UNMARKED in answer and '%s..%s' % (ident(13), ident(14)) in answer and 'ALL WELL' in go('--state') and len(N.runs()) == 2, answer[-400:]
    go('--run')
    assert not asked, asked                        # nothing is read twice
    # the limit is hit: nothing is stored, the state says so, the next start waits, and what had an answer isn't asked again
    until(20)
    broken.append('extras')
    go('--run')
    assert N.runs()[0]['result'].startswith('failed') and 'limit' in N.runs()[0]['result'] and marks() == first and 'TROUBLE: the last run failed' in go('--state'), N.runs()[0]
    N.SETTINGS = file
    assert 'TROUBLE with the marking of new talk: the last run failed: the step "extras" got no answer: You have hit' in shown(Q, '--kind', 'request')
    broken.clear()
    go('--start')
    assert not asked and marks() == first, asked
    N.state(failed=dict(N.state()['failed'], at='2026-01-01T00:00:00.000Z'))
    log = os.dup(1), os.dup(2)                      # a start writes into a log of its own
    go('--start')
    sys.stdout.flush()
    os.dup2(log[0], 1), os.dup2(log[1], 2)
    now = marks()
    assert asked[0] == 'extras:0', asked            # the answers of the steps before it were there
    assert {i: p for i, p in now.items() if i in first} == first and len(now) > len(first) and 'failed' not in N.state() and 'ALL WELL' in go('--state'), N.state()
    # a run that was killed leaves a line; two never run at once; the switch, a headless session and the day's money hold it back
    N.state(running=dict(pid=1, since='2026-01-01T10:00:00.000Z', first='x', characters=1, folder=N.ROOM + '/runs/none', paid=0), step='again')
    go('--run')
    assert 'cut off in the step "again"' in N.runs()[0]['result'] and not asked, N.runs()[0]
    until(24)
    with open(N.ROOM + '/lock', 'w') as f:
        __import__('fcntl').flock(f, 2)
        assert 'it runs already' in go('--run') and not asked
    a['on'] = False
    go('--start')
    a['on'] = True
    os.environ['FORTRESS_HEADLESS'] = '1'
    go('--run')
    del os.environ['FORTRESS_HEADLESS']
    a['dollars a day'] = 0
    go('--start')
    sys.stdout.flush()
    os.dup2(log[0], 1), os.dup2(log[1], 2)
    assert not asked and 'ALL WELL' in go('--state'), asked
    # the part ends: the rest is read, its first line gets the hash, and the files of the steps come back out of the lenses
    until(24, open_=False)
    go('--run')
    last = marks()
    assert {i: p for i, p in last.items() if i in now} == now and set(head()['on'].values()) == {W.lenses.hash_of(whole.path)} and 'until' not in head() and not A.unread() and A.check() == [], head()
    assert all(any(B.bare(i) == ident(n) for i in last) for n in range(1, 25)) and Q.UNMARKED not in shown(Q, '--kind', 'request')
    tag = '+'.join(['talk'] + ['%s-talk.%s' % (x, y) for x, y, _ in a['steps'][2:]])
    before = {x: open(W.lenses.lens_file(A.home(), x, whole.name)).read() for x in ('annotations', 'glosses')}
    __import__('shutil').rmtree(N.ROOM)
    B.TRIAL = os.environ['READING_TEST'] + '/other'
    os.makedirs(B.TRIAL)
    assert A.restore(tag, '', whole) and A.join(tag, base=os.environ['READING_TEST'] + '/copy')[0] == 1
    assert before == {x: open(W.lenses.lens_file(os.environ['READING_TEST'] + '/copy', x, whole.name)).read() for x in before}
    # two messages that reached the coordinator in one record, and lie in two stretches: the marks of the first one stay
    p, q, r = (dict(id=ident(1) + '.%d' % n, kind='curator', ts='', text=x, n=n) for n, x in enumerate(('First the shelf.', 'Then the lamp.', 'x'), 1))
    text = B.Text(ident(1), '', 'curator', 'First the shelf.\nThen the lamp.', 0, {ident(1) + '.1': 0, ident(1) + '.2': 17})
    R._records.clear()
    R._records[ident(1)] = text
    B.TRIAL = os.environ['READING_TEST'] + '/two'
    for row, words, at in ((p, 'First the shelf.', [0, 16]), (q, 'Then the lamp.', [17, 31])):
        share = type('S', (), dict(own=[row], rows=[row], quotes={}, records=R._records, name=row['id'], his=lambda self: self.own))()
        K.write([(share, dict(good=[dict(what='point', row=row, at=at, act='request', more=[], says=words, subject='x', places=[], episode=1)]))], 'two', 'test')
    got = {x['id']: x['says'] for x in B.stored('marks-two', whole)}
    assert got == {ident(1) + '.1': 'First the shelf.', ident(1) + '.2': 'Then the lamp.'}, got
    print('new talk is well')
    R.Reading.turn, K.Sessions.call = was


def late():
    """A comment on a page has the time at which it was written: one that comes in later is read with the next stretch, not passed over."""
    import annotations as A
    W = A.W
    row = lambda n, kind, via='typed': dict(id=ident(n), kind=kind, via=via, text='x', ts='')
    old, W.rows, W.lines_of = (W.rows, W.lines_of), lambda part, base=None: [row(7, 'curator', 'page'), row(1, 'curator'), row(2, 'coordinator'), row(3, 'curator')], lambda part, base=None: [dict(uuid=ident(1)), dict(uuid=ident(2)), dict(uuid=ident(3)), dict(uuid=ident(4), threads=[dict(id=ident(7) + '-4000')])]
    rows, came = A.left(None, dict(until=ident(2), known=ident(3)))
    assert [r['id'] for r in rows] == [ident(7), ident(3)] and came == [ident(7)], (rows, came)
    assert [r['id'] for r in A.left(None, dict(until=ident(2), known=ident(4)))[0]] == [ident(3)]
    W.rows, W.lines_of = old


def stores(A, tag, name):
    """Whether the join has written something, or what it finds wrong."""
    try:
        return A.join(tag, name)[1] > 0
    except SystemExit as wrong:
        return re.sub('^nothing stored, 1 faults: ', '', str(wrong))


def joined(Q, tag, name, *asks):
    """The steps' files and the stored form that is made of them give the same answers, and the stored form is the smaller one."""
    import annotations as A
    part = A.W.everything()[0][0]
    A.main('--join', tag, name)
    for x in asks:
        one, two = shown(Q, tag, *x), shown(Q, A.lens(name), *x)
        assert one == two and one, (x, [y for y in zip(one.split('\n'), two.split('\n')) if y[0] != y[1]][:3])
    assert '"says"' not in open(A.W.lenses.lens_file(A.home(), A.lens(name), part.name)).read() and set(A.glosses(name, part)) == {i for i, p in A.steps(tag, part)[0].items() if p.get('says')} != set()
    assert [x[0] for x in (A.steps(tag, part), A.load(name, part))][0].keys() == A.load(name, part)[0].keys()
    assert stores(A, tag, name) is False and A.check(name) == []                 # a second time it changes nothing
    size = lambda x: os.path.getsize(A.W.lenses.lens_file(A.home(), x, part.name))
    assert size(A.lens(name)) < sum(size(x) for x in ['marks-' + tag.split('+')[0], *tag.split('+')[1:]]), size(A.lens(name))
    A.main('--join', tag, name + '-short', '--drop', 'glosses')
    bare = lambda x: re.sub(r' \(gloss: [^)]*\)', '', x)
    assert bare(shown(Q, tag, '--owed', '--whole', '--all')) == bare(shown(Q, A.lens(name + '-short'), '--owed', '--whole', '--all')) and not A.glosses(name + '-short', part)


def shown(Q, *what):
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
        assert ('The curator says yes.' if says == 'needed' else 'accept: Yes, mend the printer.') in shown(Q, says, '--kind', 'accept', '--gloss')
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

    # the stored form: the steps of one reading in one file, with the wide topics in a table
    joined(Q, 't+extras-t.large+topics-t.large', 't', ['--owed', '--whole', '--all'], ['--topics'], ['--all'], ['--all', '--gloss'], ['--kind', 'standing'], ['--topic', 'time limit'])
    J, t = Q.Marks('annotations-t'), json.load(open(os.environ['READING_BASE'] + '/annotations-t/topics.json'))
    assert t == {'the work': ['tests', 'the time limit']} and J.points[i(3, 3)]['topic'] == ['the work', 'the time limit'] and [n['name'] for n in J.names] == ['dry run'] and len(J.episodes) == 4, (t, J.names, J.episodes)
    none = lambda M: {k: v == 'none' for k, v in M.read.items() if M.who(k) == 'curator'}
    assert none(J) == none(Q.Marks('t')) and none(J), none(J)
    # two readings side by side, and joined
    import pilot as P
    text = P.agree(a, 't', '5')
    assert '17 of them in common' in text and re.search(r'accept +\d and +\d, both +\d: 1.00', text), text
    P.join(a, '7', '5', '7and5')
    J = Q.Marks('7and5')
    assert len([p for p in J.points.values() if not p.get('made')]) == 18 and J.points[i(3, 2)]['to'][0]['id'] == i(2, 1), J.points[i(3, 2)]
    print('all well')


def talk_of(d, talk):
    """A base with one invented conversation: its folders, and the environment that points the scripts to it."""
    guid, raw = 'aaaaaaaa-0000-4000-8000-000000000000', d + '/projects/-home-user-fortress'
    os.makedirs(d + '/workbench/conversation')
    os.makedirs(raw)
    lines = [record(n, 'assistant' if kind == 'between' else kind, text, n) for n, (kind, text) in enumerate(talk, 1)]
    for x, (kind, _) in zip(lines, talk):
        if kind == 'between':           # the call after it belongs to the same answer
            del x['message']['usage']
    for path in (d + '/workbench/conversation/%s.start.jsonl' % guid, '%s/%s.jsonl' % (raw, guid)):
        with open(path, 'w') as f:
            f.writelines(json.dumps(x, separators=(',', ':')) + '\n' for x in lines)
    return dict(os.environ, READING_TEST=d, READING_BASE=d + '/workbench')


if __name__ == '__main__':
    if sys.argv[1:] in (['inside'], ['lists'], ['grows']):
        sys.path.insert(0, HERE + '/../../../../../.claude/skills/coordinator/scripts/annotate')
        import blocks
        blocks.W.BACKUP, blocks.W.LIVE, whole = os.environ['READING_TEST'], os.environ['READING_TEST'] + '/none', blocks.W.everything
        blocks.W.everything = functools.lru_cache(None)(lambda base=None: ([p._replace(open=False) for p in whole(base)[0]], whole(base)[1]))      # a part that goes on is not stored
        dict(inside=inside, lists=lists, grows=lambda: (late(), grows()))[sys.argv[1]]()
    else:
        for name, talk in (('lists', LISTS), ('grows', GROWS), ('inside', TALK)):
            with tempfile.TemporaryDirectory() as d:
                if subprocess.run([sys.executable, __file__, name], env=talk_of(d, talk)).returncode:
                    sys.exit(1)
