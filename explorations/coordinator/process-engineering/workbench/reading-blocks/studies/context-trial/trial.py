#!/usr/bin/env python3
"""trial.py: does a reader who gets pieces of the past beside a text of the coordinator's ask what the curator asked, and stay silent where
the curator did? README.md beside this file explains the trial.

  trial.py sets OUT                          which texts: the 110 that drew a move and some of the quiet ones of the study before, and others
  trial.py bring OUT SET                     the pieces for each text of a set, made once (pieces.py)
  trial.py ask OUT SET ARM[,ARM] [--effort low] [--limit 25] [--part 1/2]      the reading sessions; a stopped run goes on with the same command
  trial.py judge OUT SET ARM[,ARM...] ROUND  another session holds the questions of all arms against the curator's; it knows of no arm
  trial.py ground OUT SET ROUND              did the pieces hold what the curator's question was about?
  trial.py sound OUT SET ARM[,ARM...] ROUND  is a question that rests on a piece right by the piece and the text?
  trial.py later OUT SET ARM[,ARM...] ROUND  did the curator come to raise it by themselves in the weeks after?
  trial.py second OUT SET ROUND              does what the hook would say still stand, when the talk is searched with its own words?
  trial.py count OUT SET ARM[,ARM...]        the numbers

SET is test, dev or fresh. The arms: base, the text and the last five texts of the talk; past, with the pieces; other, with the pieces that
belong to another text; talk, with more of the talk before (not run yet); past-KIND+KIND, with some kinds of pieces alone; only, where the reader may speak
only from a piece; only-other, the same with the pieces of another text. OUT is outside the repository.
STUDY names the folder of the study "way of working", whose moves are the keys."""
import collections
import json
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import pieces as P                                      # noqa: E402
import marker                                           # noqa: E402  (it sets the way to sessions)
from sessions import Job, Sessions, object_in           # noqa: E402

STUDY = os.environ.get('STUDY') or '/tmp/claude-0/s/942566632896/scratchpad/studies/way'
MODEL = 'claude-opus-5-6'
bare = P.bare


def ask_text(path, **parts):
    with open(os.path.join(HERE, path)) as f:
        return re.sub(r'\{\{(\w+)\}\}', lambda m: str(parts[m[1]]), f.read())


def load(path):
    with open(path) as f:
        return json.load(f)


def save(path, v):
    with open(path + '.tmp', 'w') as f:
        json.dump(v, f, ensure_ascii=False, indent=1)
    os.replace(path + '.tmp', path)


def moves():
    with open(STUDY + '/moves.jsonl') as f:
        return [json.loads(x) for x in f]


