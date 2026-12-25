#!/usr/bin/env python3
"""test_way.py OUT TRIAL: the study of the way of working from the cut to the report over all shares, without a model, to see that each step
takes what the step before gives, and that no question is too long. OUT: a new folder that holds only the cut (OUT/cut). TRIAL: the folder of a
real run on one share. The readings are invented, a move for each message of the curator's; for the later steps the trial's answers stand in."""
import json
import random
import re
import sys

import run
import cuts as C

out, trial = sys.argv[1:3]
random.seed(1)
sizes = {}


def old(label):
    with open('%s/sessions/%s.json' % (trial, label.replace(':', '_'))) as f:
        return json.load(f)['text']


def call(self, label, role, text, session, again=False):
    step, name = label.split(':')
    sizes.setdefault(step, []).append(len(text))
    if again:
        print('ASKED AGAIN', label, text[:600])
    if step == 'read':
        L = []
        for m in re.finditer(r'^## (\d+)\. .*?(?=^## \d+\. |\Z)', text, re.M | re.S):
            L.append(dict(matter=int(m[1]), kind=random.choice(['design', 'fault', 'both']), stake='twenty words ' * 9, course='forty five words ' * 14, turn=None, on=None))
            for b in re.split(r'^(?=\*\*CURATOR )', m[0], flags=re.M)[1:]:
                i = re.search(run.ID, b)[0]
                q = re.search(r'^"(.{3,}?)["\n]', b, re.M)
                if q and random.random() < .85:
                    words = ' '.join(q[1].split()[:10])
                    L.append(dict(matter=int(m[1]), id=i, words=words, before='twenty five words here ' * 6, at=(re.findall(r'^set off by \S+ \S+ (' + run.ID.pattern + ')', b, re.M) or [None])[0], saw='twenty words here ' * 5, said=random.random() < .7, asks='fifteen words here ' * 4, found='some words here ' * 6, shown=random.choice([None, i]), self=random.choice(['yes', 'part', 'no']), next=random.choice(['pressed', 'went on', 'turned']), **{'yield': random.choice([3, 2, 2, 1, 0, None])}))
        for x in L:
            if 'stake' in x:
                x['turn'] = next((y['id'] for y in L if y['matter'] == x['matter'] and 'id' in y and y['yield'] == 3), None)
        return '\n'.join(map(json.dumps, L)) + '\nEND', True
    if step == 'sort':
        return '\n'.join('[%s, %d]' % (n, random.randint(0, 12)) for n in re.findall(r'^(\d+)\. \d\d-\d\d ', text, re.M)) + '\nEND', True
    if step in ('judge', 'blind'):
        return '\n'.join('[%s, %s, "a note"]' % (n, '"right", "half"' if step == 'judge' else '%s, null' % random.choice(['3', '2', '1', '0', '"open"'])) for n in re.findall(r'^# (\d+)$', text, re.M)) + '\nEND', True
    if step == 'forward':
        q = dict(sign='some words', question='What is this for?', strength=random.choice([1, 2, 3]))
        return json.dumps({'questions': [dict(q, situation=random.randint(0, 12)) if name.startswith('list') else q] if random.random() < .5 else []}), True
    if step == 'same':
        return '\n'.join('["%s", "%s"]' % (n, random.choice(['same', 'near', 'other'])) for n in re.findall(r'^- (q\d+): ', text, re.M)) + '\nEND', True
    if step == 'situations':
        return old('situations:all'), True
    if step == 'think':         # the proof's answer came before what is special to each was asked for
        v = json.loads(re.search(r'\{.*\}', old(label), re.S)[0])
        for x in v['situations']:
            x['each'] = ['something']
        return json.dumps(v), True
    return old(label), True


run.Sessions.call = call
run.main('way', out, '--lanes', '4')
for step, L in sizes.items():
    print('%-10s %3d questions, the longest %d characters, some %dK tokens' % (step, len(L), max(L), max(L) / run.CHARS / 1000))
