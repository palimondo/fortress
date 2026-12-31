"""trace_flow.py: follows a piece of information along the chain from the curator through the coordinator to the workers and back.
It asks the index of flow.py, and no model reads anything. The commands are workbench.py's:

  --origin TEXT|FILE:LINE    who first wrote these words, on whose order, what the writer had in hand that was nearest to them, and
                             each later place that took them over, changed them or dropped them
  --agent AGENT|RUN          what it was told and by whom, what it had in hand, what it wrote, and where that went
  --touched FILE|COMMIT      the agents that wrote it, and those that read it afterwards
  --up X, --down X           from words, a record, an agent, a file or a commit: up to the curator's message at the top, or on to
                             whoever received it

A line without a word on it is recorded: the transcript or git says it in a field. "inferred" stands where a link rests on equal
words, on a title or on the time alone.
"""
import collections
import functools
import glob
import json
import math
import os
import re
import subprocess

import conversation
import flow
import lenses
from conversation import seconds
from flow import CAME, HOW, TYPED

TOKEN = re.compile(r'[^\W_]+')
END = re.compile(r'(?<=[.!?;])["\'*”)]*\s+|\n\s*\n|\n(?=\s*(?:[-*|#>]|\d+\.)\s)|(?<=\|) |\\n')
WIDTH = 170
NEAR = .5           # from this share of the words on, by weight, a text can be another wording
BESIDE = .1         # what it adds to the rank if all the words stand side by side as they did
COMMON = 4000       # passages that hold the same three words: too many to tell anything
DOES = dict(curator='the curator wrote', said='said', wrote='typed', old='replaced', sent='sent', returned='reported', ran='ran', told='was told', got='was sent', page='a page\'s comments showed',
            came='was shown', given='was given by the harness')


def words_of(text):
    return [x.lower() for x in TOKEN.findall(text)]


def clip(text, size=WIDTH):
    text = ' '.join(text.split())
    return text if len(text) <= size else text[:size - 2].rstrip() + ' …'


def stamp(ts):
    return ts[:10] + ' ' + ts[11:16] if ts else '?'


def sentences(text):
    """The sentences of a text, each with the place where it starts."""
    at = 0
    for m in [*END.finditer(text), None]:
        stop = m.start() if m else len(text)
        if text[at:stop].strip():
            yield at, text[at:stop]
        at = m.end() if m else stop


def spot(text, words):
    """Where these words stand in a text, whatever stands between them; None if nowhere."""
    m = pattern(tuple(words)).search(text)
    return m.span() if m else None


@functools.lru_cache(200)
def pattern(words):
    return re.compile(r'(?<![^\W_])' + r'[\W_]+'.join(map(re.escape, words)) + r'(?![^\W_])', re.I)


def around(text, a, b):
    """The sentence in which a stretch of a text stands."""
    return next((s for at, s in sentences(text) if at <= a < at + len(s)), text[a:b])


def stem(word):
    """A word without its ending, roughly: asks, asked and ask are one."""
    return next((word[:-len(x)] for x in ('ing', 'ed', 'es', 's') if word.endswith(x) and len(word) - len(x) > 2), word)


def in_tree(path):
    """A path as git names it, whichever worktree it was given in."""
    return re.sub(r'^/home/user/fortress[\w.-]*/', '', os.path.abspath(path)) if os.path.exists(path) else path


