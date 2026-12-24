"""test_reading.py: the scripts of this folder on an invented conversation, without a model. Run it after each change of one."""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def record(n, kind, text, minute, **more):
    uuid = '%08x-0000-4000-8000-000000000000' % n
    r = dict(type=kind, uuid=uuid, timestamp='2026-01-01T10:%02d:00.000Z' % minute, **more)
    if kind == 'user':
        r['message'] = dict(role='user', content=text)
    elif kind == 'assistant':
        blocks = [dict(type='tool_use', id='t%d' % n, name='Bash', input=dict(command='x', description=text[5:]))] if text.startswith('CALL ') else [dict(type='text', text=text)]
        r['message'] = dict(role='assistant', model='claude-x', content=blocks, usage=dict(input_tokens=1, output_tokens=1))
    return r


FIRST = [record(1, 'user', 'Please raise the time limit in the settings file.', 0),
         record(8, 'assistant', 'CALL Start the whole test run', 0),
         record(2, 'assistant', "I've changed the **settings** in `b.json`, and I'll check the other two files when the run ends.\n\nMay I start the run now?", 1),
         record(3, 'user', '> May I start the run now?\n\nYes. But that is not the file I meant.', 2),
         record(4, 'assistant', 'You are right, I took the wrong file. It is undone.', 3)]
ident = lambda n: '%08x-0000' % n
CUT = dict(type='system', subtype='compact_boundary', uuid='%08x-0000-4000-8000-000000000000' % 5, timestamp='2026-01-01T10:05:00.000Z', logicalParentUuid=FIRST[-1]['uuid'], compactMetadata=dict(trigger='manual', preTokens=9))
RAW = [dict(CUT, compactMetadata=dict(trigger='manual', preTokens=9, preservedMessages=dict(allUuids=[FIRST[-1]['uuid']]))),
       dict(record(9, 'user', 'The coordinator said: "I will check the other two files when the run is over", and more.', 5), isCompactSummary=True)]
LONG = ' '.join('word%d' % n for n in range(40))
SECOND = [CUT, record(6, 'user', 'First message.Second one, about you saying I will check the other two files when the run is over.', 6, workbench=dict(sent=[['2026-01-01T10:05:30.000Z', 14], ['2026-01-01T10:05:40.000Z', 200]])),
          record(7, 'assistant', 'Both files are fine, by 0a1b2c3d4e. That was the promise.', 7), record(10, 'user', 'Good. ' + LONG, 8)]


