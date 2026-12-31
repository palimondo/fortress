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
import io
import json
import math
import os
import re
import subprocess

import conversation
import flow
import lenses
from conversation import text_of
from flow import HOW, JOINTS, LOADS, TOKEN, TYPED, ms, number, rec_of

END = re.compile(r'(?<=[.!?;])["\'*”)]*\s+|\n\s*\n|\n(?=\s*(?:[-*|#>]|\d+\.)\s)|(?<=\|) |\\n')
WIDTH = 170
NEAR = .5           # from this share of the words on, by weight, a text can be another wording
BESIDE = .1         # what it adds to the rank if all the words stand side by side as they did
COMMON = 4000       # passages that hold the same three words: too many to tell anything
DOES = dict(curator='the curator wrote', said='said', wrote='typed', old='replaced', sent='sent', returned='reported', ran='ran', told='was told', got='was sent', page='a page\'s comments showed')


def words_of(text):
    return [x.lower() for x in TOKEN.findall(text)]


def clip(text, size=WIDTH):
    text = ' '.join(text.split())
    return text if len(text) <= size else text[:size - 2].rstrip() + ' …'


def stamp(t):
    """A time as the workbench prints it."""
    return conversation.iso(t / 1000)[:16].replace('T', ' ') if t else '?'


def codes(*hows):
    return ','.join(str(JOINTS.index(x)) for x in hows)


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


