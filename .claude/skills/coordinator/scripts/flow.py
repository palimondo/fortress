#!/usr/bin/env python3
"""flow.py: the index of what passed from hand to hand, from the curator over the coordinator to the workers and back, and of every
passage that one of them wrote. It is a cache, as the conversation is: made from the raw transcripts and git alone, on this
machine alone, never in the backup. trace_flow.py asks it; its commands are workbench.py's: --origin, --agent, --touched, --up
and --down.

  flow.py --build        everything anew, from all transcripts, as in a new container or after a change of this file: some minutes,
                         so run it in the background. The index that stands answers until it ends
  flow.py --grow [held]  what the transcripts and git got since: about a second. Each question does this first. held: the caller
                         holds the backup's lock
  flow.py --state        up to when it reaches, and what fills it

THE TABLES, in workbench/.index/flow.db. Everything that repeats is a number: an agent, a path, a commit, a record of a transcript by
its first twelve digits, a file's version by the same of its hash, a time in milliseconds.

  agents    each worker, clone, run's agent, headless session and coordinator: its names, its model, the record that launched it, and
            what the reading of its transcript has to know to go on
  records   where a record of a transcript stands: agent, rec, ts, and the file with the place in it. Only those that something below
            names
  joints    a moment at which something passed on (JOINTS), in a record:
              told       the agent was given its task, or a later message (who)
              forwarded  the harness copied a message of the curator's to it, as it does since 22 December 2026
              launched   it started an agent or a run (who), and saw its ID
              got        a report or a result reached it, from who
              sent       it wrote a message to who
              returned   its last word: a report, a structured result, or the text that ended its turn
              wrote      a file (path), by a tool or by the shell; named: a program inside the command names it and writes something
              committed  a commit
              published  a page or a file for the curator
              read, loaded, given, searched      a file's text came to it, as in the lens "files": path, version, part (the lines, or the
                         entries of the record). A file that no commit has is left out, unless another agent wrote it
              fetched    a web page, or the words of a web search
              started    it ran a command that can start a headless session. The session itself names nobody
            more holds what is rare. "sure" there says how a link was inferred that no field records; without it, it is recorded
  words     the full-text index of the passages that somebody wrote: messages, files, commands, briefs, reports. A passage ends at an
            empty line. Its words stand without marks, breaks and capitals, so a sentence is found whatever quotes or stars it got on
            its way. Each passage is there once: blocks has its number, and places all records in which it stands, and how (HOW)
  commits, versions      the commits of all branches since August 2026, with the versions of each file

What tools printed is not in it: who read a sentence follows from the files that hold it and the lines that were read, and the
nearest text that a writer had in hand is looked up in the writer's transcript. The texts themselves stay in the transcripts.
"""
import collections
import fcntl
import functools
import glob
import hashlib
import itertools
import json
import multiprocessing
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import conversation  # noqa: E402
import lenses  # noqa: E402
import touched  # noqa: E402
from conversation import iso, origin, seconds, text_of  # noqa: E402
from rows import short_id  # noqa: E402

BACKUP = '/home/user/fortress-transcripts-blinded'
SINCE = '2026-08-01'        # the revival began on 18 August
# Which way a passage went: his message; a text; into a file or a program; what an edit replaced; a brief, a script or a message; a report; a
# command that carries a text, and of which the reader of the shell sees no file that it writes; and as it arrived: a brief, a report, the comments of a page.
HOW = ('curator', 'said', 'wrote', 'old', 'sent', 'returned', 'ran', 'told', 'got', 'page')
TYPED = HOW[:7]
JOINTS = ('told', 'forwarded', 'launched', 'got', 'sent', 'returned', 'wrote', 'named', 'committed', 'published', 'read', 'loaded', 'given', 'searched', 'fetched', 'started')
LOADS = ('read', 'loaded', 'given', 'searched')
LAUNCH = ('Agent', 'Task', 'Workflow')
TOKEN = re.compile(r'[^\W_]+')
COMMIT = re.compile(r'^\s*\[[^\]\n]*?\b([0-9a-f]{7,40})\] (.*)', re.M)
NUMBERS = re.compile(r'^ *\d+\t', re.M)      # the numbers that the Read tool and cat -n put before each line
HEX = re.compile(r'(?<![\w-])[0-9a-f]{7,40}(?![\w-])')
COMMITS = re.compile(r'\bgit\b[^\n;&|]*\s(?:commit|merge|cherry-pick|revert|am|rebase)\b')
HEADLESS = re.compile(r'\bclaude\b[^\n]* (?:-p|--print)\b|skill-writer|annotate|new_talk|inventory|run[\w-]*\.(?:sh|py)')
CARRIES = re.compile(r'<<|>|\btee\b|\s-c\b')
WRITES = re.compile(r'''\bwrite(?:_text|_bytes|lines|FileSync)?\(|['"][wa]b?['"]|\bdump\(|\.save\(|to_csv|inplace''')
SCHEMA = '''
create table agents(n integer primary key, name text, folder text, kind text, run text, label text, phase text, model text, effort text, use text, parent int, launch int, start int, end int,
  state text, unique(folder, name));
create table files(n integer primary key, path text unique, agent int, read int);
create table records(n integer primary key, agent int, rec int, ts int, source int, at int);
create index records_rec on records(rec);
create index records_agent on records(agent, ts);
create table paths(n integer primary key, file text, tree text, unique(file, tree));
create table joints(n integer primary key, record int, how int, path int, version int, part text, who text, hash int, more text);
create index joints_record on joints(record);
create index joints_path on joints(path) where path is not null;
create index joints_who on joints(who) where who is not null;
create index joints_hash on joints(hash) where hash is not null;
create table blocks(hash integer primary key, n int);
create table places(block int, record int, how int, primary key(block, record, how)) without rowid;
create index places_his on places(record) where how = 0;
create virtual table words using fts5(t, content='', columnsize=0, detail=full);
create table commits(n integer primary key, hash text unique, ct int, at int, subject text);
create index commits_at on commits(at);
create table versions(path int, hash int, old int, new int);
create index versions_path on versions(path);
create index versions_hash on versions(hash);
create table facts(name text primary key, value text);
'''


