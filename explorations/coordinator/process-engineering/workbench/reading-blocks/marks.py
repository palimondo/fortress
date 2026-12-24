#!/usr/bin/env python3
"""marks.py: asks the marks that marker.py left, by script alone. SCHEME.md, section 7, says what the states mean.

  marks.py TAG --owed                      what waits and in what state, oldest first; what the coordinator settled alone or put off
  marks.py TAG --yes [ID]                  each yes of the curator's, with the offers that it covers, those of the ten texts before it
                                           that no yes covers, and what was launched in that turn; launches without a yes too
  marks.py TAG --kind request,suggest      points by their act or an extra; --about 'gate|test' by their sentence or subject;
                                           --topic 'workbench' by the name of their topic; --topics lists the topics
  marks.py TAG --unanswered                the coordinator's offers and questions that they never reacted to
  marks.py TAG --back ID                   from a point to where its matter began
  marks.py --figures 'conversation|transcript'          each number with a unit in a sentence that fits, in order of time; it needs no marks
  Where: --in ID..ID or FROM [TO]; --who curator; --json gives a line for each point, with its words; --all shows the bare
         explanations too that a reader had marked against its instruction
  With more: TAG+extras-TAG.READER+asked-TAG.READER+closings-TAG.READER joins the lenses of the later goes to the points
"""
import collections
import json
import re
import signal
import sys

import blocks as B
import instruction as I

W = B.W
CLOSED = ('closed', 'replaced', 'taken back')
FINISHED = ('answered', 'said to be done', 'refused', *CLOSED)
FIGURE = re.compile(r'(?<![\w.])(?:about |some |around |~)?\$?\d[\d.,]*\s?(?:%|[KM]\b|[KMG]B\b|(?:thousand |million )?(?:tokens|minutes?|hours?|seconds?|days?|characters|lines|parts|messages|programs|tests|points|dollars|megabytes|times|min|h|s|ms)\b)|\ban hour\b|\bhalf an hour\b', re.I)