class Trace:
    """The questions, over an open index."""

    def __init__(self, index, every=False):
        self.x, self.every, self.out = index, every, []
        self.agents = {}
        self.batches = {}
        for p in sorted(glob.glob(index.base + '/runs/*.jsonl')):
            self.batches.update({r['runId']: r['name'] for r in lenses.lines(p)[1:]})

    # ---- names ----

    def agent(self, n):
        if n not in self.agents:
            row = self.x.db.execute('select n, name, folder, kind, run, label, phase, model, effort, use, parent, launch, start, end from agents where n = ?', (n,)).fetchone()
            self.agents[n] = dict(zip(('n', 'name', 'folder', 'kind', 'run', 'label', 'phase', 'model', 'effort', 'use', 'parent', 'launch', 'start', 'end'), row))
        return self.agents[n]

    def by_name(self, name):
        return [self.agent(n) for n, in self.x.rows('select n from agents where name = ? or run = ? order by start', name, name)]

    def called(self, a):
        """An agent in a few words, with the ID that the other commands take."""
        if not a:
            return 'somebody whom no transcript names'
        if a['kind'] == 'coordinator':
            return 'the coordinator'
        tier = next((x for x in ('Fable', 'Opus', 'Sonnet', 'Haiku') if x.lower() in (a['model'] or '')), '')
        what = {'clone': 'clone of the coordinator', 'headless': 'headless session', 'workflow': (a['phase'] or 'agent').lower() + ' agent of ' + self.batches.get(a['run'], a['run'] or '?')}.get(a['kind'], 'worker')
        return '%s %s%s%s' % (a['name'], what, ' "%s"' % a['label'] if a['label'] else ' in ' + a['folder'].replace('-home-user-', '').replace('-tmp-claude-0-', '')[-40:] if a['folder'] else '', ', ' + tier if tier else '')

    # ---- texts ----

    @functools.lru_cache(400)
    def raw(self, record):
        """The raw record behind a record of the index."""
        path, at, rec, agent = self.x.db.execute('select path, at, rec, r.agent from records r join files f on f.n = r.file where r.n = ?', (record,)).fetchone()
        needle = b'"uuid":"%s' % rec.encode()
        if os.path.exists(path):
            with open(path, 'rb') as f:
                f.seek(at)
                line = f.readline()
            if needle in line:
                return json.loads(line)
        for path, in self.x.rows('select path from files where agent = ?', agent):      # the backup cut the file anew since
            if os.path.exists(path) and lenses.find(path, needle) >= 0:
                with open(path, 'rb') as f:
                    f.seek(lenses.find(path, needle))
                    return json.loads(f.readline())
        return {}

    def texts(self, record, how=None):
        """The texts of a record, as the index took them in."""
        r = self.raw(record)
        kind = 'coordinator' if flow.origin(r) or flow.origin(r.get('attachment') or {}) else 'worker'
        return '\n\n'.join(t for h, t in flow.Reader(kind, history=lambda: None).read(r)[0] if how in (None, h) or how in ('told', 'sent', 'got', 'came', 'page', 'given')) if r else ''

    def places(self, words):
        """Every record in which these words stand side by side, in order of time."""
        return self.standing(tuple(words)) if words else []

    @functools.lru_cache(500)
    def standing(self, words):
        return [dict(zip(('block', 'record', 'how', 'agent', 'rec', 'ts'), (b, r, HOW[h], a, rec, ts))) for b, r, h, a, rec, ts in self.x.rows(
            'select p.block, r.n, p.how, r.agent, r.rec, r.ts from words w join places p on p.block = w.rowid join records r on r.n = p.record where words match ? order by r.ts, r.n', '"%s"' % ' '.join(words))]

    @functools.lru_cache(None)
    def weight(self, word):
        """How much a word tells: a rare one more."""
        self.x.db.execute('create virtual table if not exists temp.vocabulary using fts5vocab(main, words, row)')
        n = self.x.one('select doc from temp.vocabulary where term = ?', word) or 0
        return math.log(1 + self.all / (1 + n))

    @functools.cached_property
    def all(self):
        return self.x.one('select max(n) from blocks') or 1

    def likeness(self, sentence):
        """A measure of how near a text comes to a sentence: a function that gives (share, rank, where) of the stretch in it that
        holds most of the sentence's words, the rare ones weighing more. rank counts two neighbours that stand side by side again."""
        words = [stem(w) for w in words_of(sentence)]
        weigh = {stem(w): self.weight(w) for w in words_of(sentence)}
        total, wide, pairs = sum(weigh.values()) or 1, len(sentence) * 3 // 2 + 80, set(zip(words, words[1:]))

        def measure(text):
            hits = [(m.start(), m.end(), w) for m in TOKEN.finditer(text) for w in [stem(m.group(0).lower())] if w in weigh]
            k, inside, best = 0, collections.Counter(), (0, 0, None)
            for n, (_, stop, w) in enumerate(hits):
                inside[w] += 1
                while stop - hits[k][0] > wide:
                    inside[hits[k][2]] -= 1
                    k += 1
                share = sum(weigh[x] for x, c in inside.items() if c) / total
                if share + BESIDE > best[1]:
                    beside = {(a[2], b[2]) for a, b in zip(hits[k:n], hits[k + 1:n + 1]) if b[0] - a[1] < 4} & pairs
                    rank = share + BESIDE * len(beside) / max(1, len(pairs))
                    if rank > best[1] + 1e-9:
                        first = next(x for x in range(k, n + 1) if inside[hits[x][2]] == 1 or hits[x][2] not in {h[2] for h in hits[x + 1:n + 1]})
                        best = share, rank, (hits[first][0], stop)
            return best
        return measure

    def variants(self, words):
        """Passages with other wordings of the same: they share runs of three words. Gives (share, the stretch, block)."""
        size = 3 if len(words) > 4 else 2
        score, weigh = collections.Counter(), {}
        for run in dict.fromkeys(tuple(words[n:n + size]) for n in range(len(words) - size + 1)):
            those = [b for b, in self.x.rows('select rowid from words where words match ? limit ?', '"%s"' % ' '.join(run), COMMON)]
            if len(those) < COMMON:
                weigh[run] = math.log(1 + self.all / (1 + len(those)))
                for b in those:
                    score[b] += weigh[run]
        total, found, measure = sum(weigh.values()) or 1, [], self.likeness(' '.join(words))
        for block, s in score.most_common(600):
            if s < .25 * total:
                break
            text = self.passage(block)
            if text and not spot(text, words):
                share, _, where = measure(text)
                if share >= NEAR:
                    found.append((share, text[slice(*where)], block))
        return found

    def passage(self, block):
        """The text of a passage, from the first record that holds it."""
        record, h = self.x.db.execute('select (select min(record) from places where block = n), hash from blocks where n = ?', (block,)).fetchone()
        return record and next((p for p in flow.passages(self.texts(record), 0) if flow.hash_of(p) == h), None)

    def typed(self, places):
        """The first of these at which somebody wrote the words."""
        those = [p for p in places if p['how'] in TYPED and p['how'] != 'old']
        return next((p for p in those if p['how'] != 'ran'), those[0] if those else None)

    def brought_in(self, typed, words):
        """The commit by which the writer of these words brought them into a file; None if there is none."""
        hashes = [h for h, in self.x.rows("select hash from joints where agent = ? and how = 'committed' and ts >= ? order by ts limit 40", typed['agent'], typed['ts'])]
        for h in dict.fromkeys(hashes):
            files = self.x.rows('select old, new from versions where hash = ?', h)
            if len(files) < 80 and any(self.holds(new, words) and not self.holds(old, words) for old, new in files):
                return h
        return None

    @functools.lru_cache(100)
    def lines_of(self, commit, sign):
        """The lines that a commit took out of its files ("-"), or put in ("+")."""
        out = []
        files = self.x.rows('select old, new from versions where hash = ?', commit)
        for old, new in files if len(files) < 80 else ():
            old, new = (self.blob(x).decode('utf-8', 'replace').split('\n') for x in (old, new))
            there = set(new if sign == '-' else old)
            out += [x for x in (old if sign == '-' else new) if x not in there]
        return '\n'.join(out)

    def ancestor(self, typed, sentence):
        """The older words from which a sentence was made: what the writer's own commit took out when it put the sentence in; without a
        commit, what the writer had in hand, if it is very near. Gives (the words, how that is known). Likeness tells, so it is inferred."""
        words = words_of(sentence)
        commit = self.brought_in(typed, words)
        if commit:
            text = self.lines_of(commit, '-')
            share, _, where = self.likeness(sentence)(text)
            if share >= NEAR and words_of(text[slice(*where)]) != words:
                return text[slice(*where)], 'inferred: %d %% alike, and the commit that brought these in took those out' % (100 * share)
            return None
        for share, rank, n, how, there in self.nearest(typed['agent'], typed['ts'], sentence, 1):
            if share >= .7 and rank >= share + BESIDE / 2 and words_of(there) != words:
                return there, 'inferred: %d %% alike, and the writer had them in hand' % (100 * share)
        return None

    # ---- files ----

    @functools.cached_property
    def git(self):
        return subprocess.Popen(['git', '-C', lenses.HERE, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    @functools.lru_cache(60)
    def blob(self, name):
        """The bytes of a version of a file; none if git has it not."""
        if not name.strip('0'):
            return b''
        self.git.stdin.write(name.encode() + b'\n')
        self.git.stdin.flush()
        head = self.git.stdout.readline().split()
        return self.git.stdout.read(int(head[2]) + 1)[:-1] if len(head) == 3 and head[2].isdigit() else b''

    def holds(self, name, words):
        """Whether a version of a file holds these words."""
        return self.held(name, tuple(words))

    @functools.lru_cache(None)
    def held(self, name, words):
        data, key = self.blob(name), max(words, key=self.weight).encode()       # the rarest one is looked for first, since the files are long
        low = data.lower() if data else b''
        at = low.find(key)
        while at >= 0:
            some = data[max(0, at - 12 * len(words) - 400):at + 12 * len(words) + 400].decode('utf-8', 'replace')
            if spot(some, words):
                return True
            at = low.find(key, at + 400)
        return False

    def course(self, path, wordings):
        """What the commits did to a sentence in one file, in order of time: came in, changed, dropped. A sentence that is worded
        anew is followed under its new words. Gives (commit, time, what, the words before, the words after)."""
        known, out = [tuple(words_of(w)) for w in wordings], []
        for commit, ct, old, new in self.x.rows('select v.hash, c.ct, v.old, v.new from versions v join commits c on c.hash = v.hash where v.file = ? order by c.ct', path):
            before, after = (next((w for w in known if self.holds(x, w)), None) for x in (old, new))
            if before == after:
                continue
            there = None
            if not after:
                old_text = self.blob(old).decode('utf-8', 'replace')
                there_before = set(old_text.split('\n'))
                text = '\n'.join(x for x in self.blob(new).decode('utf-8', 'replace').split('\n') if x not in there_before)
                share, _, where = self.likeness(' '.join(before))(text)
                if share < .6:      # perhaps the same commit put it into another file, in other words
                    text = self.lines_of(commit, '+')
                    share, _, where = self.likeness(' '.join(before))(text)
                    after = next((w for w in known if spot(text, w)), None)
                if not after and share >= .6:
                    there = around(text, *where)
                    there = there if len(there) < 3 * (where[1] - where[0]) else text[slice(*where)]
                    after = tuple(words_of(there))
                    known.append(after)
            out.append((commit, ct, 'came in' if not before else 'changed' if after and after != before else 'dropped', ' '.join(before or ()), there or ' '.join(after or ())))
        return out

    @functools.cached_property
    def landed(self):
        return set(lenses.git('rev-list', '--since=' + flow.SINCE, 'main').stdout.decode().split())

    def committers(self, commit):
        """The agents that made a commit, each with the record and how that is known. If no call of git shows it, a script made it:
        then it is the one who typed its title shortly before, or whose tool first printed the title."""
        those = [(self.agent(a), rec, json.loads(more or '{}').get('sure')) for a, rec, more in self.x.rows("select agent, rec, more from joints where hash = ? and how = 'committed' order by ts", commit)]
        if those:
            return those
        at, title = self.x.db.execute('select at, subject from commits where hash = ?', (commit,)).fetchone()
        near = [(p, seconds(p['ts']) - at) for p in self.places(words_of(title)[:12])] if len(words_of(title)) > 2 else []
        for word, some in (('it typed the title', [p for p, late in near if p['how'] in TYPED and -900 < late < 60][-1:]), ('its tool printed the title first', [p for p, late in near if p['how'] == 'came' and -5 < late < 120][:1])):
            if some:
                return [(self.agent(p['agent']), p['rec'], 'by time: ' + word) for p in some]
        return []

    def by(self, commit):
        those = {}
        for a, _, sure in sorted(self.committers(commit), key=lambda x: bool(x[2])):
            those.setdefault(self.called(a), sure)
        return 'by ' + '; '.join(who + (' (inferred %s)' % sure if sure else '') for who, sure in list(those.items())[:2]) if those else 'by an unknown hand: no transcript shows the commit'

    # ---- one step up ----

    def targets(self, rec, agent):
        """What a record did with its text: the files that it wrote, and what else."""
        out = []
        for how, file, who, h, more in self.x.rows('select how, file, who, hash, more from joints where rec = ? and agent = ? order by n', rec, agent):
            more = json.loads(more or '{}')
            if how in ('wrote', 'named', 'published'):
                out.append(('into ' if how == 'wrote' else 'published ' if how == 'published' else 'in a program that names ') + (more.get('tree', '') + ':' if more.get('tree') else '') + file)
            elif how == 'committed' and h:
                out.append('and commits ' + h[:10])
            elif how in ('launched', 'sent'):
                out.append('to ' + (self.called(next(iter(self.by_name(who)), None)) if who and not who.startswith('wf_') else self.batches.get(who, 'the run ' + str(who))))
        return ', '.join(dict.fromkeys(out))

    def call_of(self, record):
        """Of a tool's result, the call: (its record's ID, its tool, what it was for)."""
        r = self.raw(record)
        call = (r.get('sourceToolAssistantUUID') or r.get('parentUuid') or '')[:13]
        agent = self.x.one('select agent from records where n = ?', record)
        n = self.x.one('select n from records where rec = ? and agent = ?', call, agent)
        for b in ((self.raw(n).get('message') or {}).get('content') or []) if n else ():
            if isinstance(b, dict) and b.get('type') == 'tool_use':
                i = b.get('input') or {}
                return call, b.get('name'), clip(str(i.get('description') or i.get('file_path') or i.get('pattern') or i.get('url') or i.get('command') or ''), 90)
        return call, '', ''

    def told_by(self, a):
        """Who launched an agent, with the record: (agent, rec, ts, how sure)."""
        if a['launch']:
            ts = self.x.one('select ts from joints where rec = ? and agent = ?', a['launch'], a['parent']) or self.x.one('select ts from records where rec = ? and agent = ?', a['launch'], a['parent'])
            return self.agent(a['parent']), a['launch'], ts, None
        if a['kind'] == 'headless':     # no field names its launcher: the shell call that was running when it began
            for agent, rec, ts in self.x.rows('select r.agent, r.rec, r.ts from records r where r.ts between ? and ? and r.agent != ? order by r.ts desc limit 400', conversation.iso(seconds(a['start']) - 900), a['start'], a['n']):
                n = self.x.one('select n from records where rec = ? and agent = ?', rec, agent)
                command = ' '.join(str((b.get('input') or {}).get('command') or '') for b in ((self.raw(n).get('message') or {}).get('content') or []) if isinstance(b, dict) and b.get('type') == 'tool_use')
                if re.search(r'\bclaude\b[^\n]* (-p|--print)\b|skill-writer|annotate|new_talk|inventory|run[\w-]*\.(sh|py)', command):
                    return self.agent(agent), rec, ts, 'inferred by time'
        return None, None, None, None

    def opened_by(self, agent, ts):
        """The curator's last message to the coordinator before a moment: (rec, ts, text)."""
        row = self.x.db.execute("select r.n, r.rec, r.ts from records r where r.agent = ? and r.ts <= ? and exists (select 1 from places p where p.record = r.n and p.how = 0) order by r.ts desc limit 1", (agent, ts)).fetchone()
        return row and (row[1], row[2], self.texts(row[0], 'curator'))

    def line(self, *parts):
        self.out.append(' '.join(x for x in parts if x))

    def chain(self, a, ts=None):
        """The launches above an agent, up to the curator's message."""
        copied = set()
        later = [x for x in self.joints(a, 'told')[1:] if x['ts'] < ts][-1:] if ts and a['kind'] != 'coordinator' else ()
        for x in later:
            n = self.x.one('select n from records where rec = ? and agent = ?', x['rec'], a['n'])
            self.line('  ^', stamp(x['ts']), x['rec'], 'the last message sent to it before that:', '"%s"' % clip(self.texts(n), 200) if n else '')
        while a and a['kind'] != 'coordinator':
            above, rec, at, sure = self.told_by(a)
            if not above:
                self.line('  ^ who launched it, no field says' + (', and no command of that moment shows' if a['kind'] == 'headless' else ''))
                return
            self.line('  ^', stamp(at), rec, 'launched by', self.called(above), '(%s)' % sure if sure else '')
            copied = {y for x in self.joints(a, 'forwarded') for y in x['about']}
            a, ts = above, at
        his = a and self.opened_by(a['n'], ts)
        if his:
            gap = round((seconds(ts) - seconds(his[1])) / 60)
            self.line('  ^', stamp(his[1]), his[0], 'the curator\'s last message before that, %s earlier (inferred by time%s):' % ('%d min' % gap if gap < 120 else '%.0f h' % (gap / 60), '; the harness copied it to the worker' if his[0] in copied else ''), '"%s"' % clip(his[2], 200))

    def nearest(self, agent, ts, sentence, much=3):
        """What an agent had in hand before a moment that is nearest to a sentence: (share, rank, record, how, the stretch)."""
        a, measure, best, since = self.agent(agent), self.likeness(sentence), [], ''
        if a['kind'] == 'coordinator':      # it lost what stood before its last compaction
            since = self.opening(a, ts)
        rows = self.x.rows('select n from records where agent = ? and ts < ? and ts >= ? order by ts', agent, ts, since)
        if a['kind'] == 'clone' and a['launch']:        # it began with all that the coordinator had
            above = self.agent(a['parent'])
            rows = self.x.rows('select n from records where agent = ? and ts < ? and ts >= ? order by ts', above['n'], a['start'], self.opening(above, a['start'])) + rows
        for n, in rows:
            r = self.raw(n)
            for how, text in flow.Reader('coordinator' if flow.origin(r) or flow.origin(r.get('attachment') or {}) else 'worker', history=lambda: None).read(r)[0] if r.get('type') != 'assistant' else ():
                share, rank, where = measure(text)
                if share >= .3:
                    best.append((share, rank, n, how, text[slice(*where)]))
        out = []
        for x in sorted(best, key=lambda x: -x[1]):
            if x[4] not in [y[4] for y in out]:
                out.append(x)
            if len(out) == much:
                break
        return out

    def opening(self, a, ts):
        """When the context of the coordinator opened that it had at a moment."""
        return max((p.start for p in lenses.chronology(self.x.base) if p.of == a['name'] and p.start <= ts), default='')

    # ---- where words come from, and where they went ----

    @functools.lru_cache(None)
    def homes(self, text, search=False):
        """The files that hold these words now or held them: those that a writer named, and, if asked, those of main."""
        paths, words = collections.Counter(), words_of(text)
        for p in self.places(words):
            if p['how'] in ('wrote', 'old', 'ran'):
                paths.update(f for f, in self.x.rows("select file from joints where rec = ? and agent = ? and file is not null and how in ('wrote', 'named')", p['rec'], p['agent']))
        if search:      # the three neighbours that tell most, on one line
            n = max(range(max(1, len(words) - 2)), key=lambda n: sum(map(self.weight, words[n:n + 3])))
            for f in lenses.git('grep', '-l', '-I', '-i', '-E', '[^[:alnum:]]+'.join(re.escape(w) for w in words[n:n + 3]), 'main', '--', ':(top)').stdout.decode('utf-8', 'replace').split('\n'):
                if f and self.holds(self.head(f[5:]), words):
                    paths[f[5:]] += 1
        return [f for f in paths if self.x.one('select 1 from versions where file = ? limit 1', f)]

    def head(self, path):
        """The version of a file on main now."""
        return self.tree.get(path) or '0'

    @functools.cached_property
    def tree(self):
        return {x.partition('\t')[2]: x.split()[2] for x in lenses.git('ls-tree', '-r', '-z', '--full-tree', 'main').stdout.decode('utf-8', 'replace').split('\0') if x}

    def life(self, text):
        """The wordings of a sentence, the oldest first: up from the one that was asked, over the words from which its writer made it;
        then down, over what the commits put in its place. Gives them, how each is known to come from the one before, and what the
        commits did, as (commit, time, what, the words before, the words after, the file)."""
        known, made = [text], {}
        while len(known) < 5:
            typed = self.typed(self.places(words_of(known[0])))
            older = self.ancestor(typed, known[0]) if typed and typed['how'] != 'curator' else None
            if not older or words_of(older[0]) in [words_of(x) for x in known] or self.likeness(text)(older[0])[0] < NEAR - .1:
                break
            made[known[0]] = older[1]
            known.insert(0, older[0])
        todo, done = [f for w in known for f in self.homes(w, w == text)], {}
        for _ in range(3):
            much = len(known)
            for path in dict.fromkeys(todo):
                done[path] = self.course(path, known)
                for commit, _, what, before, after in done[path]:
                    if what == 'changed' and words_of(after) not in [words_of(x) for x in known] and len(known) < 9 and self.likeness(text)(after)[0] >= NEAR:
                        known.append(after)
                        made[after] = 'inferred: the commit %s took those out and put these in' % commit[:10]
            todo = [f for w in known for f in self.homes(w)]
            for path in list(done):         # the commit that dropped it may have put it somewhere else
                for commit, _, what, before, after in done[path]:
                    others = self.x.rows('select file, new from versions where hash = ?', commit) if what != 'came in' else ()
                    todo += [f for f, new in others if f not in done and len(others) < 80 and any(self.holds(new, words_of(w)) for w in known)]
            todo = [f for f in dict.fromkeys(todo) if f not in done] + (list(done) if len(known) > much else [])
            if not todo:
                break
        return known, made, sorted((*x, f) for f, course in done.items() for x in course)

    def next_in_series(self, commits):
        """Files whose names differ only in a number, such as CLIMB-BATCH-42.md: the first one, after the last that took the words
        over, that never had them: (time, commit, file, that last one). Nothing was dropped there, it was just not copied."""
        kinds = collections.defaultdict(list)
        for commit, ct, what, _, _, file in commits:
            if what == 'came in' and re.search(r'\d', file):
                kinds[re.sub(r'\d+', '[0-9]*', file)].append((ct, file))
        for like, those in kinds.items():
            ct, last = max(those)
            after = self.x.rows('select min(c.ct), c.hash, v.file from versions v join commits c on c.hash = v.hash where v.file glob ? group by v.file order by 1', like) if len(those) > 1 else ()
            for began, commit, file in after:
                if began > ct and re.sub(r'\d+', '[0-9]*', file) == like and file not in {f for _, f in those}:
                    yield began, commit, file, last
                    break

    def told(self, places):
        """To whom words were told in a brief: one line for all, with the first and the last company."""
        runs = collections.OrderedDict()
        for p in places:
            a = self.agent(p['agent'])
            if p['how'] == 'told':
                runs.setdefault(a['run'] or (a['kind'], a['start'][:10]), []).append((p, a))
        name = lambda key, those: (self.called(those[0][1]) if len(those) == 1 else '%d agents of %s (%s)' % (len(those), self.batches.get(key, key), ', '.join('%s%s' % (x, ' x%d' % n if n > 1 else '') for x, n in collections.Counter(
            (a['label'] or a['phase'] or '?').split(':')[0] for _, a in those).most_common(4))) if isinstance(key, str) else '%d %s of %s' % (len(those), {'headless': 'headless sessions'}.get(key[0], key[0] + 's'), key[1]))
        items = list(runs.items())
        if len(items) > 3 and not self.every:
            yield items[0][1][0][0]['ts'], '> told to %d agents in %d groups, from %s %s %s to %s %s' % (sum(len(x) for _, x in items), len(items), name(*items[0]), stamp(items[0][1][0][0]['ts']), items[0][1][0][0]['rec'], name(*items[-1]), stamp(items[-1][1][0][0]['ts']))
        else:
            for key, those in items:
                yield those[0][0]['ts'], '> told to %s, %s' % (name(key, those), those[0][0]['rec'])

    def taken(self, places, typed):
        """Who else typed the words later: each once, with what it went into."""
        seen = {typed['agent']}
        for p in places:
            a = self.agent(p['agent'])
            if p['how'] in ('wrote', 'sent', 'returned', 'curator') and p['agent'] not in seen and p['ts'] > typed['ts']:
                seen.add(p['agent'])
                yield p['ts'], '" %s %s %s' % (p['rec'], 'the curator wrote it' if p['how'] == 'curator' else DOES[p['how']] + ' by ' + self.called(a), self.targets(p['rec'], p['agent']))

    def wording(self, text, before, made, commits, above):
        """One wording of a sentence: who typed it, from what, and what became of it."""
        places = self.places(words_of(text))
        typed = self.typed(places)
        first = places[0] if places else None
        self.line('§ %s "%s"' % (stamp((typed or first)['ts']) if places else 'no transcript holds these words:', clip(text, 300)))
        if first and (not typed or first['ts'] < typed['ts']):
            self.line('  seen first', stamp(first['ts']), first['rec'], self.called(self.agent(first['agent'])), DOES[first['how']], self.shown_by(first))
        if typed:
            a = self.agent(typed['agent'])
            self.line('  typed by', 'the curator' if typed['how'] == 'curator' else self.called(a) + ',', typed['rec'], self.targets(typed['rec'], a['n']))
            if typed['how'] != 'curator' and a['n'] not in above:
                self.chain(a, typed['ts'])
            above.add(a['n'])
            whole = self.texts(typed['record'], typed['how'])
            at = spot(whole, words_of(text))
            whole = around(whole, *at) if at else ''
            if len(whole) > len(text) + 20:
                self.line('  in: "%s"' % clip(whole, 260))
            if before and text in made:
                self.line('  < made from the words above (%s)' % made[text])
            elif typed['how'] != 'curator':
                self.in_hand(a, typed, text)
        after = lambda x: (conversation.iso(x[1]), '%s %s %s %s%s, %s' % ({'came in': '+', 'dropped': '-', 'changed': '~'}[x[2]], x[0][:10], {'came in': 'into', 'dropped': 'dropped from', 'changed': 'changed into this in'}[x[2]], x[5],
                                                                 '' if x[0] in self.landed else ' (not on main)', self.by(x[0])))
        events = [after(x) for x in commits if words_of(text) == (words_of(x[3]) if x[2] == 'dropped' else words_of(x[4]))]
        others = list(self.taken(places, typed)) if typed else []
        events += [(conversation.iso(ct), '. %s not taken over from %s into %s, the next of its kind, %s' % (h[:10], last.split('/')[-1], file, self.by(h))) for ct, h, file, last in
                   self.next_in_series([x for x in commits if x[2] == 'came in' and words_of(x[4]) == words_of(text)])]
        if not self.every and len(others) > 4:
            others = others[:3] + [(others[3][0], '" and typed by %d others later: --all' % (len(others) - 3))]
        if not self.every and len(events) > 10:
            events = events[:5] + [(events[5][0], '… %d more commits: --all' % (len(events) - 10))] + events[-5:]
        for ts, line in sorted([*events, *self.told(places), *others]):
            self.line('  ' + stamp(ts), line)
        said = [p for p in places if p['how'] == 'said' and self.agent(p['agent'])['kind'] == 'coordinator']
        self.line('  = the coordinator wrote these words to the curator:', ', '.join(dict.fromkeys('%s %s' % (stamp(p['ts']), p['rec']) for p in said[:3])) + (', and later' if len(said) > 3 else '') if said else 'never, in the chat')
        return places

    def origin(self, text):
        """--origin: the life of a sentence, one wording after the other."""
        if len(words_of(text)) < 3:
            raise SystemExit('workbench.py: give at least three words')
        known, made, commits = self.life(text)
        above, before = set(), None
        if not self.places(words_of(text)) and len(known) == 1:
            self.line('§ no transcript holds these words: "%s"' % clip(text))
            for share, there, block in sorted(self.variants(words_of(text)), key=lambda x: -x[0])[:5]:
                self.line('  %d %% of them, by weight:' % (100 * share), '"%s"' % clip(there))
        else:
            order = sorted(known, key=lambda w: next((p['ts'] for p in [self.typed(self.places(words_of(w)))] if p), '9'))
            for w in order:
                self.wording(w, before, made, commits, above)
                before = w
        homes = [f for w in known for f in self.homes(w, w == text) if self.holds(self.head(f), words_of(w))]
        homes = sorted(set(homes), key=lambda f: ('process-engineering' in f or 'reviews/' in f, f))
        self.line('§ on main now, in one of these wordings:', ', '.join(homes[:5]) + (', and %d more' % (len(homes) - 5) if len(homes) > 5 else '') if homes else 'nowhere')

    def shown_by(self, p):
        call, tool, what = self.call_of(p['record']) if p['how'] in ('came', 'page') else ('', '', '')
        return 'by %s %s: %s' % (tool, call, what) if tool else ''

    def in_hand(self, a, typed, text):
        """What the writer had in hand that is nearest to what it wrote."""
        for share, _, n, how, there in self.nearest(a['n'], typed['ts'], text)[:3 if self.every else 1]:
            rec, ts = self.x.db.execute('select rec, ts from records where n = ?', (n,)).fetchone()
            self.line('  < nearest in its hand: %s %s, %d %% of the words by weight (inferred), from %s: "%s"' % (stamp(ts), rec, 100 * share, self.source(n, how), clip(there, 200)))

    def source(self, record, how):
        """Where a text that came in was from: a file, an agent, a tool."""
        rec, agent = self.x.db.execute('select rec, agent from records where n = ?', (record,)).fetchone()
        if how in ('told', 'curator'):
            return 'the curator\'s message' if how == 'curator' else 'its brief'
        if how == 'got':
            who = self.x.one("select who from joints where rec = ? and how = 'got'", rec)
            return 'the report of ' + (self.called(next(iter(self.by_name(who)), None)) if who and not who.startswith('wf_') else self.batches.get(who, who or 'an agent'))
        copy = self.x.one("select more from joints where rec = ? and agent = ? and how = 'forwarded'", rec, agent)
        if copy:
            return 'the curator\'s message %s, which the harness copied to it' % json.loads(copy)['about'][0]
        call, tool, what = self.call_of(record)
        files = [f for f, in self.x.rows("select distinct file from joints where rec = ? and agent = ? and how in ('read', 'loaded', 'given', 'searched')", call, agent)]
        return ', '.join(files[:3]) + (' and %d more' % (len(files) - 3) if len(files) > 3 else '') if files else '%s: %s' % (tool, what) if tool else 'the harness'

    # ---- an agent, a run ----

    def brief(self, a):
        """The task of an agent, without the frame that the harness puts around it: (its record, the text)."""
        row = self.x.db.execute("select r.n, r.rec from records r join joints j on j.rec = r.rec and j.agent = r.agent where r.agent = ? and j.how = 'told' order by j.n limit 1", (a['n'],)).fetchone()
        text = self.texts(row[0], 'told') if row else ''
        if a['kind'] == 'clone' and row:
            text = next((b['input'].get('prompt') or '' for b in self.raw(row[0])['message']['content'] if isinstance(b, dict) and b.get('id') == a['use']), text)
        text = re.sub(r'^\[Workflow harness.*?follows:\s*|<fork-boilerplate>.*?</fork-boilerplate>|^\[Subagent.*?follows:\s*', '', text, flags=re.S)
        return row and row[1], text.strip()

    def joints(self, a, *hows):
        return [dict(zip(('rec', 'ts', 'how', 'file', 'who', 'hash'), x[:6]), **json.loads(x[6] or '{}')) for x in self.x.rows(
            'select rec, ts, how, file, who, hash, more from joints where agent = ? and how in (%s) order by ts, n' % ','.join('?' * len(hows)), a['n'], *hows)]

    def whole_agent(self, name):
        """--agent: one agent, or a line for each of a run."""
        those = self.by_name(name) or self.by_name(self.x.one('select name from agents where name >= ? and name < ? limit 1', name, name + 'g') or '?')
        if not those:
            raise SystemExit('workbench.py: the index has no agent or run ' + name)
        if len(those) > 1 or name.startswith('wf_'):
            return self.whole_run(name, those)
        a = those[0]
        self.line('§ agent', self.called(a) + ',', stamp(a['start']), 'to', stamp(a['end']))
        rec, text = self.brief(a)
        self.line('§ told %s, %d characters (whole: --brief %s): "%s"' % (rec, len(text), a['name'], clip(text, 260)))
        self.chain(a)
        later = self.joints(a, 'told')[1:]
        for x in later if self.every else later[:4]:
            n = self.x.one('select n from records where rec = ? and agent = ?', x['rec'], a['n'])
            self.line('  and later', stamp(x['ts']), x['rec'], 'from ' + self.called(next(iter(self.by_name(x['who'])), None)) if x.get('who') and x['who'] != 'main' else '', '"%s"' % clip(self.texts(n), 120) if n else '')
        if len(later) > 4 and not self.every:
            self.line('  and %d more messages: --all' % (len(later) - 4))
        copied = self.joints(a, 'forwarded')
        if copied:
            self.line('  and %d messages of the curator\'s that the harness copied to it, the last ones' % len(copied), ', '.join(x['about'][0] for x in copied[-3:]))
        loads, files = self.joints(a, *flow.LOADS), collections.OrderedDict()
        for x in loads:
            f = files.setdefault((x.get('tree', '') + ':' if x.get('tree') not in (None, 'fortress') else '') + x['file'], [x['ts'], [], x.get('version'), 0])
            f[1] += [x.get('part') or 'whole'] + [' '.join(x.get('entries') or ())]
            f[3] += x['how'] == 'searched'
        self.line('§ in hand: %d files' % len(files) + (', and all that the coordinator had: --hand ' + a['launch'] if a['kind'] == 'clone' and a['launch'] else ''))
        some = list(files.items())
        for file, (ts, parts, version, found) in some if self.every else some[:12]:
            self.line('  ', stamp(ts), file, '@' + version if version else '', clip(' | '.join(dict.fromkeys(filter(None, parts))), 100))
        if len(some) > 12 and not self.every:
            self.line('   and %d more: --all' % (len(some) - 12))
        for x in self.joints(a, 'fetched'):
            self.line('  ', stamp(x['ts']), x['rec'], 'the web:', x.get('url', '')[:120])
        for x in self.joints(a, 'got'):
            self.line('  ', stamp(x['ts']), x['rec'], 'the report of', self.called(next(iter(self.by_name(x['who'] or '?')), None)))
        self.line('§ wrote')
        wrote = collections.Counter((x.get('tree', '') + ':' if x.get('tree') else '') + x['file'] + (' (named in a program)' if x['how'] == 'named' else '') for x in self.joints(a, 'wrote', 'named'))
        shown = sorted(wrote.items(), key=lambda x: bool(re.search(r'^/|(^|:)tmp/|\.\./', x[0])))
        for file, n in shown if self.every else shown[:10]:
            self.line('  ', file, 'x%d' % n if n > 1 else '')
        if len(shown) > 10 and not self.every:
            self.line('   and %d more: --all' % (len(shown) - 10))
        for x in self.joints(a, 'committed'):
            self.line('   commit', x['hash'][:10], stamp(x['ts']), clip(self.x.one('select subject from commits where hash = ?', x['hash']) or '', 110), '(inferred %s)' % x['sure'] if x.get('sure') else '')
        passed = collections.OrderedDict()
        for x in self.joints(a, 'launched', 'sent', 'published'):
            passed.setdefault((x['how'], x.get('who') or x.get('file') or ''), []).append(x)
        for (how, what), those in passed.items():
            b = next(iter(self.by_name(what)), None) if how != 'published' and not what.startswith('wf_') else None
            self.line('  ', how, those[0]['rec'], 'to the coordinator' if what == 'main' else self.called(b) if b else what, 'x%d' % len(those) if len(those) > 1 else '', those[0].get('url', ''))
        self.reported(a)
        self.went_on(a)

    def reported(self, a):
        last = self.joints(a, 'returned')[-1:]
        for x in last:
            n = self.x.one('select n from records where rec = ? and agent = ?', x['rec'], a['n'])
            self.line('§ reported %s %s: "%s"' % (stamp(x['ts']), x['rec'], clip(self.texts(n, 'returned') or self.texts(n, 'said') if n else '', 260)))
        got = self.x.rows("select agent, rec, ts from joints where how = 'got' and who in (?, ?) order by ts", a['name'], a['run'] or a['name'])
        for agent, rec, ts in got[-2:]:
            self.line('  >', stamp(ts), rec, 'received by', self.called(self.agent(agent)), '' if self.x.one("select 1 from joints where rec = ? and who = ?", rec, a['name']) else 'with the result of its run')

    def whole_run(self, name, those):
        self.line('§ run', name, self.batches.get(name, ''), '%d agents, %s to %s' % (len(those), stamp(those[0]['start']), stamp(max(a['end'] or '' for a in those))))
        self.chain(those[0])
        for a in those:
            commits = [x['hash'][:10] for x in self.joints(a, 'committed')]
            back = self.joints(a, 'returned')
            self.line('  ', stamp(a['start']), a['name'], a['label'] or a['phase'] or '', 'reported ' + back[-1]['rec'] if back else 'no report', 'commits ' + ' '.join(dict.fromkeys(commits[-4:])) if commits else '')
        for agent, rec, ts in self.x.rows("select agent, rec, ts from joints where how = 'got' and who = ? order by ts", name):
            self.line('  >', stamp(ts), rec, 'the result reached', self.called(self.agent(agent)))

    def went_on(self, a, record=None):
        """Which sentences of an agent stand later in what others wrote: equal words, so a link that nobody recorded."""
        rows = self.x.rows('select distinct r.n, r.ts from records r join places p on p.record = r.n where r.n = ?', record) if record else self.x.rows(
            "select r.n, r.ts from records r join joints j on j.rec = r.rec and j.agent = r.agent where r.agent = ? and j.how in ('returned', 'wrote', 'named', 'sent') "
            "order by j.how != 'returned', j.file is null or j.file like '/%' or j.file like 'tmp/%', r.ts desc limit 60", a['n'])
        tried, found, much = set(), collections.OrderedDict(), 2000 if self.every else 150
        for n, ts in dict.fromkeys(rows):
            for how, text in flow.Reader('worker', history=lambda: None).read(self.raw(n))[0]:
                for _, s in sentences(text) if how in ('returned', 'wrote', 'said', 'sent') else ():
                    key = tuple(words_of(s))
                    if 8 <= len(key) <= 60 and key not in tried and len(tried) < much and 'Claude' not in s:
                        tried.add(key)
                        places = self.places(key)
                        for p in places if (self.typed(places) or {}).get('agent') == a['n'] else ():      # not what it took from others itself
                            if p['agent'] != a['n'] and p['ts'] > ts and p['how'] in ('wrote', 'sent', 'returned', 'said'):
                                found.setdefault((p['agent'], p['how']), []).append((p, s))
        self.line('§ went on, by equal words (inferred): %s' % ('%d of the %d sentences that were tried' % (len({s for x in found.values() for _, s in x}), len(tried)) if found else 'none of the %d sentences that were tried' % len(tried)))
        best = sorted(found.items(), key=lambda x: -len({s for _, s in x[1]}))
        for (agent, how), those in best if self.every else best[:6]:
            p, s = those[0]
            b = self.agent(agent)
            self.line('  >', stamp(p['ts']), p['rec'], ('the coordinator told the curator' if how == 'said' and b['kind'] == 'coordinator' else DOES[how] + ' by ' + self.called(b)) + ',', '%d of them,' % len({s for _, s in those}), self.targets(p['rec'], agent), '"%s"' % clip(s, 120))

    # ---- a file, a commit ----

    def touched(self, what):
        """--touched: who wrote a file or a commit, and who read it afterwards."""
        commit = self.x.rows('select hash, ct, subject from commits where hash >= ? and hash < ?', what, what + 'g') if re.fullmatch(r'[0-9a-f]{7,40}', what) else ()
        if commit:
            h, ct, subject = commit[0]
            self.line('§ commit', h[:10], stamp(conversation.iso(ct)), clip(subject, 160))
            self.line('  ' + self.by(h))
            for a, rec, _ in self.committers(h)[:1]:
                self.line('  in its record', rec)
                self.chain(a)
            files = self.x.rows('select file, new from versions where hash = ?', h)
            self.line('§ its %d files, and who read this version of them' % len(files))
            for file, new in files if self.every else files[:12]:
                those = self.x.rows("select distinct agent from joints where file = ? and how in ('read', 'loaded', 'given', 'searched') and more like ?", file, '%"version": "' + new[:12] + '"%')
                self.line('  ', file, '%d agents' % len(those) + (': ' + '; '.join(self.called(self.agent(n)) for n, in those[:2]) if those else ''))
            if len(files) > 12 and not self.every:
                self.line('   and %d more: --all' % (len(files) - 12))
            return
        path = in_tree(what)
        history = self.x.rows('select v.hash, c.ct, c.subject, v.old, v.new from versions v join commits c on c.hash = v.hash where v.file = ? order by c.ct', path)
        wrote = self.x.rows("select agent, rec, ts, how, more from joints where file = ? and how in ('wrote', 'named', 'published') order by ts", path)
        read = self.x.rows("select agent, rec, ts, how, more from joints where file = ? and how in ('read', 'loaded', 'given', 'searched') order by ts", path)
        if not (history or wrote or read):
            raise SystemExit('workbench.py: no transcript and no commit names ' + path)
        self.line('§ %s: %d commits, %d agents wrote it, %d had some of it in hand' % (path, len(history), len({x[0] for x in wrote}), len({x[0] for x in read})))
        self.line('§ written')
        for h, ct, subject, old, new in history if self.every else history[:1] + history[1:][-7:]:
            self.line('  ', stamp(conversation.iso(ct)), h[:10], '' if new.strip('0') else 'DELETED', self.by(h) + ':', clip(subject, 90))
        named = {a['n'] for h, *_ in history for a, _, _ in self.committers(h)}
        others = list(dict.fromkeys(x[0] for x in wrote if x[0] not in named))
        for n in others if self.every else others[-4:]:
            rec, ts, how = next(x[1:4] for x in wrote if x[0] == n)
            self.line('  ', stamp(ts), rec, {'wrote': 'written', 'named': 'named in a program', 'published': 'published'}[how] + ' by', self.called(self.agent(n)) + ', which committed nothing of it')
        last = conversation.iso(history[-1][1]) if history else wrote[-1][2] if wrote else ''
        after = collections.OrderedDict()
        for agent, rec, ts, how, more in read:
            if ts > last:
                after.setdefault(agent, []).append((rec, ts, how, json.loads(more or '{}')))
        self.line('§ read since its last change: by %d agents' % len(after))
        for agent, those in list(after.items())[:None if self.every else 8]:
            rec, ts, how, more = those[0]
            self.line('  ', stamp(ts), rec, how + ' by', self.called(self.agent(agent)) + ',', clip(more.get('part') or ('a part' if more.get('entries') else 'whole'), 60), 'x%d' % len(those) if len(those) > 1 else '')
        if len(after) > 8 and not self.every:
            self.line('   and %d more: --all' % (len(after) - 8))

    # ---- one step up or down ----

    def record(self, one):
        """The record of an ID, eight digits or twelve: the one of its own agent, not the copy at the head of a clone's transcript."""
        found = self.x.rows('select r.n, r.agent, r.rec, r.ts from records r join agents a on a.n = r.agent where r.rec >= ? and r.rec < ? order by a.kind != ?, r.n', one, one + 'g', 'coordinator')
        return found[0] if found else None

    def place_of(self, one):
        """Where a record stands in the raw transcripts: (file, the place of its line)."""
        row = self.record(one)
        for path, in self.x.rows('select path from files where agent = ?', row[1]) if row else ():
            at = lenses.find(path, b'"uuid":"%s' % row[2].encode()) if os.path.exists(path) else -1
            if at >= 0:
                return path, at

    def text_of(self, what):
        """The words that a FILE:LINE of the tree, or of main, names; else the words as they were given."""
        m = re.fullmatch(r'(\S+?):(\d+)', what)
        if not m:
            return what
        path, n = m.group(1), int(m.group(2))
        path = in_tree(path)
        data = lenses.git('show', 'main:' + path)
        if data.returncode:
            raise SystemExit('workbench.py: main has no file ' + path)
        return (data.stdout.decode('utf-8', 'replace').split('\n') + [''] * n)[n - 1]

    def up(self, what):
        """--up: from a thing to where it came from, step by step, to the curator's message where there is one."""
        if re.fullmatch(r'[0-9a-f]{8}(-[0-9a-f]{4})?(\.\d+)?', what) and self.record(what.partition('.')[0]):
            n, agent, rec, ts = self.record(what.partition('.')[0])
            a, r = self.agent(agent), self.raw(n)
            texts = flow.Reader('coordinator' if a['kind'] == 'coordinator' else 'worker', history=lambda: None).read(r)[0]
            self.line('§ %s %s, %s: "%s"' % (rec, stamp(ts), 'the curator' if texts[0][0] == 'curator' else self.called(a) + ' ' + DOES[texts[0][0]], clip(texts[0][1], 260)))
            if texts[0][0] == 'curator':
                return self.line('  the top of the chain')
            if texts[0][0] in CAME:
                return self.line('  <', 'from', self.source(n, texts[0][0]))
            self.line('  ', self.targets(rec, agent))
            return self.chain(a, ts)
        if self.by_name(what):
            a = self.by_name(what)[0]
            self.line('§', self.called(a))
            return self.chain(a)
        if re.fullmatch(r'[0-9a-f]{7,40}', what) and self.x.rows('select 1 from commits where hash >= ? and hash < ?', what, what + 'g'):
            h, subject = self.x.db.execute('select hash, subject from commits where hash >= ? and hash < ?', (what, what + 'g')).fetchone()
            self.line('§ commit', h[:10], clip(subject), self.by(h))
            for a, rec, _ in self.committers(h)[:1]:
                self.line('  ^ in its record', rec)
                self.chain(a, self.x.one('select ts from joints where rec = ? and agent = ?', rec, a['n']))
            return
        text, seen = self.text_of(what), set()
        if len(words_of(text)) < 3:
            return self.touched(what)
        text = max((s for _, s in sentences(text)), key=lambda s: sum(map(self.weight, set(words_of(s)))))
        self.line('§ "%s"' % clip(text, 260))
        for step in range(8):
            typed = self.typed(self.places(words_of(text)))
            if not typed:
                return self.line('  ^ nobody typed these words: a program made them, or they are older than the transcripts')
            a = self.agent(typed['agent'])
            if (a['n'], text) in seen:
                return
            seen.add((a['n'], text))
            self.line('  ^', stamp(typed['ts']), typed['rec'], 'first typed by', 'the curator' if typed['how'] == 'curator' else self.called(a), self.targets(typed['rec'], a['n']))
            if typed['how'] == 'curator':
                return
            near = [x for x in self.nearest(a['n'], typed['ts'], text) if x[0] >= NEAR + .05]
            if not near:
                self.line('  ^ nothing that it had in hand comes near. Who sent it:')
                return self.chain(a, typed['ts'])
            share, _, n, how, there = near[0]
            rec, ts = self.x.db.execute('select rec, ts from records where n = ?', (n,)).fetchone()
            whole = self.texts(n)
            m = whole.find(there)
            measure = self.likeness(text)
            text = max((s for at, s in sentences(whole) if at < m + len(there) and at + len(s) > m), key=lambda s: measure(s)[1], default=there) if m >= 0 else there
            self.line('  < nearest in its hand: %s %s, %d %% of the words by weight (inferred), from %s: "%s"' % (stamp(ts), rec, 100 * share, self.source(n, how), clip(text, 260)))
            if not 3 <= len(words_of(text)) <= 100:
                return self.chain(a, typed['ts'])

    def down(self, what):
        """--down: from a thing to those who received it."""
        one = what.partition('.')[0]
        if re.fullmatch(r'[0-9a-f]{8}(-[0-9a-f]{4})?', one) and self.record(one):
            n, agent, rec, ts = self.record(one)
            a, r = self.agent(agent), self.raw(n)
            texts = flow.Reader('coordinator' if a['kind'] == 'coordinator' else 'worker', history=lambda: None).read(r)[0]
            self.line('§ %s %s, %s: "%s"' % (rec, stamp(ts), 'the curator' if texts[0][0] == 'curator' else self.called(a) + ' ' + DOES[texts[0][0]], clip(texts[0][1], 200)))
            if texts[0][0] == 'curator':
                until = self.x.one("select min(r.ts) from records r where r.agent = ? and r.ts > ? and exists (select 1 from places p where p.record = r.n and p.how = 0)", agent, ts) or '9'
                those = self.x.rows("select rec, ts, how, file, who, hash from joints where agent = ? and ts > ? and ts < ? and how in ('launched', 'sent', 'wrote', 'committed', 'published') order by ts", agent, ts, until)
                self.line('  what the coordinator did before the next message (inferred by time): %d things' % len(those))
                for rec, ts, how, file, who, h in those if self.every else those[:14]:
                    self.line('  >', stamp(ts), rec, how, file or (h or '')[:10] or (self.called(next(iter(self.by_name(who or '?')), None)) if not (who or '').startswith('wf_') else '%s %s' % (who, self.batches.get(who, ''))))
                return
            children = [x for x in self.joints(a, 'launched', 'sent') if x['rec'] == rec]
            for x in children:
                for b in self.by_name(x['who'] or '?')[:6]:
                    self.line('  >', 'reached', self.called(b), stamp(b['start']))
            for file, more in self.x.rows("select file, more from joints where rec = ? and agent = ? and how in ('wrote', 'named', 'published')", rec, agent):
                read = self.x.rows("select distinct agent from joints where file = ? and ts > ? and agent != ? and how in ('read', 'loaded', 'given', 'searched') order by ts", file, ts, agent)
                self.line('  >', file, 'was read later by %d agents' % len(read) + (': ' + '; '.join(self.called(self.agent(x)) for x, in read[:3]) if read else ''))
            if any(x['rec'] == rec for x in self.joints(a, 'returned')):
                self.reported(a)
            return self.went_on(a, n)
        if self.by_name(what):
            a = self.by_name(what)[0]
            self.line('§', self.called(a) if not what.startswith('wf_') else 'run %s %s' % (what, self.batches.get(what, '')))
            self.reported(a)
            return self.went_on(a) if not what.startswith('wf_') else None
        if re.fullmatch(r'[0-9a-f]{7,40}', what) or '/' in what and ' ' not in what and ':' not in what:
            return self.touched(what)
        text = self.text_of(what)
        places = self.places(words_of(text))
        typed = self.typed(places)
        if not typed:
            return self.line('§ nobody typed "%s"' % clip(text))
        self.line('§ "%s", typed %s by %s' % (clip(text, 200), stamp(typed['ts']), 'the curator' if typed['how'] == 'curator' else self.called(self.agent(typed['agent']))))
        for ts, line in sorted([*self.told(places), *self.taken(places, typed)])[:None if self.every else 20]:
            self.line('  ' + stamp(ts), line)
        came = [p for p in places if p['how'] in ('came', 'got') and p['ts'] > typed['ts'] and p['agent'] != typed['agent']]
        for n in list(dict.fromkeys(p['agent'] for p in came))[:None if self.every else 8]:
            p = next(p for p in came if p['agent'] == n)
            self.line('  ' + stamp(p['ts']), '. %s %s it' % (p['rec'], DOES[p['how']]), 'to', self.called(self.agent(n)) + ', from', self.source(p['record'], p['how']))


def ask(command, what, base=None, every=False, grow=True):
    """The answer to one question, as lines. The index takes in first what came since."""
    index, note = flow.Index(base).open(), None
    if grow:
        try:
            index.grow()
        except flow.Busy:
            note = 'The backup is at work: this reaches to %s only.' % stamp(index.one('select max(end) from agents'))
    t = Trace(index, every)
    if command == 'origin':
        text = t.text_of(what)
        those = [s for _, s in sentences(text) if len(words_of(s)) >= 4]
        if len(those) > 1 and not t.places(words_of(text)) or len(words_of(text)) > 60:
            t.line('§ %d sentences: the first that typed each. Ask for one with --origin "ITS WORDS"' % len(those))
            for s in those if every else those[:12]:
                p = t.typed(t.places(words_of(s)))
                t.line('  %s "%s"' % ('%s %s %s' % (stamp(p['ts']), p['rec'], 'the curator' if p['how'] == 'curator' else t.called(t.agent(p['agent']))) if p else 'typed by nobody', clip(s, 130)))
        else:
            t.origin(text)
    elif command == 'agent':
        t.whole_agent(what)
    else:
        getattr(t, command)(what)
    return t.out + ([note] if note else [])