# ---- numbers in place of what repeats ----

def number(digits):
    """The first twelve digits of an ID or a hash as a number; None of nothing."""
    return int(digits.replace('-', '')[:12], 16) if digits else None


def rec_of(n):
    n = '%012x' % n
    return n[:8] + '-' + n[8:]


def ms(ts):
    return round(seconds(ts) * 1000)


# ---- one transcript ----

def strings(x):
    """Every text inside a value, in its order."""
    if isinstance(x, str):
        yield x
    else:
        for y in x.values() if isinstance(x, dict) else x if isinstance(x, list) else ():
            yield from strings(y)


def passages(text):
    """A text in passages, each up to an empty line. An escaped line break inside a program counts as one."""
    return (x for x in re.split(r'\n[ \t]*\n', text.replace('\\n', '\n')) if x.strip())


def plain(passage):
    """The words of a passage alone, as they are indexed."""
    return ' '.join(TOKEN.findall(passage.lower()))


def hash_of(words):
    return int.from_bytes(hashlib.blake2b(words.encode('utf-8', 'replace'), digest_size=8).digest(), 'big', signed=True)


class Reader:
    """Reads the records of one agent in their order. read(record, place) gives the texts of it that somebody wrote, as (how, text),
    and the joints that are complete with it. A joint belongs to the record that did it, which can stand further up: it has its id,
    its time and its place. state holds what has to be known of the records before; it goes to disk and back as JSON."""

    def __init__(self, kind, use=None, state=None, history=None):
        self.kind, self.use, self.history = kind, use, history
        self.state = state or dict(calls={}, begun=False)

    def read(self, r, place=None):
        self.texts, self.joints = [], []
        self.own = dict(id=short_id(r['uuid']), ts=r['timestamp'], at=place)
        if r['type'] == 'assistant' and isinstance(r.get('message'), dict) and r['message'].get('model') != '<synthetic>':
            self.answer(r)
        elif r['type'] == 'user':
            self.user(r)
        elif r['type'] == 'attachment':
            a = r['attachment']
            if a.get('type') == 'queued_command':
                self.message(a, text_of(a.get('prompt')))
            elif a.get('filename') and a.get('type') != 'compact_file_reference':
                self.joint('given', **self.place(a['filename']))
        return self.texts, self.joints

    def text(self, how, text):
        if text and text.strip():
            self.texts.append((how, text))

    def joint(self, how, own=None, **more):
        self.joints.append(dict(own or self.own, how=how, **{x: y for x, y in more.items() if y not in (None, '', [])}))

    def place(self, path):
        """A file by its path in the repository, and its worktree if that is another one."""
        path = touched.relative(path)
        other = re.match(r'/home/user/(fortress-[\w.-]+)/(.+)', path)
        return dict(file=other.group(2), tree=other.group(1)) if other else dict(file=path)

    def answer(self, r):
        m = r['message']
        for b in m.get('content') or []:
            if b.get('type') == 'text':
                self.text('said', b['text'])
                if m.get('stop_reason') in lenses.ENDS and b['text'].strip():
                    self.joint('returned')
            elif b.get('type') == 'tool_use':
                name, i = (b.get('name') or '?').split('__')[-1], b.get('input') or {}
                if b.get('id') == self.use:     # a clone's transcript opens with the call that launched it
                    self.begin(i.get('prompt') or '')
                    continue
                call = dict(self.own, tool=name, input=i)
                if (r.get('cwd') or '').rstrip('/') + '/' != touched.ROOT and r.get('cwd'):
                    call['here'] = r['cwd'].rstrip('/') + '/'
                how = 'sent' if name in LAUNCH + ('SendMessage',) else 'returned' if name in lenses.REPORTS else 'wrote' if name in ('Write', 'NotebookEdit', 'Artifact') else None
                if name == 'Edit':
                    self.text('wrote', i.get('new_string'))
                    self.text('old', i.get('old_string'))
                elif name == 'Bash':
                    call['does'] = self.does(call)
                    if HEADLESS.search(i.get('command') or ''):
                        self.joint('started')
                    if call['does'] or CARRIES.search(re.sub(r'\d?>+\s*(/dev/null|&\d)', '', i.get('command') or '')):        # a search or a test run carries no text on
                        self.text('wrote' if call['does'] else 'ran', i.get('command'))
                elif how:
                    self.text(how, '\n\n'.join(strings(i)))
                if name in ('Write', 'Edit'):
                    call['input'] = dict(file_path=i.get('file_path'))
                self.state['calls'][b.get('id')] = call

    def does(self, call):
        """What a command writes, as joints: files, those that its program names, and whether it commits."""
        out, command = [], call['input'].get('command') or ''
        try:
            things = touched.touches(call)[0]
        except (ValueError, IndexError, RecursionError):
            things = []
        for x in things:
            if x['how'] == 'written' or x['how'] == 'named' and WRITES.search(command):
                for path in lenses.places_of(dict(x, range=x.get('range') or ''), call, self.history()) if x['path'] == 'FACTS or POSITIONS' else [x['path']]:
                    if not re.match(r'/dev/|&|$', path) and '$' not in path:
                        out.append(dict(how='wrote' if x['how'] == 'written' else 'named', **self.place(path)))
            elif x['how'] == 'committed':
                out.append(dict(how='committed'))
        if COMMITS.search(command) and not any(x['how'] == 'committed' for x in out):
            out.append(dict(how='committed'))
        return [x for n, x in enumerate(out) if x not in out[:n]]

    def begin(self, text, who=None):
        self.state['begun'] = True
        self.text('told', text)
        self.joint('told', who=who)

    def user(self, r):
        content = r['message'].get('content')
        for b in content if isinstance(content, list) else ():
            if isinstance(b, dict) and b.get('type') == 'tool_result':
                self.result(b, r)
        text = '\n\n'.join(b.get('text') or '' for b in content if isinstance(b, dict) and b.get('type') == 'text') if isinstance(content, list) else content or ''
        if not text.strip():
            return
        if origin(r) in ('human', 'peer', 'task-notification'):
            self.message(r, text)
        elif self.kind != 'coordinator' and not self.state['begun'] and not r.get('isMeta'):
            self.begin(text)

    def message(self, r, text):
        """A message that somebody sent: the curator, another agent, or the harness with what a run gave back."""
        whose = 'task-notification' if text.startswith('<task-notification') else origin(r)
        if r.get('forwardedIntent'):        # the harness lays the curator's last messages before a new worker's task
            self.joint('forwarded', about=short_id(r['forwardedIntent'].get('lineage') or ''))
        elif whose == 'human' and self.kind == 'coordinator':
            self.text('curator', text)
        elif whose == 'peer':
            self.text('got', text)
            self.joint('got' if self.kind == 'coordinator' or r['origin'].get('handback') else 'told', who=r['origin'].get('from') or (re.search(r'<agent-message from="([^"]+)"', text) or [None, None])[1])
        elif whose == 'task-notification':
            use, task = (re.search(r'<%s>([^<]+)<' % x, text) for x in ('tool-use-id', 'task-id'))
            if '<result>' in text or use and '<status>completed' in text:
                self.text('got', text)
                self.joint('got', use=use and use.group(1), task=task and task.group(1))
        else:
            self.text('told', text)
            self.joint('told')

    def result(self, b, r):
        """What a call gave back, and with it what the call did."""
        call, text, more = self.state['calls'].pop(b.get('tool_use_id'), None), text_of(b.get('content')), r.get('toolUseResult')
        more = more if isinstance(more, dict) else {}
        tool = call['tool'] if call else ''
        self.text('page', text) if tool == 'ArtifactComments' else self.text('got', text) if tool in LAUNCH and more.get('status') == 'completed' else None
        if not call:
            return
        own = {x: call[x] for x in ('id', 'ts', 'at')}
        for x in call.get('does') or ():
            if x['how'] != 'committed':
                self.joint(own=own, **x)
            else:       # the hash that git printed; else the pass looks for a commit of that moment
                hashes = dict(COMMIT.findall(text))
                for h, title in hashes.items():
                    self.joint('committed', own, commit=h, title=title)
                if not hashes and not b.get('is_error'):
                    self.joint('committed', own, until=self.own['ts'], command=call['input'].get('command'), printed=sorted(set(HEX.findall(text)))[:40])
        if b.get('is_error'):
            return
        if tool in LAUNCH:
            who, state = more.get('runId') or more.get('agentId'), more.get('status')
            if who:
                self.joint('launched', own, who=who, use=b.get('tool_use_id'), task=more.get('taskId') if more.get('runId') else None)
                if state == 'completed':
                    self.joint('got', who=who)
        elif tool == 'SendMessage':
            self.joint('sent', own, who=call['input'].get('to'))
        elif tool in lenses.REPORTS:
            self.joint('returned', own)
        elif tool in ('Write', 'Edit', 'NotebookEdit'):
            self.joint('wrote', own, **self.place(call['input'].get('file_path') or call['input'].get('notebook_path') or ''))
        elif tool in ('Artifact', 'SendUserFile'):
            url = re.search(r'https://claude\.ai/\S*?artifact/[\w-]+', text)
            path = call['input'].get('file_path') or next((x for x in strings(call['input']) if x.startswith('/')), None)
            if path:
                self.joint('published', own, **self.place(path), url=url and url.group(0))
        elif tool in ('WebFetch', 'WebSearch'):
            self.joint('fetched', own, url=call['input'].get('url') or call['input'].get('query'))
        else:
            self.loads(call, b, text, more)

    def loads(self, call, b, text, more):
        """The files whose text came with a result, as the lens "files" finds them, a little shorter."""
        call.update(touched.brought(text, more), size=lenses.chars(b.get('content')))
        if len(text) < 300000 and re.search(r'grep|\brg |facts-extract', call['tool'].lower() + str(call['input'].get('command') or '')):
            call['text'] = text
        try:
            found = lenses.loads(call, self.history())
        except (ValueError, IndexError, KeyError, RecursionError):      # a command that the reader of the shell cannot take apart
            found = []
        for x in found:
            part = re.sub(r'\b(\d+)-\1\b', r'\1', ' '.join(x.get('entries') or x.get('entries_cut') or ()) or x.get('part') or '')
            self.joint(x['how'], {y: call[y] for y in ('id', 'ts', 'at')}, file=x['file'], tree=x.get('tree') if x.get('tree') != 'fortress' else None, version=x.get('version'),
                       part=part if len(part) <= 80 else part[:80].rpartition(' ')[0] + ' …')