def covers(part, line):
    """Whether the lines that came with a call hold this line: None if the part does not tell."""
    if not part:
        return True
    spans = [(int(a), int(b or a)) for a, b in re.findall(r'(?<![\w.])(\d+)(?:-(\d+))?(?![\w.])', part)] if not re.search(r'bytes|last|from|[FPRQ]-\d', part) else []
    if any(a <= line <= b for a, b in spans):
        return True if 'filtered' not in part else None
    return False if spans and '…' not in part else None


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

    @functools.lru_cache(4)
    def from_git(self, name):
        return lenses.git('show', name).stdout

    @functools.lru_cache(400)
    def raw(self, record):
        """The raw record behind a record of the index."""
        path, at, rec, agent = self.x.db.execute('select path, at, rec, r.agent from records r join files f on f.n = r.source where r.n = ?', (record,)).fetchone()
        needle = b'"uuid":"%s' % rec_of(rec).encode()
        if path.startswith('git:'):
            data = self.from_git(path[4:])
            return json.loads(data[at:data.find(b'\n', at)])
        there = path, at
        if not os.path.exists(path) or needle not in self.line_at(path, at):       # the backup cut the file anew since
            there = self.place_of(record)
        return json.loads(self.line_at(*there)) if there else {}

    def line_at(self, path, at):
        with open(path, 'rb') as f:
            f.seek(at)
            return f.readline()

    def place_of(self, record):
        """Where a record stands in the raw transcripts now: (file, the place of its line)."""
        rec, agent = self.x.db.execute('select rec, agent from records where n = ?', (record,)).fetchone()
        for path, in self.x.rows('select path from files where agent = ?', agent):
            at = lenses.find(path, b'"uuid":"%s' % rec_of(rec).encode()) if os.path.exists(path) else -1
            if at >= 0:
                return path, at

    def read(self, r):
        """What somebody wrote in a raw record: (how, text)."""
        return flow.Reader('coordinator' if flow.origin(r) or flow.origin(r.get('attachment') or {}) else 'worker', history=lambda: None).read(r)[0] if r else []

    def texts(self, record, how=None):
        """The texts of a record, all or those that went one way. How a brief or a clone's launch is meant, only its agent's reading tells."""
        return '\n\n'.join(t for h, t in self.read(self.raw(record)) if how in (None, h) or how in ('told', 'sent', 'got', 'page'))

    def came_in(self, r):
        """What a raw record brought into the context of its agent: (how, text)."""
        if r.get('type') == 'user':
            content = r['message'].get('content')
            for b in content if isinstance(content, list) else ():
                if isinstance(b, dict) and b.get('type') == 'tool_result':
                    yield 'came', flow.NUMBERS.sub('', text_of(b.get('content')))
            text = content if isinstance(content, str) else '\n\n'.join(b.get('text') or '' for b in content or [] if isinstance(b, dict) and b.get('type') == 'text')
            if text:
                yield {'human': 'curator', 'peer': 'got', 'task-notification': 'got'}.get(flow.origin(r), 'given' if r.get('isMeta') else 'told'), text
        elif r.get('type') == 'attachment':
            a = r['attachment']
            if a.get('type') == 'queued_command':
                yield 'forwarded' if a.get('forwardedIntent') else {'human': 'curator', 'peer': 'got', 'task-notification': 'got'}.get(flow.origin(a), 'told'), text_of(a.get('prompt'))
            elif a.get('filename') or a.get('type') in ('invoked_skills', 'instructions', 'nested_memory'):
                yield 'given', '\n\n'.join(text_of(x.get('content')) for x in r.get('rendered') or [] if isinstance(x, dict))

    def places(self, words):
        """Every record in which these words stand side by side, in order of time."""
        return self.standing(tuple(words)) if words else []

    @functools.lru_cache(500)
    def standing(self, words):
        return [dict(zip(('block', 'record', 'how', 'agent', 'rec', 'ts'), (b, r, HOW[h], a, rec_of(rec), ts))) for b, r, h, a, rec, ts in self.x.rows(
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
        record = self.x.one('select min(record) from places where block = ?', block)
        return record and next((p for p in flow.passages(self.texts(record)) if self.x.one('select n from blocks where hash = ?', flow.hash_of(flow.plain(p))) == block), None)

    def typed(self, places):
        """The first of these at which somebody wrote the words."""
        those = [p for p in places if p['how'] in TYPED and p['how'] != 'old']
        return next((p for p in those if p['how'] != 'ran'), those[0] if those else None)

    def brought_in(self, typed, words):
        """The commit by which the writer of these words brought them into a file; None if there is none."""
        hashes = [h for h, in self.x.rows('select hash from joints j join records r on r.n = j.record where agent = ? and how = ? and ts >= ? order by ts limit 40', typed['agent'], JOINTS.index('committed'), typed['ts'])]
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
        for share, rank, _, how, there in self.nearest(typed['agent'], typed['ts'], sentence, 1):
            if share >= .7 and rank >= share + BESIDE / 2 and words_of(there) != words:
                return there, 'inferred: %d %% alike, and the writer had them in hand' % (100 * share)
        return None

    # ---- files ----

    @functools.cached_property
    def git(self):
        return subprocess.Popen(['git', '-C', lenses.HERE, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    @functools.lru_cache(60)
    def blob(self, version):
        """The bytes of a version of a file, by its number; none if git has it not."""
        if not version:
            return b''
        self.git.stdin.write(b'%012x\n' % version)
        self.git.stdin.flush()
        head = self.git.stdout.readline().split()
        return self.git.stdout.read(int(head[2]) + 1)[:-1] if len(head) == 3 and head[2].isdigit() else b''

    def holds(self, version, words):
        """Whether a version of a file holds these words."""
        return self.where(version, tuple(words)) >= 0

    @functools.lru_cache(None)
    def where(self, version, words):
        """Where these words begin in a version of a file, in bytes; -1 if nowhere."""
        data, key = self.blob(version), max(words, key=self.weight).encode()       # the rarest one is looked for first, since the files are long
        low = data.lower() if data else b''
        at = low.find(key)
        while at >= 0:
            start = max(0, at - 12 * len(words) - 400)
            some = data[start:at + 12 * len(words) + 400].decode('utf-8', 'replace')
            found = spot(some, words)
            if found:
                return start + len(some[:found[0]].encode())
            at = low.find(key, at + 400)
        return -1

    def course(self, path, wordings):
        """What the commits did to a sentence in one file, in order of time: came in, changed, dropped. A sentence that is worded
        anew is followed under its new words. Gives (commit, time, what, the words before, the words after)."""
        known, out = [tuple(words_of(w)) for w in wordings], []
        for commit, ct, old, new in self.x.rows('select v.hash, c.ct, v.old, v.new from versions v join commits c on c.n = v.hash where v.path = ? order by c.ct', self.numbered(path)):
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

    def numbered(self, path):
        return self.x.one("select n from paths where file = ? and tree = ''", path)

    @functools.cached_property
    def landed(self):
        return set(lenses.git('rev-list', '--since=' + flow.SINCE, 'main').stdout.decode().split())

    def hashed(self, commit):
        return self.x.one('select hash from commits where n = ?', commit)

    def committers(self, commit):
        """The agents that made a commit, each with the record and how that is known. If no call of git shows it, a script made it:
        then it is the one who typed its title shortly before."""
        those = [(self.agent(a), r, json.loads(more or '{}').get('sure')) for a, r, more in self.x.rows('select agent, r.n, more from joints j join records r on r.n = j.record where hash = ? and how = ? order by ts', commit, JOINTS.index('committed'))]
        if those:
            return those
        at, title = self.x.db.execute('select at, subject from commits where n = ?', (commit,)).fetchone()
        near = [p for p in self.places(words_of(title)[:12]) if p['how'] in TYPED and -900 < p['ts'] / 1000 - at < 60] if len(words_of(title)) > 2 else []
        return [(self.agent(p['agent']), p['record'], 'by time: it typed the title') for p in near[-1:]]

    def by(self, commit):
        those = {}
        for a, _, sure in sorted(self.committers(commit), key=lambda x: bool(x[2])):
            those.setdefault(self.called(a), sure)
        return 'by ' + '; '.join(who + (' (inferred %s)' % sure if sure else '') for who, sure in list(those.items())[:2]) if those else 'by an unknown hand: no transcript shows the commit'

    # ---- one step up ----

    def targets(self, record):
        """What a record did with its text: the files that it wrote, and what else."""
        out = []
        for how, file, tree, who, h in self.x.rows('select how, file, tree, who, hash from joints j left join paths p on p.n = j.path where record = ? order by j.n', record):
            how = JOINTS[how]
            if how in ('wrote', 'named', 'published'):
                out.append(('into ' if how == 'wrote' else 'published ' if how == 'published' else 'in a program that names ') + (tree + ':' if tree else '') + file)
            elif how == 'committed':
                out.append('and commits ' + self.hashed(h)[:10])
            elif how in ('launched', 'sent'):
                out.append('to ' + (self.called(next(iter(self.by_name(who)), None)) if who and not who.startswith('wf_') else self.batches.get(who, 'the run ' + str(who))))
        return ', '.join(dict.fromkeys(out))

    def called_by(self, r, agent):
        """Of a tool's result, the call: (its record, its tool, what it was for)."""
        call = (r.get('sourceToolAssistantUUID') or r.get('parentUuid') or '')[:13]
        n = self.x.one('select n from records where rec = ? and agent = ?', number(call), agent) if call else None
        for b in ((self.raw(n).get('message') or {}).get('content') or []) if n else ():
            if isinstance(b, dict) and b.get('type') == 'tool_use':
                i = b.get('input') or {}
                return n, b.get('name'), clip(str(i.get('description') or i.get('file_path') or i.get('pattern') or i.get('url') or i.get('command') or ''), 90)
        return n, '', ''

    def moment(self, record):
        """The ID and the time of a record."""
        rec, ts = self.x.db.execute('select rec, ts from records where n = ?', (record,)).fetchone()
        return rec_of(rec), ts

    def told_by(self, a):
        """Who launched an agent, with the record: (agent, record, how sure)."""
        if a['launch']:
            return self.agent(a['parent']), a['launch'], None
        if a['kind'] == 'headless' and a['start']:     # no field names its launcher: the shell call that was running when it began
            for agent, n in self.x.rows('select agent, r.n from joints j join records r on r.n = j.record where how = ? and ts between ? and ? and agent != ? order by ts desc limit 1', JOINTS.index('started'), a['start'] - 900000, a['start'], a['n']):
                return self.agent(agent), n, 'inferred by time'
        return None, None, None

    def opened_by(self, agent, ts):
        """The curator's last message to the coordinator before a moment: its record."""
        return self.x.one('select r.n from records r where r.agent = ? and r.ts <= ? and exists (select 1 from places p where p.record = r.n and p.how = 0) order by r.ts desc limit 1', agent, ts)

    def line(self, *parts):
        self.out.append(' '.join(x for x in parts if x))

    def chain(self, a, ts=None):
        """The launches above an agent, up to the curator's message."""
        copied = set()
        later = [x for x in self.joints(a, 'told')[1:] if x['ts'] < ts][-1:] if ts and a['kind'] != 'coordinator' else ()
        for x in later:
            self.line('  ^', stamp(x['ts']), x['rec'], 'the last message sent to it before that:', '"%s"' % clip(self.texts(x['record']), 200))
        while a and a['kind'] != 'coordinator':
            above, record, sure = self.told_by(a)
            if not above:
                self.line('  ^ who launched it, no field says' + (', and no command of that moment shows' if a['kind'] == 'headless' else ''))
                return
            rec, at = self.moment(record)
            self.line('  ^', stamp(at), rec, 'launched by', self.called(above), '(%s)' % sure if sure else '')
            copied = {x['about'] for x in self.joints(a, 'forwarded')}
            a, ts = above, at
        his = a and self.opened_by(a['n'], ts)
        if his:
            rec, at = self.moment(his)
            gap = round((ts - at) / 60000)
            self.line('  ^', stamp(at), rec, 'the curator\'s last message before that, %s earlier (inferred by time%s):' % ('%d min' % gap if gap < 120 else '%.0f h' % (gap / 60), '; the harness copied it to the worker' if rec in copied else ''),
                      '"%s"' % clip(self.texts(his, 'curator'), 200))

    def span(self, a, since, until):
        """The raw records of an agent between two moments, read from its transcripts."""
        first, last = (self.x.db.execute('select source, at from records where agent = ? and ts >= ? and ts <= ? order by ts %s, n %s limit 1' % (x, x), (a['n'], since, until)).fetchone() for x in ('', 'desc'))
        files = self.x.rows('select n, path from files where agent = ? order by n', a['n'])
        files = [x for x in files if x[1].startswith('git:') or os.path.exists(x[1])]
        names = [n for n, _ in files]
        if not (first and first[0] in names and last[0] in names):
            first = last = None
        for n, path in files[names.index(first[0]):names.index(last[0]) + 1] if first and names.index(first[0]) <= names.index(last[0]) else files:
            f = io.BytesIO(self.from_git(path[4:])) if path.startswith('git:') else open(path, 'rb')
            f.seek(first[1] if first and n == first[0] else 0)
            for line in f:
                if b'"assistant"' in line[:400] and b'"tool_result"' not in line or b'"type":"user"' not in line and b'"type":"attachment"' not in line:
                    continue
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                if r.get('type') in ('user', 'attachment') and r.get('timestamp') and r.get('uuid') and since <= ms(r['timestamp']) < until:
                    yield r
                elif last and n == last[0] and r.get('timestamp') and ms(r['timestamp']) >= until:
                    break
            f.close()

    def nearest(self, agent, ts, sentence, much=3):
        """What an agent had in hand before a moment that is nearest to a sentence: (share, rank, (the raw record, its agent), how, the stretch)."""
        a, measure, best = self.agent(agent), self.likeness(sentence), []
        spans = [(a, self.opening(a, ts) if a['kind'] == 'coordinator' else 0, ts)]     # the coordinator lost what stood before its last compaction
        if a['kind'] == 'clone' and a['launch']:        # it began with all that the coordinator had
            above = self.agent(a['parent'])
            spans.insert(0, (above, self.opening(above, a['start']), a['start']))
        for b, since, until in spans:
            for r in self.span(b, since, until):
                for how, text in self.came_in(r):
                    share, rank, where = measure(text)
                    if share >= .3:
                        best.append((share, rank, (r, b['n']), how, text[slice(*where)]))
        out = []
        for x in sorted(best, key=lambda x: -x[1]):
            if x[4] not in [y[4] for y in out]:
                out.append(x)
            if len(out) == much:
                break
        return out

    def opening(self, a, ts):
        """When the context of the coordinator opened that it had at a moment."""
        return max((ms(p.start) for p in lenses.chronology(self.x.base) if p.of == a['name'] and ms(p.start) <= ts), default=0)

    # ---- where words come from, and where they went ----

    @functools.lru_cache(None)
    def homes(self, text, search=False):
        """The files that hold these words now or held them: those that a writer named, and, if asked, those of main."""
        paths, words = collections.Counter(), words_of(text)
        for p in self.places(words):
            if p['how'] in ('wrote', 'old', 'ran'):
                paths.update(f for f, in self.x.rows('select file from joints j join paths p on p.n = j.path where record = ? and how in (%s)' % codes('wrote', 'named'), p['record']))
        if search:      # the three neighbours that tell most, on one line
            n = max(range(max(1, len(words) - 2)), key=lambda n: sum(map(self.weight, words[n:n + 3])))
            for f in lenses.git('grep', '-l', '-I', '-i', '-E', '[^[:alnum:]]+'.join(re.escape(w) for w in words[n:n + 3]), 'main', '--', ':(top)').stdout.decode('utf-8', 'replace').split('\n'):
                if f and self.holds(self.head(f[5:]), words):
                    paths[f[5:]] += 1
        return [f for f in paths if self.x.one('select 1 from versions where path = ? limit 1', self.numbered(f))]

    def head(self, path):
        """The version of a file on main now."""
        return self.tree.get(path) or 0

    @functools.cached_property
    def tree(self):
        return {x.partition('\t')[2]: number(x.split()[2]) for x in lenses.git('ls-tree', '-r', '-z', '--full-tree', 'main').stdout.decode('utf-8', 'replace').split('\0') if x}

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
                        made[after] = 'inferred: the commit %s took those out and put these in' % self.hashed(commit)[:10]
            todo = [f for w in known for f in self.homes(w)]
            for path in list(done):         # the commit that dropped it may have put it somewhere else
                for commit, _, what, before, after in done[path]:
                    others = self.x.rows('select file, new from versions v join paths p on p.n = v.path where hash = ?', commit) if what != 'came in' else ()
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
            after = self.x.rows('select min(c.ct), v.hash, file from versions v join commits c on c.n = v.hash join paths p on p.n = v.path where file glob ? group by file order by 1', like) if len(those) > 1 else ()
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
                runs.setdefault(a['run'] or (a['kind'], stamp(a['start'])[:10]), []).append((p, a))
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
                yield p['ts'], '" %s %s %s' % (p['rec'], 'the curator wrote it' if p['how'] == 'curator' else DOES[p['how']] + ' by ' + self.called(a), self.targets(p['record']))

    def wording(self, text, before, made, commits, above):
        """One wording of a sentence: who typed it, from what, and what became of it."""
        places = self.places(words_of(text))
        typed = self.typed(places)
        first = places[0] if places else None
        self.line('§ %s "%s"' % (stamp((typed or first)['ts']) if places else 'no transcript holds these words:', clip(text, 300)))
        if first and (not typed or first['ts'] < typed['ts']):
            self.line('  seen first', stamp(first['ts']), first['rec'], self.called(self.agent(first['agent'])), DOES[first['how']])
        if typed:
            a = self.agent(typed['agent'])
            self.line('  typed by', 'the curator' if typed['how'] == 'curator' else self.called(a) + ',', typed['rec'], self.targets(typed['record']))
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
        after = lambda x: (x[1] * 1000, '%s %s %s %s%s, %s' % ({'came in': '+', 'dropped': '-', 'changed': '~'}[x[2]], self.hashed(x[0])[:10], {'came in': 'into', 'dropped': 'dropped from', 'changed': 'changed into this in'}[x[2]], x[5],
                                                                 '' if self.hashed(x[0]) in self.landed else ' (not on main)', self.by(x[0])))
        events = [after(x) for x in commits if words_of(text) == (words_of(x[3]) if x[2] == 'dropped' else words_of(x[4]))]
        others = list(self.taken(places, typed)) if typed else []
        events += [(ct * 1000, '. %s not taken over from %s into %s, the next of its kind, %s' % (self.hashed(h)[:10], last.split('/')[-1], file, self.by(h))) for ct, h, file, last in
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
            order = sorted(known, key=lambda w: next((p['ts'] for p in [self.typed(self.places(words_of(w)))] if p), math.inf))
            for w in order:
                self.wording(w, before, made, commits, above)
                before = w
        homes = [f for w in known for f in self.homes(w, w == text) if self.holds(self.head(f), words_of(w))]
        homes = sorted(set(homes), key=lambda f: ('process-engineering' in f or 'reviews/' in f, f))
        self.line('§ on main now, in one of these wordings:', ', '.join(homes[:5]) + (', and %d more' % (len(homes) - 5) if len(homes) > 5 else '') if homes else 'nowhere')

    def in_hand(self, a, typed, text):
        """What the writer had in hand that is nearest to what it wrote."""
        for share, _, there, how, words in self.nearest(a['n'], typed['ts'], text)[:3 if self.every else 1]:
            self.line('  < nearest in its hand:', self.held(there), '%d %% of the words by weight (inferred), from %s: "%s"' % (100 * share, self.source(*there, how), clip(words, 200)))

    def held(self, there):
        return '%s %s,' % (stamp(ms(there[0]['timestamp'])), there[0]['uuid'][:13])

    def source(self, r, agent, how):
        """Where a text that came in was from: a file, an agent, a tool."""
        if how == 'forwarded':
            return 'the curator\'s message %s, which the harness copied to it' % r['attachment']['forwardedIntent'].get('lineage', '')[:13]
        if how in ('told', 'curator', 'given'):
            return {'told': 'its brief', 'curator': 'the curator\'s message', 'given': 'the harness'}[how]
        n, tool, what = self.called_by(r, agent) if how == 'came' else (None, '', '')
        if how == 'got':
            who = self.x.one('select who from joints j join records r on r.n = j.record where rec = ? and agent = ? and how = ?', number(r['uuid']), agent, JOINTS.index('got'))
            return 'the report of ' + (self.called(next(iter(self.by_name(who)), None)) if who and not who.startswith('wf_') else self.batches.get(who, who or 'an agent'))
        files = [f for f, in self.x.rows('select distinct file from joints j join paths p on p.n = j.path where record = ? and how in (%s)' % codes(*LOADS), n)] if n else ()
        return ', '.join(files[:3]) + (' and %d more' % (len(files) - 3) if len(files) > 3 else '') if files else '%s: %s' % (tool, what) if tool else 'a tool'

    def readers(self, text, since):
        """Who read these words in a file: (time, record, agent, whether the lines that came are known to hold them). It follows from
        the version of the file and the lines that the call read. A file in another worktree has no version, and is left out."""
        words, out, seen = tuple(words_of(text)), [], set()
        for file in self.homes(text, True):
            for n, agent, ts, version, part in self.x.rows('select r.n, agent, ts, version, part from joints j join records r on r.n = j.record where path = ? and ts > ? and how in (%s) and version is not null order by ts' % codes(*LOADS), self.numbered(file), since):
                at = self.where(version, words)
                if at >= 0 and (agent, file) not in seen:
                    data = self.blob(version)
                    sure = covers(part, data.count(b'\n', 0, at) + 1)
                    if sure is not False:
                        seen.add((agent, file))
                        out.append((ts, n, agent, sure, file))
        return sorted(out)

    # ---- an agent, a run ----

    def brief(self, a):
        """The task of an agent, without the frame that the harness puts around it: (its record, the text)."""
        first = next(iter(self.joints(a, 'told')), None)
        text = self.texts(first['record'], 'told') if first else ''
        if a['kind'] == 'clone' and first:
            text = next((b['input'].get('prompt') or '' for b in self.raw(first['record'])['message']['content'] if isinstance(b, dict) and b.get('id') == a['use']), text)
        text = re.sub(r'^\[Workflow harness.*?follows:\s*|<fork-boilerplate>.*?</fork-boilerplate>|^\[Subagent.*?follows:\s*', '', text, flags=re.S)
        return first and first['rec'], text.strip()

    def joints(self, a, *hows):
        """The joints of an agent, of some kinds, in order of time."""
        return [dict(record=n, rec=rec_of(rec), ts=ts, how=JOINTS[how], file=file and (tree + ':' if tree else '') + file, version=version, part=part, who=who, hash=h, **json.loads(more or '{}'))
                for n, rec, ts, how, file, tree, version, part, who, h, more in self.x.rows(
                    'select r.n, rec, ts, how, file, tree, version, part, who, hash, more from records r join joints j on j.record = r.n left join paths p on p.n = j.path where agent = ? and how in (%s) order by ts, j.n' % codes(*hows), a['n'])]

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
            self.line('  and later', stamp(x['ts']), x['rec'], 'from ' + self.called(next(iter(self.by_name(x['who'])), None)) if x['who'] and x['who'] != 'main' else '', '"%s"' % clip(self.texts(x['record']), 120))
        if len(later) > 4 and not self.every:
            self.line('  and %d more messages: --all' % (len(later) - 4))
        copied = self.joints(a, 'forwarded')
        if copied:
            self.line('  and %d messages of the curator\'s that the harness copied to it, the last ones' % len(copied), ', '.join(x['about'] for x in copied[-3:]))
        files = collections.OrderedDict()
        for x in self.joints(a, *LOADS):
            files.setdefault(x['file'], [x['ts'], [], x['version']])[1].append(x['part'] or 'whole')
        self.line('§ in hand: %d files' % len(files) + (', and all that the coordinator had: --hand ' + self.moment(a['launch'])[0] if a['kind'] == 'clone' and a['launch'] else ''))
        some = list(files.items())
        for file, (ts, parts, version) in some if self.every else some[:12]:
            self.line('  ', stamp(ts), file, '@%012x' % version if version else '', clip(' | '.join(dict.fromkeys(parts)), 100))
        if len(some) > 12 and not self.every:
            self.line('   and %d more: --all' % (len(some) - 12))
        for x in self.joints(a, 'fetched'):
            self.line('  ', stamp(x['ts']), x['rec'], 'the web:', x.get('url', '')[:120])
        for x in self.joints(a, 'got'):
            self.line('  ', stamp(x['ts']), x['rec'], 'the report of', self.called(next(iter(self.by_name(x['who'] or '?')), None)))
        self.line('§ wrote')
        wrote = collections.Counter(x['file'] + (' (named in a program)' if x['how'] == 'named' else '') for x in self.joints(a, 'wrote', 'named'))
        shown = sorted(wrote.items(), key=lambda x: bool(re.search(r'^/|(^|:)tmp/|\.\./', x[0])))
        for file, n in shown if self.every else shown[:10]:
            self.line('  ', file, 'x%d' % n if n > 1 else '')
        if len(shown) > 10 and not self.every:
            self.line('   and %d more: --all' % (len(shown) - 10))
        for x in self.joints(a, 'committed'):
            self.line('   commit', self.hashed(x['hash'])[:10], stamp(x['ts']), clip(self.x.one('select subject from commits where n = ?', x['hash']) or '', 110), '(inferred %s)' % x['sure'] if x.get('sure') else '')
        passed = collections.OrderedDict()
        for x in self.joints(a, 'launched', 'sent', 'published'):
            passed.setdefault((x['how'], x['who'] or x['file'] or ''), []).append(x)
        for (how, what), those in passed.items():
            b = next(iter(self.by_name(what)), None) if how != 'published' and not what.startswith('wf_') else None
            self.line('  ', how, those[0]['rec'], 'to the coordinator' if what == 'main' else self.called(b) if b else what, 'x%d' % len(those) if len(those) > 1 else '', those[0].get('url', ''))
        self.reported(a)
        self.went_on(a)

    def reported(self, a):
        for x in self.joints(a, 'returned')[-1:]:
            self.line('§ reported %s %s: "%s"' % (stamp(x['ts']), x['rec'], clip(self.texts(x['record'], 'returned') or self.texts(x['record'], 'said'), 260)))
        for agent, rec, ts, who in self.x.rows('select agent, rec, ts, who from joints j join records r on r.n = j.record where how = ? and who in (?, ?) order by ts', JOINTS.index('got'), a['name'], a['run'] or a['name'])[-2:]:
            self.line('  >', stamp(ts), rec_of(rec), 'received by', self.called(self.agent(agent)), '' if who == a['name'] else 'with the result of its run')

    def whole_run(self, name, those):
        self.line('§ run', name, self.batches.get(name, ''), '%d agents, %s to %s' % (len(those), stamp(those[0]['start']), stamp(max(a['end'] or '' for a in those))))
        self.chain(those[0])
        for a in those:
            commits = [self.hashed(x['hash'])[:10] for x in self.joints(a, 'committed')]
            back = self.joints(a, 'returned')
            self.line('  ', stamp(a['start']), a['name'], a['label'] or a['phase'] or '', 'reported ' + back[-1]['rec'] if back else 'no report', 'commits ' + ' '.join(dict.fromkeys(commits[-4:])) if commits else '')
        for agent, rec, ts in self.x.rows('select agent, rec, ts from joints j join records r on r.n = j.record where how = ? and who = ? order by ts', JOINTS.index('got'), name):
            self.line('  >', stamp(ts), rec_of(rec), 'the result reached', self.called(self.agent(agent)))

    def went_on(self, a, record=None):
        """Which sentences of an agent stand later in what others wrote: equal words, so a link that nobody recorded."""
        rows = self.x.rows('select n, ts from records where n = ?', record) if record else self.x.rows(
            "select r.n, r.ts from records r join joints j on j.record = r.n left join paths p on p.n = j.path where agent = ? and how in (%s) "
            "order by how != ?, file is null or file like '/%%' or file like 'tmp/%%', ts desc limit 60" % codes('returned', 'wrote', 'named', 'sent'), a['n'], JOINTS.index('returned'))
        tried, found, much = set(), collections.OrderedDict(), 2000 if self.every else 150
        for n, ts in dict.fromkeys(rows):
            for how, text in self.read(self.raw(n)):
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
            self.line('  >', stamp(p['ts']), p['rec'], ('the coordinator told the curator' if how == 'said' and b['kind'] == 'coordinator' else DOES[how] + ' by ' + self.called(b)) + ',', '%d of them,' % len({s for _, s in those}), self.targets(p['record']), '"%s"' % clip(s, 120))

    # ---- a file, a commit ----

    def commit(self, digits):
        """A commit by the first digits of its hash: (its number, its hash, its time, its title)."""
        return self.x.db.execute('select n, hash, ct, subject from commits where hash >= ? and hash < ?', (digits, digits + 'g')).fetchone() if re.fullmatch(r'[0-9a-f]{7,40}', digits) else None

    def touched(self, what):
        """--touched: who wrote a file or a commit, and who read it afterwards."""
        commit = self.commit(what)
        if commit:
            n, h, ct, subject = commit
            self.line('§ commit', h[:10], stamp(ct * 1000), clip(subject, 160))
            self.line('  ' + self.by(n))
            for a, record, _ in self.committers(n)[:1]:
                self.line('  in its record', self.moment(record)[0])
                self.chain(a, self.moment(record)[1])
            files = self.x.rows('select path, file, new from versions v join paths p on p.n = v.path where hash = ?', n)
            self.line('§ its %d files, and who read this version of them' % len(files))
            for path, file, new in files if self.every else files[:12]:
                those = self.x.rows('select distinct agent from joints j join records r on r.n = j.record where path = ? and version = ? and how in (%s)' % codes(*LOADS), path, new)
                self.line('  ', file, '%d agents' % len(those) + (': ' + '; '.join(self.called(self.agent(n)) for n, in those[:2]) if those else ''))
            if len(files) > 12 and not self.every:
                self.line('   and %d more: --all' % (len(files) - 12))
            return
        path = in_tree(what)
        history = self.x.rows('select v.hash, ct, subject, new from versions v join commits c on c.n = v.hash where path = ? order by ct', self.numbered(path))
        some = lambda *hows: self.x.rows('select agent, rec, ts, how, part from joints j join records r on r.n = j.record join paths p on p.n = j.path where file = ? and how in (%s) order by ts' % codes(*hows), path)
        wrote, read = some('wrote', 'named', 'published'), some(*LOADS)
        if not (history or wrote or read):
            raise SystemExit('workbench.py: no transcript and no commit names ' + path)
        self.line('§ %s: %d commits, %d agents wrote it, %d had some of it in hand' % (path, len(history), len({x[0] for x in wrote}), len({x[0] for x in read})))
        self.line('§ written')
        for h, ct, subject, new in history if self.every else history[:1] + history[1:][-7:]:
            self.line('  ', stamp(ct * 1000), self.hashed(h)[:10], '' if new else 'DELETED', self.by(h) + ':', clip(subject, 90))
        named = {a['n'] for h, *_ in history for a, _, _ in self.committers(h)}
        others = list(dict.fromkeys(x[0] for x in wrote if x[0] not in named))
        for n in others if self.every else others[-4:]:
            rec, ts, how = next(x[1:4] for x in wrote if x[0] == n)
            self.line('  ', stamp(ts), rec_of(rec), {'wrote': 'written', 'named': 'named in a program', 'published': 'published'}[JOINTS[how]] + ' by', self.called(self.agent(n)) + ', which committed nothing of it')
        last, after = history[-1][1] * 1000 if history else wrote[-1][2] if wrote else 0, collections.OrderedDict()
        for agent, rec, ts, how, part in read:
            if ts > last:
                after.setdefault(agent, []).append((rec, ts, how, part))
        self.line('§ read since its last change: by %d agents' % len(after))
        for agent, those in list(after.items())[:None if self.every else 8]:
            rec, ts, how, part = those[0]
            self.line('  ', stamp(ts), rec_of(rec), JOINTS[how] + ' by', self.called(self.agent(agent)) + ',', clip(part or 'whole', 60), 'x%d' % len(those) if len(those) > 1 else '')
        if len(after) > 8 and not self.every:
            self.line('   and %d more: --all' % (len(after) - 8))

    # ---- one step up or down ----

    def record(self, one):
        """The number of the record of an ID, eight digits or twelve: the one of its own agent, not the copy at the head of a clone's transcript."""
        digits = one.replace('-', '')
        first, last = (int(digits.ljust(12, x), 16) for x in '0f')
        return self.x.one("select r.n from records r join agents a on a.n = r.agent where rec between ? and ? order by a.kind != 'coordinator', r.n", first, last)

    def shown(self, record, much):
        """The head of an answer on one record; gives how its text went, its agent and its time."""
        rec, ts = self.moment(record)
        a = self.agent(self.x.one('select agent from records where n = ?', record))
        r = self.raw(record)
        texts = self.read(r) or [(None, ' '.join(clip(json.dumps(b.get('input'), ensure_ascii=False), much) for b in (r.get('message') or {}).get('content') or [] if isinstance(b, dict) and b.get('input')))]
        how = 'curator' if a['kind'] == 'coordinator' and any(h == 'curator' for h, _ in texts) else texts[0][0]
        self.line('§ %s %s, %s: "%s"' % (rec, stamp(ts), 'the curator' if how == 'curator' else self.called(a) + ' ' + DOES.get(how, 'called a tool'), clip(texts[0][1], much)))
        return how, a, ts

    def named(self, what):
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
        one = what.partition('.')[0]
        if re.fullmatch(r'[0-9a-f]{8}(-[0-9a-f]{4})?', one) and self.record(one):
            record = self.record(one)
            how, a, ts = self.shown(record, 260)
            if how == 'curator':
                return self.line('  the top of the chain')
            self.line('  ', self.targets(record))
            return self.chain(a, ts)
        if self.by_name(what):
            a = self.by_name(what)[0]
            self.line('§', self.called(a))
            return self.chain(a)
        if self.commit(what):
            n, h, _, subject = self.commit(what)
            self.line('§ commit', h[:10], clip(subject), self.by(n))
            for a, record, _ in self.committers(n)[:1]:
                rec, ts = self.moment(record)
                self.line('  ^ in its record', rec)
                self.chain(a, ts)
            return
        if self.x.one('select 1 from paths where file = ?', in_tree(what)):
            return self.touched(what)
        text, seen = self.named(what), set()
        if len(words_of(text)) < 3:
            raise SystemExit('workbench.py: give at least three words, an ID, an agent, a commit or a file that the index has')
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
            self.line('  ^', stamp(typed['ts']), typed['rec'], 'first typed by', 'the curator' if typed['how'] == 'curator' else self.called(a), self.targets(typed['record']))
            if typed['how'] == 'curator':
                return
            near = [x for x in self.nearest(a['n'], typed['ts'], text) if x[0] >= NEAR + .05]
            if not near:
                self.line('  ^ nothing that it had in hand comes near. Who sent it:')
                return self.chain(a, typed['ts'])
            share, _, there, how, words = near[0]
            whole = next((t for h, t in self.came_in(there[0]) if h == how and words in t), words)
            m, measure = whole.find(words), self.likeness(text)
            text = max((x for at, x in sentences(whole) if at < m + len(words) and at + len(x) > m), key=lambda x: measure(x)[1], default=words)
            self.line('  < nearest in its hand:', self.held(there), '%d %% of the words by weight (inferred), from %s: "%s"' % (100 * share, self.source(*there, how), clip(text, 260)))
            if not 3 <= len(words_of(text)) <= 100:
                return self.chain(a, typed['ts'])

    def down(self, what):
        """--down: from a thing to those who received it."""
        one = what.partition('.')[0]
        if re.fullmatch(r'[0-9a-f]{8}(-[0-9a-f]{4})?', one) and self.record(one):
            record = self.record(one)
            how, a, ts = self.shown(record, 200)
            if how == 'curator':
                until = self.x.one('select min(r.ts) from records r where r.agent = ? and r.ts > ? and exists (select 1 from places p where p.record = r.n and p.how = 0)', a['n'], ts) or math.inf
                those = [x for x in self.joints(a, 'launched', 'sent', 'wrote', 'committed', 'published') if ts < x['ts'] < until]
                self.line('  what the coordinator did before the next message (inferred by time): %d things' % len(those))
                for x in those if self.every else those[:14]:
                    who = x['who'] or ''
                    self.line('  >', stamp(x['ts']), x['rec'], x['how'], x['file'] or (self.hashed(x['hash'])[:10] if x['hash'] else '%s %s' % (who, self.batches.get(who, '')) if who.startswith('wf_') else self.called(next(iter(self.by_name(who or '?')), None))))
                return
            own = [x for x in self.joints(a, 'launched', 'sent', 'wrote', 'named', 'published', 'returned') if x['record'] == record]
            for x in own:
                for b in self.by_name(x['who'])[:6] if x['who'] else ():
                    self.line('  >', 'reached', self.called(b), stamp(b['start']))
                if x['file']:
                    read = self.x.rows('select distinct agent from joints j join records r on r.n = j.record join paths p on p.n = j.path where file = ? and ts > ? and agent != ? and how in (%s) order by ts' % codes(*LOADS), x['file'].rpartition(':')[2], ts, a['n'])
                    self.line('  >', x['file'], 'was read later by %d agents' % len(read) + (': ' + '; '.join(self.called(self.agent(y)) for y, in read[:3]) if read else ''))
            if any(x['how'] == 'returned' for x in own):
                self.reported(a)
            return self.went_on(a, record)
        if self.by_name(what):
            a = self.by_name(what)[0]
            self.line('§', self.called(a) if not what.startswith('wf_') else 'run %s %s' % (what, self.batches.get(what, '')))
            self.reported(a)
            return self.went_on(a) if not what.startswith('wf_') else None
        if self.commit(what) or self.x.one('select 1 from paths where file = ?', in_tree(what)):
            return self.touched(what)
        text = self.named(what)
        places = self.places(words_of(text))
        typed = self.typed(places)
        if not typed:
            return self.line('§ nobody typed "%s"' % clip(text))
        self.line('§ "%s", typed %s by %s' % (clip(text, 200), stamp(typed['ts']), 'the curator' if typed['how'] == 'curator' else self.called(self.agent(typed['agent']))))
        for ts, line in sorted([*self.told(places), *self.taken(places, typed)])[:None if self.every else 20]:
            self.line('  ' + stamp(ts), line)
        read = [x for x in self.readers(text, typed['ts']) if x[2] != typed['agent']]
        self.line('§ read in a file since by %d agents' % len({x[2] for x in read}))
        for ts, record, agent, sure, file in read if self.every else read[:8]:
            self.line('  ' + stamp(ts), '.', self.moment(record)[0], self.called(self.agent(agent)) + ', in', file, '' if sure else '(inferred: it read this file, and which lines came is not known)')
        if len(read) > 8 and not self.every:
            self.line('  and %d more: --all' % (len(read) - 8))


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
        text = t.named(what)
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
