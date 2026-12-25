"""cuts.py: what the scripts of this folder share that cut the ground of a study out of the marked conversation. An agent then reasons over
the cut alone, so nothing that it needs may fall away here. Four rules follow from the first trials (STUDY-CUTS.md):

  - What the curator said stands whole. Only a message of more than WHOLE characters is cut, to the sentences of the points that matter,
    and the reader's glosses say what else is in it. An admission of the coordinator's stands whole too.
  - Where words are cut, the gloss stands beside them.
  - The unit is the message, and not the point: its faults stand together, with every place that they go back to.
  - What lies on the border of a rule is shown with its name ("a no to a question"), and not left out.

  T = Talk(FROM, TO)       the conversation between two times with its marks; without times, all that readers have marked
  T.occasions              the places at which something went wrong: see Occasion
  T.before(o, n)           what had been asked, agreed, promised or ruled before on the matter of an occasion, the likeliest first
  T.matters()              the episodes, joined where one carries on another
  T.words, T.message, T.places, T.hand       passages as text
  shares(blocks, limit)    blocks in their order, divided so that one agent can hold a share

The marks: SCHEME.md. The tag of the lens is "annotations", or the environment's MARKS.
"""
import bisect
import collections
import functools
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get('ANNOTATE') or os.path.abspath(HERE + '/../../../../../../.claude/skills/coordinator/scripts/annotate'))
import blocks as B                  # noqa: E402
import instruction as I             # noqa: E402
import marks as Q                   # noqa: E402
from marker import sentence         # noqa: E402