def lines_from(path, at):
    """The whole lines of a file from a place on, each with its place."""
    with open(path, 'rb') as f:
        f.seek(at)
        for line in f:
            if not line.endswith(b'\n'):
                return
            yield at, line
            at += len(line)


def digest(job, history, sent=None):
    """What the files of one agent say from the given places on: its records with their passages, its joints, its new state. sent: the
    passages whose words went out already, which are not sent again."""
    agent, seen = job['agent'], job['seen']
    reader, records, joints = Reader(agent['kind'], agent['use'], agent['state'], history), [], []
    reached = {}
    for path, start in job['files']:
        reached[path] = start
        for at, line in lines_from(path, start):
            reached[path] = at + len(line)
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if not (isinstance(r, dict) and r.get('uuid') and r.get('timestamp') and r.get('type') in ('user', 'assistant', 'attachment')) or r['uuid'][:13] in seen:
                continue
            if agent['kind'] == 'coordinator' and (r.get('isSidechain') or conversation.is_headless(r)):
                continue
            seen.add(r['uuid'][:13])
            texts, found = reader.read(r, [path, at])
            now = ms(r['timestamp'])
            if not (r.get('attachment') or {}).get('forwardedIntent'):      # these keep the time at which the curator wrote them
                agent['start'], agent['end'] = min(agent['start'] or now, now), max(agent['end'] or 0, now)
            if r['type'] == 'assistant' and (r.get('message') or {}).get('model') not in (None, '<synthetic>'):
                agent['model'], agent['effort'] = r['message']['model'], r.get('effort')
            places = {}
            for how, text in texts:
                for words in map(plain, passages(text)):
                    if len(words) > 12 or how == 'curator' and words:
                        h = hash_of(words)
                        fresh = sent is None or h not in sent
                        if sent is not None:
                            sent.add(h)
                        places.setdefault((h, HOW.index(how)), words if fresh else None)
            if places:
                records.append((dict(reader.own), [(h, how, words) for (h, how), words in places.items()]))
            joints += found
    agent['state'] = reader.state
    return agent, reached, records, joints


