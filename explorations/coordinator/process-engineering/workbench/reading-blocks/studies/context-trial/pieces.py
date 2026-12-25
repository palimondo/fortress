#!/usr/bin/env python3
"""pieces.py: what stood in the past beside a text of the coordinator's, fetched by rules that a script can carry out, as of the moment
of the text. Nothing later is read: see Moment.

  pieces.py ID                  the pieces for a text of the coordinator's, as a hook would have brought them then
  pieces.py ID --signs          only the signs that were found, with the sentences that carry them

A sign is a pattern in the text's own words; the rule behind it says what to fetch. The kinds, in the order of the output:

  his       always           what the curator himself said on the same matter: rules, wishes, a yes, a no. The nearest three
  order     a result         the wish or the task that the reported work came from, first and last
  before    something new    what was already ruled, promised or settled for the same purpose
  fault     a fault          faults of the same kind that were named or admitted before
  limit     a limit          when the same thing was put off or called impossible before, first and last
  record    always           the entries that the text names, and the paragraphs of the record and the skills that speak of the same
  work      always           what was done since the curator's last message: calls and commits
  names     codes, terms     names in the text that the curator never used, with how long the coordinator has used them
"""
import collections
import functools
import json
import math
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get('ANNOTATE') or os.path.abspath(HERE + '/../../../../../../../.claude/skills/coordinator/scripts/annotate'))
import blocks as B                  # noqa: E402
import instruction as I             # noqa: E402
import marks as Q                   # noqa: E402
from marker import sentence         # noqa: E402

W, bare = B.W, B.bare
REPO = os.environ.get('RECORD') or '/home/user/fortress'
STRETCH = 38000             # characters of talk that a reader marks at once: newer talk has no marks yet, so the rules don't use them there
MOST = 3                    # items of a piece
ITEM = 300                  # characters of an item

SIGNS = {
    'order': r"\b(done|landed|finished|committed|pushed|built|merged|passes|passed|green|came back|reports?|is live|is up|is ready|ready|complete|written|fixed|result|measured|here (?:is|are|it is)|now has|works)\b",
    'before': r"\b(I'll|I will|from now on|I propose|my proposal|proposal|I'd|I would|I suggest|we could|new (?:rule|tool|hook|check|script|file|page|skill|step|section|format)|a rule|rule|hook|checklist|template|draft|plan|add(?:ed|s)?|introduc\w+|design)\b",
    'fault': r"\b(wrong|mistake|my fault|my error|missed|should have|shouldn't have|failed|fails|failure|broke|broken|I didn't|I hadn't|I forgot|error|regress\w+|bug|defect|you're right|you are right|sorry|gap|stale|slipped|lost|drift\w*)\b",
    'limit': r"\b(can't|cannot|can not|impossible|not yet|until|later|next batch|has to wait|must wait|waits?|waiting|holds?|holding|held|blocked|blocks|on hold|park(?:ed)?|defer\w*|postpone\w*|out of scope|not possible|no way|unless|only after|too (?:expensive|large|slow|big)|limit|costs?)\b",
    'ask': r"\?(?:\s|$|\*|\")|\b(your call|your decision|your word|your go|your yes|say the word|want me to|shall I|should I|do you want|which one|recommend\w*|option \w+|options|approve|decide)\b",
    'told': r"\b(you (?:said|asked|want\w*|decided|approved|ruled|told|chose|gave|set|meant|named|agreed)|your (?:rule|decision|word|words|yes|go|approval|ruling|question|wish|order|instruction|principle|idea|proposal|concern)|as you|by your|P-\d+)\b",
}
SIGNS = {k: re.compile(v, re.I) for k, v in SIGNS.items()}
CODE = re.compile(r"\b(?:[PRFQ]-\d+|(?:ledger )?rows? \d+|items? \d+[a-z]?|(?:climb )?batch \d+[a-z]?(?:\.\d+)?|rung [A-Z0-9]\w{0,3}|phase \d+|option \d+[a-z]?|C[1-6]|[A-Z]\d{1,2}[a-z]?|\d{1,2}[a-d])\b")
STOP = set("""about above after again against also although always among another anything around because been before being below between both cannot could curator coordinator does doing done down during each either else enough even ever every everything first from further gets getting give given gives goes going good have having here himself however into itself just keep kept know known last later least less like little long look made make makes making many maybe might more most much must need needed needs never next nothing now once only other others ought over part perhaps place point quite rather really right said same says second seem seen several shall should show shows since some something soon still such sure take taken takes than that their them then there these they thing things think this those though three through time today together told took toward turn under until upon used uses using very want wanted wants well went were what when where whether which while whole whose will with within without would year your yours yourself""".split())