def inside():
    import blocks as B
    import points as Q
    import quotes
    import reader as R
    text = 'Can the end — of a **batch** go [faster](http://x.y/z)? Yes, it can.'
    assert text[slice(*B.place(text, 'the end of a batch ... faster'))] == 'the end — of a **batch** go [faster', B.place(text, 'the end of a batch ... faster')
    assert B.place(text, 'no such words') is None
    assert [t.id for t in B.texts()] == [ident(n) for n in (1, 2, 3, 4, 6, 7, 10)]
    joined = next(t for t in B.texts() if t.id == ident(6))
    assert joined.shift[ident(6) + '.1'] == 0 and joined.shift[ident(6) + '.2'] == 14, joined.shift

    f, found = quotes.everything()
    lines = {q['id']: q for L in found.values() for q in L}
    said = {t.id: t.text for t in B.texts()}
    marked, spoken = lines[ident(3)], lines[ident(6)]
    assert marked['how'] == 'marked' and marked['about'] == [ident(2)] and marked['cuts'] == 0 and 'kept' not in marked and said[ident(2)][slice(*marked['about_at'])] == 'May I start the run now', marked
    assert spoken['how'] == 'same words' and spoken['cuts'] == 1 and 'check the other two files when the run' in said[ident(6)][slice(*spoken['at'])], spoken
    assert spoken['kept'] is False and spoken['in_summary'], spoken
    quotes.main('--write')

    s = R.Share('00000001..00000004')
    assert '§4 curator' in s.text and 'come from §3' in s.text and 'model' not in s.text, s.text
    late = R.Share('00000006.1..00000007')
    assert 'come from B1' in late.text and late.before[0][0] == ident(2), late.text
    answer = '\n'.join(json.dumps(x) for x in [
        ['P', 1, 'request', 'Please raise the ... settings file', 'The curator wants the limit raised.', 'time limit', 'opens', '', ''],
        ['P', 3, 'promise', "I'll check the other ... run ends", 'It will check two files.', 'settings file', 'answers', 1, 'settings file'],
        ['P', 3, 'proposal+question', 'May I start the run', 'It asks to start.', 'run', 'opens', '', ''],
        ['P', 4, 'decision', 'Yes.', 'The run may start.', 'run', 'accepts', 3, 'May I start the run now?'],
        ['P', 5, 'correction', 'not the file I meant', 'The wrong file was changed.', 'settings file', 'rejects', 3, "I've changed the settings"],      # the number of a neighbour, of the other speaker
        ['P', 4, 'correction', 'not the file I meant', 'The wrong file was changed.', 'settings file', 'rejects', 3, "I've changed the settings"],
        ['P', 4, 'correction', 'not the file I meant', 'The wrong file was changed.', 'settings file', 'takes up', 1, 'the settings file'],            # a second tie
        ['P', 4, 'question', 'But that is not', 'Why was the run started?', 'run', 'takes up', 2, 'the test run'],                                      # to something done
        ['P', 4, 'decision', 'May I start the run now', 'x', 'x', 'opens', '', ''],                                                                    # somebody else's words
        ['P', 5, 'correction', 'I took the wrong file', 'It took the wrong file.', 'settings file', 'accepts', 9, 'no such line'],                       # a wrong tie: the point stays
        ['P', 4, 'wish', 'Yes', 'x', 'x', 'opens', '', '']]) + json.dumps(['E', 1, 'settings file', 'a', 'b', 'c']) + '\nwords around it'
    got = R.sort(s, [['answer', answer]])
    assert len(got['good']) == 9 and len(got['wrong']) == 5 and not got['unread'] and not got['ended'] and not got['uncovered'], (len(got['good']), got['wrong'])
    part = s.part
    P, T, E = R.write(part, [(s, got)], '', 'test')
    ties = {(t['id'], t['tie']): t for t in T}
    assert [p['id'] for p in P] == [ident(1) + '.1', ident(2) + '.1', ident(2) + '.2', ident(3) + '.1', ident(3) + '.2', ident(3) + '.3', ident(4) + '.1'], P
    assert P[2]['kinds'] == ['proposal', 'question'] and ties[ident(2) + '.1', 'accepts']['about'] == [ident(1) + '.1'], (P[2], T)      # what is only promised is no answer
    assert ties[ident(3) + '.1', 'accepts']['about'] == [ident(2) + '.2'] and ties[ident(3) + '.1', 'accepts']['how'] == 'quote', ties
    assert ties[ident(3) + '.3', 'rejects']['about'] == [ident(2)] and ties[ident(3) + '.3', 'takes up']['about'] == [ident(1) + '.1'], ties
    assert ties[ident(3) + '.2', 'takes up']['about'] == [ident(8)], ties
    assert not [t for t in T if t['id'] == ident(4) + '.1'], T
    assert E == [dict(id=ident(1), subject='settings file', wanted='a', done='b', came='c')], E

    # read again: a number keeps its words, none is given twice, and what is not read again stays
    second = R.Share('00000003..00000004')
    new = R.sort(second, [['answer', '\n'.join(json.dumps(x) for x in [['P', 1, 'correction', 'that is not the file I meant', 'The wrong file.', 'settings file', 'opens', '', ''], ['P', 2, 'report', 'It is undone', 'Undone.', 'settings file', 'answers', 1, 'not the file'], ['E', 1, 'x', '', '', ''], ['Z']])]])
    P, T, _ = R.write(part, [(second, new)], '', 'test')
    now = {p['id']: p['kinds'] for p in P}
    assert now[ident(3) + '.3'] == ['correction'] and now[ident(3) + '.1'] == ['gone'] and now[ident(4) + '.2'] == ['report'] and now[ident(1) + '.1'] == ['request'], now
    assert next(t for t in T if t['id'] == ident(4) + '.2')['about'] == [ident(3) + '.3'], T

    # the later part: a message without a line is "unread", words in no point are named, and a tie over the border is led later
    late = R.Share('00000005')
    got = R.sort(late, [['answer', '\n'.join(json.dumps(x) for x in [['P', 2, 'statement', 'about you saying I will ... is over', 'It recalls the promise.', 'settings file', 'takes up', 'B1', ''],
                                                                    ['P', 3, 'report', 'Both files are fine, by 0a1b2c3d4e', 'The files are fine.', 'settings file', 'answers', 'B1', "I'll check the other two files"], ['P', 4, 'decision', 'Good.', 'It is fine.', 'settings file', 'accepts', 3, 'Both files are fine'], ['E', 1, 'x', '', '', ''], ['Z']])]])
    assert got['unread'] == [1] and got['ended'] and [n for _, _, n in got['uncovered']] == [40], got
    P, T, _ = R.write(late.part, [(late, got)], '', 'test')
    assert next(t for t in T if t['id'] == ident(7) + '.1')['about'] == [ident(2)], T
    R.join('')
    M = Q.Marks()
    assert M.ties[ident(7) + '.1'][0]['about'] == [ident(2) + '.1'], M.ties
    owed, news = M.owed()
    state = {p['id']: s for s, _, p, _ in owed}
    assert state[ident(2) + '.1'] == 'closed' and state[ident(1) + '.1'] == 'taken on' and state[ident(3) + '.3'] == 'said', state
    assert [x[1] for x in M.back(ident(10) + '.1')][:2] == [ident(7) + '.1', ident(2) + '.1'], M.back(ident(10) + '.1')

    # a long text is read in pieces
    R.CUT, R.LEAD = 260, 400
    pieces = R.Share('00000001').pieces()
    assert len(pieces) == 2 and pieces[1].first > 1 and [r['id'] for p in pieces for r in p.own] == [r['id'] for r in R.Share('00000001').rows], [(p.name, p.first) for p in pieces]
    assert 'before §%d stand' % pieces[1].first in R.prompt(pieces[1])
    print('all well')


if __name__ == '__main__':
    if sys.argv[1:] == ['inside']:
        sys.path.insert(0, HERE + '/../../../../../.claude/skills/coordinator/scripts/annotate')
        import blocks
        blocks.W.BACKUP, blocks.W.LIVE = os.environ['READING_TEST'], os.environ['READING_TEST'] + '/none'
        inside()
    else:
        with tempfile.TemporaryDirectory() as d:
            guid, raw = 'aaaaaaaa-0000-4000-8000-000000000000', d + '/projects/-home-user-fortress'
            os.makedirs(d + '/workbench/conversation')
            os.makedirs(raw)
            for name, lines in (('workbench/conversation/%s.start' % guid, FIRST), ('workbench/conversation/%s.comp-00000005-0000' % guid, SECOND), ('projects/-home-user-fortress/' + guid, FIRST + RAW + SECOND[1:])):
                with open('%s/%s.jsonl' % (d, name), 'w') as f:
                    f.writelines(json.dumps(x, separators=(',', ':')) + '\n' for x in lines)
            sys.exit(subprocess.run([sys.executable, __file__, 'inside'], env=dict(os.environ, READING_TEST=d, READING_BASE=d + '/workbench')).returncode)