class Marks:
    """The points of one reading, for the whole conversation or some parts, with every place led to the point that stands there."""

    def __init__(self, tag, parts=None):
        tag, *more = tag.split('+')
        self.text, self.points, self.episodes, self.names = {t.id: t for t in B.texts()}, {}, {}, []
        extra = {'more': collections.defaultdict(list), 'ground': {}, 'closing': {}}
        for p in parts or W.everything()[0]:
            for x in B.stored('marks-' + tag, p) or ():
                if x['act'] not in ('none', 'unread', 'gone'):
                    self.points[x['id']] = dict(x, more=list(x.get('more', ())))
            for x in B.stored('episodes-' + tag, p) or ():
                self.episodes[x['id']] = x
            self.names += B.stored('names-' + tag, p) or ()
            for lens in more:
                for x in B.stored(lens, p) or ():
                    if x['id'] in self.points:
                        self.points[x['id']]['more'] += [y for y in x.get('more', ()) if y not in self.points[x['id']]['more']]
                        self.points[x['id']].update({k: [{'id': i} for i in x[k]] for k in ('restates', 'replaces') if k in x})
                        self.points[x['id']].update({k: x[j] for j, k in (('ground', 'ground'), ('asked', 'asked'), ('topic', 'topic'), ('by', 'closed_by'), ('how', 'closed_how')) if j in x})
        when = lambda x: (self.text[B.bare(x['id'])].ts, x.get('at') or [0])
        self.points = {p['id']: p for p in sorted(self.points.values(), key=when)}
        by = collections.defaultdict(list)
        for p in self.points.values():
            by[B.bare(p['id'])].append(p)
        self.came = collections.defaultdict(list)       # what leads to a point: [(link, point)]
        from marker import lead
        for p in self.points.values():
            for link in I.LINKS:
                if link in p:
                    led = []
                    for t in p[link]:
                        L = lead(dict(about=[t['id']], about_at=t.get('at'), id=p['id']), by) if t.get('id') and '.' not in t['id'] and B.bare(t['id']) in self.text else []
                        led += [dict(t, id=x['id']) for x in L] or [t]
                    p[link] = led
                    for i in dict.fromkeys(t['id'] for t in led if t.get('id')):
                        self.came[i].append((link, p))
        self.memo = {}
        for p in self.points.values():
            self.by_rule(p)

    def by_rule(self, p):
        """What the rules leave no choice in, a script says, since readers differ on it. The coordinator's finished work is an answer if a
        question had set it off, else an inform. A fault is found only by the curator, and a reject says it already."""
        mine = self.who(p['id']) == 'coordinator'
        if mine and I.DONE in p['more'] and p['act'] in ('accept', 'promise', 'inform', 'answer'):
            p['act'] = 'answer' if any(q['act'] == 'question' and self.who(q['id']) == 'curator' for q in self.leads(p)) else 'inform'
        if 'negative' in p['more'] and (mine or p['act'] == 'reject'):
            p['more'] = [x for x in p['more'] if x != 'negative']
        if p.get('ground') not in I.HELD:
            p.pop('ground', None)

    def who(self, i):
        return self.text[B.bare(i)].who if B.bare(i) in self.text else 'work'

    def ts(self, p):
        return self.text[B.bare(p['id'])].ts

    def words(self, p):
        return self.text[B.bare(p['id'])].text[slice(*p['at'])]

    def leads(self, p, link='to'):
        """The points that a point leads to."""
        return [self.points[t['id']] for t in p.get(link, ()) if t.get('id') in self.points]

    def same(self, p):
        """The points of one speaker that say the same thing again, this one among them, the earliest first."""
        seen, todo = {}, [p]
        while todo:
            q = todo.pop()
            if q['id'] not in seen:
                seen[q['id']] = q
                todo += [x for x in self.leads(q, 'restates') + [x for link, x in self.came[q['id']] if link == 'restates'] if self.who(x['id']) == self.who(p['id'])]
        return sorted(seen.values(), key=self.ts)

    # ---- what waits ----

    def finishes(self, q):
        return I.DONE in q['more'] or q['act'] in ('answer', 'retract') and self.who(q['id']) == 'coordinator'

    def waits(self, p):
        """Whether something is still owed once this was said."""
        act, more, to = p['act'], p['more'], self.leads(p)
        if self.who(p['id']) == 'coordinator':
            return act == 'promise' or act == 'accept' and any(self.who(q['id']) == 'curator' and q['act'] in ('request', 'suggest', 'accept', 'decide') for q in to)
        if act in ('question', 'request', 'suggest', 'decide') or 'standing' in more or 'autoNegative' in more:
            return True
        theirs = [q for q in to if self.who(q['id']) == 'coordinator']
        if act == 'accept':             # a yes to work that is done, or to a sentence, asks for nothing more
            return not theirs or any(q['act'] in ('offer', 'suggest', 'question') and I.DONE not in q['more'] for q in theirs)
        if act == 'reject':             # a no to an offer closes it. What they correct else has to reach the record, also where the coordinator has admitted it
            return not theirs or any(q['act'] not in ('offer', 'suggest', 'question') for q in theirs)
        return False

    def state(self, p, seen=()):
        """(state, the ID that shows it). The last word counts. Silence closes nothing."""
        if p['id'] in self.memo:
            return self.memo[p['id']]
        if p['id'] in seen:
            return 'open', ''
        seen, who = (*seen, p['id']), self.who(p['id'])
        group = self.same(p)
        ids = {q['id'] for q in group} | ({q['id'] for q in self.leads(p) if q['act'] in ('offer', 'suggest')} if who == 'curator' and p['act'] == 'accept' else set())
        events = sorted({q['id']: q for i in ids for link, q in self.came[i] if link == 'to' and q['id'] not in ids}.values(), key=self.ts)
        now = ('open', '')
        for q in events:
            if self.who(q['id']) == 'curator':
                if who == 'curator':
                    now = ('taken back', q['id']) if q['act'] == 'retract' else ('put off', q['id']) if 'deferred' in q['more'] else now
                elif q['act'] == 'reject':
                    now = ('refused', q['id'])
                continue
            if I.DONE in q['more']:
                now = ('said to be done', q['id'])
            elif q['act'] == 'answer' or q['act'] == 'retract' and p['act'] in ('question', 'reject') or p['act'] == 'question' and q['act'] in ('suggest', 'offer', 'decide', 'inform'):
                now = ('answered', q['id'])
            elif q['act'] == 'reject':
                now = ('refused', q['id'])
            elif 'deferred' in q['more']:
                now = ('put off', q['id'])
            elif q['act'] in ('accept', 'promise') and now[0] in ('open', 'put off', 'open again'):
                now = ('taken on', q['id'])
            if now[1] != q['id'] or now[0] not in ('said to be done', 'answered', 'refused'):
                continue
            for r in sorted((r for link, r in self.came[q['id']] if link == 'to' and self.who(r['id']) == 'curator'), key=self.ts):
                if r['act'] == 'accept' or 'alloPositive' in r['more']:
                    now = ('closed', r['id'])
                elif r['act'] == 'reject' or {'negative', 'alloNegative'} & set(r['more']):
                    now = ('open again', r['id'])
                    # it goes on in what they asked for then: settled only if all of that is
                    asked = [self.state(x, seen) for link, x in self.came[q['id']] if link == 'to' and B.bare(x['id']) == B.bare(r['id']) and x['act'] == 'request' and 'standing' not in x['more']]
                    if asked and all(s[0] in FINISHED for s in asked):
                        now = min(asked, key=lambda s: FINISHED.index(s[0]))
        if who == 'coordinator' and now[0] == 'open' and 'deferred' not in p['more']:
            for q in self.leads(p):         # what finishes a request later on finishes the promises and accepts on it; words finish only what asked for words
                if self.who(q['id']) == 'curator' and self.waits(q):
                    s = self.state(q, seen)
                    if s[0] in FINISHED and self.ts(self.points[s[1]] if s[1] in self.points else p) > self.ts(p) and (s[0] != 'answered' or q['act'] == 'question'):
                        now = s if p['act'] == 'accept' or s[0] != 'closed' else ('said to be done', s[1])
        later = [q for g in group for link, q in self.came[g['id']] if link == 'replaces' and self.who(q['id']) == 'curator']
        now = ('replaced', later[-1]['id']) if later else now
        if p.get('closed_how') == 'settled' and now[0] not in CLOSED:       # only a commit or a word of the curator's closes
            now = ('closed' if '-' not in p['closed_by'] or self.who(p['closed_by']) == 'curator' else 'said to be done', p['closed_by'])
        if len(seen) == 1:
            self.memo[p['id']] = now
        return now

    def owed(self):
        """[(state, what shows it, the point, the points that say it again)] of all that waits, oldest first."""
        out, done = [], set()
        for i, p in self.points.items():
            if i not in done and self.waits(p):
                group = self.same(p)
                done |= {q['id'] for q in group}
                out.append((*self.state(p), p, [q['id'] for q in group if q['id'] != i]))
        return out

    def unanswered(self):
        """The coordinator's offers and questions that nothing of the curator's leads to."""
        return [p for i, p in self.points.items() if self.who(i) == 'coordinator' and p['act'] in ('offer', 'question') and not any(link == 'to' and self.who(q['id']) == 'curator' for x in self.same(p) for link, q in self.came[x['id']])]

    # ---- what a yes covered ----

    def yes(self, p):
        """The offers that a yes covers, those that say one of them again, and those that none covers yet."""
        direct = {t['id']: t for t in self.leads(p) if t['act'] in ('offer', 'suggest', 'question')}
        again = {q['id']: q for t in direct.values() for q in self.same(t) if q['id'] not in direct}
        covered = [*direct.values(), *again.values()]
        texts = [t for t in self.text.values() if t.who == 'coordinator' and t.ts < self.ts(p)][-10:]
        near, held = {t.id for t in texts}, {q['id'] for q in covered}
        reacted = lambda q: any(link == 'to' and self.who(r['id']) == 'curator' and self.ts(r) <= self.ts(p) for x in self.same(q) for link, r in self.came[x['id']])
        return [*direct.values()], [*again.values()], [q for i, q in self.points.items() if B.bare(i) in near and q['act'] == 'offer' and i not in held and not reacted(q)]

    def spare(self, p):
        """A bare explanation of the coordinator's that a reader has marked all the same: nothing leads to it, and it holds no figure."""
        return self.who(p['id']) == 'coordinator' and p['act'] == 'inform' and not p['more'] and not p.get('made') and not self.came[p['id']] and not FIGURE.search(self.words(p))

    def back(self, p):
        out, seen = [p], {p['id']}
        while True:
            to = [t for t in out[-1].get('to', ()) if t.get('id') and t['id'] not in seen]
            if not to or to[0]['id'] not in self.points:
                return out, to[0] if to else next(iter(out[-1].get('to', ())), None)
            seen.add(to[0]['id'])
            out.append(self.points[to[0]['id']])


