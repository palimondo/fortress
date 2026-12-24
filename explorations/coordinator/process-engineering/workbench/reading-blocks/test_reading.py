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
        r['message'] = dict(role='assistant', model='claude-x', content=[dict(type='text', text=text)], usage=dict(input_tokens=1, output_tokens=1))
    return r


FIRST = [record(1, 'user', 'Please raise the time limit in the settings file.', 0),
         record(2, 'assistant', "I've changed the **settings** in `b.json`, and I'll check the other two files when the run ends.\n\nMay I start the run now?", 1),
         record(3, 'user', '> May I start the run now?\n\nYes. But that is not the file I meant.', 2),
         record(4, 'assistant', 'You are right, I took the wrong file. It is undone.', 3)]
CUT = dict(type='system', subtype='compact_boundary', uuid='%08x-0000-4000-8000-000000000000' % 5, timestamp='2026-01-01T10:05:00.000Z', logicalParentUuid=FIRST[-1]['uuid'], compactMetadata=dict(trigger='manual', preTokens=9))
SECOND = [CUT, record(6, 'user', 'First message.Second one, about you saying I will check the other two files when the run is over.', 6, workbench=dict(sent=[['2026-01-01T10:05:30.000Z', 14], ['2026-01-01T10:05:40.000Z', 200]])),
          record(7, 'assistant', 'Both files are fine.', 7)]


def inside():
    import blocks as B
    import quotes
    import reader as R
    ident = lambda n: '%08x-0000' % n
    text = 'Can the end — of a **batch** go [faster](http://x.y/z)? Yes, it can.'
    assert text[slice(*B.place(text, 'the end of a batch ... faster'))] == 'the end — of a **batch** go [faster', B.place(text, 'the end of a batch ... faster')
    assert B.place(text, 'no such words') is None
    assert [t.id for t in B.texts()] == [ident(n) for n in (1, 2, 3, 4, 6, 7)]
    joined = next(t for t in B.texts() if t.id == ident(6))
    assert joined.shift[ident(6) + '.1'] == 0 and joined.shift[ident(6) + '.2'] == 14, joined.shift

    f, found = quotes.everything()
    lines = {q['id']: q for L in found.values() for q in L}
    said = {t.id: t.text for t in B.texts()}
    marked, spoken = lines[ident(3)], lines[ident(6)]
    assert marked['how'] == 'marked' and marked['about'] == [ident(2)] and marked['cuts'] == 0 and said[ident(2)][slice(*marked['about_at'])] == 'May I start the run now', marked
    assert spoken['how'] == 'same words' and spoken['cuts'] == 1 and 'check the other two files when the run' in said[ident(6)][slice(*spoken['at'])], spoken
    quotes.main('--write')

    s = R.Share('00000001..00000004')
    assert '§3 curator' in s.text and 'come from §2' in s.text and 'model' not in s.text, s.text
    late = R.Share('00000006.1..00000007')
    assert 'come from B1' in late.text and late.before[0][0] == ident(2), late.text
    answer = '\n'.join(json.dumps(x) for x in [
        ['P', 1, 'request', 'raise the time limit', 'The curator wants the limit raised.', 'time limit', 'opens', '', ''],
        ['P', 2, 'promise', "I'll check the other ... run ends", 'It will check two files.', 'settings file', 'takes up', 1, 'settings file'],
        ['P', 2, 'question', 'May I start the run', 'It asks to start.', 'run', 'opens', '', ''],
        ['P', 3, 'decision', 'Yes.', 'The run may start.', 'run', 'accepts', 2, 'May I start the run now?'],
        ['P', 4, 'correction', 'not the file I meant', 'The wrong file was changed.', 'settings file', 'rejects', 2, "I've changed the settings"],      # the number of a neighbour, of the other speaker
        ['P', 3, 'correction', 'not the file I meant', 'The wrong file was changed.', 'settings file', 'rejects', 2, "I've changed the settings"],
        ['P', 3, 'correction', 'not the file I meant', 'The wrong file was changed.', 'settings file', 'takes up', 1, 'the settings file'],            # a second tie
        ['P', 3, 'wish', 'Yes', 'x', 'x', 'opens', '', ''], ['E', 1, 'settings file', 'a', 'b', 'c', '']]) + '\nwords around it'
    good, wrong, lack = R.Reading.sort(s, ['his', 'mine', 'episodes'], [answer])
    assert len(good) == 7 and len(wrong) == 3 and not lack, (len(good), wrong, lack)
    L = R.lens_lines(s, good)
    ties = {(t['id'], t['tie']): t for t in L['ties']}
    assert [p['id'] for p in L['points']] == [ident(1) + '.1', ident(2) + '.1', ident(2) + '.2', ident(3) + '.1', ident(3) + '.2'], L['points']
    assert ties[ident(3) + '.1', 'accepts']['about'] == [ident(2) + '.2'] and ties[ident(3) + '.1', 'accepts']['how'] == 'quote', ties
    assert ties[ident(3) + '.2', 'rejects']['about'] == [ident(2)] and ties[ident(3) + '.2', 'takes up']['about'] == [ident(1)], ties
    assert L['episodes'][0]['id'] == ident(1) and L['episodes'][0]['to'] == ident(4)
    assert R.missing(s, good[:1], ['his'])[0].endswith('3')
    print('all well')


if __name__ == '__main__':
    if sys.argv[1:] == ['inside']:
        sys.path.insert(0, HERE)
        import blocks
        blocks.W.BACKUP, blocks.W.LIVE = os.environ['READING_TEST'], os.environ['READING_TEST'] + '/none'
        inside()
    else:
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(d + '/workbench/conversation')
            guid = 'aaaaaaaa-0000-4000-8000-000000000000'
            for name, lines in (('start', FIRST), ('comp-00000005-0000', SECOND)):
                with open('%s/workbench/conversation/%s.%s.jsonl' % (d, guid, name), 'w') as f:
                    f.writelines(json.dumps(x, separators=(',', ':')) + '\n' for x in lines)
            sys.exit(subprocess.run([sys.executable, __file__, 'inside'], env=dict(os.environ, READING_TEST=d, READING_BASE=d + '/workbench')).returncode)