# ---- the index ----

class Busy(Exception):
    """Somebody else holds the lock."""


class Index:
    """The index of a base, workbench/.index/flow.db beside its lenses. projects: the folder of the raw transcripts."""

    def __init__(self, base=None, projects=None, first=lenses.FIRST):
        self.base = base or BACKUP + '/workbench'
        self.projects = projects or os.path.dirname(os.path.abspath(self.base)) + '/projects'
        self.folder, self.first, self.known = self.base + '/.index', first, None
        self.db, self.loose, self.numbers, self.last = None, [], {}, None        # last: the number of the last passage

    @property
    def path(self):
        return self.folder + '/flow.db'

    def open(self):
        if not os.path.exists(self.path):
            raise SystemExit('workbench.py: there is no index of the chain yet. Make it, some minutes in the background: python3 %s/flow.py --build' % HERE)
        self.db = sqlite3.connect(self.path, timeout=30)
        self.db.execute('pragma mmap_size=2000000000')
        return self

    def rows(self, sql, *values):
        return self.db.execute(sql, values).fetchall()

    def one(self, sql, *values):
        return next(iter(self.db.execute(sql, values).fetchone() or ()), None)

    def fact(self, name, value=None):
        if value is None:
            return self.one('select value from facts where name = ?', name)
        self.db.execute('insert or replace into facts values (?, ?)', (name, value))

    def number_of(self, file, tree=None):
        """The number of a path."""
        key = file, tree or ''
        if key not in self.numbers:
            self.numbers[key] = self.one('select n from paths where file = ? and tree = ?', *key) or self.db.execute('insert into paths(file, tree) values (?,?)', key).lastrowid
        return self.numbers[key]

    # ---- the transcripts ----

    def described(self, one, files):
        """What is known of an agent before its transcript is read."""
        folder, name = one
        meta, run = {} if folder else lenses.notes(files), lenses.run_of(files)
        kind = ('coordinator' if folder == lenses.PROJECT and is_ours(files) else 'headless') if folder else 'workflow' if run else 'clone' if meta.get('agentType') == 'fork' else 'worker'
        return dict(name=name, folder=folder, kind=kind, run=run, label=meta.get('description'), phase=meta.get('workflowPhase') or (meta.get('agentType') if kind == 'worker' else None), use=meta.get('toolUseId'),
                    model=meta.get('model'), effort=meta.get('effort'), start=None, end=None, state=None)

    # ---- everything anew ----

    def build(self, processes=4):
        """Index everything, beside the index that stands, and put it in its place at the end. The transcripts of the first container
        lie on a branch: they are unpacked for the time of the build, and later read from git."""
        began, new, away = time.time(), self.path + '.new', self.folder + '/first'
        shutil.rmtree(away, ignore_errors=True)
        os.makedirs(self.folder, exist_ok=True)
        for x in (new, new + '-wal', new + '-shm'):
            if os.path.exists(x):
                os.remove(x)
        if self.first and lenses.git('rev-parse', '--verify', '-q', self.first).returncode == 0:
            os.makedirs(away)
            top = lenses.git('rev-parse', '--show-toplevel').stdout.decode().strip()
            tar = subprocess.Popen(['git', '-C', top, 'archive', self.first, 'projects'], stdout=subprocess.PIPE)
            subprocess.run(['tar', '-x', '-C', away], stdin=tar.stdout, check=True)
        self.db, self.known, self.numbers = sqlite3.connect(new), {}, {}
        self.db.executescript('pragma journal_mode=off; pragma synchronous=off; pragma cache_size=-1000000;' + SCHEMA)
        everyone, jobs, words = {}, [], 0
        for root in (self.projects, away + '/projects'):
            for one, files in lenses.worker_files(root).items() if os.path.isdir(root) else ():
                everyone.setdefault(one, []).extend(files)
        for one, files in everyone.items():
            jobs.append((sum(map(os.path.getsize, files)), dict(agent=self.described(one, files), files=[(p, 0) for p in files], seen=set())))
        jobs = [j for _, j in sorted(jobs, key=lambda x: -x[0])]
        with multiprocessing.Pool(processes, _begin) as pool:
            for n, out in enumerate(pool.imap_unordered(_digest, jobs, chunksize=1), 1):
                words += self.store(*out)
                if n % 2000 == 0:
                    print('%d of %d transcripts, %d s' % (n, len(jobs), time.time() - began), file=sys.stderr, flush=True)
        self.db.executemany('insert into blocks values (?,?)', sorted(self.known.items()))
        self.known = None
        self.settle(0)
        if os.path.isdir(away):
            self.db.execute('update files set path = ? || substr(path, ?) where path like ?', ('git:%s:' % self.first, len(away) + 2, away + '/%'))
            shutil.rmtree(away)
        self.db.execute('delete from paths where n not in (select path from versions union select path from joints where path is not null)')
        self.db.execute("insert into words(words) values('optimize')")
        self.db.execute('analyze')
        self.fact('built', '%s, %d s, %d characters of words' % (iso(began), time.time() - began, words))
        self.db.commit()
        self.db.execute('vacuum')
        self.db.close()
        for x in ('-wal', '-shm'):
            if os.path.exists(self.path + x):
                os.remove(self.path + x)
        os.replace(new, self.path)
        self.open().db.execute('pragma journal_mode=wal')
        return time.time() - began

    def store(self, agent, reached, records, joints):
        """Put what one agent's transcript said into the index. Gives the characters of the words that were new."""
        db, much = self.db, 0
        state = json.dumps(agent['state'], ensure_ascii=False)
        n = self.one('select n from agents where folder = ? and name = ?', agent['folder'], agent['name'])
        names = ('model', 'effort', 'start', 'end')
        if n is None:
            more = ('name', 'folder', 'kind', 'run', 'label', 'phase', 'use')
            n = db.execute('insert into agents(%s, state) values (%s)' % (', '.join(names + more), ', '.join('?' * 12)), [agent[x] for x in names + more] + [state]).lastrowid
        else:
            db.execute('update agents set model = ?, effort = ?, start = ?, end = ?, state = ? where n = ?', [agent[x] for x in names] + [state, n])
        for path, read in reached.items():
            db.execute('insert into files(path, agent, read) values (?,?,?) on conflict(path) do update set read = excluded.read', (path, n, read))
        files, here = {}, {}

        def record(own):
            """The number of a record; None if another transcript of the coordinator's has it, as after a /clear."""
            rec = number(own['id'])
            if rec not in here:
                there = self.rows('select r.n, r.agent, a.kind from records r join agents a on a.n = r.agent where rec = ?', rec)
                here[rec] = next((r for r, a, _ in there if a == n), None)
                if here[rec] is None and not (agent['kind'] == 'coordinator' and any(kind == 'coordinator' for *_, kind in there)):
                    path, at = own['at']
                    if path not in files:
                        files[path] = self.one('select n from files where path = ?', path)
                    here[rec] = db.execute('insert into records(agent, rec, ts, source, at) values (?,?,?,?,?)', (n, rec, ms(own['ts']), files[path], at)).lastrowid
            return here[rec]
        fresh, places, rows = [], [], []
        for own, texts in records:
            r = record(own)
            for h, how, words in texts:
                b = self.known.get(h) if self.known is not None else self.one('select n from blocks where hash = ?', h)
                if b is None:
                    if self.last is None:
                        self.last = self.one('select max(n) from blocks') or 0
                    b = self.last = self.last + 1
                    if self.known is not None:
                        self.known[h] = b
                    else:
                        db.execute('insert into blocks values (?,?)', (h, b))
                    fresh.append((b, words or ''))
                    much += len(words or '')
                places += [(b, r, how)] if r else []
        db.executemany('insert into words(rowid, t) values (?,?)', fresh)
        db.executemany('insert or ignore into places values (?,?,?)', places)
        for x in joints:
            r = record(x)
            if r and (x['how'] == 'committed' or x['how'] == 'got' and not x.get('who')):
                self.loose.append((r, ms(x['ts']), x))
            elif r:
                more = {y: z for y, z in x.items() if y not in ('id', 'ts', 'at', 'how', 'file', 'tree', 'version', 'part', 'who')}
                rows.append((r, JOINTS.index(x['how']), self.number_of(x['file'], x.get('tree')) if x.get('file') else None, number(x.get('version')), x.get('part'), x.get('who'), json.dumps(more, ensure_ascii=False) if more else None))
        db.executemany('insert into joints(record, how, path, version, part, who, more) values (?,?,?,?,?,?,?)', rows)
        return much

    # ---- what came since ----

    def grow(self, wait=False, held=False):
        """Take in what the transcripts and git got since, under the backup's lock. Gives the number of agents that had news; Busy
        if somebody holds the lock. held: the caller holds it."""
        with open(os.path.dirname(os.path.abspath(self.base)) + '/.backup.lock', 'a') as lock:
            try:
                held or fcntl.flock(lock, fcntl.LOCK_EX | (0 if wait else fcntl.LOCK_NB))
            except OSError:
                raise Busy
            read = dict(self.rows('select path, read from files'))
            news = collections.defaultdict(list)
            for folder, _, names in os.walk(self.projects):
                for name in names:
                    if name.endswith('.jsonl') and name != 'journal.jsonl':
                        p = folder + '/' + name
                        if os.path.getsize(p) != read.get(p, -1):
                            news[self.owner(p)].append(p)
            news.pop(None, None)
            newest, last = self.one('select max(end) from agents'), self.one('select max(n) from joints') or 0
            history = functools.lru_cache(None)(lambda: lenses.History(newest and iso(newest / 1000 - 3 * 86400)))
            some, names = 0, ('n', 'name', 'folder', 'kind', 'run', 'label', 'phase', 'use', 'model', 'effort', 'start', 'end', 'state')
            for one, files in news.items():
                row = self.db.execute('select %s from agents where folder = ? and name = ?' % ', '.join(names), one).fetchone()
                agent = dict(zip(names, row), state=json.loads(row[-1])) if row else self.described(one, files)
                todo = [(p, read[p] if p in read and os.path.getsize(p) > read[p] else 0) for p in sorted(files, key=lambda p: ('.until-' not in p, p))]
                out = digest(dict(agent=agent, files=todo, seen=Known(self, row and row[0])), history)
                self.store(*out)
                some += bool(out[2] or out[3])
            self.settle(last)
            self.db.commit()
            return some

    def owner(self, path):
        """(folder, name) of the agent whose transcript this file is, as lenses.worker_files() has them; None if it is none."""
        at = path[len(self.projects):].strip('/').split('/')
        agent, piece = 'subagents' in at[2:3], len(at) == 3 and '.jsonl.parts' in at[1]
        if not (agent and at[-1].startswith('agent-') or piece or len(at) == 2):
            return None
        return '' if agent else at[0], re.match(r'(?:agent-)?([\w-]+)', (at[1] if piece else at[-1]).split('.')[0]).group(1)

    # ---- the ends of the joints ----

    def settle(self, last):
        """Close what one transcript alone cannot tell, for the joints after this number: the commits by their whole hash, who
        launched an agent, whose report came, and which scratch files passed from one hand to another."""
        self.read_commits()
        db, common, add = self.db, lambda text: ' '.join(re.findall(r'\w+', text)), []
        launched, by_task, by_who = {}, {}, collections.defaultdict(list)
        for r, agent, ts, who, more in self.rows('select r.n, r.agent, r.ts, who, more from joints j join records r on r.n = j.record where how = ? order by r.ts', JOINTS.index('launched')):
            more = json.loads(more or '{}')
            launched[more.get('use')] = by_task[more.get('task')] = (r, agent, who)
            by_who[who].append((ts, r, agent))
        for r, ts, x in self.loose:
            if x['how'] == 'got':
                there = launched.get(x.get('use') or '?') or by_task.get(x.get('task') or '?')
                if there:       # else a command in the background ended, and no agent
                    add.append((r, x['how'], there[2], None, None))
                continue
            h, sure, at = x.get('commit'), None, ts // 1000
            if h:
                those = self.rows('select n, at, subject from commits where hash >= ? and hash < ?', h, h + 'g')
                if not those:       # amended or rebased since: no branch holds it, only one with its title
                    those, sure = self.rows('select n, at, subject from commits where at between ? and ? and subject = ? limit 1', at - 1, at + 86400, x.get('title')), 'by its title, it was rewritten since'
            else:
                near, said = self.rows('select n, at, subject, hash from commits where at between ? and ?', at - 1, int(seconds(x['until'])) + 1), common(x.get('command') or '')
                those = [y for y in near if any(y[3].startswith(z) for z in x.get('printed') or ())][:1]
                if not those:
                    those, sure = [y for y in near if common(y[2])[:50] in said][:1], 'by time and title'
                if not those and len({y[1:3] for y in near}) == 1:
                    those, sure = near[:1], 'by time'
            for y in those[:1]:     # what nobody can name is left out: a commit of another repository, or one that is lost
                copies = [z for z, title in self.rows('select n, subject from commits where at = ?', y[1]) if title == y[2] and z != y[0]]
                add += [(r, x['how'], None, y[0], sure)] + [(r, x['how'], None, z, 'a copy of it on another branch, by time and title') for z in copies]
        self.loose = []
        db.executemany('insert into joints(record, how, who, hash, more) values (?,?,?,?,?)', [(r, JOINTS.index(how), who, h, json.dumps(dict(sure=sure)) if sure else None) for r, how, who, h, sure in add])
        for n, name, run, use, start in self.rows("select n, name, run, use, start from agents where launch is null and folder = ''"):
            own = launched[use][:2] if use in launched else self.running(use, start)
            those = by_who.get(run or name) or ()
            own = own or ([x[1:] for x in those if x[0] <= (start or 0)][-1:] or [x[1:] for x in those][:1] or [None])[0]
            if own:
                db.execute('update agents set launch = ?, parent = ? where n = ?', (*own, n))
        # A file that no commit has passes something on only if another agent wrote it. So the reads of one's own logs go.
        loads, writes = (','.join(str(JOINTS.index(x)) for x in y) for y in (LOADS, ('wrote', 'named', 'published')))
        tree = set(lenses.git('ls-tree', '-r', '-z', '--name-only', '--full-tree', 'main').stdout.decode('utf-8', 'replace').split('\0'))
        for path, file in self.rows('select distinct p.n, file from joints j join paths p on p.n = j.path where j.n > ? and how in (%s)' % loads, last):
            if file not in tree and not self.one('select 1 from versions v join paths p on p.n = v.path where p.file = ? and p.tree = ? limit 1', file, ''):
                writers = {a for a, in self.rows('select distinct r.agent from joints j join records r on r.n = j.record where path = ? and how in (%s)' % writes, path)}
                for a, in self.rows('select distinct r.agent from joints j join records r on r.n = j.record where path = ? and j.n > ? and how in (%s)' % loads, path, last):
                    if not writers - {a}:
                        db.execute('delete from joints where path = ? and n > ? and how in (%s) and record in (select n from records where agent = ?)' % loads, (path, last, a))

    def running(self, use, start):
        """The call that launched an agent, while it still runs: its result, which names the agent, comes at the end."""
        if use and start and self.one('select max(end) from agents') - start < 2 * 86400000:
            for n, state in self.rows('select n, state from agents where instr(state, ?)', '"%s"' % use):
                call = json.loads(state)['calls'].get(use)
                if call:
                    r = self.one('select n from records where rec = ? and agent = ?', number(call['id']), n)
                    return (r, n) if r else None

    def read_commits(self):
        """The commits of all branches but those of the transcripts, with the versions of the files that each one changed."""
        tips = lenses.git('for-each-ref', '--format=%(objectname) %(refname)').stdout.decode().split('\n')
        tips = sorted({x.split()[0] for x in tips if x and not re.search(r'/transcripts\b', x)})
        before = (self.fact('tips') or '').split()
        fresh = [x for x in tips if x not in set(before)]
        if not fresh:
            return
        said = subprocess.run(['git', '-C', lenses.HERE, 'log', '--stdin', '--ignore-missing', '--raw', '--abbrev=12', '--no-renames', '--since=' + SINCE, '--format=@%H %ct %at %s'],
                              input='\n'.join(fresh + ['^' + x for x in before]).encode(), capture_output=True).stdout.decode('utf-8', 'replace')
        commit, versions = None, []
        for line in said.split('\n'):
            if line[:1] == '@':
                h, ct, at, subject = (line[1:].split(' ', 3) + [''])[:4]
                commit = None if self.one('select 1 from commits where hash = ?', h) else self.db.execute('insert into commits(hash, ct, at, subject) values (?,?,?,?)', (h, int(ct), int(at), subject)).lastrowid
            elif line[:1] == ':' and commit:
                about, path = line.split('\t', 1)
                versions.append((self.number_of(path), commit, *map(number, about.split()[2:4])))
        self.db.executemany('insert into versions values (?,?,?,?)', versions)
        self.fact('tips', ' '.join(tips))

    def fill(self):
        """What fills the index: (table or index, MB), the largest first."""
        return self.rows('select name, round(sum(pgsize) / 1048576.0, 1) from dbstat group by name having sum(pgsize) > 1000000 order by 2 desc')


