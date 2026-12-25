#!/usr/bin/env python3
"""annotate.py: has readers mark the conversation, the newest talk first, and stores what they leave as the lenses "annotations" and
"glosses" of the workbench (annotations.py). It works in parts that each finish: all steps over one part, then a proof by script on the days whose right answer is known,
then the next part. A stop costs only the sessions that were running: the same command goes on.

  annotate.py ARGS.json --with small=NAME middle=NAME large=NAME      which models these are; once, it is kept in OUT, not here
  annotate.py ARGS.json --plan           the parts, with length, price and time as they are expected. No session is started
  annotate.py ARGS.json                  the reading. Start it in the background with a log. It ends by itself where a proof fails or a step
                                       costs more than twice what it should; --go-on goes past a failed proof, once somebody has read why
  annotate.py ARGS.json --context ID     one context alone, through all steps and the proof. Its marks are those of the whole reading, so
                                       the reading leaves it out later
  annotate.py ARGS.json --state          what is done, what it cost, how long it took
  annotate.py ARGS.json --proof          the proof again over all that is read
  annotate.py ARGS.json --anew STEP ID...      a step made anew, and all that follow it, for parts that are stored: ID begins a part. The files
                                       of the steps are made from the lenses, so it takes no run's folder. "read" reads the talk again
  annotate.py ARGS.json --store          joins and stores all parts that are read, as the reading does after each of its parts; a second
                                       time it changes nothing. --follow does so while another process reads, until its plan is read

The steps, for each context: "read", the talk, in pieces of about "size" characters; then over the points alone "cut", "extras", "claims",
"again" and "topics" (instruction.py has their questions, marker.py asks them). None of them closes
anything: that takes a commit, or a word of the curator's that a reader has read in the talk. A step is done anew if its question has changed since, and with it all that follow.

ARGS: "out": the run's folder; "base": where the steps leave their files (else READING_BASE in the environment, else the workbench, where
      git ignores them); "name": for a trial, which then stores annotations-NAME; "from": the oldest day; "part": characters of a part;
      "lanes": sessions at once, sixteen at most; "steps": [[step, reader, effort], ...]; "dollars": what a million characters cost in
      each step, "minutes": how long all steps take for them; "known": the file of the known days, by its path from ARGS.json;
      "says": the sentence of a point, "always", "needed" or "never" (marker.py)
"""
import collections
import fcntl
import hashlib
import json
import os
import re
import subprocess
import sys
import time

import annotations as A
import blocks as B
import instruction as I
import marker as K
import marks as Q
import reader as R

W = B.W
FREE = 2 << 30          # bytes of memory without which no step starts
ASKED = {'cut': I.CUT, 'extras': I.OVER + I.ASKS['extras'], 'claims': I.OVER + I.ASKS['claims'], 'again': I.AGAIN, 'topics': I.TOPICS + I.TOPICS_KNOWN}
BARS = dict(known=0.85, uncovered=0.35, wrong=0.05, own=0.80, points=1.5)          # known lines on the list; words of the curator's in no point; refused lines; points of the pilot's key with a line of their own; points in 1,000 characters (the pilot had 3.9)


def ground():
    """The way to the conversation beside the files of the steps, which name the hash of what they were read from."""
    if not os.path.exists(B.TRIAL + '/conversation'):
        os.makedirs(B.TRIAL, exist_ok=True)
        os.symlink(W.BACKUP + '/workbench/conversation', B.TRIAL + '/conversation')


def say(*what):
    print(time.strftime('%H:%M:%S', time.gmtime()), *what, flush=True)


