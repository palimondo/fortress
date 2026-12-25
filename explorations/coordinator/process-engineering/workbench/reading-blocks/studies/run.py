#!/usr/bin/env python3
"""run.py: one of the three studies on the marked talk, from the cut to the report, with one command. A stopped run goes on with the same one.

  run.py way|agreements|mistakes OUT             the whole study; OUT is a folder outside the repository, a new one for each study
  run.py STUDY OUT --plan                        no session: the cut, the steps, what each is expected to cost, and how long it takes
  run.py STUDY OUT --state                       what is done and what it has cost, in dollars at list price and in points of the week
  options: --shares 3,14    only these shares of the cut, for a trial. OUT then holds a study of these alone
           --until STEP     stops after a step            --limit DOLLARS   no new session above it (else half as much again as the estimate)
           --effort read=medium     another effort for a step, to compare
           --lanes 8        so many sessions at once      --from TIME --to TIME   a stretch of the talk
           --without        goes on although some answers never came; how many is written into the counts

The questions are the .md files of this folder and of the study's; the steps of each study are in its steps.py. Every session has no
tools, no settings and no file: it sees its question alone (sessions.py, marker.py). A script checks each answer. An ID has to stand in the
text that was asked about, quoted words have to stand in it, and nothing numbered may be left out. At the first faults the session is asked
once more; after that a line that is still wrong falls away and is counted in OUT/fallen.txt.

OUT/cut         the shares that were asked about; made once, so that a run doesn't change under way
OUT/sessions    each answer as it came; OUT/log.tsv has a line for each call
OUT/left-out.txt    questions that a safety classifier stopped: they are not asked again, in this form or another, and the counts name them
OUT/lens.jsonl  what the workbench takes as a lens, with --put
OUT/counts.md   what a script counted; OUT/report.md: the report
"""
import collections
import json
import os
import re
import subprocess
import sys
import threading

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cuts as C                                        # noqa: E402
import marker                                           # noqa: E402
from sessions import Job, Sessions, object_in, spent    # noqa: E402  (marker has set the way to it)

LARGE = 'claude-opus-5-6'
ID = re.compile(r'\b[0-9a-f]{8}-[0-9a-f]{4}\b')
POINT = (36, 45)                                        # dollars at list price for one point of the week's limit, lowest and highest measured
IN, OUT, CHARS = 4e-6, 20e-6, 2.8                       # dollars for a token in and out, characters for a token (these texts are full of IDs)
norm = lambda text: ' '.join(re.findall(r'[^\W_]+', text.lower().replace('\u2019', "'")))
points = lambda d: '$%.2f, %.2f to %.2f points of the week' % (d, d / POINT[1], d / POINT[0])


def ask_text(path, **parts):
    """A question from its file, with its parts put in."""
    with open(os.path.join(HERE, path)) as f:
        text = f.read()
    for k in re.findall(r'\{\{(\w+)\}\}', text):
        if k not in parts:
            raise KeyError('%s wants %s' % (path, k))
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(parts[m[1]]), text)


# words of health, home or family: a line that holds one is for a person to read first; that a line holds none proves nothing
PRIVATE = re.compile(r'\b(ill|sick|doctor|hospital|pain|sleep|slept|tired|exhausted|wife|husband|partner|kids?|child(?:ren)?|daughter|son|mother|father|family|birthday|therap\w*|medic\w*|anxi\w*|depress\w*|salary|mortgage|holiday|vacation|christmas|dinner|bed)\b', re.I)
STOPPED = re.compile(r'safety (classifier|system|filter)', re.I)


class Guarded(Sessions):
    """Sessions that start no new one when what was paid and what is under way would pass the limit."""
    def __init__(self, out, lanes, limit):
        super().__init__(out, lanes, out + '/claude.sh')
        marker.wrapped(self, 64000, 'You answer exactly in the form that is asked for.')
        self.limit, self.going, self.held, self.gate = limit, {}, 0, threading.Lock()

    def spent(self):
        path = self.out + '/log.tsv'
        return sum(float(x.rstrip('\n').split('\t')[10]) for x in open(path)) if os.path.exists(path) else 0.0

    def one(self, job):
        path = '%s/sessions/%s.json' % (self.out, re.sub(r'[^\w.+-]', '_', job.label))
        cost = len(job.prompt) / CHARS * IN + 12000 * OUT
        if job.label in self.left_out():
            return None
        with self.gate:
            there = os.path.exists(path) and json.load(open(path))['state'] == 'done'
            if not there and self.spent() + sum(self.going.values()) + cost > self.limit:
                self.held += 1
                return None
            self.going[job.label] = cost
        try:
            value = super().one(job)
            if value is None and os.path.exists(path):
                with open(path) as f:
                    text = json.load(f)['text']
                if len(text) < 2000 and STOPPED.search(text):
                    with self.gate, open(self.out + '/left-out.txt', 'a') as f:
                        f.write(job.label + '\n')
            return value
        finally:
            del self.going[job.label]

    def left_out(self):
        path = self.out + '/left-out.txt'
        return set(open(path).read().split()) if os.path.exists(path) else set()