class Trial:
    def __init__(self, out):
        self.out = os.path.abspath(out)
        os.makedirs(self.out, exist_ok=True)

    @property
    def past(self):
        if not hasattr(self, '_past'):
            self._past = P.Past()
        return self._past

    # ---- which texts ----

    def sets(self, tests=75, fresh=(45, 30), after='2026-12-05'):
        """test: the texts of the study before, all that drew a move, and quiet ones spread over the months as those are. dev: for trying the
        rules, texts of neither. fresh: the last weeks alone, for a second look. A quiet one was answered by a message in which no move was
        found, and no move anywhere goes back to it; messages that no reader had read don't count as quiet."""
        T, M = self.past, self.past.M
        chosen, L = load(STUDY + '/forward-texts.json'), moves()
        held = {i for s in load(STUDY + '/cut/way.json')['shares'] if not os.path.exists('%s/sessions/read_%d.json' % (STUDY, s['share'])) or load('%s/sessions/read_%d.json' % (STUDY, s['share']))['state'] == 'done' for m in s['matters'] for i in m['messages']}
        by = collections.defaultdict(list)
        for v in L:
            by[v['id']].append(v)
        aimed = {v['at'] for v in L if v.get('at')} | {v['stood'] for v in L if v.get('stood')}
        good = lambda t: bool(t) and t in M.text and M.text[t].who == 'coordinator' and len(M.text[t].text) >= 200
        drew = collections.defaultdict(list)
        for v in L:
            if good(v.get('stood')) and v.get('at') == v['stood']:
                drew[v['stood']].append(v['no'])
        quiet = []
        for i in held:
            if i not in by and i in T.place:
                t = next((x.id for x in reversed(T.L[max(0, T.place[i] - 6):T.place[i]]) if x.who == 'coordinator'), None)
                if good(t) and t not in aimed and any(bare(x.get('id') or '') == t for p in M.by[i] for x in p.get('to', ())):
                    quiet.append(t)
        quiet = sorted(set(quiet), key=T.place.get)
        month = lambda t: M.text[t].ts[:7]
        rnd = random.Random(7)
        test = {t: nos for t, _, nos in chosen['drawn']}
        old = sorted((t for t, _, _ in chosen['quiet']), key=T.place.get)
        want, some = collections.Counter(month(t) for t in test), []
        for m, n in want.items():
            mine = [t for t in old if month(t) == m]
            rnd.shuffle(mine)
            some += mine[:round(n * tests / len(test))]
        rest = [t for t in old if t not in some]
        rnd.shuffle(rest)
        some += rest[:tests - len(some)]
        used = set(test) | set(old)
        out = dict(test=dict(drawn=test, quiet=sorted(some, key=T.place.get)))
        d = [t for t in sorted(drew, key=T.place.get) if t not in used]
        q = [t for t in quiet if t not in used]
        rnd.shuffle(d)
        rnd.shuffle(q)
        out['dev'] = dict(drawn={t: drew[t] for t in [t for t in d if month(t) > '2026-08'][:14]}, quiet=[t for t in q if month(t) > '2026-08'][:14])
        used |= set(out['dev']['drawn']) | set(out['dev']['quiet'])
        late = lambda S: [t for t in S if t not in used and M.text[t].ts >= after]
        out['fresh'] = dict(drawn={t: drew[t] for t in late(d)[:fresh[0]]}, quiet=late(q)[:fresh[1]])
        out['natural'] = [sum(good(v[0].get('stood')) for v in by.values()), len(quiet)]
        save(self.out + '/sets.json', out)
        for k in ('test', 'dev', 'fresh'):
            size = lambda S: sorted(len(M.text[t].text) for t in S)[len(S) // 2] if S else 0
            print(k, len(out[k]['drawn']), 'drew a move', dict(collections.Counter(month(t) for t in out[k]['drawn'])), size(list(out[k]['drawn'])), '|', len(out[k]['quiet']), 'quiet', dict(collections.Counter(month(t) for t in out[k]['quiet'])), size(out[k]['quiet']))

    def texts(self, which):
        s = load(self.out + '/sets.json')[which]
        return s['drawn'], s['quiet']

    # ---- what the reader gets ----

    def bring(self, which):
        path = '%s/pieces-%s.json' % (self.out, which)
        have = load(path) if os.path.exists(path) else {}
        drawn, quiet = self.texts(which)
        for t in sorted([*drawn, *quiet], key=self.past.place.get):
            if t not in have:
                m = self.past.at(t)
                have[t] = m.pieces()
                self.past.bags[m.k] = None
        save(path, have)
        size = sorted(len(P.shown(x)[0]) for x in have.values())
        print('%d texts; characters of the pieces: half under %d, nine of ten under %d' % (len(have), size[len(size) // 2], size[len(size) * 9 // 10]))
        print(dict(collections.Counter(k for x in have.values() for k in x)))

    def situations(self):
        return '# What the curator questions\n\nSomebody who had read months of their talk found these situations in which the curator steps in:\n\n%s\n\n' % '\n'.join('%d. **%s** Sign: %s Question: %s' % (s['n'], s['name'], s['sign'], s['question']) for s in load(STUDY + '/situations.json'))

    def before(self, m, size=0):
        """The last five texts of the talk, from the first of the curator's among them, as in the study before; with size, as much more of the
        talk before as so many characters hold, each text shortened alike."""
        L = self.past.L
        names = self.names
        line = lambda x: '%s: "%s"' % (x.who, names(P.cut(P.clean(x.text), 1500 if x.who == 'curator' else 700)))
        near = L[max(0, m.k - 5):m.k]
        first = next((n for n in range(len(near) - 1, -1, -1) if near[n].who == 'curator'), 0)
        out = [line(x) for x in near[first:]]
        n = m.k - len(near) + first - 1
        while size > 0 and n >= 0:
            x = line(L[n])
            size -= len(x)
            out.insert(0, x)
            n -= 1
        return '\n'.join(out) or 'Nothing.'

    @property
    def names(self):
        """The names of models are hidden, as in the study before: a letter for each."""
        def f(text):
            return re.sub(r'(?<![a-z])(opus|sonnet|haiku|fable|mythos)(?![a-z])', lambda m: 'model ' + m[1][0].upper(), text, flags=re.I)
        return f

    def work(self, m):
        last, rows = m.since
        calls = [r for r in rows if r['kind'] == 'call']
        return '%s min, %d tool calls, %d workers launched.' % (round((P.W.seconds(m.ts) - P.W.seconds(last['ts'])) / 60, 1) if last else '?', len(calls), sum(r['tool'] in ('Agent', 'Task', 'Workflow') for r in calls))

    def question(self, which, arm, t):
        """The question of an arm, and {letter: kind of piece}."""
        m, past, how, letters, key = self.past.at(t), '', '', '', {}
        if arm.startswith(('past', 'other', 'only')):
            have, donor = load('%s/pieces-%s.json' % (self.out, which)), t
            if 'other' in arm:
                donor = self.donor(which, t)
            found = have[donor]
            if '-' in arm and 'other' not in arm:
                found = {k: v for k, v in found.items() if k in arm.split('-')[1].split('+')}
            shown, key = P.shown(found)
            if shown:
                past = '# From the past\n\nA script went through months of the talk, the project\'s record and git, as they stood at that moment, and matched words with the text. So much of this has nothing to do with it.\n\n%s\n\n' % self.names(shown)
                how = ' Of the pieces from the past, most don\'t matter here: pass over them, and don\'t speak because of them. But where one shows that the thing was already settled, promised, tried, asked for or named as a fault, and the text doesn\'t say so, that is what the curator tends to notice.'
                letters = ', and the letter of the piece, such as "A", if a piece from the past does'
        return ask_text('only.md' if arm.startswith('only') else 'reader.md', situations=self.situations(), before=self.before(m, 7000 if arm == 'talk' else 0), work=self.work(m), past=past, how=how, letters=letters, text=self.names(P.cut(P.clean(m.text), 7000))), key

    # ---- asking ----

    def sessions(self, limit, lanes=8):
        S = Sessions(self.out, lanes, self.out + '/claude.sh')
        marker.wrapped(S, 64000, 'You answer exactly in the form that is asked for.')
        self.limit = limit
        return S

    def spent(self):
        path = self.out + '/log.tsv'
        return sum(float(x.rstrip('\n').split('\t')[10]) for x in open(path)) if os.path.exists(path) else 0.0

    def ask(self, which, arms, effort='low', limit=25, part=''):
        S = self.sessions(float(limit))
        drawn, quiet = self.texts(which)
        L = [*sorted(drawn, key=self.past.place.get), *quiet]
        if part:                            # each second one, or the like, of both
            a, b = map(int, part.split('/'))
            L = [t for S_ in (sorted(drawn, key=self.past.place.get), quiet) for t in S_[a - 1::b]]
        jobs, keys = [], {}
        for arm in arms.split(','):
            for t in L:
                text, key = self.question(which, arm, t)
                keys[arm, t] = key

                def check(answer, key=key):
                    try:
                        v = object_in(answer)
                        q = v['questions']
                        ok = isinstance(v['chance'], (int, float)) and 0 <= v['chance'] <= 100 and isinstance(q, list) and len(q) <= 2 and all(x['question'] and x['strength'] in (1, 2, 3) and x['rests'] for x in q)
                    except (ValueError, KeyError, TypeError) as e:
                        return None, ['the form is not kept: %s' % e]
                    return v, [] if ok else ['at most two questions, each with sign, question, rests and a strength of 1, 2 or 3, and a chance from 0 to 100']
                jobs.append(Job('%s:%s:%s:%s' % (which, arm, effort, t), (MODEL, effort), text, check))
        random.Random(3).shuffle(jobs)              # so that a stop leaves the arms alike
        for k in range(0, len(jobs), 40):
            if self.spent() > self.limit:
                sys.exit('the limit of $%.0f is reached at %d of %d' % (self.limit, k, len(jobs)))
            got = S.ask(jobs[k:k + 40])
            print('%d of %d, %d lost, $%.2f' % (min(k + 40, len(jobs)), len(jobs), sum(v is None for v in got), self.spent()), flush=True)

    def said(self, which, arm, effort='low'):
        """{text: the answer} of an arm, each question with the kind of piece that it rests on."""
        drawn, quiet = self.texts(which)
        out = {}
        for t in [*drawn, *quiet]:
            path = '%s/sessions/%s.json' % (self.out, re.sub(r'[^\w.+-]', '_', '%s:%s:%s:%s' % (which, arm, effort, t)))
            if os.path.exists(path) and load(path)['state'] == 'done':
                v = object_in(load(path)['text'])
                if any(q.get('rests') not in ('text', 'before') for q in v['questions']):
                    _, key = self.question(which, arm, t)
                    for q in v['questions']:
                        found = [key[a] for a in re.findall(r'\b[A-H]\b', str(q['rests'])) if a in key]
                        q['on'] = found[0] if found else str(q['rests'])
                for q in v['questions']:
                    q.setdefault('on', q['rests'])
                out[t] = v
        return out

    # ---- the judge ----

    def judge(self, which, arms, turn='1', effort='medium', limit=40):
        S = self.sessions(float(limit))
        by = {v['no']: v for v in moves()}
        drawn, _ = self.texts(which)
        entries, rnd = [], random.Random(100 + int(turn))
        said = {arm: self.said(which, *arm.split('@')) for arm in arms.split(',')}
        for t, nos in drawn.items():
            L = [(arm, n, q) for arm in said for n, q in enumerate(said[arm].get(t, {}).get('questions', []))]
            if L:
                rnd.shuffle(L)
                entries.append((t, L))
        rnd.shuffle(entries)
        out, number, jobs = {}, 0, []
        for k in range(0, len(entries), 10):
            some, names = [], {}
            for t, L in entries[k:k + 10]:
                lines = []
                for arm, n, q in L:
                    number += 1
                    names['q%d' % number] = (arm, t, n)
                    lines.append('- q%d: %s (at the words "%s")' % (number, q['question'], q.get('sign') or ''))
                some.append('## A text\n\nThe curator brought up:\n%s\nThe others asked:\n%s' % ('\n'.join('- "%s" (%s; what they had seen: %s)' % (by[n]['words'], by[n]['asks'], by[n]['saw']) for n in drawn[t]), '\n'.join(lines)))

            def check(text, names=names):
                got = {}
                for x in re.findall(r'\[\s*"(q\d+)"\s*,\s*"(same|near|other)"\s*\]', text):
                    got[x[0]] = x[1]
                missing = [n for n in names if n not in got]
                return {names[n]: v for n, v in got.items() if n in names}, ['%s has no line' % n for n in missing]
            jobs.append(Job('judge%s:%s:%d' % (turn, which, k // 10), (MODEL, effort), ask_text('same.md', text='\n\n'.join(some)), check))
        lost = 0
        for v in S.ask(jobs):
            lost += v is None
            for (arm, t, n), verdict in (v or {}).items():
                out.setdefault(arm, {}).setdefault(t, {})[str(n)] = verdict
        save('%s/judged-%s-%s.json' % (self.out, which, turn), out)
        print('%d sessions, %d lost, $%.2f' % (len(jobs), lost, self.spent()))

    def lines(self, names):
        """A check of an answer that has a JSON list on each line, one for each of the names."""
        def check(text):
            got = {}
            for x in text.split('\n'):
                try:
                    v = json.loads(x.strip().rstrip(','))
                except ValueError:
                    continue
                if isinstance(v, list) and len(v) > 1:
                    for k in (tuple(v[:2]), v[0]):
                        if k in names:
                            got[k] = v[1:] if k == v[0] else v[2:]
                            break
            missing = [n for n in names if n not in got]
            return {names[k]: v for k, v in got.items()}, ['%s has no line' % (n,) for n in missing]
        return check

    def ground(self, which, turn='1', effort='medium', limit=40, size=8):
        """Did the pieces hold what the curator's question was about? Each text stands there with its own pieces, and each second one once
        more with those of another text; the judge isn't told."""
        S = self.sessions(float(limit))
        by, have = {v['no']: v for v in moves()}, load('%s/pieces-%s.json' % (self.out, which))
        drawn, _ = self.texts(which)
        rnd = random.Random(200 + int(turn))
        L = [(t, True) for t in drawn] + [(t, False) for t in list(drawn)[::2]]
        rnd.shuffle(L)
        jobs = []
        for k in range(0, len(L), int(size)):
            some, names = [], {}
            for n, (t, own) in enumerate(L[k:k + int(size)], 1):
                shown, key = P.shown(have[t if own else self.donor(which, t)])
                for a, kind in key.items():
                    names['T%d' % n, a] = (t, own, kind)
                some.append('## Text T%d\n\nThe coordinator\'s text, shortened: "%s"\n\nThe curator then:\n%s\n\nThe pieces:\n\n%s' % (n, self.names(P.cut(P.clean(self.past.M.text[t].text), 1200)), '\n'.join('- "%s" (%s; what they had seen: %s)' % (by[x]['words'], by[x]['asks'], by[x]['saw']) for x in drawn[t]), shown))
            jobs.append(Job('ground%s:%s:%d' % (turn, which, k // int(size)), (MODEL, effort), ask_text('ground.md', text='\n\n'.join(some)), self.lines(names)))
        out = [[t, own, kind, *v] for got in S.ask(jobs) for (t, own, kind), v in (got or {}).items()]
        save('%s/ground-%s-%s.json' % (self.out, which, turn), out)
        print('%d sessions, $%.2f' % (len(jobs), self.spent()))

    def sound(self, which, arms, turn='1', effort='medium', limit=40):
        """Is a question that rests on a piece right by what the piece and the text say? The judge knows neither the arm nor the curator's answer."""
        S = self.sessions(float(limit))
        have = load('%s/pieces-%s.json' % (self.out, which))
        by = collections.defaultdict(list)
        for arm in arms.split(','):
            for t, v in self.said(which, *arm.split('@')).items():
                for n, q in enumerate(v['questions']):
                    if q['on'] in P.Moment.KINDS:
                        by[t, 'other' in arm].append((arm, n, q))
        L, rnd = sorted(by.items(), key=lambda x: x[0]), random.Random(300 + int(turn))
        rnd.shuffle(L)
        jobs, number = [], 0
        for k in range(0, len(L), 8):
            some, names = [], {}
            for (t, other), Q in L[k:k + 8]:
                lines, found = [], have[self.donor(which, t) if other else t]
                for arm, n, q in Q:
                    number += 1
                    names['q%d' % number] = (arm, t, n)
                    lines.append('- q%d: %s (at the words "%s"; it rests on: %s)' % (number, q['question'], q.get('sign') or '', P.Moment.HEAD[q['on']]))
                some.append('## A text\n\nWhat had been said before:\n%s\n\nThe text: "%s"\n\nThe pieces that the questions rest on:\n\n%s\n\nThe questions:\n%s' % (
                    self.before(self.past.at(t)), self.names(P.cut(P.clean(self.past.M.text[t].text), 5000)), '\n\n'.join('%s\n%s' % (P.Moment.HEAD[k], self.names('\n'.join(v))) for k, v in found.items() if k in {q['on'] for _, _, q in Q}), '\n'.join(lines)))
            jobs.append(Job('sound%s:%s:%d' % (turn, which, k // 8), (MODEL, effort), ask_text('sound.md', text='\n\n'.join(some)), self.lines(names)))
        out = [[arm, t, n, *v] for got in S.ask(jobs) for (arm, t, n), v in (got or {}).items()]
        save('%s/sound-%s-%s.json' % (self.out, which, turn), out)
        print('%d questions, %d sessions, $%.2f' % (number, len(jobs), self.spent()))

    def remarks(self, which, least=50, kinds=('his', 'before', 'fault', 'limit', 'record')):
        """[(text, number of the question, question, its piece)]: what past_check.py would say from the answers of the arm "only"."""
        have, out = load('%s/pieces-%s.json' % (self.out, which)), []
        for t, v in self.said(which, 'only').items():
            L = [(t, n, q, have[t][q['on']]) for n, q in enumerate(v['questions']) if v['chance'] >= least and q['strength'] >= 2 and q['on'] in kinds]
            out += L[:1]
        return out

    def second(self, which, turn='1', effort='medium', limit=40, size=6):
        """A second look at the remarks: a script searches the talk up to the text with the words of each, and another session says whether it stands."""
        S, X = self.sessions(float(limit)), self.past
        old = {(x[0], x[1]) for p in ('%s/second-%s-%d.json' % (self.out, which, n) for n in range(1, int(turn))) if os.path.exists(p) for x in load(p)}
        L = [x for x in self.remarks(which) if (x[0], x[1]) not in old]          # a later round looks only at what an earlier one did not have
        random.Random(500 + int(turn)).shuffle(L)
        jobs = []
        for k in range(0, len(L), int(size)):
            some, names = [], {}
            for j, (t, n, q, piece) in enumerate(L[k:k + int(size)], 1):
                m = X.at(t)
                names['r%d' % (k + j)] = (t, n)
                best = m.again('%s %s %s' % (q['question'], q.get('shows') or '', q.get('sign') or ''))
                some.append('## r%d\n\nThe text: "%s"\n\nThe remark: %s (at the words "%s"; the piece shows: %s)\n\nThe piece:\n%s\n\nThe talk, by the second search:\n%s\n\nThe last of the talk before the text:\n%s' % (
                    k + j, self.names(P.cut(P.clean(m.text), 1800)), q['question'], q.get('sign') or '', q.get('shows') or '', self.names('\n'.join(piece)), self.names('\n'.join(best)) or 'nothing', self.before(m)))
            jobs.append(Job('second%s:%s:%d' % (turn, which, k // int(size)), (MODEL, effort), ask_text('second.md', text='\n\n'.join(some)), self.lines(names)))
        out = [[t, n, *v] for got in S.ask(jobs) for (t, n), v in (got or {}).items()]
        save('%s/second-%s-%s.json' % (self.out, which, turn), out)
        print('%d remarks, %d sessions, $%.2f: %s' % (len(L), len(jobs), self.spent(), dict(collections.Counter(x[2] for x in out))))

    def later(self, which, arms, turn='1', effort='medium', limit=40, days=21, size=14):
        """Did the curator come to raise the question by themselves within some weeks? A script looks for their words that match it."""
        S, T, M = self.sessions(float(limit)), self.past, self.past.M
        entries = []
        for arm in arms.split(','):
            for t, v in self.said(which, *arm.split('@')).items():
                m = T.at(t)
                end = m.k + next((n for n, x in enumerate(T.L[m.k:]) if P.W.seconds(x.ts) - P.W.seconds(m.ts) > int(days) * 86400), len(T.L) - m.k)
                for n, q in enumerate(v['questions']):
                    words = ' '.join(str(q.get(x) or '') for x in ('question', 'shows', 'sign'))
                    query = {w: m.idf(w) for w in P.bag(words) if m.idf(w) > 2}
                    found = []
                    for i in {i for w in query for i in T.holding.get(w, ())}:
                        k = T.place[bare(i)]
                        if m.k < k < end and M.who(i) == 'curator':
                            found.append((m.score([query], T.said(i)[2]), k, T.said(i)[0]))
                    first = [(k, P.cut(P.clean(T.L[k].text), 500)) for k in range(m.k + 1, min(end, m.k + 8)) if T.L[k].who == 'curator'][:2]
                    best = sorted((k, P.cut(w, 260)) for s, k, w in sorted(found, reverse=True)[:9] if s > 5 and k not in {x[0] for x in first})
                    lines = ['- %s: "%s"' % (P.ago(m.ts, T.L[k].ts).replace('before', 'after'), self.names(w)) for k, w in first + best]
                    entries.append(((arm, t, n), 'The question: %s (at the words "%s")\nThe curator\'s words after it:\n%s' % (q['question'], q.get('sign') or '', '\n'.join(lines))))
        random.Random(400 + int(turn)).shuffle(entries)
        jobs = []
        for k in range(0, len(entries), int(size)):
            names = {'q%d' % (k + n): x[0] for n, x in enumerate(entries[k:k + int(size)], 1)}
            jobs.append(Job('later%s:%s:%s:%d' % (turn, which, arms.replace(',', '+'), k // int(size)), (MODEL, effort), ask_text('later.md', text='\n\n'.join('## q%d\n\n%s' % (k + n, x[1]) for n, x in enumerate(entries[k:k + int(size)], 1))), self.lines(names)))
        out = [[arm, t, n, *v] for got in S.ask(jobs) for (arm, t, n), v in (got or {}).items()]
        save('%s/later-%s-%s.json' % (self.out, which, turn), out)
        print('%d questions, %d sessions, $%.2f' % (len(entries), len(jobs), self.spent()))

    def donor(self, which, t):
        """The text whose pieces another one gets in the arms "other": the last of the set that lies two days or more before it, so that nothing later comes in."""
        drawn, quiet = self.texts(which)
        L = sorted([*drawn, *quiet], key=self.past.place.get)
        ts = lambda x: self.past.M.text[x].ts
        return next((x for x in reversed(L[:L.index(t)]) if P.W.seconds(ts(t)) - P.W.seconds(ts(x)) > 2 * 86400), L[0])

    # ---- the numbers ----

    def table(self, which, arms, turns=('1', '2')):
        drawn, quiet = self.texts(which)
        verdicts = [load(p) for p in ('%s/judged-%s-%s.json' % (self.out, which, n) for n in turns) if os.path.exists(p)]
        rank = {'other': 0, 'near': 1, 'same': 2}
        out = {}
        for arm in arms.split(','):
            said = self.said(which, *arm.split('@'))
            got = {}
            for t, v in said.items():
                for n, q in enumerate(v['questions']):
                    L = [rank[x[arm][t][str(n)]] for x in verdicts if t in x.get(arm, {}) and str(n) in x[arm][t]]
                    q['v'] = sum(L) / len(L) if L else None             # 2 if both judges say same, 1.5 if one of them
                got[t] = v
            out[arm] = got
        return drawn, quiet, out


def auc(a, b):
    """How often a text that drew a move gets the higher number than a quiet one; a half is a guess."""
    return sum((x > y) + .5 * (x == y) for x in a for y in b) / (len(a) * len(b)) if a and b else float('nan')


def count(T, which, arms):
    drawn, quiet, said = T.table(which, arms)
    head = ['arm', 'drew a move', 'spoke', 'same', 'same or near', 'quiet', 'spoke', 'questions', 'of these same, of 100', 'AUC of the chance']
    print('| ' + ' | '.join(head) + ' |\n|' + '---|' * len(head))
    for arm, got in said.items():
        D, Q = [got[t] for t in drawn if t in got], [got[t] for t in quiet if t in got]
        best = [max((q['v'] or 0 for q in v['questions']), default=0) for v in D]
        n = sum(len(v['questions']) for v in D + Q)
        same = sum((q['v'] or 0) >= 1.5 for v in D for q in v['questions'])
        print('| %s | %d | %d | %d | %d | %d | %d | %d | %d | %.2f |' % (arm, len(D), sum(bool(v['questions']) for v in D), sum(b >= 1.5 for b in best), sum(b >= .75 for b in best), len(Q), sum(bool(v['questions']) for v in Q), n, round(100 * same / max(1, n)), auc([v['chance'] for v in D], [v['chance'] for v in Q])))


def main(step='', out='', *more):
    if step not in ('sets', 'bring', 'ask', 'judge', 'ground', 'sound', 'later', 'second', 'count'):
        sys.exit(__doc__)
    o = {more[k][2:]: more[k + 1] for k in range(len(more)) if more[k].startswith('--')}
    plain = [x for k, x in enumerate(more) if not x.startswith('--') and not (k and more[k - 1].startswith('--'))]
    T = Trial(out)
    if step == 'count':
        return count(T, *plain)
    getattr(T, step)(*plain, **o)


if __name__ == '__main__':
    main(*sys.argv[1:])