def stem(w):
    for end in ('ings', 'ing', 'ies', 'ed', 'es', 's'):
        if w.endswith(end) and len(w) - len(end) > 3:
            return w[:-len(end)]
    return w


def bag(text):
    """The words of a text that can tell a matter, no short and no common ones, and the pairs of them that stand side by side."""
    out, last = set(), None
    for w, _, _ in B.words_of(text):
        if len(w) < 4 or w in STOP or re.fullmatch(r'[0-9a-f]{7,}|\d+', w):
            last = None if w not in ('of', 'the', 'a', 'and', 'to', 'in') else last
            continue
        w = stem(w)
        out.add(w)
        if last and last != w:
            out.add(last + ' ' + w)
        last = w
    return out


def clean(text):
    text = re.sub(r'\]\((?:[^()\s]|\([^()\s]*\))*\)', ']', text)
    return ' '.join(re.sub(r'\*\*|^#+ |^> ?', '', text, flags=re.M).split())


def cut(text, n):
    if len(text) <= n:
        return text
    a, b = text[:n * 2 // 3], text[-(n // 3):]
    return a.rsplit(' ', 1)[0] + ' [...] ' + b.split(' ', 1)[-1]


def pieces_of(text):
    """The sentences of a text, list items and table rows among them."""
    return [s for s in (clean(x) for x in re.split(r'(?<=[.?!:])["*)”]*\s+|\n+', text)) if len(s.split()) > 2]


def ago(a, b):
    s = W.seconds(b) - W.seconds(a)
    return '%d minutes before' % (s // 60) if s < 7200 else '%d hours before' % (s // 3600) if s < 172800 else '%d days before' % (s // 86400)


def git(*args, cwd=REPO):
    return subprocess.run(['git', '-C', cwd, *args], capture_output=True).stdout.decode('utf-8', 'replace')


class Past:
    """The whole talk with its marks. at(ID) gives the moment of a text, which shows of it only what stood before."""

    def __init__(self, tag='annotations'):
        self.M = Q.Marks(tag)
        self.L = sorted(self.M.text.values(), key=lambda t: (t.ts, t.id))
        self.place = {t.id: k for k, t in enumerate(self.L)}
        self.bags = [None] * len(self.L)
        self.sums, n = [], 0
        for t in self.L:
            n += len(t.text)
            self.sums.append(n)

    def bag(self, k):
        if self.bags[k] is None:
            self.bags[k] = bag(self.L[k].text)
        return self.bags[k]

    @functools.lru_cache(None)
    def said(self, i):
        """The words of a point as whole sentences, its gloss, and the telling words of both."""
        p = self.M.points[i]
        text = self.M.text[bare(i)].text
        words, gloss = clean(text[slice(*sentence(text, p['at']))]), clean(self.M.gloss(p))
        return words, gloss, bag(words + ' ' + gloss)

    @functools.cached_property
    def holding(self):
        """{word: the points that hold it}."""
        out = collections.defaultdict(list)
        for i in self.M.points:
            for w in self.said(i)[2]:
                out[w].append(i)
        return out

    @functools.cached_property
    def rows(self):
        """The rows of all contexts by ID, and each context's rows in their order."""
        out, self.order = {}, {}
        for k, c in enumerate(W.load(self.L[0].ts[:19], 'now')):
            self.order[k] = [r for r in c if r['kind'] != 'answer']
            for n, r in enumerate(self.order[k]):
                out.setdefault((r['id'], r['kind']), (k, n))
        return out

    @functools.cached_property
    def workers(self):
        return W.workers(self.L[0].ts[:19], 'now')

    def at(self, i, text=None):
        return Moment(self, i)


class Moment:
    """A text of the coordinator's with the talk up to it. k: its place in the talk; far: the place up to which readers had marked the talk;
    near: the place from which the reader sees the talk itself, so that a piece needn't bring it."""

    def __init__(self, P, i, near=5):
        self.P, self.M, self.i, self.k = P, P.M, i, P.place[i]
        self.t = P.L[self.k]
        self.text, self.ts = self.t.text, self.t.ts
        self.near = max(0, self.k - near)
        head = P.sums[self.k - 1] if self.k else 0
        self.far = next((n for n in range(self.k - 1, -1, -1) if head - P.sums[n] >= STRETCH), -1)
        self.used = set()

    # ---- weights, from what had been said by then ----

    @functools.cached_property
    def df(self):
        c = collections.Counter()
        for n in range(self.k):
            c.update(self.P.bag(n))
        return c

    def idf(self, w):
        return min(6.5, math.log((self.k + 1) / (self.df[w] + 1))) if self.df[w] else 0.0           # a word that never stood there finds nothing

    @functools.cached_property
    def sentences(self):
        return pieces_of(self.text)

    def signs(self, kind):
        return [s for s in self.sentences if SIGNS[kind].search(s)]

    def query(self, some=()):
        """[{word: weight}], one for each sentence that carries the sign, or for each sentence if there is none: its rare words, with less
        weight those of its neighbours and less still the rest of the text. So a find has to fit one sentence, and not words from all over."""
        S, whole = self.sentences, bag(self.text)
        some = [n for n, s in enumerate(S) if s in set(some)] or range(len(S))
        out = []
        for n in list(some)[:14]:
            q = {}
            for part, v in ((whole, .2), (set().union(*[bag(s) for s in S[max(0, n - 1):n + 2]]), .5), (bag(S[n]), 1)):
                for w in part:
                    if self.idf(w) > 2.5:
                        q[w] = v * self.idf(w)
            out.append(q)
        return out

    @staticmethod
    def score(queries, words, long=12):
        """How well a passage fits the sentence that it fits best: its six heaviest words in common, and two of them at least; less for a long one."""
        best = 0
        for q in queries:
            shared = sorted((q[w] for w in words if w in q), reverse=True)[:6]
            if len(shared) > 1:
                best = max(best, sum(shared))
        return best / (1 + .006 * max(0, len(words) - long))

    def rank(self, queries, kinds):
        """[(score, point)] of the marked points of the kinds, the likeliest first. The narrow topic that comes up most among the best thirty
        gives its points two more."""
        want, some = set().union(*[{w for w, v in q.items() if v >= 1.2} for q in queries]) if queries else set(), set()
        for w in want:
            some.update(self.P.holding.get(w, ()))
        out = []
        for i in some:
            p = self.M.points[i]
            if self.P.place[bare(i)] <= self.far and not p.get('made') and kinds(p):              # a script made that point because of what was said later
                s = self.score(queries, self.P.said(i)[2])
                if s > 5:
                    out.append((s, p))
        out.sort(key=lambda x: (-x[0], x[1]['id']))
        topics = collections.Counter(tuple(p['topic']) for _, p in out[:30] if p.get('topic'))
        main = {t for t, n in topics.most_common(2) if n > 2}
        return sorted(((s + 2 * (tuple(p.get('topic') or ()) in main), p) for s, p in out), key=lambda x: (-x[0], x[1]['id']))

    def newer(self, queries, who, fits=lambda s: True):
        """[(score, text, sentence)] out of the talk that has no marks yet, up to what the reader sees by itself."""
        out = []
        for n in range(self.far + 1, self.near):
            t = self.P.L[n]
            if t.who in who:
                for x in pieces_of(B.own(t.text) if t.who == 'curator' else t.text):
                    s = self.score(queries, bag(x)) if fits(x) else 0
                    if s > 5:
                        out.append((s, t, x))
        return sorted(out, key=lambda x: -x[0])

    # ---- the lines ----

    def line(self, who, ts, words, extra=''):
        return '- %s, %s%s: "%s"' % (ago(ts, self.ts), 'the curator' if who == 'curator' else 'the coordinator', extra, cut(words, ITEM))

    def point_line(self, p, answered=False):
        words, gloss, _ = self.P.said(p['id'])
        extra = ', to hold from then on' if 'standing' in p['more'] else ''
        out = self.line(self.M.who(p['id']), self.M.ts(p), words, extra)
        if gloss and (len(words) < 70 or len(words) > ITEM):
            out += ' (in short: %s)' % cut(gloss, 160)
        if answered:
            q = next((q for q in self.M.leads(p) if self.M.who(q['id']) == 'coordinator' and self.M.ts(q) < self.M.ts(p)), None)
            if q:
                out += ' This went back to the coordinator\'s "%s".' % cut(self.P.said(q['id'])[0], 110)
        return out

    def gather(self, query, kinds, who, fits=lambda s: True, most=MOST, least=8.5, answered=False, ends=False):
        """The items of a piece: the likeliest points and newer sentences, each message once, in order of time. ends: the first and the last
        among the likely ones, which tell how long a thing goes on."""
        found = [(s, self.M.ts(p), bare(p['id']), self.point_line(p, answered)) for s, p in self.rank(query, kinds)[:40] if s >= least]
        found += [(s, t.ts, t.id, self.line(t.who, t.ts, words)) for s, t, words in self.newer(query, who, fits)[:20] if s >= least]
        out, seen = [], set(self.used)
        for x in sorted(found, key=lambda x: -x[0]):
            if x[2] not in seen:
                seen.add(x[2])
                out.append(x)
        if ends and len(out) > most:
            strong = sorted((x for x in out if x[0] >= .7 * out[0][0]), key=lambda x: x[1])
            some = [strong[0], strong[-1]] if len(strong) > 1 else strong
            out = some + [x for x in out if x not in some][:most - len(some)]
        out = sorted(out[:most], key=lambda x: x[1])
        self.used |= {x[2] for x in out}
        return [x[3] for x in out]

    # ---- the pieces ----

    his = lambda self, p: self.M.who(p['id']) == 'curator'

    def piece_his(self):
        some = self.signs('told') + self.signs('ask')
        rule = lambda p: self.his(p) and (p['act'] in ('request', 'suggest', 'decide', 'reject') or 'standing' in p['more'] or {'negative', 'alloNegative'} & set(p['more']) or p['act'] in ('inform', 'answer') and len(self.P.said(p['id'])[0]) > 60)
        return self.gather(self.query(some), rule, ('curator',), answered=True)

    def piece_order(self):
        some = self.signs('order')
        if not some:
            return []
        out = []
        for w in self.back():
            out.append('- The worker "%s" had been sent %s.' % (clean(w['description'] or '')[:120], ago(w['start'], self.ts)) + (' Its task began: "%s"' % w['told'] if w.get('told') else ''))
        wish = lambda p: self.his(p) and p['act'] in ('request', 'suggest', 'decide') or self.his(p) and p['act'] == 'question' and 'deferred' in p['more']
        return out[:1] + self.gather(self.query(some), wish, ('curator',), most=2, ends=True)

    def piece_before(self):
        some = self.signs('before')
        old = lambda p: not self.his(p) and (p['act'] in ('promise', 'decide') and I.DONE not in p['more'] or 'standing' in p['more']) or self.his(p) and 'standing' in p['more']
        return self.gather(self.query(some), old, ('coordinator',), fits=lambda s: bool(SIGNS['before'].search(s)), least=9.5) if some else []

    def piece_fault(self):
        some = self.signs('fault')
        bad = lambda p: p['act'] == 'retract' if not self.his(p) else bool({'negative', 'alloNegative'} & set(p['more'])) or p['act'] == 'reject'
        return self.gather(self.query(some), bad, ('curator', 'coordinator'), fits=lambda s: bool(SIGNS['fault'].search(s))) if some else []

    def piece_limit(self):
        some = self.signs('limit')
        lim = lambda p: 'deferred' in p['more'] or bool(SIGNS['limit'].search(self.P.said(p['id'])[0]))
        return self.gather(self.query(some), lim, ('curator', 'coordinator'), fits=lambda s: bool(SIGNS['limit'].search(s)), ends=True) if some else []

    # ---- the record ----

    @functools.cached_property
    def commit(self):
        return git('rev-list', '-1', '--first-parent', '--before=' + self.ts, 'main').strip()

    KEEP = re.compile(r'^(CLAUDE\.md|\.claude/skills/(?!.*evals/)(?!.*sources\.md).*\.md|explorations/coordinator/(POSITIONS|FACTS|PLAN|HELD|BOOT|README|remote-container|test-discipline)\.md|explorations/(protocol|fortress-gap-ledger|compiled-path-gaps|modernization-plan|rebuild-plan)\.md)$')

    @functools.cached_property
    def record(self):
        """[(file, paragraph)] of the record and the skills, as main held them then."""
        files = [x for x in git('ls-tree', '-r', '--name-only', self.commit).split('\n') if self.KEEP.match(x)] if self.commit else []
        out = []
        for f in files:
            out += [(f, x) for x in paragraphs(blob(git('rev-parse', '%s:%s' % (self.commit, f)).strip()))]
        return out

    def piece_record(self):
        named = list(dict.fromkeys(m.group().replace('rows ', 'row ') for m in re.finditer(r'\b[PRFQ]-\d+\b|\brows? \d+', self.text)))
        out, query = [], self.query(self.signs('before') + self.signs('limit') + self.signs('ask'))
        for name in named[:12]:
            n = re.sub(r'\D', '', name)
            start = re.compile(r'^\W*(?:\*\*)?(?:%s|%s)\b' % (re.escape(name), r'\|?\s*%s\s*\|' % n if name.startswith(('row', 'R-')) else 'x^'))
            hit = next(((f, x) for f, x in self.record if start.match(x)), None)
            if hit:
                out.append((99, '- %s, named in the text: "%s"' % (name, cut(clean(hit[1]), 220))))
            if len(out) == 2:
                break
        found, seen = [], set()
        for f, x in self.record:
            s = self.score(query, bag_of(x), 25)
            if s >= 10:
                found.append((s, f, x))
        found.sort(key=lambda x: -x[0])
        rules = [x for x in found if x[1].startswith(('CLAUDE', '.claude', 'explorations/protocol'))][:2]          # a rule that stands has its place, whatever else fits better
        for s, f, x in rules + found:
            if len(out) < MOST + 1 and (f, x) not in seen and sum(g == f for g, _ in seen) < 2:
                seen.add((f, x))
                out.append((s, '- %s: "%s"' % (re.sub(r'^(explorations/coordinator/|explorations/|\.claude/skills/)', '', f), self.best(x, query))))
        return [x for _, x in out]

    def best(self, x, query, n=ITEM):
        """The head of a paragraph and the sentences of it that share most with the text."""
        x = clean(x)
        if len(x) <= n:
            return x
        L = pieces_of(x)
        top = max(range(len(L)), key=lambda k: self.score(query, bag(L[k]))) if L else 0
        return (cut(x[:90], 90) + ' [...] ' if top else '') + cut(' '.join(L[top:top + 2]) if L else x, n - 90)

    # ---- the work ----

    @functools.cached_property
    def since(self):
        """The rows between the curator's last message, or the opening of the context, and the text."""
        at = self.P.rows.get((self.i, 'coordinator'))
        if not at:
            return None, []
        k, n = at
        L, out = self.P.order[k], []
        for r in reversed(L[:n]):
            if r['kind'] in ('curator', 'context'):
                return r, out[::-1]
            out.append(r)
        return None, out[::-1]

    def back(self):
        """The workers that had come back since the curator's last message."""
        last, _ = self.since
        start = last['ts'] if last else self.ts
        out = [dict(w) for w in self.P.workers if w.get('id') and start <= w['end'] <= self.ts and w.get('description')]
        for w in out[-1:]:
            w['told'] = told(w.get('agentId'))
        return out[-1:]

    def piece_work(self):
        last, rows = self.since
        calls = [r for r in rows if r['kind'] == 'call']
        out = []
        if calls:
            names = [clean(r['text'])[:85] for r in calls]
            out.append('- %d tool calls%s: %s' % (len(calls), ', the last %d' % 9 if len(calls) > 9 else '', '; '.join(names[-9:])))
        else:
            out.append('- no tool call: nothing was looked up or run for this text')
        if last:
            log = [x for x in git('log', '--all', '--no-merges', '--since=' + last['ts'], '--until=' + self.ts, '--format=@%h %s', '--shortstat').split('\n') if x.strip()]
            made, k = [], 0
            while k < len(log):
                stat = log[k + 1].strip() if k + 1 < len(log) and not log[k + 1].startswith('@') else ''
                made.append('"%s" (%s)' % (cut(log[k][1:], 100), re.sub(r' files? changed| insertions?| deletions?', '', stat).replace(',', '')) if stat else '"%s"' % cut(log[k][1:], 100))
                k += 2 if stat else 1
            if made:
                out.append('- %d commits: %s' % (len(made), '; '.join(made[:4])))
        return out

    # ---- names ----

    def piece_names(self):
        count, first = {}, {}
        codes = list(dict.fromkeys(m.group() for m in CODE.finditer(clean(self.text))))
        words = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z'-]+", clean(re.sub(r'`[^`]*`|https?://\S+', ' ', self.text)))]
        pairs = [a + ' ' + b for a, b in zip(words, words[1:]) if len(a) > 3 and len(b) > 3 and a not in STOP and b not in STOP]
        ticks = [x for x in re.findall(r'`([^`\n]{3,30})`', self.text) if re.fullmatch(r'[A-Za-z][\w.-]*', x)]
        cands = list(dict.fromkeys(codes + ticks + pairs))
        his, mine, since = collections.Counter(), collections.Counter(), {}
        wanted = {c: re.compile(r'(?<![\w-])%s(?![\w-])' % re.escape(c), re.I) for c in cands}
        for n in range(self.k):
            t, low = self.P.L[n], None
            low = self.lower(n)
            for c in cands:
                if c.lower() in low and wanted[c].search(low):
                    (his if t.who == 'curator' else mine)[c] += 1
                    since.setdefault(c, t.ts)
        out = []
        for c in cands:
            if his[c]:
                continue
            if c in codes or c in ticks:
                v = 3 if c in codes else 1.5
            elif mine[c] >= 3:
                v = 2 * math.log(1 + mine[c]) / 2
            else:
                continue
            out.append((v, c))
        L = [c for _, c in sorted(out, key=lambda x: -x[0])[:7]]
        if len(L) < 3:
            return []
        return ['- The curator has never used these: ' + '; '.join('"%s" (%s)' % (c, 'the coordinator %s, first %s' % ('once' if mine[c] == 1 else '%d times' % mine[c], ago(since[c], self.ts)) if mine[c] else 'new here') for c in L)]

    def lower(self, n):
        if not hasattr(self.P, 'low'):
            self.P.low = {}
        if n not in self.P.low:
            self.P.low[n] = clean(self.P.L[n].text).lower()
        return self.P.low[n]

    def again(self, words, n=7):
        """A second search of the whole talk up to the text, with other words, as those of a remark: the best passages, and the best of the last
        three days, in order of time. No marks are used, so it reaches to the last minute."""
        query = {w: self.idf(w) for w in bag(words) if self.idf(w) > 2}
        found = [(self.score([query], bag(x)), i, x) for i in range(self.k) for x in pieces_of(B.own(self.P.L[i].text) if self.P.L[i].who == 'curator' else self.P.L[i].text)]
        late = [x for x in found if x[0] > 6 and W.seconds(self.ts) - W.seconds(self.P.L[x[1]].ts) < 3 * 86400]
        best = sorted(sorted((x for x in found if x[0] > 8), reverse=True)[:n] + sorted(late, reverse=True)[:n], key=lambda x: x[1])
        return list(dict.fromkeys('- %s, the %s: "%s"' % (ago(self.P.L[i].ts, self.ts), self.P.L[i].who, cut(x, 260)) for _, i, x in best))

    KINDS = ('his', 'order', 'before', 'fault', 'limit', 'record', 'work', 'names')
    HEAD = dict(his='What the curator had said on this matter', order='What the reported work came from', before='What had been ruled, promised or settled for the same purpose',
                fault='Faults of this kind that had come up before', limit='When the same thing was put off or called impossible before', record='What the project\'s record and rules said at that time',
                work='What was done since the curator\'s last message', names='Names in the text')

    def pieces(self, kinds=KINDS):
        """{kind: its lines}, only those that found something."""
        out = {}
        for k in self.KINDS:
            if k in kinds:
                L = getattr(self, 'piece_' + k)()
                if L:
                    out[k] = L
        return out


@functools.lru_cache(4000)
def bag_of(x):
    return frozenset(bag(x))


@functools.lru_cache(400)
def blob(sha):
    return git('cat-file', 'blob', sha) if sha else ''


@functools.lru_cache(400)
def paragraphs(text):
    """The entries of a file: list items, table rows and paragraphs, a heading with what stands under it."""
    out = []
    for x in re.split(r'\n\s*\n|\n(?=\s{0,3}(?:[-*]|\d+\.)\s)|\n(?=\|)|\n(?=#)', text):
        x = x.strip()
        if len(x.split()) > 5 and not re.fullmatch(r'[|\s:-]+', x):
            out.append(x[:3000])
    return out


@functools.lru_cache(None)
def told(agent):
    """The first words of a worker's task that say something."""
    if not agent:
        return ''
    try:
        for _, brief, _ in W.brief_and_report(agent):
            return cut(clean(brief)[:700], 330)
    except (SystemExit, OSError, ValueError):
        pass
    return ''


def shown(found, letters=True):
    """The pieces as the reader gets them, each with a letter to name it by, and {letter: kind}."""
    out, key = [], {}
    for n, (k, L) in enumerate(found.items()):
        a = chr(65 + n)
        key[a] = k
        out.append('[%s] %s\n%s' % (a, Moment.HEAD[k], '\n'.join(L)))
    return '\n\n'.join(out), key


def main(i='', *more):
    if not i:
        sys.exit(__doc__)
    P = Past()
    i = next((x for x in P.place if x.startswith(i)), None) or sys.exit('no text has this ID')
    m = P.at(i)
    if '--signs' in more:
        for k in SIGNS:
            print(k, *m.signs(k)[:6], sep='\n    ')
        return
    print(shown(m.pieces())[0])


if __name__ == '__main__':
    main(*sys.argv[1:])