class Known:
    """The records of an agent that the index has already."""

    def __init__(self, index, agent):
        self.index, self.agent, self.here = index, agent, set()

    def __contains__(self, rec):
        return rec in self.here or self.agent is not None and self.index.one('select 1 from records where rec = ? and agent = ?', number(rec), self.agent) is not None

    def add(self, rec):
        self.here.add(rec)


def is_ours(files):
    """Whether a transcript is the curator's and the coordinator's: a person typed in it."""
    for p in files:
        with open(p, 'rb') as f:
            if re.search(rb'"kind": ?"human"', f.read(2 << 20)):
                return True
    return False


_history, _sent = None, set()


def _begin():
    global _history
    os.nice(10)
    _history = functools.lru_cache(None)(lenses.History)


def _digest(job):
    return digest(job, _history, _sent)


def main(command='', *more):
    index = Index()
    if command == '--build':
        print('built in %d s' % index.build())
    elif command == '--grow':
        began = time.time()
        some = index.open().grow(wait=True, held='held' in more)
        print('%d transcripts had news, %.1f s' % (some, time.time() - began))
    elif command != '--state':
        return print(__doc__)
    index = index if index.db else index.open()
    print('the newest record: %s; %s; %d MB: %s' % (iso(index.one('select max(end) from agents') / 1000), ', '.join('%d %s' % (index.one('select count(*) from ' + x), x) for x in ('agents', 'records', 'blocks', 'joints', 'commits')),
                                                 os.path.getsize(index.path) >> 20, ', '.join('%s %s' % x for x in index.fill()[:8])))


if __name__ == '__main__':
    main(*sys.argv[1:])