class Run:
    def __init__(self, study, out, o):
        self.study, self.out, self.o = study, os.path.abspath(out), o
        self.lanes, self.only = int(o['lanes']), {int(x) for x in o['shares'].split(',') if x}
        self.steps = __import__('steps')
        os.makedirs(self.out, exist_ok=True)
        if self.out.startswith(os.path.abspath(HERE + '/../../../../../..') + '/'):
            sys.exit('OUT holds the talk itself, so it has to lie outside the repository')

    # ---- the ground ----

    def cut(self, name, script, *more):
        """The shares of a cut, made once: {number: text}, and what is in each."""
        where = '%s/%s' % (self.out, name)
        if not os.path.exists(where + '/done'):
            stretch = [x for k in ('from', 'to') if self.o[k] for x in ('--' + k, self.o[k])]
            print('cutting: %s' % os.path.basename(script), flush=True)
            subprocess.run([sys.executable, os.path.join(HERE, script), '--out', where, *stretch, *more], check=True)
            open(where + '/done', 'w').close()
        base = next(f[:-5] for f in sorted(os.listdir(where)) if f.endswith('.json') and os.path.exists('%s/%s-01.md' % (where, f[:-5])))
        with open('%s/%s.json' % (where, base)) as f:
            index = json.load(f)
        texts = {}
        for s in index['shares']:
            if not self.only or s['share'] in self.only or name != 'cut':
                with open('%s/%s-%02d.md' % (where, base, s['share'])) as f:
                    texts[s['share']] = f.read()
        return texts, {s['share']: s for s in index['shares'] if s['share'] in texts}

    @property
    def T(self):
        if not hasattr(self, '_T'):
            self._T = C.Talk(self.o['from'], self.o['to'])
        return self._T

    # ---- asking ----

    def limit(self):
        return float(self.o['limit'] or 1.5 * self.steps.estimate(self))

    def ask(self, step, jobs):
        """The answers of a step, {name: value}. jobs: [(name, effort, question, check)]. If some are missing the run ends here, unless told otherwise."""
        if not hasattr(self, 'S'):
            self.S = Guarded(self.out, self.lanes, self.limit())
        before = self.S.spent()
        print('%s: %d session%s' % (step, len(jobs), 's' * (len(jobs) != 1)), flush=True)
        other = dict(x.split('=') for x in self.o['effort'].split(',') if x)
        got = self.S.ask([Job('%s:%s' % (step, name), (LARGE, other.get(step, effort)), text, check) for name, effort, text, check in jobs])
        out = {j[0]: v for j, v in zip(jobs, got) if v is not None}
        now = self.S.spent()
        print('%s: %d of %d answers are there; this step $%.2f, the study so far %s' % (step, len(out), len(jobs), now - before, points(now)), flush=True)
        stopped = [j[0] for j in jobs if j[0] not in out and '%s:%s' % (step, j[0]) in self.S.left_out()]
        if stopped:
            self.note('%s: a safety classifier stopped the answer to %s, and it was not asked again' % (step, ', '.join(stopped)))
        if len(out) + len(stopped) < len(jobs) or len(out) < 0.8 * len(jobs):
            why = 'the limit of $%.0f holds %d back; --limit raises it' % (self.S.limit, self.S.held) if self.S.held else 'an answer failed its check twice, or never came'
            if not (self.o['without'] and len(out) >= 0.8 * len(jobs)) or self.S.held:
                sys.exit('stopped in the step "%s": %s. What is there is kept, and the same command goes on from here%s' % (step, why, '' if self.S.held else '; with --without it goes on without them'))
            self.note('the step %s went on without %d of %d answers: %s' % (step, len(jobs) - len(out), len(jobs), ', '.join(str(j[0]) for j in jobs if j[0] not in out)))
        self.pause(step)
        return out

    def pause(self, step):
        if self.o['until'] == step:
            print('stopped after the step "%s", as asked' % step)
            sys.exit(0)

    def note(self, line):
        path = self.out + '/fallen.txt'
        old = open(path).read().split('\n') if os.path.exists(path) else []
        if line not in old:
            with open(path, 'a') as f:
                f.write(line + '\n')

    def lines(self, name, judge, needs, least=0.9):
        """A check of an answer that has a JSON value on each line. judge(value) gives a fault, or None; needs(values): the faults of the whole.
        The value of the answer is always what passed. A second answer passes if so many of its lines do."""
        asked = []

        def check(text):
            good, faults, n = [], [], 0
            for line in text.split('\n'):
                line = line.strip().rstrip(',')
                if not line or line[0] not in '{[' or line in '[]':
                    continue
                n += 1
                try:
                    v = json.loads(line)
                    fault = judge(v)
                except ValueError as e:
                    v, fault = None, 'no JSON: %s' % e
                except (KeyError, TypeError, IndexError, AttributeError) as e:
                    fault = 'the form is not kept: %s %s' % (type(e).__name__, e)
                if fault:
                    faults.append('%s: %s' % (line[:90], fault))
                else:
                    good.append(v)
            whole = needs(good)
            if not re.search(r'\bEND\b', text[-40:]):
                whole.insert(0, 'the last line END is missing, so the answer may be cut')
            asked.append(1)
            if faults or whole:
                self.note('%s, answer %d: %d of %d lines fall away%s' % (name, len(asked), len(faults), n, ''.join('\n    ' + x for x in (faults[:8] + whole[:4]))))
            bad = len(faults) + sum(1 for _ in whole)
            enough = len(good) >= least * max(1, n) and len(whole) <= 0.1 * max(10, len(good))
            return good, [] if enough and (len(asked) > 1 or bad <= 0.03 * max(1, n)) else whole + faults
        return check

    def whole(self, name, judge):
        """A check of an answer that is one JSON value: judge(value) gives its faults."""
        def check(text):
            try:
                v = object_in(text)
                faults = judge(v)
            except ValueError as e:
                return None, [str(e)]
            except (KeyError, TypeError, IndexError, AttributeError) as e:
                return None, ['the form is not kept: %s %s' % (type(e).__name__, e)]
            if faults:
                self.note('%s: %s' % (name, '; '.join(faults[:12])))
            return v, faults
        return check

    def made(self, index, what, missing=()):
        """How the study was made, for the thinking steps and the report: they know nothing else of it."""
        spans, day = [s['of'] for s in index.values()], lambda t: '%d %s' % (int(t[8:10]), ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][int(t[5:7]) - 1])
        a, z = min(x[0] for x in spans), max(x[1] for x in spans)
        his = [t for t in self.T.M.text.values() if t.who == 'curator' and any(x[0] <= t.ts <= x[1] for x in spans)]
        return ('# How the study was made\n\nIt covers the talk of the curator and the coordinator from %s to %s 2026, %d messages of the curator\'s%s. The coordinator was a language model all that time, and changed from one model to another. '
                'Models had first marked each point of the talk: what it does and what it goes back to. By these marks a script cut out %s, in %d shares. Each share was read by a session of a large language model that saw nothing else, and it wrote the lines on which all numbers rest. '
                'Other sessions of the same model held a sample of the lines against the talk, thought over the whole, and looked for what was wrong in that. No person has checked any of it yet.%s\n\n') % (
                day(a), day(z), len(his), ' (a trial on %s of the shares alone: the months outside it were not read, and their zeros mean nothing)' % ('one' if len(index) == 1 else len(index)) if self.only else '', what, len(index), ''.join(' One share more, with the talk from %s to %s, is missing: a safety classifier stopped its reader, and it was not asked again. So these days are thinner in every count.' % (day(m['of'][0]), day(m['of'][1])) for m in missing))

    # ---- the talk around a message ----

    @property
    def order(self):
        """The texts of the talk in order of time, and the place of each."""
        if not hasattr(self, '_order'):
            L = sorted(self.T.M.text.values(), key=lambda t: (t.ts, t.id))
            self._order = L, {t.id: k for k, t in enumerate(L)}
        return self._order

    def around(self, i, before=1200, after=1200, own=1500, more=1):
        """A message with the text of the coordinator's before it and what followed, as it stands in the talk."""
        L, at = self.order
        k, clean = at[i], self.T.clean
        tail = lambda s, n: s if len(s) <= n else '[...] ' + s[-n:]
        line = lambda t, s: '%s %s %s: "%s"' % (C.stamp(t.ts), t.id, t.who, s)
        out, x = [], k - 1
        while x >= 0 and L[x].who == L[k].who == 'curator' and k - x < 3:
            x -= 1
        for t in L[max(0, x):k]:
            out.append(line(t, tail(clean(t.text), before)))
        out.append('>> ' + line(L[k], C.cut(clean(L[k].text), own)))
        n = 0
        first = True
        for t in L[k + 1:k + 8 + 6 * more]:
            out.append(line(t, C.cut(clean(t.text), (after if first else after // 2) if t.who == 'coordinator' else 500)))
            first = first and t.who == 'curator'
            n += t.who == 'curator'
            if n > more:
                break
        return '\n'.join(out)

    def cases(self, ids, most=280000, **how):
        """The talk around some messages; where they are many, each gets less, so that a session can hold them."""
        L = sorted(dict.fromkeys(i for i in ids if i in self.order[1]), key=lambda i: self.order[1][i])
        for part in (1, .75, .55, .4, .3):
            text = '\n\n'.join(self.around(i, **{k: v if k == 'more' else int(v * part) for k, v in how.items()}) for i in L)
            if len(text) <= most:
                break
        return text

    # ---- the end, alike for all ----

    def report(self, words, **parts):
        """The report: written, read by somebody who knows nothing, mended. Each quote and each ID is held against the talk."""
        said = ' | '.join(norm(self.T.clean(t.text)) for t in self.order[0]) + ' | ' + ' | '.join(norm(t.text) for t in self.order[0])
        name = self.steps.FOLDER

        def judge(text):
            text = re.sub(r'^```(?:markdown)?\n|\n```\s*$', '', text.strip())
            faults = ['no message has the ID %s' % i for i in dict.fromkeys(ID.findall(text)) if i not in self.order[1]]
            for q in re.findall(r'"([^"\n]*)"|\u201c([^\u201d\n]*)\u201d', text):          # the short ones too, or the pairs shift
                q = q[0] or q[1]
                for piece in re.split(r'\[?(?:\.\.\.|\u2026)\]?', q):
                    if len(piece.split()) > 2 and norm(piece) not in said:
                        faults.append('these words stand nowhere in the talk, so they may not be in quotation marks: "%s"' % piece.strip()[:120])
                if len(q.split()) > 25:
                    faults.append('a quote of more than 25 words: "%s"' % q[:80])
            if len(text.split()) > 1.25 * words:
                faults.append('%d words, where at most %d were asked for' % (len(text.split()), words))
            if len(ID.findall(text)) < 6:
                faults.append('fewer than six cases have an ID')
            if faults:
                self.note('the report: ' + '; '.join(faults[:12]))
            return text, faults
        first = self.ask('report', [('first', 'high', ask_text(name + '/report.md', words=words, **parts), judge)])['first']
        cold = self.ask('cold', [('reader', 'medium', ask_text('cold.md', report=first), self.whole('cold', lambda v: [] if isinstance(v, list) and all('where' in x and 'what' in x for x in v) else ['a list of objects was asked for']))])['reader']
        ids = [i for i in ID.findall(first) if i in self.order[1]]
        last = self.ask('mend', [('report', 'medium', ask_text('mend.md', report=first, faults='\n'.join('- %s: %s %s' % (x['where'], x['what'], x.get('how') or '') for x in cold) or 'Nothing.', cases=self.cases(ids, before=700, after=500, own=900, more=0), words=words, counts=parts['counts']), judge)])['report']
        self.write('report.md', last + '\n')
        print('the report: %s/report.md, %d words' % (self.out, len(last.split())))
        return last

    def end(self, counts, judge, question, fine, drawn, words, legend=""):
        """From the lines to the report: one session thinks over the whole, another one looks for what is wrong in it, then the report.
        drawn(IDs that the claims rest on): the lines that the second one gets besides. legend: what the report alone may know."""
        claims = self.ask('think', [('whole', 'high', question, self.whole('think', fine))])['whole']
        text, used, ids = self.write('claims.json', json.dumps(claims, indent=1, ensure_ascii=False)), ids_in(claims), self.order[1]
        attack = self.ask('attack', [('whole', 'high', ask_text('attack.md', claims=text, counts=counts, judge=judge, text=drawn(used), cases=self.cases(used, before=900, after=900, own=1200)),
                                      self.whole('attack', lambda v: ['no message has the ID %s' % i for i in ids_in(v) if i not in ids] + ([] if v['verdicts'] else ['no verdicts'])))])['whole']
        return self.report(words, claims=text, attack=json.dumps(attack, indent=1, ensure_ascii=False), judge=judge, counts=counts + legend, cases=self.cases(used + ids_in(attack), before=900, after=900, own=1200))

    def write(self, name, text):
        with open('%s/%s' % (self.out, name), 'w') as f:
            f.write(text)
        return text

    def lens(self, L):
        """Writes the lens. Words that the workbench's own check doesn't find in its copy of the message fall away; the ID stays."""
        L = sorted(L, key=lambda r: self.order[1].get(r['id'], 0))
        put = lambda: self.write('lens.jsonl', ''.join(json.dumps({k: v for k, v in r.items() if v not in (None, '', [])}, ensure_ascii=False) + '\n' for r in L))
        put()
        check = subprocess.run([sys.executable, HERE + '/../../../../../../.claude/skills/coordinator/scripts/workbench.py', '--check', self.out + '/lens.jsonl'], capture_output=True, text=True).stdout
        gone = {tuple(m) for m in re.findall(r'^the words do not stand in (\S+): (.*)$', check, re.M)}
        for r in L:
            if (r['id'], str(r.get('words'))[:60]) in gone:
                r['words'] = None
        put()
        self.write('lens-to-read-first.jsonl', ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in L if PRIVATE.search(' '.join(v for v in r.values() if isinstance(v, str)))))

    def known(self, pattern, L, read):
        """How many of the cases that earlier studies had found the lines name, by script (coverage.py). read: the messages that were asked
        about; a case that shows at none of them doesn't count."""
        self.write('named.jsonl', ''.join(json.dumps(r) + '\n' for r in L))
        out = []
        for f in sorted(os.listdir(HERE + '/keys')):
            if f.startswith(pattern):
                with open(HERE + '/keys/' + f) as g:
                    some = [c for c in json.load(g) if 'case' in c and any(p['id'] in read for p in c['places'] if p['role'] != 'agreed')]
                if not some:
                    continue
                os.makedirs(self.out + '/keys', exist_ok=True)
                self.write('keys/' + f, json.dumps(some))
                r = subprocess.run([sys.executable, HERE + '/coverage.py', self.out + '/keys/' + f, '--answers', self.out + '/named.jsonl'], capture_output=True, text=True)
                out.append('%s: %s' % (f[:-5], (r.stdout or r.stderr).strip().split('\n')[0]))
        return '\n'.join(out)


def ids_in(v):
    """The IDs of an answer, each once, in their order."""
    return list(dict.fromkeys(ID.findall(json.dumps(v))))


def table(head, rows):
    """A table in Markdown."""
    return '\n'.join('| ' + ' | '.join(map(str, r)) + ' |' for r in [head, ['---'] * len(head), *rows])


def spread(L, n):
    """n of a list, evenly spread over it: over a list in order of time, over the months."""
    return [L[int((k + .5) * len(L) / n)] for k in range(n)] if len(L) > n else list(L)


def main(study='', out='', *more):
    o = C.options([x for x in more if x not in ('--plan', '--state', '--without')], shares='', until='', limit='', lanes='8', effort='', to=None, **{'from': None})
    o['without'] = '--without' in more
    folder = {'way': 'way-of-working', 'agreements': 'agreements', 'mistakes': 'mistakes'}.get(study)
    if not folder or not out:
        sys.exit(__doc__)
    sys.path.insert(0, os.path.join(HERE, folder))
    R = Run(study, out, o)
    if '--state' in more:
        if os.path.exists(R.out + '/log.tsv'):
            spent(R.out)
            print('together ' + points(sum(float(x.rstrip('\n').split('\t')[10]) for x in open(R.out + '/log.tsv'))))
        return print('the report is there' if os.path.exists(R.out + '/report.md') else 'no report yet')
    if '--plan' in more:
        total = sum(n * d for _, n, _, d, _ in R.steps.plan(R))
        print(table(['step', 'sessions', 'effort', 'dollars'], [[a, n, e, '%.1f' % (n * d)] for a, n, e, d, _ in R.steps.plan(R)]))
        return print('together %s; the limit is $%.0f. With %d sessions at once about %d minutes' % (points(total), R.limit(), R.lanes, sum(-(-n // R.lanes) * m for _, n, _, _, m in R.steps.plan(R))))
    R.steps.run(R)
    print('done: ' + points(R.S.spent()))


if __name__ == '__main__':
    main(*sys.argv[1:])