class Newest:
    def __init__(self, a):
        self.a, self.out, self.tag = a, os.path.abspath(a['out']), a['name'] + 'talk'
        os.makedirs(self.out, exist_ok=True)
        self.steps = [tuple(x) for x in a['steps']]
        self.state = self.load('state.json', {'contexts': {}, 'steps': []})
        self.lens = '+'.join([self.tag] + ['%s-%s.%s' % (go, self.tag, reader) for go, reader, _ in self.steps if go in ('extras', 'claims', 'again', 'topics')])

    def load(self, name, default):
        path = self.out + '/' + name
        if not os.path.exists(path):
            return default
        with open(path) as f:
            return json.load(f)

    def save(self, name, what):
        with open(self.out + '/' + name + '.tmp', 'w') as f:
            json.dump(what, f, ensure_ascii=False, indent=1)
        os.replace(self.out + '/' + name + '.tmp', self.out + '/' + name)

    # ---- the plan ----

    def parts(self):
        """[[context, ...], ...], the newest first. Once made it stays, so that a stopped run goes on with the same parts; what has ended
        since comes as a part of its own at the end. What is stored already, by a run whose folder is gone, is left out."""
        plan = self.mine(self.load('plan.json', None) or [])
        have, new = {c['id'] for part in plan for c in part}, []
        for p in reversed(W.everything()[0]):
            rows = W.rows(p) if p.start[:10] >= self.a['from'] and not p.open else ()
            if rows and rows[0]['id'] not in have and A.stored(A.lens(self.a['name']), p) is None and any(r['kind'] == 'curator' and r['text'] not in ('.', '') for r in rows):
                new.append(dict(id=rows[0]['id'], start=p.start[:16], size=len(R.Share(rows[0]['id']).text)))
        for n, c in enumerate(new):
            if not n or sum(x['size'] for x in plan[-1]) + c['size'] / 2 > self.a['part']:
                plan.append([])
            plan[-1].append(c)
        if new:
            self.save('plan.json', plan)
        return plan

    def mine(self, plan):
        """The plan without what somebody else has read and stored since it was made, as new_talk.py does with a part that has ended. Two
        readings give one number to different words, so the second could never be stored. What this run has begun stays."""
        held = {W.rows(p)[0]['id'] for p in W.everything()[0] if W.rows(p) and W.rows(p)[0]['id'] not in self.state['contexts'] and A.stored(A.lens(self.a['name']), p) is not None}
        left = [part for part in ([c for c in part if c['id'] not in held] for part in plan) if part]
        if left != plan:
            self.save('plan.json', left)
        return left

    def rules(self, k):
        """What a step rests on: its own question and those of the steps before it."""
        asked = [K.Form(says=self.a.get('says', 'always')).RULES_KEY] + [ASKED[go] + reader + effort for go, reader, effort in self.steps[1:k + 1]]
        return hashlib.sha1(' '.join([str(self.a['size']), *self.steps[0][1:], *asked]).encode()).hexdigest()[:12]

    def todo(self, contexts, k):
        return [c for c in contexts if self.state['contexts'].get(c['id'], {}).get(self.steps[k][0]) != self.rules(k)]

    def expected(self, contexts, k):
        return sum(c['size'] for c in contexts) / 1e6 * self.a['dollars'][self.steps[k][0]]

    # ---- the reading ----

    def spent(self, folder):
        n = 0
        for root, _, files in os.walk(folder):
            if 'log.tsv' in files:
                with open(root + '/log.tsv') as f:
                    n += sum(float(x.rstrip('\n').split('\t')[10]) for x in f)
        return n

    def memory(self):
        while R.free() < FREE:
            say('less than 2 GB of memory are free, so I wait')
            time.sleep(60)

    def points(self, contexts):
        ids = {c['id'] for c in contexts}
        return {x['id'] for p in W.everything()[0] if W.rows(p) and W.rows(p)[0]['id'] in ids for x in B.stored('marks-' + self.tag, p) or () if '.' in x['id'] and x['act'] != 'gone'}

    def step(self, folder, contexts, k):
        """One step over some contexts. True if every session has answered."""
        go, reader, effort = self.steps[k]
        a = dict(self.a, out=folder, topics=self.out + '/topics.json', stretches=[c['id'] for c in contexts])
        if go == 'read':
            a['readings'] = {'talk': dict(reader=reader, effort=effort, cut=self.a['size'], limit=sum(3 * c['size'] + 60000 for c in contexts))}
            run = K.Run(a, 'talk')
            run.go()
            have, health = collections.Counter(s.context[0]['id'] for s, _ in run.read), collections.defaultdict(collections.Counter)
            need = collections.Counter(s.context[0]['id'] for g in run.groups() for s in g)
            for s, g in run.read:
                health[s.context[0]['id']].update(messages=len(s.his()), unread=len(g['unread']), words=sum(len(B.words_of(B.own(r['text']))) for r in s.his()), uncovered=sum(n for _, _, n in g['uncovered']), wrong=len(g['wrong']), points=sum(x['what'] == 'point' for x in g['good']), cut_off=int(not g['ended']))
            done = [c for c in contexts if have[c['id']] == need[c['id']]]
        else:
            only = self.points(contexts)
            lost = K.over(a, go, self.tag, reader, effort, only) if only else 0
            done, health = [] if lost else contexts, {}
        for c in done:
            mine = self.state['contexts'].setdefault(c['id'], {})
            mine[go] = self.rules(k)
            if c['id'] in health:
                mine['health'] = dict(health[c['id']])
        self.save('state.json', self.state)
        return len(done) == len(contexts)

    def part(self, name, contexts):
        """All steps over a part. A step that lost sessions is made once more; then the run ends, since what follows would rest on a hole."""
        folder = self.out + '/' + name
        os.makedirs(folder, exist_ok=True)
        with open(self.out + '/readers.json') as f, open(folder + '/readers.json', 'w') as g:
            g.write(f.read())
        if not os.path.exists(self.out + '/topics.json'):
            self.save('topics.json', A.subjects(self.a['name']))
        for k, (go, reader, _) in enumerate(self.steps):
            for again in range(3):
                left = self.todo(contexts, k)
                if not left:
                    break
                if again == 2:
                    sys.exit('%s, %s: some sessions gave no answer, twice. The same command goes on from here' % (name, go))
                self.memory()
                before, began, plan = self.spent(folder), time.time(), self.expected(left, k)
                say('%s, %s: %d contexts, about $%.2f' % (name, go, len(left), plan))
                self.step(folder, left, k)
                cost = self.spent(folder) - before
                self.state['steps'].append(dict(part=name, step=go, contexts=len(left), characters=sum(c['size'] for c in left), dollars=round(cost, 3), seconds=round(time.time() - began)))
                self.save('state.json', self.state)
                say('%s, %s: $%.2f in %d minutes' % (name, go, cost, (time.time() - began) / 60 + 0.5))
                if cost > 2 * plan + 0.25:
                    sys.exit('%s, %s cost $%.2f, more than twice the $%.2f that it should: something has gone wrong, so I stop here' % (name, go, cost, plan))

    def store(self):
        """What the steps have left of all contexts that are read, into the lenses that marks.py and the proof read."""
        ids = {c['id'] for c in self.is_read(self.load('plan.json', None) or [])}
        n, changed = A.join(self.lens, self.a['name'], {p.name for p in W.everything()[0] if W.rows(p) and W.rows(p)[0]['id'] in ids})
        say('%d parts of the conversation are stored, %d files new or changed' % (n, changed))

    def follow(self, file):
        """Stores what another process reads, whenever it has read more, until its plan is read."""
        stored = set()
        while True:
            plan, self.state = self.load('plan.json', None) or [], self.load('state.json', self.state)
            read = {c['id'] for c in self.is_read(plan)}
            if read != stored and not subprocess.run([sys.executable, os.path.abspath(__file__), file, '--store']).returncode:
                stored = read
            if plan and len(stored) == sum(map(len, plan)):
                return say('the whole plan is stored')
            time.sleep(120)

    # ---- the proof ----

    def proof(self, contexts):
        """(whether it holds, the text): the known lines, what is closed, the reading's own faults, and the pilot's key where it was read."""
        ids = {c['id'] for c in contexts}
        read = [p for p in W.everything()[0] if W.rows(p) and W.rows(p)[0]['id'] in ids]
        M = Q.Marks(A.lens(self.a['name']), read)
        mine = {B.bare(r['id']) for p in read for r in W.rows(p)}
        owed = {i: (s, by) for s, by, p, again in M.owed() for i in (p['id'], *again)}
        waiting, out, bad, look = {p['id'] for p in M.for_curator()}, [], [], M.unheld() + M.loose()
        with open(self.a['known']) as f:
            known = [k for k in json.load(f)['known'] if k['id'] in mine]
        found = 0
        for k in known:
            text = M.text[k['id']].text
            at = B.place(text, k['words']) if k['words'] else [0, len(text)]
            size = at[1] - at[0]
            L = [p for p in M.by[k['id']] if B.over(p['at'], at) >= (0.5 * min(size, p['at'][1] - p['at'][0]) if k['words'] else 1)]
            states = [owed.get(p['id'], ('waits for the curator', '') if p['id'] in waiting else ('', '')) for p in L]
            closed = [p['id'] for p, (s, _) in zip(L, states) if s in Q.CLOSED]
            false = [(p['id'], by) for p, (s, by) in zip(L, states) if s in Q.SAID and by in M.points and M.ts(M.points[by]) < k.get('false_before', '')]
            on, seen = any(s and s not in Q.CLOSED for s, _ in states), any(i == k['id'] and B.over(x, at) >= 0.5 * min(size, x[1] - x[0]) for i, x in look)
            found += on or seen
            what = 'CLOSED WRONGLY' if closed else 'on the list' if on else 'on the list, among the words that no point holds' if seen else 'NOT ON THE LIST' if L else 'NO POINT HOLDS IT'
            out.append('  %s %s: %s%s' % (k['id'], what, k['what'], ''.join('; %s is WRONGLY SAID TO BE DONE by %s: "%s"' % (i, by, Q.cut(M.words(M.points[by]), 100)) for i, by in false)))
            bad += ['%s is closed and was not done' % ', '.join(closed)] * bool(closed)
        if known:
            out.insert(0, 'Known to be owed: %d of %d on the list, %d closed wrongly, %d said to be done too early' % (found, len(known), len(bad), sum('WRONGLY SAID' in x for x in out)))
            bad += ['only %d of the %d known lines are on the list' % (found, len(known))] * (found < BARS['known'] * len(known))
        else:
            out.append('No day of the known ones is read yet')
        states = collections.Counter(s for s, _ in owed.values())
        out.append('Of %d things that can wait: %s' % (len(owed), ', '.join('%d %s' % (n, s) for s, n in states.most_common())))
        out += ['  closed: %s "%s"\n     by %s' % (i, Q.cut(M.words(M.points[i]), 120), Q.Print(M).short(by, 160)) for i, (s, by) in owed.items() if s in Q.CLOSED]          # each of them is there to be read
        sum_ = collections.Counter()
        for c in contexts:
            sum_.update(self.state['contexts'].get(c['id'], {}).get('health', {}))
        if sum_['words']:
            out.append('The reading: %d messages of the curator\'s, %d without a line; %d of %d of their words in no point; %d points, %d lines refused; %d answers without their end' % tuple(sum_[k] for k in ('messages', 'unread', 'uncovered', 'words', 'points', 'wrong', 'cut_off')))
            size = sum(c['size'] for c in contexts) / 1000
            bad += ['only %.1f points in 1,000 characters' % (sum_['points'] / size)] * (sum_['points'] < BARS['points'] * size)
            bad += ['%d messages have no line' % sum_['unread']] * (sum_['unread'] > 0.01 * sum_['messages'])
            bad += ['%d of 100 of the curator\'s words stand in no point' % (100 * sum_['uncovered'] / sum_['words'])] * (sum_['uncovered'] > BARS['uncovered'] * sum_['words'])
            bad += ['%d lines were refused' % sum_['wrong']] * (sum_['wrong'] > BARS['wrong'] * sum_['points']) + ['%d answers were cut off' % sum_['cut_off']] * bool(sum_['cut_off'])
        T = Q.Marks('pkeym', read) if any(B.stored('marks-pkeym', p) for p in read) else None
        if T and T.points:
            on = {B.bare(i) for i in T.points}
            mine_, key = ([p for i, p in Z.points.items() if B.bare(i) in on and not p.get('made') and Z.who(i) == 'curator'] for Z in (M, T))
            got = len(K.one_to_one(mine_, key))
            out.append('The pilot\'s key, where it was read: %d of %d of the curator\'s points have a line of their own' % (got, len(key)))
            bad += ['only %d of %d of the key\'s points have a line of their own' % (got, len(key))] * (got < BARS['own'] * len(key))
        return not bad, '\n'.join(['THE PROOF HOLDS' if not bad else 'THE PROOF FAILS: ' + '; '.join(bad)] + out)

    def held(self, name):
        """Whether the proof after a part has held. One that failed is made again, so that nobody goes past it by the same command."""
        path = '%s/proof-%s.txt' % (self.out, name)
        if not os.path.exists(path):
            return False
        with open(path) as f:
            return f.readline().startswith('THE PROOF HOLDS')

    def prove(self, name, contexts, go_on):
        ok, text = self.proof(contexts)
        with open('%s/proof-%s.txt' % (self.out, name), 'w') as f:
            f.write(text + '\n')
        print(text, flush=True)
        if not ok and not go_on:
            sys.exit('%s is read and stays. No other part is started: read %s/proof-%s.txt, and then mend, or go on with --go-on' % (name, self.out, name))

    # ---- the command ----

    def lock(self):
        self.locked = open(self.out + '/lock', 'w')
        try:
            fcntl.flock(self.locked, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            sys.exit('it runs already')

    def quotes(self, contexts):
        """The lens of the quotes, which the readers are told from: made before a reading and not while one runs."""
        if self.todo(contexts, 0):
            say('the quotes first, by script')
            subprocess.run([sys.executable, B.HERE + '/quotes.py', '--write'], check=True, env=dict(os.environ, READING_BASE=B.TRIAL))

    def is_read(self, plan):
        return [c for part in plan for c in part if not any(self.todo([c], k) for k in range(len(self.steps)))]

    def restore(self, contexts):
        """The files of the steps for contexts that are stored."""
        for c in contexts:
            if not A.restore(self.lens, self.a['name'], next(p for p in W.everything()[0] if W.rows(p) and W.rows(p)[0]['id'] == c['id'])):
                sys.exit('%s is read, but its files are not in %s, and it is not stored: set READING_BASE, or "base" in ARGS. Else all would be read again' % (c['id'], B.TRIAL))

    def anew(self, step, ids, go_on):
        """A step made anew with all that follow it, for parts that are stored."""
        if not ids or step not in [go for go, _, _ in self.steps]:
            sys.exit('--anew takes a step (%s) and the IDs of parts' % ', '.join(go for go, _, _ in self.steps))
        self.lock()
        ground()
        L = [dict(id=W.rows(p)[0]['id'], start=p.start[:16], size=len(R.Share(W.rows(p)[0]['id']).text)) for p in W.everything()[0] if any(p.part.endswith(x) or p.part.partition('-')[2].startswith(x) for x in ids)]
        self.restore(L)
        for c in L:
            self.state['contexts'][c['id']] = {go: self.rules(k) for k, (go, _, _) in enumerate(self.steps) if k < [x[0] for x in self.steps].index(step)}
        self.quotes(L)
        name = 'anew-%s-%s' % (step, time.strftime('%m%d-%H%M', time.gmtime()))
        self.part(name, L)
        plan = self.load('plan.json', None) or []
        new = [c for c in L if c['id'] not in {x['id'] for part in plan for x in part}]
        self.save('plan.json', plan + [new] * bool(new))
        self.store()
        self.prove(name, L, go_on)

    def run(self, go_on=False):
        plan = self.parts()
        self.lock()
        ground()
        there = {W.rows(p)[0]['id'] for p in W.everything()[0] if W.rows(p) and B.stored('marks-' + self.tag, p) is not None}
        self.restore([c for c in self.is_read(plan) if c['id'] not in there])
        self.quotes([c for part in plan for c in part])
        n = 0
        while n < len(plan):
            n, part = n + 1, plan[n]
            left = any(self.todo(part, k) for k in range(len(self.steps)))
            if left:
                say('part %d of %d: %s back to %s, %d characters' % (n, len(plan), part[0]['start'], part[-1]['start'], sum(c['size'] for c in part)))
                self.part('part-%d' % n, part)
                self.store()
            if left or not self.held('part-%d' % n):
                self.prove('part-%d' % n, [c for part in plan[:n] for c in part], go_on)
            plan = self.mine(plan)
        say('all parts are read, for $%.2f. Ask them: marks.py %s --owed' % (self.spent(self.out), A.lens(self.a['name'])))

    def one(self, what, go_on):
        c = next((c for part in self.parts() for c in part if c['id'].startswith(what)), None) or sys.exit('no ended context since %s has the ID %s' % (self.a['from'], what))
        self.lock()
        ground()
        self.quotes([c])
        self.part('context-' + c['id'][:8], [c])
        self.store()
        self.prove('context-' + c['id'][:8], [c], go_on)

    def show_plan(self):
        plan, all_ = self.parts(), 0
        for n, part in enumerate(plan, 1):
            size = sum(c['size'] for c in part)
            dollars = sum(self.expected(self.todo(part, k), k) for k in range(len(self.steps)))
            all_ += dollars
            left = self.a['minutes'] * dollars / sum(self.a['dollars'].values())
            print('part %d: %s back to %s, %d contexts, %d characters, about $%.0f and %.0f minutes to go' % (n, part[0]['start'], part[-1]['start'], len(part), size, dollars, left + 5 * bool(dollars)))
        print('together %d characters, about $%.0f and %.1f hours to go' % (sum(c['size'] for part in plan for c in part), all_, (self.a['minutes'] * all_ / sum(self.a['dollars'].values()) + 5 * len(plan)) / 60))

    def show_state(self):
        plan = self.parts()
        for n, part in enumerate(plan, 1):
            print('part %d: %s' % (n, ', '.join('%s %d of %d' % (go, len(part) - len(self.todo(part, k)), len(part)) for k, (go, _, _) in enumerate(self.steps))))
        by = collections.OrderedDict()
        for x in self.state['steps']:
            by.setdefault(x['step'], collections.Counter()).update(dollars=x['dollars'], seconds=x['seconds'], characters=x['characters'])
        for go, x in by.items():
            print('%-7s $%.2f, %d minutes, %d characters: $%.2f and %.1f minutes for a million' % (go, x['dollars'], x['seconds'] / 60, x['characters'], 1e6 * x['dollars'] / x['characters'], 1e6 * x['seconds'] / 60 / x['characters']))
        print('spent $%.2f' % self.spent(self.out))


def main(file, *what):
    with open(file) as f:
        a = json.load(f)
    a['known'] = os.path.join(os.path.dirname(os.path.abspath(file)), a['known'])
    B.TRIAL = a.get('base') or B.TRIAL
    if what[:1] == ('--with',):
        return K.names(a, what[1:]) and None
    N = Newest(a)
    if a.get('lanes', 8) > 16:
        sys.exit('the machine is shared: sixteen sessions at once are the most')
    if what[:1] == ('--plan',):
        return N.show_plan()
    if what[:1] == ('--state',):
        return N.show_state()
    if what[:1] == ('--store',):
        return N.follow(file) if '--follow' in what else N.store()
    if what[:1] == ('--proof',):
        N.store()
        return print(N.proof(N.is_read(N.parts()))[1])
    K.names(a)
    if what[:1] == ('--context',):
        return N.one(what[1], '--go-on' in what)
    if what[:1] == ('--anew',):
        return N.anew(what[1], [x for x in what[2:] if x != '--go-on'], '--go-on' in what)
    N.run('--go-on' in what)


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 1 and sys.argv[1][:1] != '-' else print(__doc__)