W, bare = B.W, B.bare
TAG = os.environ.get('MARKS') or 'annotations'
WHOLE = 2000                                # a message of the curator's up to this length stands whole
FAULT = {'negative', 'alloNegative'}
AIMS = ('offer', 'suggest', 'question')     # a no to one of these may be a choice and no fault
stamp = lambda t: t[5:16].replace('T', ' ')
ago = lambda s: '%d min' % (s // 60) if s < 7200 else '%d hours' % (s // 3600) if s < 172800 else '%d days' % (s // 86400)


def cut(text, n):
    """A text in at most n characters, or a few more, with its middle left out."""
    if len(text) <= n:
        return text
    a, b = text[:n * 2 // 3], text[-(n // 3):]
    return a.rsplit(' ', 1)[0] + ' [...] ' + b.split(' ', 1)[-1]


class Occasion:
    """A place at which something went wrong, as the marks show it. i: the message or text that shows it; points: those of its points that do,
    each with its kinds in why: "fault" (the curator names one, or says that they were misread), "no" (they say no to something said or done),
    "no to an offer", "admitted" (it led the coordinator to an admission), "lost" (they couldn't follow), "again" (they had to say a thing
    again); or, of a text of the coordinator's, "told" (it admits something that nothing of the curator's had led to)."""
    __slots__ = ('i', 'points', 'why', 'n')

    def __init__(self, i):
        self.i, self.points, self.why, self.n = i, [], collections.defaultdict(list), 0


class Talk:
    def __init__(self, a=None, z=None, tag=TAG):
        self.M = M = Q.Marks(tag)
        times = [M.ts(p) for p in M.points.values()]
        self.a, self.z = W.span(a or times[0][:16], z or times[-1][:16])
        self.inside = lambda ts: self.a <= ts <= self.z
        self.points = [p for p in M.points.values() if self.inside(M.ts(p))]
        self.sought = {}

    his = lambda self, p: self.M.who(p['id']) == 'curator'
    ts = lambda self, p: self.M.ts(p)
    topic = lambda self, p: tuple(p.get('topic') or ('No topic', p.get('subject') or ''))
    since = lambda self, a, b: W.seconds(b) - W.seconds(a)

    @functools.cached_property
    def read(self):
        """The numbers of the parts that readers have marked."""
        return {self.M.text[bare(p['id'])].part for p in self.M.points.values()}

    @functools.cached_property
    def loose(self):
        return [x for x in self.M.loose() if self.inside(self.M.text[x[0]].ts)]

    # ---- the text ----

    @functools.cached_property
    def contexts(self):
        return W.load(self.a, self.z)

    @functools.cached_property
    def names(self):
        """The names of models, each with a letter: a study that judges the coordinator is not to know which model it was."""
        ids = {str(r.get('model') or '') for c in self.contexts for r in c if r['kind'] == 'answer'} | {str(w.get('model') or '') for w in W.workers(self.a, self.z)}
        return {n: chr(65 + k) for k, n in enumerate(sorted({x for i in ids for x in re.findall(r'[a-z]{4,}', i)} - {'claude', 'synthetic'}))}

    @functools.cached_property
    def named(self):
        return re.compile(r'(?<![a-z])(%s)(?![a-z])' % '|'.join(self.names), re.I)

    def clean(self, text):
        text = re.sub(r'\]\((?:[^()\s]|\([^()\s]*\))*\)', ']', text)
        text = ' '.join(re.sub(r'\*\*|^#+ |^> ?', '', text, flags=re.M).split())
        return self.named.sub(lambda m: 'model ' + self.names[m[1].lower()], text) if self.names else text

    def words(self, L, n=700):
        """The words of points of one text, in whole sentences. A point of more than n characters is cut, and then its gloss stands behind it,
        as it does where the words say too little by themselves."""
        text, runs = self.M.text[bare(L[0]['id'])].text, []
        for p in sorted(L, key=lambda p: p['at']):
            a, b = sentence(text, p['at'])
            if runs and a <= runs[-1][1] + 2 and max(b, runs[-1][1]) - runs[-1][0] <= n:
                runs[-1][1] = max(b, runs[-1][1])
                runs[-1][2].append(p)
            else:
                runs.append([a, b, [p]])
        out = []
        for a, b, some in runs:
            said = self.clean(text[a:b].lstrip('-* '))
            short = ' '.join(filter(None, (self.clean(self.M.gloss(p)) for p in some))) if len(said) > n else ''.join(self.M.meant(p)[8:-1] for p in some if len(said) < 90 and self.M.meant(p))
            out.append('"%s"%s' % (cut(said, n), ' (in short: %s)' % cut(short, 400) if short else ''))
        return ' / '.join(out)

    @functools.lru_cache(None)
    def own(self, i):
        """A message of the curator's without the lines that it quotes; whole, where points of theirs stand in such lines, as when they paste
        their own dictation."""
        text = self.M.text[i].text
        said = B.own(text)
        return self.clean(text if any(len(said[slice(*p['at'])].strip()) < 0.3 * (p['at'][1] - p['at'][0]) for p in self.M.by[i]) else said)

    def message(self, i, main, most=WHOLE, n=1500):
        """A message of the curator's without the lines that it quotes: whole, or the sentences of the points that matter, and what else is in it."""
        said = self.own(i)
        if len(said) <= most:
            short = [g for g in (self.M.meant(p)[9:-1] for p in main) if g]
            return '"%s"%s' % (said, ' (in short: %s)' % self.clean(' '.join(short)) if short and len(said) < 90 else '')
        ids = {p['id'] for p in main}
        rest = [cut(self.clean(self.M.gloss(p)) or self.clean(self.M.words(p)), 110) for p in self.M.by[i] if p['id'] not in ids]
        return self.words(main, n) + (' | else in it: ' + ' '.join(rest[:12]) + (' And %d points more.' % (len(rest) - 12) if len(rest) > 12 else '') if rest else '')

    def line(self, i, whole=400):
        """A message of the curator's that no occasion shows, in one line: a short one in its words, a longer one in the glosses of its points."""
        t, L = self.M.text[i], sorted(self.M.by[i], key=lambda p: p['at'])
        said = self.own(i)
        rule = ', to hold from then on' if any('standing' in p['more'] for p in L) else ''
        head = '\u00b7 %s %s curator%s: ' % (stamp(t.ts), i, rule)
        if not L:
            return head + '"%s" (no mark holds it)' % cut(said, 400)
        if len(said) <= whole:
            to = next((x for p in L for x in p.get('to', ()) if x.get('id') and bare(x['id']) in self.M.text and self.M.text[bare(x['id'])].who == 'coordinator'), None)
            short = self.clean(self.M.gloss(L[0])) if len(said) < 60 else ''
            return head + '"%s"' % said + (' (in short: %s)' % short if short else '') + (', to %s' % bare(to['id']) if to else '')
        return head + ' '.join(self.clean(self.M.gloss(p) or cut(self.M.words(p), 120)) for p in L)

    def log(self, skip=()):
        """[(time, line)] of the curator's messages that no occasion shows. With the occasions, no message of theirs is missing from a cut."""
        for t in self.M.text.values():
            if t.who == 'curator' and self.inside(t.ts) and t.part in self.read and t.id not in skip and (self.M.by[t.id] or len(self.own(t.id)) > 3):
                yield t.ts, self.line(t.id)

    def deeds(self, skip=(), done=True, most=6):
        """[(time, line)] of the coordinator's side: what it promised, settled, offered or called finished, in the glosses; what it launched; and
        where its context was cut. done: what it called finished too."""
        M = self.M
        for i, L in M.by.items():
            t = M.text[i]
            if t.who == 'coordinator' and self.inside(t.ts) and i not in skip:
                L = [p for p in sorted(L, key=lambda p: p['at']) if p['act'] in ('offer', 'promise', 'decide') and not M.small(p) or done and I.DONE in p['more'] or 'standing' in p['more'] and p['act'] != 'retract' and I.DONE not in p['more']]
                if L:
                    yield t.ts, '\u00b7 %s %s coordinator: %s' % (stamp(t.ts), i, ' '.join(cut(self.clean(M.gloss(p) or M.words(p)), 110) for p in L[:most]) + (' And %d more.' % (len(L) - most) if len(L) > most else ''))
        self.rows
        for k, L in self.order.items():
            for r in L:
                if self.inside(r['ts']):
                    if r['kind'] == 'call' and r['tool'] in ('Agent', 'Task', 'Workflow'):
                        yield r['ts'], '\u00b7 %s %s launched: %s' % (stamp(r['ts']), r['id'], cut(self.clean(r['text']), 120))
                    elif r['kind'] == 'context':
                        yield r['ts'], '\u00b7 %s the context was cut here: %s' % (stamp(r['ts']), r['text'])

    # ---- what was in hand ----

    @functools.cached_property
    def rows(self):
        """{ID: [(context, place in it, row, how full the context was)]}, and the rows of each context without its answers"""
        out = collections.defaultdict(list)
        self.order = {}
        for k, c in enumerate(self.contexts):
            size = {r['id']: W.size(r) for r in c if r['kind'] == 'answer'}
            L = self.order[k] = []
            for r, s in W.states(c):
                if r['kind'] != 'answer':
                    out[r['id']].append((k, len(L), r, (size.get(r.get('answer')) if r['kind'] in ('coordinator', 'call') else None) or s['full'] or 0))
                    L.append(r)
        self.calls = sorted((r['ts'], r['id'], r['tool'], r['text']) for L in self.order.values() for r in L if r['kind'] == 'call')
        return out

    def hand(self, i, n=3):
        """How full the context was at a record, how long it had been open, and what the coordinator did between the words or the report that
        set it off and this record: the state at the act itself, and not where somebody told of it later."""
        if i not in self.rows:
            return ''
        k, at, row, full = self.rows[i][0]
        calls, since = [], None
        for r in reversed(self.order[k][:at]):
            if r['kind'] in ('curator', 'context') or r['kind'] == 'coordinator' and r.get('final'):
                since = r
                break
            if r['kind'] == 'call':
                calls.insert(0, r)
        head = 'K%d, %dK full, open for %s, ' % (k + 1, round(full / 1000), ago(self.since(self.contexts[k][0]['ts'], row['ts'])))
        what = '' if since and since['kind'] == 'curator' else ' since its last text' if since and since['kind'] == 'coordinator' else ' since the context opened'
        if not calls:
            return head + 'no call' + what
        return head + '%d call%s%s%s' % (len(calls), 's' * (len(calls) > 1), what, ': ' + ('... ' if len(calls) > n else '') + ' / '.join(cut(self.clean(r['text']), 80) for r in calls[-n:]) if n else '')

    def between(self, a, b):
        """What work lay between two moments: its calls, the workers launched, the commits."""
        self.rows
        calls = self.calls[bisect.bisect_right(self.calls, (a,)):bisect.bisect_left(self.calls, (b,))]
        made = [cut(self.clean(text), 90) for _, _, tool, text in calls if tool in ('Agent', 'Task', 'Workflow') and text not in ('Agent', 'Workflow', '')]
        done = sum(bool(tool == 'Bash' and re.match(r'(?:\S+ and )?commit', text, re.I)) for _, _, tool, text in calls)
        return ', '.join(['%d calls' % len(calls)] * bool(calls) + ['launched: ' + '; '.join(made[:3]) + (' and %d more' % (len(made) - 3) if len(made) > 3 else '')] * bool(made) + ['%d commits' % done] * bool(done))

    # ---- places ----

    def place(self, p, t, n=500):
        """(ID, who, when, words, the point or None) of a place that a point leads to."""
        M, i = self.M, t.get('id')
        if i in M.points:
            return i, M.who(i), M.ts(M.points[i]), self.words([M.points[i]], n), M.points[i]
        if i and bare(i) in M.text:
            x = M.text[bare(i)]
            return i, x.who, x.ts, '"%s"' % cut(self.clean(x.text[slice(*(sentence(x.text, t['at']) if t.get('at') else [0, 400]))]), n), None
        if i:
            rows = [x for x in self.rows.get(i, ()) if x[2]['kind'] in ('call', 'work')]
            text = next((r['text'] for _, _, r, _ in rows if r['kind'] == 'call' and r.get('text')), '')
            return i, 'work', rows[0][2]['ts'] if rows else '', cut(self.clean(text), n) or 'a tool call', None
        if t.get('seek'):
            if (p['id'], t['seek']) not in self.sought:
                self.sought[p['id'], t['seek']] = M.sought(p, t['seek'])
            x = self.sought[p['id'], t['seek']]
            if x and x[1]:
                y = M.text[x[0]]
                return x[0], y.who, y.ts, '"%s" (found by a search for "%s")' % (cut(self.clean(y.text[slice(*sentence(y.text, x[1]))]), n), t['seek']), None
            return '', 'before', '', '"%s" (the marking reader\'s words for it)' % t['seek'], None
        return None

    def places(self, o, n=500):
        """What was wrong, for an occasion: the words or the work that an admission takes back, and what the curator's words go back to; each
        with the points that lead there, those named most first."""
        out = collections.OrderedDict()
        admitted = [q for p in o.points for link, q in self.M.came[p['id']] if link == 'to' and q['act'] == 'retract' and not self.his(q)] if self.his(o.points[0]) else o.points
        for link, L in (('retracts', admitted), ('to', o.points)):
            for p in L:
                for t in p.get(link, ()):
                    x = self.place(p, t, n)
                    if x and x[1] != 'curator' and bare(x[0]) != o.i and x[3]:
                        out.setdefault(x[0] or x[3], [x, []])[1].append(p)
        return [x for x, _ in sorted(out.values(), key=lambda v: -len(v[1]))]

    # ---- where something went wrong ----

    @functools.cached_property
    def occasions(self):
        out = {}

        def add(p, why):
            i = bare(p['id'])
            o = out.setdefault(i, Occasion(i))
            if p['id'] not in o.why:
                o.points.append(p)
            o.why[p['id']].append(why)
        for p in self.points:
            if self.his(p):
                to = self.M.leads(p)
                if p['act'] == 'reject':
                    add(p, 'no to an offer' if to and all(self.his(q) or q['act'] in AIMS for q in to) and not FAULT & set(p['more']) else 'no')
                if FAULT & set(p['more']):
                    add(p, 'fault')
                if any(link == 'to' and q['act'] == 'retract' and not self.his(q) for link, q in self.M.came[p['id']]):
                    add(p, 'admitted')
                if 'autoNegative' in p['more']:
                    add(p, 'lost')
                if any(self.his(q) and self.since(self.ts(q), self.ts(p)) > 600 for q in self.M.leads(p, 'restates')):
                    add(p, 'again')
            elif p['act'] == 'retract' and not any(self.his(q) for q in self.M.leads(p)):
                add(p, 'told')
        L = sorted(out.values(), key=lambda o: self.M.text[o.i].ts)
        for n, o in enumerate(L, 1):
            o.n = n
            o.points.sort(key=lambda p: p['at'])
        return L

    # ---- what had been agreed or told before ----

    @functools.cached_property
    def df(self):
        return collections.Counter(w for p in self.M.points.values() for w in {w for w, _, _ in B.words_of(self.said(p))})

    def said(self, p):
        return ' '.join([self.M.words(p), self.M.gloss(p), p.get('subject') or ''])

    idf = lambda self, w: math.log(len(self.M.points) / self.df[w]) if self.df[w] else 6.0

    @functools.lru_cache(None)
    def bag(self, i):
        """The rare words of a point, its gloss among them, since the dictation has garbled some."""
        return frozenset(w for w, _, _ in B.words_of(self.said(self.M.points[i])) if len(w) > 3 and self.df[w] > 1 and self.idf(w) > 3.6 and w not in ('curator', 'coordinator'))

    over = lambda self, a, b: sum(self.idf(w) for w in a & b)

    def holds(self, p):
        """What a point leaves behind that a later deed can break: its name, or ''. What the curator only says, or asks, can be a position too
        ("It is a compile time type"): it counts for less."""
        act, more = p['act'], p['more']
        if self.his(p):
            if act == 'accept' or 'alloPositive' in more:
                return 'yes'
            return 'rule' if 'standing' in more else 'wish' if act in ('request', 'suggest', 'decide') else 'no' if act == 'reject' or FAULT & set(more) else 'word' if act in ('inform', 'answer', 'question') else ''
        if I.DONE in more or act == 'retract':
            return ''
        return 'own rule' if 'standing' in more else act if act in ('promise', 'decide', 'accept') else 'said back' if 'autoPositive' in more else ''

    @functools.cached_property
    def agreed(self):
        """Every point that leaves something behind, in order of time, with two ways to it: by its topic and by its rare words."""
        L = [p for p in self.M.points.values() if self.holds(p)]
        self.of_topic, self.of_word = collections.defaultdict(list), collections.defaultdict(list)
        for p in L:
            self.of_topic[self.topic(p)].append(p)
            for w in self.basis(p['id']):
                self.of_word[w].append(p)
        return L

    @functools.lru_cache(None)
    def basis(self, i):
        """The rare words of a point, and for a yes those of what it says yes to: "Yes" names nothing."""
        p = self.M.points[i]
        own = self.bag(i)
        if self.holds(p) in ('yes', 'no', 'accept') or len(own) < 3:
            own = own.union(*[self.bag(q['id']) for q in self.M.leads(p)])
        return own

    @functools.cached_property
    def ties(self):
        """[(point, link, earlier point, "right" or "half" or None, whether it came from the rules)]: what a reader has tied together over many weeks,
        where the lens "across" is there. The links: said again, took its place, not kept or finished. The wrong ones are left out."""
        out, where = [], os.path.join(W.BACKUP, 'workbench', os.environ.get('ACROSS') or 'across')
        for f in sorted(os.listdir(where)) if os.path.isdir(where) else ():
            for x in B.lenses.lines(os.path.join(where, f)) if f.endswith('.jsonl') else ():
                for p in x.get('points') or ():
                    i = '%s.%s' % (x.get('id'), p.get('n'))
                    for link, t in ((link, t) for link in ('to', 'restates', 'replaces') for t in p.get(link) or ()):
                        t = t if isinstance(t, dict) else {'id': t}
                        if i in self.M.points and t['id'] in self.M.points and t.get('judged') != 'wrong':
                            out.append((i, link, t['id'], t.get('judged'), bool(t.get('by'))))
        return out

    @functools.cached_property
    def across(self):
        """{point: [(earlier point, steps)]} out of these ties. One counts as two of the marks', for a third of them are only half right (ACROSS.md);
        as three, where the judge called it half right, or where it came from holding a complaint against all rules."""
        out = collections.defaultdict(list)
        for i, _, j, judged, rule in self.ties:
            out[i].append((j, 3 if judged == 'half' or rule else 2))
        return out

    @functools.cached_property
    def again(self):
        """{point: [(point, sure)]}: which points say the same wish, in both directions, by the marks and by these ties."""
        out = collections.defaultdict(list)
        for i, j, sure in [(p['id'], q['id'], True) for p in self.M.points.values() for q in self.M.leads(p, 'restates')] + [(i, j, judged == 'right') for i, link, j, judged, _ in self.ties if link == 'restates']:
            out[i].append((j, sure))
            out[j].append((i, sure))
        return out

    def steps(self, o):
        """{point: how many ties lie between it and an occasion}, three at most, in both directions of what its words go back to."""
        seen = {p['id']: 0 for p in o.points}
        front = list(o.points) + [q for p in o.points for link, q in self.M.came[p['id']] if link == 'to' and q['act'] == 'retract']
        for n in (1, 2, 3):
            after = []
            for p in front:
                for link in ('retracts', 'restates', 'replaces', 'to'):
                    for q in self.M.leads(p, link):
                        if q['id'] not in seen:
                            seen[q['id']] = n
                            after.append(q)
            front = after
        for p in o.points:
            for j, n in self.across.get(p['id'], ()):
                seen[j] = min(n, seen.get(j, n))
        return seen

    def before(self, o, n=6, least=5, until=None):
        """[(score, message, its points, how it was found)] of what stood before an occasion and may be what it breaks, the likeliest first, one for
        each message; until: only what was said before that time. A tie counts most, then the topic, the episode, rare words in common, and
        that it was said on the same day or the day before."""
        self.agreed
        at, steps, own = self.M.text[o.i].ts, self.steps(o), {p['id'] for p in o.points}
        near = [q for p in o.points for link in ('to', 'retracts') for q in self.M.leads(p, link)] + [q for p in o.points for link, q in self.M.came[p['id']] if link == 'to' and q['act'] == 'retract']
        mine = frozenset().union(*[self.bag(p['id']) for p in list(o.points) + near])
        main, beside = {self.topic(p) for p in o.points}, {self.topic(p) for p in self.M.by[o.i] + near}
        wide, eps = {t[0] for t in main}, {p.get('episode') for p in o.points}
        some = {p['id']: p for t in main | beside for p in self.of_topic[t]}
        some.update({p['id']: p for w in mine for p in self.of_word[w]})
        some.update({i: self.M.points[i] for i in steps if self.holds(self.M.points[i])})
        found = {}
        for i, p in some.items():
            if self.ts(p) >= min(at, until or at) or i in own or bare(i) == o.i:
                continue
            kind, shared, t, days = self.holds(p), self.over(mine, self.basis(i)), self.topic(p), self.since(self.ts(p), at) / 86400
            s = {1: 9, 2: 7, 3: 4}.get(steps.get(i), 0) + (3 if t in main else 2 if t in beside else 0) + (t[0] in wide) + 2 * (p.get('episode') in eps) + min(9, shared / 3)
            s += KIND.get(kind, 0) + (2 if days < 1 else 1 if days < 3 else 0)
            if s >= least:
                x = found.setdefault(bare(i), [0, bare(i), [], set()])
                x[0] = round(max(x[0], s) + .3 * bool(x[2]), 1)
                x[2].append(p)
                x[3] |= {'a tie of %d step%s' % (steps[i], 's' * (steps[i] > 1))} if steps.get(i) else {'the same topic'} if t in main | beside else {'words'}
        return sorted((tuple(x) for x in found.values()), key=lambda x: -x[0])[:n]


    # ---- episodes that carry on one another ----

    def matters(self, most=60, pause=20):
        """([[episode, ...]], {episode: its points}, {pair: weight}), in order of time: the episodes joined to matters. A reader opens a new episode whenever the talk turns, so a design or a
        hunt for a fault lies in several. Two are one matter if ties lead from the one to the other (one of the curator's counts 3, one of the
        coordinator's 1), if the curator talks in both about the same narrow topic, or a main one of the one is opened in the other, within
        "pause" hours. The strongest links come first, and no matter gets more than "most" messages of theirs."""
        M, EP = self.M, collections.defaultdict(list)
        for p in self.points:
            if p.get('episode'):
                EP[p['episode']].append(p)
        his = {e: {bare(p['id']) for p in L if self.his(p)} for e, L in EP.items()}
        start, end = {e: self.ts(L[0]) for e, L in EP.items()}, {e: self.ts(L[-1]) for e, L in EP.items()}
        link, topics, of = collections.Counter(), {}, collections.defaultdict(set)
        for e, L in EP.items():
            for p in L:
                for how in ('to', 'restates', 'replaces', 'retracts'):
                    for q in M.leads(p, how):
                        f = q.get('episode')
                        if f in EP and f != e:
                            link[tuple(sorted((e, f)))] += 3 if self.his(p) else 1
            topics[e] = collections.Counter(self.topic(p) for p in L if self.his(p))
            for t in topics[e]:
                of[t].add(e)
        for t, L in of.items():
            L = sorted(L, key=start.get)
            for k, e in enumerate(L):
                for f in L[k + 1:k + 12]:
                    if self.since(end[e], start[f]) < pause * 3600:
                        n = min(topics[e][t], topics[f][t])
                        link[tuple(sorted((e, f)))] += 1.5 * min(n, 4) + 2 * (topics[e].most_common(1)[0][0] == t or topics[f].most_common(1)[0][0] == t)
        up, size = {e: e for e in EP}, {e: len(his[e]) for e in EP}

        def top(e):
            while up[e] != e:
                e = up[e]
            return e
        for (e, f), n in sorted(link.items(), key=lambda x: (-x[1], x[0])):
            a, b = top(e), top(f)
            if n >= 3 and a != b and size[a] + size[b] <= most:
                up[b] = a
                size[a] += size[b]
        out = collections.defaultdict(list)
        for e in EP:
            out[top(e)].append(e)
        found = sorted((sorted(L, key=start.get) for L in out.values()), key=lambda L: start[L[0]])
        home, beside = {e: L[0] for L in found for e in L}, collections.Counter()
        for (e, f), n in link.items():
            if home[e] != home[f]:
                beside[tuple(sorted((home[e], home[f]), key=start.get))] += n
        return found, EP, beside


KIND = {'yes': 1.5, 'rule': 2, 'own rule': 1, 'wish': 1, 'no': .5, 'word': -1, 'promise': 0, 'decide': .5, 'said back': 0, 'accept': -1}


SAY = dict(inform='says', answer='answers', question='asks', request='wants', suggest='suggests', offer='offers', promise='promises', accept='says yes', reject='says no', retract='admits', decide='settles')
MORE = {I.DONE: 'finished', 'negative': 'finds fault', 'autoNegative': 'could not follow', 'alloNegative': '"you misread me"', 'autoPositive': 'says the meaning back', 'alloPositive': '"you got me right"', 'feedbackElicitation': 'asks whether understood',
        'standing': 'to hold from then on', 'deferred': 'puts off', 'conditional': 'on a condition', 'uncertain': 'unsure'}
WHY = {'fault': 'finds fault', 'no': 'says no', 'no to an offer': 'says no to an offer or a question', 'admitted': 'led to an admission', 'lost': 'could not follow', 'again': 'had to say it again', 'told': 'the coordinator tells of it unasked'}
FOUND = {'yes': 'yes', 'rule': 'rule', 'own rule': 'own rule', 'wish': 'wish', 'no': 'correction', 'word': 'words', 'promise': 'promise', 'decide': 'settled it', 'said back': 'said back', 'accept': 'agreed'}


def label(p):
    """What a point does, in words."""
    return ', '.join([SAY[p['act']]] + [MORE[x] for x in p['more'] if x in MORE])


def block(T, o, before=2, least=5, near=None, found=None, most=WHOLE, place=500, admit=700, then=1, calls=2, full=True):
    """An occasion as text: what was wrong and what was in hand then, the curator's words, the admission, what followed, what stood before.
    before, then, calls: how many of what stood before, of the answers and of the tool calls; place, admit: the characters of a faulted passage
    and of an admission; found: what T.before had found. full=False gives the words and the admission alone."""
    M, his, day = T.M, T.his(o.points[0]), T.M.text[o.i].ts
    short = lambda t: t[11:16] if t[:10] == day[:10] else stamp(t)
    gloss = lambda p, n: cut(T.clean(M.gloss(p) or M.words(p)), n)
    out = ['**%d** %s %s %s | %s' % (o.n, stamp(day), o.i, 'curator' if his else 'coordinator', ', '.join(dict.fromkeys(WHY[w] for L in o.why.values() for w in L)))]
    seen = set()
    for i, who, ts, words, q in T.places(o, place if full else 200)[:3 if his and full else 1]:
        kind = ' '.join(filter(None, [short(ts) if ts else '', bare(i), '(%s)' % (label(q) + (', on somebody\'s word' if q.get('ground') else '')) if q else '(work)' if who == 'work' else '']))
        out.append('- faulted%s: %s' % (' ' * bool(kind) + kind, words))
        if full and who in ('coordinator', 'work') and bare(i) not in seen and T.hand(bare(i)):
            out.append('  in hand: ' + T.hand(bare(i), calls))
            seen.add(bare(i))
    if his:
        out.append('- CURATOR: ' + T.message(o.i, o.points, most))
    else:
        out.append('- ADMITTED: ' + T.words(o.points, admit))
    for i, q in list({bare(q['id']): q for p in o.points for q in M.leads(p, 'restates') if 'again' in o.why[p['id']]}.items())[:2]:
        came = any(link == 'to' and not T.his(r) and T.ts(r) < day for link, r in M.came[q['id']])
        out.append('- said before, %s %s, %s: %s' % (stamp(T.ts(q)), i, 'and the coordinator had answered' if came else 'and nothing had come back', gloss(q, 200)))
    ids, texts = {p['id'] for p in o.points}, collections.OrderedDict()
    for p in M.by[o.i] if his else o.points:
        for link, q in M.came[p['id']]:
            if link == 'to' and not T.his(q) and bare(q['id']) != o.i:
                texts.setdefault(bare(q['id']), {})[q['id']] = (q, p['id'] in ids)
    weight = lambda q: (I.DONE in q['more']) * 2 + ('standing' in q['more']) * 2 + (q['act'] in ('promise', 'decide')) + (q['act'] in ('answer', 'reject'))
    for i, L in sorted(texts.items(), key=lambda x: M.text[x[0]].ts)[:4]:
        took = [q for q, _ in L.values() if q['act'] == 'retract']
        rest = sorted((q for q, main in L.values() if q['act'] != 'retract' and main), key=weight, reverse=True)[:then if full else 0]
        if took:
            out.append('- ADMITTED %s %s: %s' % (short(M.text[i].ts), i, T.words(took, admit)))
        for q in sorted(rest, key=lambda q: q['at']):
            out.append('- then %s %s, %s: %s' % (short(T.ts(q)), i, label(q), gloss(q, 200)))
    found = () if not full else T.before(o, before, least) if found is None else found
    if found:
        out.append('- stood before:')
        for s, i, L, how in sorted(found, key=lambda x: M.text[x[1]].ts):
            L = sorted(L, key=lambda p: (-(T.topic(p) in {T.topic(q) for q in o.points}), p['at']))[:2]
            out.append('  - %s %s, %s, %s (%s): %s' % (stamp(M.text[i].ts), i, 'curator' if T.his(L[0]) else 'coordinator', '/'.join(dict.fromkeys(FOUND[T.holds(p)] for p in L)), ', '.join(sorted(how)), ' '.join(gloss(p, 140) for p in L)))
    return '\n'.join(out)


def shares(blocks, limit, extra=lambda some: 0):
    """[(time, text, ...)] in its order, divided into shares of at most limit characters: [[block, ...]]. extra(blocks): the characters that a
    share needs beside them. A border goes to the longest pause of the last fifth, so that what belongs together stays in one share."""
    out, now, size = [], [], 0
    for b in blocks:
        if now and size + len(b[1]) + 2 + extra(now) > limit:
            least = max(1, len(now) * 4 // 5) if len(now) > 40 else len(now)          # of a few large blocks none is put off
            pause = [(W.seconds(y[0]) - W.seconds(x[0]), k) for k, (x, y) in enumerate(zip(now + [b], (now + [b])[1:]), 1) if k >= least]
            k = max(pause)[1]
            out.append(now[:k])
            now = now[k:]
            size = sum(len(x[1]) + 2 for x in now)
        now.append(b)
        size += len(b[1]) + 2
    return out + [now] * bool(now)


def options(argv, **known):
    """--name value of a command line, for the names known, with their defaults."""
    out = dict(known)
    for name, value in zip(argv, argv[1:] + [None]):
        if name.startswith('--'):
            if name[2:] not in known:
                sys.exit('unknown: %s; known: %s' % (name, ', '.join('--' + x for x in known)))
            out[name[2:]] = value
    return out


def together(some):
    """The blocks of a share as one text: the lines of the log stand close, everything else has a blank line around it."""
    out = ''
    for b in some:
        out += ('' if not out else '\n' if b[1][0] == out[out.rfind('\n') + 1] == '\u00b7' else '\n\n') + b[1]
    return out


def lay(out, name, texts, index):
    """Writes the shares of a cut as NAME-01.md and so on, and NAME.json, which says what is in each."""
    import json
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        if re.fullmatch(re.escape(name) + r'(-\d+\.md|\.json)', f):
            os.remove(os.path.join(out, f))
    for n, text in enumerate(texts, 1):
        with open('%s/%s-%02d.md' % (out, name, n), 'w') as f:
            f.write(text)
    with open('%s/%s.json' % (out, name), 'w') as f:
        json.dump(index, f, indent=1, ensure_ascii=False)
    sizes = [len(x) for x in texts]
    print('%s: %d characters in %d shares, %s; %s' % (name, sum(sizes), len(sizes), ', '.join('%dK' % round(x / 1000) for x in sizes), {k: v for k, v in index.items() if isinstance(v, int)}))