def launches(M, i):
    """The workers and runs that were started between a message of the curator's and their next one."""
    part = W.everything()[0][M.text[i].part]
    rows, on, out = W.rows(part), False, []
    for r in rows:
        if r['kind'] == 'curator':
            on = B.bare(r['id']) == i
        elif on and r['kind'] == 'call' and r['tool'] in ('Agent', 'Task', 'Workflow'):
            out.append((r['id'], r['text']))
    return out


def main(*what):
    o, name, tag = collections.defaultdict(list), None, None
    for x in what:
        if x.startswith('--'):
            name = x[2:]
            o[name]
        elif name:
            o[name].append(x)
        else:
            tag = x
    inside = lambda t: True
    if o.get('in'):
        import points
        _, inside = points.parts_of(o['in'])
    if 'figures' in o:
        for t in B.texts():
            for m in re.finditer(r'[^.?!\n]*(?:[.?!](?=\S)[^.?!\n]*)*', t.text):
                if inside(t) and re.search(o['figures'][0], m[0], re.I) and FIGURE.search(m[0]):
                    print('%s %s %s [%s] %s' % (t.id, t.ts[5:16].replace('T', ' '), t.who, '; '.join(x[0].strip() for x in FIGURE.finditer(m[0])), ' '.join(m[0].split())[:240]))
        return
    M = Marks(tag)
    stamp = lambda p: M.ts(p)[5:16].replace('T', ' ')
    fits = lambda p: inside(M.text[B.bare(p['id'])]) and (not o.get('who') or M.who(p['id']) == o['who'][0]) and (not o.get('about') or re.search(o['about'][0], p.get('says', '') + ' ' + p['subject'], re.I)) and (not o.get('topic') or re.search(o['topic'][0], ' / '.join(p.get('topic', ())), re.I)) and (
        not o.get('kind') or {p['act'], *p['more']} & set(o['kind'][0].split(',')))
    line = lambda p: '%s %s %s, %s: %s' % (p['id'], stamp(p), M.who(p['id']), '+'.join([p['act'], *p['more']]), p.get('says') or '"%s"' % ' '.join(M.words(p).split())[:200])
    if 'topics' in o:
        for (wide, narrow), n in sorted(collections.Counter(tuple(p['topic']) for p in M.points.values() if p.get('topic') and fits(p)).items()):
            print('%3d  %s / %s' % (n, wide, narrow))
    elif 'owed' in o:
        L = [x for x in M.owed() if fits(x[2])]
        print('; '.join('%s: %s' % (w, ', '.join('%d %s' % (n, s) for s, n in collections.Counter(s for s, _, p, _ in L if M.who(p['id']) == w).most_common())) for w in ('curator', 'coordinator')))
        for s, by, p, again in L:
            if s not in CLOSED:
                print(json.dumps(dict(p, state=s, by=by, again=again, who=M.who(p['id']), ts=M.ts(p), words=M.words(p)), ensure_ascii=False) if 'json' in o else '%s%s%s | %s' % (s, ' by ' + by if by else '', ', said %d times' % (len(again) + 1) if again else '', line(p)))
        for p in M.points.values():
            if fits(p) and M.who(p['id']) == 'coordinator' and (p.get('asked', 'own' if p['act'] == 'decide' else '') == 'own' or 'deferred' in p['more']) and not any(link == 'to' and M.who(q['id']) == 'curator' for link, q in M.came[p['id']]) and p.get('closed_how') is None and 'json' not in o:
                print('%s, no word of theirs yet | %s' % ('put off' if 'deferred' in p['more'] else 'settled alone' if p['act'] == 'decide' else 'done alone', line(p)))
    elif 'unanswered' in o:
        for p in filter(fits, M.unanswered()):
            print(line(p))
    elif 'yes' in o:
        turns = collections.defaultdict(list)
        for p in M.points.values():
            if M.who(p['id']) == 'curator' and fits(p) and (not o['yes'] or p['id'].startswith(o['yes'][0])):
                turns[B.bare(p['id'])].append(p)
        for i, L in turns.items():
            yes, started = [p for p in L if p['act'] == 'accept'], launches(M, i)
            for p in yes:
                covered, again, not_covered = M.yes(p)
                print(line(p))
                for label, L in (('covers', covered), ('covers, if it is the same offer', again), ('NOT covered by a yes', not_covered)):
                    for q in L:
                        print('   %s: %s' % (label, line(q)))
            if started and not yes:
                print('no yes in %s %s: %s' % (i, stamp(L[0]), ' / '.join(p.get('says', '') for p in L)[:300]))
            for x, text in started:
                print('   launched: %s %s' % (x, text[:160]))
    elif 'back' in o:
        chain, end = M.back(next(p for i, p in M.points.items() if i.startswith(o['back'][0])))
        for p in chain:
            print(line(p))
        print('then: %s' % json.dumps(end, ensure_ascii=False) if end else 'there it began')
    else:
        for p in M.points.values():
            if fits(p) and ('all' in o or not M.spare(p)):
                print(json.dumps(dict(p, who=M.who(p['id']), ts=M.ts(p), words=M.words(p)), ensure_ascii=False) if 'json' in o else line(p))


if __name__ == '__main__':
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main(*sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
