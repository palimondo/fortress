"""test_across.py: across.py on an invented talk of three evenings, without a model. Run it after each change of the program."""
import collections
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../../../../../.claude/skills/coordinator/scripts/annotate')
import across as X      # noqa: E402

# (part, day, message, number, who, act, sentence, topic, what it leads to within its part)
TALK = [(0, 1, 'aaaaaaaa-0001', 1, 'curator', 'request+standing', 'The curator wants the shed locked each night.', 'shed', ()),
        (0, 1, 'aaaaaaaa-0002', 1, 'coordinator', 'promise+standing', 'The coordinator will lock the shed each night.', 'shed', ('aaaaaaaa-0001.1',)),
        (0, 1, 'aaaaaaaa-0002', 2, 'coordinator', 'inform', 'The shed is made of wood.', 'shed', ()),
        (0, 1, 'aaaaaaaa-0002', 3, 'coordinator', 'promise', 'The coordinator will paint the shed.', 'shed', ()),
        (1, 5, 'bbbbbbbb-0001', 1, 'curator', 'question+negative', 'The curator asks why the shed was open again.', 'shed', ()),
        (1, 5, 'bbbbbbbb-0002', 1, 'coordinator', 'retract', 'The coordinator admits it forgot to lock the shed.', 'shed', ('bbbbbbbb-0001.1',)),
        (1, 5, 'bbbbbbbb-0003', 1, 'curator', 'accept', 'The curator agrees.', 'something else', ('bbbbbbbb-0002.1',)),
        (2, 9, 'cccccccc-0001', 1, 'curator', 'decide', 'The curator settles that the shed has a lock that shuts by itself.', 'shed', ()),
        (2, 9, 'cccccccc-0002', 1, 'coordinator', 'inform+executionPositive', 'The shed is painted.', 'shed', ()),
        (2, 9, 'cccccccc-0003', 1, 'coordinator', 'inform+executionPositive', 'The boat is painted.', 'boat', ())]
Text = collections.namedtuple('Text', 'ts who text part')


class Marks:
    """As much of marks.Marks as the program asks for."""
    since, to = '', '9'

    def __init__(self):
        self.text, self.points, self.came, self.by = {}, {}, collections.defaultdict(list), collections.defaultdict(list)
        for part, day, i, n, who, act, says, topic, to in TALK:
            self.text[i] = Text('2026-12-%02dT10:00:00Z' % day, who, says, part)
            act, *more = act.split('+')
            p = self.points['%s.%d' % (i, n)] = dict(id='%s.%d' % (i, n), at=[0, len(says)], act=act, more=more, says=says, subject=topic, topic=['wide', topic], to=[{'id': x} for x in to])
            self.by[i].append(p)
        for p in self.points.values():
            for t in p['to']:
                self.came[t['id']].append(('to', p))

    who = lambda self, i: self.text[X.B.bare(i)].who
    ts = lambda self, p: self.text[X.B.bare(p['id'])].ts
    gloss = lambda self, p: p['says']
    words = lambda self, p: p['says']
    leads = lambda self, p, link='to': [self.points[t['id']] for t in p.get(link, ())]


X.interim = lambda: set()
M = Marks()
P = X.points_of(M, {'topics': ['shed']})
ids = [p['id'] for p in P]
assert 'aaaaaaaa-0002.2' not in ids and 'cccccccc-0003.1' not in ids, 'a bare statement and another matter stay out'
assert 'bbbbbbbb-0003.1' in ids, 'a yes to a point of the matter comes in with it, whatever its topic'
text = X.asked(M, P, 0, {'sees': 'gloss'}, True)
assert text.count('==== ') == 3 and '["S", [numbers]]' in text and '1. curator, request+standing: The curator wants the shed locked each night.' in text
n = {i: k for k, i in enumerate(ids, 1)}
check = X.checker(M, P, 0, True)
say = lambda *L: '\n'.join(map(json.dumps, L))
lines = [[n['bbbbbbbb-0001.1'], 'restates', [n['aaaaaaaa-0001.1']]], [n['bbbbbbbb-0001.1'], 'unkept', n['aaaaaaaa-0002.1']], [n['cccccccc-0001.1'], 'replaces', [str(n['aaaaaaaa-0001.1'])]],
         [n['cccccccc-0002.1'], 'done', [n['aaaaaaaa-0002.3']]], [n['bbbbbbbb-0002.1'], 'unkept', [n['aaaaaaaa-0002.1']]]]
ends = [['S', [n['cccccccc-0001.1']]], ['O', []], ['Z']]
got, bad = check(say(*lines, *ends))
assert not bad and len(got['ties']) == 5 and got['stands'] == ['cccccccc-0001.1'] and got['open'] == [], (got, bad)
got, bad = check(say([n['bbbbbbbb-0002.1'], 'unkept', [n['bbbbbbbb-0001.1']]], [n['bbbbbbbb-0002.1'], 'restates', [n['aaaaaaaa-0001.1']]], *ends))
assert not bad and not got['ties'], 'a tie within one part, and a repetition of the other speaker, fall away'
for wrong in ([1, 'restates', [2]], [2, 'likes', [1]], [99, 'done', [1]]):
    assert check(say(wrong, *ends))[1], wrong
assert len(check(say(*lines))[1]) == 3, 'the last three lines are asked for'

with tempfile.TemporaryDirectory() as folder:
    a = {'out': folder, 'readings': {'r': {'reader': 'large', 'effort': 'low', 'sees': 'gloss'}}, 'matters': {'the shed': {'topics': ['shed']}}}
    with open(folder + '/ties-r.json', 'w') as f:
        json.dump({'the shed': check(say(*lines, *ends))[0]}, f)
    S = X.Matter(a, M, 'r', 'the shed')
    T = S.again()
    assert [[p['id'] for p in t] for t in T] == [['aaaaaaaa-0001.1', 'bbbbbbbb-0001.1']]
    assert S.agreed(T[0][1], T[0][0])['id'] == 'aaaaaaaa-0002.1', 'what had been agreed before it was said again'
    assert {q: [p['id'] for p in L] for q, L in S.unkept().items()} == {'aaaaaaaa-0002.1': ['bbbbbbbb-0001.1', 'bbbbbbbb-0002.1']}
    assert X.finds_fault(M, M.points['bbbbbbbb-0001.1']) and X.finds_fault(M, M.points['bbbbbbbb-0002.1']) and not X.finds_fault(M, M.points['cccccccc-0002.1'])
    kept, X.B.store = X.B.store, lambda lens, part, L, *more: out.extend(L)
    out = []
    with open(folder + '/ties-r.json') as f:
        kinds = json.load(f)
    kinds['rules'] = {'ties': [['bbbbbbbb-0002.1', 'unkept', 'aaaaaaaa-0001.1'], ['bbbbbbbb-0002.1', 'unkept', 'aaaaaaaa-0002.1']]}
    with open(folder + '/ties-r.json', 'w') as f:
        json.dump(kinds, f)
    with open(folder + '/verdicts.json', 'w') as f:
        json.dump({'bbbbbbbb-0001.1 restates aaaaaaaa-0001.1': 'right', 'bbbbbbbb-0001.1 unkept aaaaaaaa-0002.1': 'half', 'cccccccc-0002.1 done aaaaaaaa-0002.3': 'wrong'}, f)
    assert ('cccccccc-0002.1', 'done', 'aaaaaaaa-0002.3') not in X.Matter(a, M, 'r', 'the shed').ties, 'what was judged wrong is left out'
    os.makedirs(folder + '/across')
    X.store(a, M, 'r', folder)
    X.B.store = kept
    lens = {x['id']: x['points'] for x in out}
    assert lens['bbbbbbbb-0001'] == [{'n': 1, 'to': [{'id': 'aaaaaaaa-0002.1', 'judged': 'half'}], 'restates': [{'id': 'aaaaaaaa-0001.1', 'judged': 'right'}]}], out
    assert lens['bbbbbbbb-0002'] == [{'n': 1, 'to': [{'id': 'aaaaaaaa-0002.1'}, {'id': 'aaaaaaaa-0001.1', 'by': 'rules'}]}], 'only what no matter had found is by --rules'
    assert lens['cccccccc-0002'] == [{'n': 1, 'to': [{'id': 'aaaaaaaa-0002.3', 'judged': 'wrong'}]}], 'a wrong tie stands there, with the verdict'
    with open(folder + '/across/matters.json') as f:
        assert json.load(f)['the shed'] == {'topics': ['shed'], 'holds': ['cccccccc-0001.1'], 'unchecked': [], 'until': 'cccccccc-0002.1'}
# what became of a thing: marks.py asks it of the stored ties
import marks as Q       # noqa: E402
ties = Q.tied(out)
course = lambda i: [(word, q['id']) for word, q, _ in Q.became(M, M.points[i], ties)]
sure = lambda i: {q['id'] for _, q, ok in Q.became(M, M.points[i], ties) if ok}
assert course('aaaaaaaa-0001.1') == [('this point', 'aaaaaaaa-0001.1'), ('taken on', 'aaaaaaaa-0002.1'), ('said again', 'bbbbbbbb-0001.1'), ('admitted', 'bbbbbbbb-0002.1'), ('took its place', 'cccccccc-0001.1')], course('aaaaaaaa-0001.1')
assert course('aaaaaaaa-0002.3')[1:] == [], 'a tie that was judged wrong counts for nothing'
assert 'bbbbbbbb-0001.1' not in sure('aaaaaaaa-0002.1') and 'bbbbbbbb-0002.1' in sure('aaaaaaaa-0002.1'), 'half right is not sure'
assert ('shows that it was not kept', 'bbbbbbbb-0001.1') in course('aaaaaaaa-0002.1')
assert course('cccccccc-0001.1')[0] == ('held before, and this took its place', 'aaaaaaaa-0001.1') and len(course('cccccccc-0003.1')) == 1

# no new session over the limit, and what was answered before it is kept
class Asked:
    lanes, lost, stopped = 1, 0, False
    ask = staticmethod(lambda jobs: jobs)
with tempfile.TemporaryDirectory() as folder:
    os.makedirs(folder + '/read-r')
    turns = X.in_turns({'out': folder, 'limit': 3}, Asked, [1, 2, 3, 4, 5])
    assert next(turns) == (0, [1, 2])
    with open(folder + '/read-r/log.tsv', 'w') as f:
        f.write('\t'.join(['x'] * 10 + ['3.5']) + '\n')
    assert list(turns) == [], 'the limit is reached'
print('all well')
