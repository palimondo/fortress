#!/usr/bin/env python3
"""flow.py: the lens "flow", the joints of the chain from the curator through the coordinator to the workers and back, and the
index that answers from it. No model reads anything. trace_flow.py asks it; its commands are workbench.py's: --origin, --agent,
--touched, --up and --down.

  flow.py --build        everything anew, from every raw transcript, as after a change of this file: 8 to 17 minutes, so run it in
                         the background. The index that stands answers until it ends
  flow.py --grow [held]  what the transcripts and git got since: about a second. Each question does this first. held: the caller
                         holds the backup's lock
  flow.py --state        up to when it reaches, and how large it is

THE LENS. A line stands for one moment at which something passed from one hand to another. It lies in the file of the part in
which the worker, or the first agent of its run, started, as in the lens "workers". The lines come in the order in which a pass
met them, by time within a pass; none ever changes.

  {"id": "764af7ac-84b3", "agentId": "aaa2dacc2aafa7d42", "timestamp": "2026-10-08T22:03:38.120Z", "how": "wrote", "file": "explorations/…"}

  id         the record that did it, in the transcript of its agent
  agentId    whose transcript that is, or sessionId of a headless session; without either, the coordinator's
  how        told       it was given its task, or a later message: who and about say by whom, and in which record
             forwarded  the harness copied a message of the curator's to it (about), as it does since 22 December 2026
             launched   it started an agent or a run (who), of which it saw the ID; use is the call's own ID
             got        a report or a result reached it, from who
             sent       it wrote a message to who
             returned   its last word: a report, a structured result, or the text that ended its turn
             wrote      a file, by a tool or by the shell; named: a program inside the command names it and writes something
             committed  a commit (all its forty digits)
             published  a page or a file for the curator (file, url)
             read, loaded, given, searched      a file's text came to it, as in the lens "files", which has the coordinator's
             fetched    a web page, or the words of a web search (url)
  files      of a search: the files of which it brought lines, each with its worktree, if another, and the lines; 40 at most
  sure       how a link was inferred that no field of the transcript records; a line without it is recorded

THE INDEX lies in workbench/.index/, on this machine alone, and can be made again. It holds the same joints, the commits of every
branch since August 2026 with the versions of each file, and every passage of text that went through a transcript, each once,
with all the records in which it stands and which way it went (HOW). A passage ends at an empty line. Its words are indexed
without marks, breaks and capitals, so a sentence is found whatever quotes, line breaks or stars it got on its way.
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
# Which way a passage went. The first ones were written by somebody; the last ones came in.
HOW = ('curator', 'said', 'wrote', 'old', 'sent', 'returned', 'ran', 'told', 'got', 'page', 'came', 'given')
#      his message; a text; into a file or a program; what an edit replaced; a brief, a script or a message; a report; a command that wrote nothing;
#      a brief as it arrived; a report or a message as it arrived; the comments of a page; a tool's result; by the harness
TYPED, CAME = HOW[:7], HOW[7:]
LOADS = ('read', 'loaded', 'given', 'searched')
LAUNCH = ('Agent', 'Task', 'Workflow')
GIVEN = '''file edited_text_file invoked_skills instructions nested_memory hook_additional_context compact_file_reference pdf_reference'''.split()
COMMIT = re.compile(r'^\s*\[[^\]\n]*?\b([0-9a-f]{7,40})\] (.*)', re.M)
NUMBERS = re.compile(r'^ *\d+\t', re.M)      # the numbers that the Read tool and cat -n put before each line
HEX = re.compile(r'(?<![\w-])[0-9a-f]{7,40}(?![\w-])')
COMMITS = re.compile(r'\bgit\b[^\n;&|]*\s(?:commit|merge|cherry-pick|revert|am|rebase)\b')
WRITES = re.compile(r'''\bwrite(?:_text|_bytes|lines|FileSync)?\(|['"][wa]b?['"]|\bdump\(|\.save\(|to_csv|inplace''')
SCHEMA = '''
create table agents(n integer primary key, name text, folder text, kind text, run text, label text, phase text, model text, effort text, use text, parent int, launch text, part text,
  start text, end text, state text, unique(folder, name));
create table files(n integer primary key, path text unique, agent int, read int);
create table records(n integer primary key, agent int, rec text, ts text, file int, at int);
create index records_rec on records(rec);
create index records_agent on records(agent, ts);
create table blocks(n integer primary key, hash int unique);
create table places(block int, record int, how int, primary key(block, record, how)) without rowid;
create index places_his on places(record) where how = 0;
create virtual table words using fts5(t, content='', columnsize=0, detail=full);
create table joints(n integer primary key, agent int, rec text, ts text, how text, file text, who text, hash text, more text);
create index joints_agent on joints(agent, ts);
create index joints_file on joints(file) where file is not null;
create index joints_who on joints(who) where who is not null;
create index joints_hash on joints(hash) where hash is not null;
create index joints_rec on joints(rec);
create table commits(hash text primary key, ct int, at int, subject text) without rowid;
create index commits_at on commits(at);
create table versions(file text, hash text, old text, new text);
create index versions_file on versions(file);
create index versions_hash on versions(hash);
create table facts(name text primary key, value text);
'''


# ---- one transcript ----

def strings(x):
    """Every text inside a value, in its order."""
    if isinstance(x, str):
        yield x
    else:
        for y in x.values() if isinstance(x, dict) else x if isinstance(x, list) else ():
            yield from strings(y)


def passages(text, least=12):
    """A text in passages, each up to an empty line. An escaped line break inside a program counts as one."""
    for x in re.split(r'\n[ \t]*\n', text.replace('\\n', '\n')):
        x = x.strip()
        if len(x) > least:
            yield x


def hash_of(passage):
    return int.from_bytes(hashlib.blake2b(passage.encode('utf-8', 'replace'), digest_size=8).digest(), 'big', signed=True)


class Reader:
    """Reads the records of one agent in their order. read(record) gives the texts of it, as (how, text), and the joints that
    are complete with it. state holds what has to be known of the records before; it goes to disk and back as JSON."""

    def __init__(self, kind, use=None, state=None, history=None):
        self.kind, self.use, self.history = kind, use, history
        self.state = state or dict(calls={}, begun=False)

    def read(self, r):
        kind, self.texts, self.joints = r['type'], [], []
        self.id, self.ts = short_id(r['uuid']), r['timestamp']
        if kind == 'assistant' and isinstance(r.get('message'), dict) and r['message'].get('model') != '<synthetic>':
            self.answer(r)
        elif kind == 'user':
            self.user(r)
        elif kind == 'attachment':
            a = r['attachment']
            if a.get('type') == 'queued_command':
                self.message(a, text_of(a.get('prompt')), a.get('timestamp') or self.ts)
            elif a.get('type') in GIVEN:
                text = '\n\n'.join(text_of(x.get('content')) for x in r.get('rendered') or [] if isinstance(x, dict)) or '\n\n'.join(strings(a.get('content') or a.get('files') or ''))
                self.text('given', text)
                if a.get('filename') and a['type'] != 'compact_file_reference':
                    self.joint('given', **self.place(a['filename']))
        return self.texts, self.joints

    def text(self, how, text):
        if text and text.strip():
            self.texts.append((how, text))

    def joint(self, how, id=None, ts=None, **more):
        self.joints.append(dict(id=id or self.id, timestamp=ts or self.ts, how=how, **{x: y for x, y in more.items() if y not in (None, '', [])}))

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
                    self.joint('returned', chars=len(b['text']))
            elif b.get('type') == 'tool_use':
                name, i = (b.get('name') or '?').split('__')[-1], b.get('input') or {}
                if b.get('id') == self.use:     # a clone's transcript opens with the call that launched it
                    self.begin(i.get('prompt') or '')
                    continue
                call = dict(id=self.id, ts=self.ts, tool=name, input=i)
                if (r.get('cwd') or '').rstrip('/') + '/' != touched.ROOT and r.get('cwd'):
                    call['here'] = r['cwd'].rstrip('/') + '/'
                how = 'sent' if name in LAUNCH + ('SendMessage',) else 'returned' if name in lenses.REPORTS else 'wrote' if name in ('Write', 'NotebookEdit', 'Artifact') else 'ran'
                if name == 'Edit':
                    self.text('wrote', i.get('new_string'))
                    self.text('old', i.get('old_string'))
                elif name == 'Bash':
                    call['does'] = self.does(call)
                    how = 'wrote' if call['does'] else 'ran'
                    self.text(how, i.get('command'))
                    self.text('ran', i.get('description'))
                else:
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
        self.joint('told', chars=len(text), who=who)

    def user(self, r):
        content = r['message'].get('content')
        for b in content if isinstance(content, list) else ():
            if isinstance(b, dict) and b.get('type') == 'tool_result':
                self.result(b, r)
        text = '\n\n'.join(b.get('text') or '' for b in content if isinstance(b, dict) and b.get('type') == 'text') if isinstance(content, list) else content or ''
        if not text.strip():
            return
        if origin(r) in ('human', 'peer', 'task-notification'):
            self.message(r, text, self.ts)
        elif self.kind != 'coordinator' and not self.state['begun'] and not r.get('isMeta'):
            self.begin(text)
        else:
            self.text('given', text)

    def message(self, r, text, ts):
        """A message that somebody sent: the curator, another agent, or the harness with what a run gave back."""
        whose = 'task-notification' if text.startswith('<task-notification') else origin(r)
        if r.get('forwardedIntent'):        # the harness lays the curator's last messages before a new worker's task
            self.text('given', text)
            return self.joint('forwarded', ts=ts, about=[short_id(r['forwardedIntent'].get('lineage') or '')])
        if whose == 'human' and self.kind == 'coordinator':
            return self.text('curator', text)
        if whose == 'peer':
            who = r['origin'].get('from') or (re.search(r'<agent-message from="([^"]+)"', text) or [None, None])[1]
            self.text('got', text)
            return self.joint('got' if self.kind == 'coordinator' or r['origin'].get('handback') else 'told', ts=ts, who=who, chars=len(text))
        if whose == 'task-notification':
            use, task = (re.search(r'<%s>([^<]+)<' % x, text) for x in ('tool-use-id', 'task-id'))
            if '<result>' in text or use and '<status>completed' in text:
                self.text('got', text)
                self.joint('got', ts=ts, use=use and use.group(1), task=task and task.group(1), chars=len(text))
            return
        self.text('told', text)
        self.joint('told', ts=ts, chars=len(text))

    def result(self, b, r):
        """What a call gave back, and with it what the call did."""
        call, text, more = self.state['calls'].pop(b.get('tool_use_id'), None), text_of(b.get('content')), r.get('toolUseResult')
        plain = NUMBERS.sub('', text)
        more = more if isinstance(more, dict) else {}
        tool = call['tool'] if call else ''
        self.text('page' if tool == 'ArtifactComments' else 'got' if tool in LAUNCH and more.get('status') == 'completed' else 'came', plain)
        if not call:
            return
        own = dict(id=call['id'], ts=call['ts'])
        for x in call.get('does') or ():
            if x['how'] != 'committed':
                self.joint(**own, **x)
            else:       # the hash that git printed; else the pass looks for a commit of that moment
                hashes = dict(COMMIT.findall(text))
                for h, title in hashes.items():
                    self.joint(**own, how='committed', commit=h, title=title)
                if not hashes and not b.get('is_error'):
                    self.joint(**own, how='committed', until=self.ts, command=call['input'].get('command'), printed=sorted(set(HEX.findall(text)))[:40])
        if b.get('is_error'):
            return
        if tool in LAUNCH:
            who, state = more.get('runId') or more.get('agentId'), more.get('status')
            if who:
                self.joint('launched', **own, who=who, use=b.get('tool_use_id'), task=more.get('taskId') if more.get('runId') else None)
                if state == 'completed':
                    self.joint('got', who=who, chars=len(text))
        elif tool == 'SendMessage':
            self.joint('sent', **own, who=call['input'].get('to'), chars=len(str(call['input'].get('message') or '')))
        elif tool in lenses.REPORTS:
            self.joint('returned', **own, chars=len(json.dumps(call['input'], ensure_ascii=False)))
        elif tool in ('Write', 'Edit', 'NotebookEdit'):
            self.joint('wrote', **own, **self.place(call['input'].get('file_path') or call['input'].get('notebook_path') or ''))
        elif tool in ('Artifact', 'SendUserFile'):
            url = re.search(r'https://claude\.ai/\S*?artifact/[\w-]+', text)
            path = call['input'].get('file_path') or next((x for x in strings(call['input']) if x.startswith('/')), None)
            if path:
                self.joint('published', **own, **self.place(path), url=url and url.group(0))
        elif tool in ('WebFetch', 'WebSearch'):
            self.joint('fetched', **own, url=call['input'].get('url') or call['input'].get('query'))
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
            x.pop('words', None)
            x.pop('id')
            if len(x.get('part') or '') > 80:
                x['part'] = x['part'][:80].rpartition(' ')[0] + ' …'
            self.joint(id=call['id'], ts=call['ts'], **x)


def lines_from(path, at):
    """The whole lines of a file from a place on, each with its place."""
    with open(path, 'rb') as f:
        f.seek(at)
        for line in f:
            if not line.endswith(b'\n'):
                return
            yield at, line
            at += len(line)


def digest(job, history, seen_texts=None):
    """What the files of one agent say from the given places on: its records with their passages, its joints, its new state."""
    agent, todo, seen = job['agent'], job['files'], job['seen']
    reader, records, joints = Reader(agent['kind'], agent['use'], agent['state'], history), [], []
    reached = {}
    for n, path, start in todo:
        reached[n] = start
        for at, line in lines_from(path, start):
            reached[n] = at + len(line)
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if not (isinstance(r, dict) and r.get('uuid') and r.get('timestamp') and r.get('type') in ('user', 'assistant', 'attachment')) or r['uuid'][:13] in seen:
                continue
            if agent['kind'] == 'coordinator' and (r.get('isSidechain') or conversation.is_headless(r)):
                continue
            seen.add(r['uuid'][:13])
            texts, found = reader.read(r)
            if not (r.get('attachment') or {}).get('forwardedIntent'):      # these keep the time at which the curator wrote them
                agent['start'], agent['end'] = min(agent['start'] or r['timestamp'], r['timestamp']), max(agent['end'] or '', r['timestamp'])
            if r['type'] == 'assistant' and (r.get('message') or {}).get('model') not in (None, '<synthetic>'):
                agent['model'], agent['effort'] = r['message']['model'], r.get('effort')
            places = {}
            for how, text in texts:
                for x in passages(text, 0 if how == 'curator' else 12):
                    h = hash_of(x)
                    fresh = seen_texts is None or h not in seen_texts
                    if seen_texts is not None:
                        seen_texts.add(h)
                    places.setdefault((h, HOW.index(how)), x if fresh else None)
            if places:
                records.append((short_id(r['uuid']), r['timestamp'], n, at, [(h, how, x) for (h, how), x in places.items()]))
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
        self.db = None

    @property
    def path(self):
        return self.folder + '/flow.db'

    def open(self):
        if not os.path.exists(self.path):
            raise SystemExit('workbench.py: there is no index yet. Make it, 8 to 17 minutes in the background: python3 %s/flow.py --build' % HERE)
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

    @property
    def maker(self):
        return 'flow.py@' + lenses.by_script().partition('@')[2]

    # ---- the transcripts ----

    def roots(self):
        return [x for x in (self.projects, self.folder + '/first/projects') if os.path.isdir(x)]

    def unpack_first(self):
        """The transcripts of the first container lie on a branch: a copy of its files, since places in them are looked up."""
        there = self.folder + '/first'
        if self.first and not os.path.isdir(there) and lenses.git('rev-parse', '--verify', '-q', self.first).returncode == 0:
            os.makedirs(there + '.tmp')
            tar = subprocess.Popen(['git', '-C', lenses.HERE + '/' + lenses.git('rev-parse', '--show-cdup').stdout.decode().strip(), 'archive', self.first, 'projects'], stdout=subprocess.PIPE)
            subprocess.run(['tar', '-x', '-C', there + '.tmp'], stdin=tar.stdout, check=True)
            os.rename(there + '.tmp', there)

    def found(self):
        """All agents and sessions with their files: (folder, name) to the files."""
        out = {}
        for root in self.roots():
            for one, files in lenses.worker_files(root).items():
                out.setdefault(one, []).extend(files)
        return out

    def described(self, one, files):
        """What is known of an agent before its transcript is read."""
        folder, name = one
        meta, run = {} if folder else lenses.notes(files), lenses.run_of(files)
        kind = ('coordinator' if folder == lenses.PROJECT and is_ours(files) else 'headless') if folder else 'workflow' if run else 'clone' if meta.get('agentType') == 'fork' else 'worker'
        return dict(name=name, folder=folder, kind=kind, run=run, label=meta.get('description'), phase=meta.get('workflowPhase') or (meta.get('agentType') if kind == 'worker' else None), use=meta.get('toolUseId'),
                    model=meta.get('model'), effort=meta.get('effort'), start=None, end=None, state=None)

    # ---- everything anew ----

    def build(self, processes=4):
        """Index everything, beside the index that stands, and put it in its place at the end; then write the lens anew."""
        began = time.time()
        os.makedirs(self.folder, exist_ok=True)
        self.unpack_first()
        new, self.known = self.path + '.new', {}
        for x in (new, new + '-wal', new + '-shm'):
            if os.path.exists(x):
                os.remove(x)
        self.db = sqlite3.connect(new)
        self.db.executescript('pragma journal_mode=off; pragma synchronous=off; pragma cache_size=-1000000;' + SCHEMA)
        jobs = []
        for one, files in self.found().items():
            jobs.append((sum(map(os.path.getsize, files)), dict(agent=self.described(one, files), files=[(p, p, 0) for p in files], seen=set())))
        jobs = [j for _, j in sorted(jobs, key=lambda x: -x[0])]
        texts = 0
        with multiprocessing.Pool(processes, _begin) as pool:
            for n, out in enumerate(pool.imap_unordered(_digest, jobs, chunksize=1), 1):
                texts += self.store(*out)
                if n % 2000 == 0:
                    print('%d of %d transcripts, %.1f GB of new text, %d s' % (n, len(jobs), texts / 1e9, time.time() - began), file=sys.stderr, flush=True)
        self.known = None
        self.settle()
        self.db.execute("insert into words(words) values('optimize')")
        self.db.execute('analyze')
        self.fact('built', iso(began))
        self.fact('exported', '0')
        self.db.commit()
        self.db.close()
        for x in ('-wal', '-shm'):
            if os.path.exists(self.path + x):
                os.remove(self.path + x)
        os.replace(new, self.path)
        self.open()
        self.db.execute('pragma journal_mode=wal')
        with lenses.Lock(self.base):
            for p in glob.glob(self.base + '/flow/*.jsonl'):
                os.remove(p)
            self.export()
        return time.time() - began

    def store(self, agent, reached, records, joints):
        """Put what one agent's transcript said into the index. Gives the characters of the text that was new."""
        db, much = self.db, 0
        state = json.dumps(agent['state'], ensure_ascii=False)
        n = self.one('select n from agents where folder = ? and name = ?', agent['folder'], agent['name'])
        if n is None:
            n = db.execute('insert into agents(name, folder, kind, run, label, phase, model, effort, use, start, end, state) values (?,?,?,?,?,?,?,?,?,?,?,?)',
                           [agent[x] for x in ('name', 'folder', 'kind', 'run', 'label', 'phase', 'model', 'effort', 'use', 'start', 'end')] + [state]).lastrowid
        else:
            db.execute('update agents set model = ?, effort = ?, start = ?, end = ?, state = ? where n = ?', [agent[x] for x in ('model', 'effort', 'start', 'end')] + [state, n])
        files = {}
        for path, read in reached.items():
            db.execute('insert into files(path, agent, read) values (?,?,?) on conflict(path) do update set read = excluded.read', (path, n, read))
            files[path] = self.one('select n from files where path = ?', path)
        twice = set()
        if agent['kind'] == 'coordinator' and records:      # after a /clear, a session's transcript takes in what stands in another
            twice = {rec for rec, *_ in records if self.one("select 1 from records r join agents a on a.n = r.agent where r.rec = ? and a.kind = 'coordinator' and a.n != ?", rec, n)}
        fresh, places = [], []
        for rec, ts, path, at, texts in records:
            r = None if rec in twice else db.execute('insert into records(agent, rec, ts, file, at) values (?,?,?,?,?)', (n, rec, ts, files[path], at)).lastrowid
            for h, how, text in texts:
                b = self.known.get(h) if self.known is not None else self.one('select n from blocks where hash = ?', h)
                if b is None:
                    b = db.execute('insert into blocks(hash) values (?)', (h,)).lastrowid
                    if self.known is not None:
                        self.known[h] = b
                    fresh.append((b, text or ''))
                    much += len(text or '')
                places += [(b, r, how)] if r else []
        db.executemany('insert into words(rowid, t) values (?,?)', fresh)
        db.executemany('insert or ignore into places values (?,?,?)', places)
        db.executemany('insert into joints(agent, rec, ts, how, file, who, hash, more) values (?,?,?,?,?,?,?,?)', [
            (n, x.pop('id'), x.pop('timestamp'), x.pop('how'), x.pop('file', None), x.pop('who', None), x.pop('commit', None), json.dumps(x, ensure_ascii=False) if x else None) for x in joints if x['id'] not in twice])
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
            read = {path: (n, much) for n, path, much in self.rows('select agent, path, read from files')}
            news = collections.defaultdict(list)
            for folder, _, names in os.walk(self.projects):
                for name in names:
                    if name.endswith('.jsonl') and name != 'journal.jsonl':
                        p = folder + '/' + name
                        if os.path.getsize(p) != read.get(p, (0, -1))[1]:
                            news[self.owner(p)].append(p)
            news.pop(None, None)
            newest = self.one('select max(end) from agents')
            history = functools.lru_cache(None)(lambda: lenses.History(newest and iso(seconds(newest) - 3 * 86400)))
            some = 0
            for one, files in news.items():
                row = self.db.execute('select n, name, folder, kind, run, label, phase, use, model, effort, start, end, state from agents where folder = ? and name = ?', one).fetchone()
                if row:
                    agent = dict(zip(('name', 'folder', 'kind', 'run', 'label', 'phase', 'use', 'model', 'effort', 'start', 'end', 'state'), row[1:]))
                    agent['state'] = json.loads(agent['state'])
                else:
                    agent = self.described(one, files)
                todo = [(p, p, read[p][1] if p in read and os.path.getsize(p) > read[p][1] else 0) for p in sorted(files, key=lambda p: ('.until-' not in p, p))]
                out = digest(dict(agent=agent, files=todo, seen=Known(self, row and row[0])), history)
                self.store(*out)
                some += bool(out[2] or out[3])
            self.settle()
            self.db.commit()
            self.export()
            return some

    def owner(self, path):
        """(folder, name) of the agent whose transcript this file is, as lenses.worker_files() has them; None if it is none."""
        at = path[len(self.projects):].strip('/').split('/')
        agent, piece = 'subagents' in at[2:3], len(at) == 3 and '.jsonl.parts' in at[1]
        if not (agent and at[-1].startswith('agent-') or piece or len(at) == 2):
            return None
        return '' if agent else at[0], re.match(r'(?:agent-)?([\w-]+)', (at[1] if piece else at[-1]).split('.')[0]).group(1)

    # ---- the ends of the joints ----

    def settle(self):
        """Close what one transcript alone cannot tell: the commits by their whole hash, who launched an agent, whose report came."""
        self.read_commits()
        db = self.db
        plain = lambda text: ' '.join(re.findall(r'\w+', text))
        for n, h, more, ts, agent, rec in self.rows("select n, hash, more, ts, agent, rec from joints where how = 'committed' and (hash is null or length(hash) < 40)"):
            more, sure = json.loads(more or '{}'), None
            title, command, until, printed = (more.pop(x, None) for x in ('title', 'command', 'until', 'printed'))
            if h:
                those = self.rows('select hash, at, subject from commits where hash >= ? and hash < ?', h, h + 'g')
                if not those:       # amended or rebased since: no branch holds it, only one with its title
                    those, sure = self.rows('select hash, at, subject from commits where at between ? and ? and subject = ? limit 1', int(seconds(ts)) - 1, int(seconds(ts)) + 86400, title), 'by its title, it was rewritten since'
            else:
                near, said = self.rows('select hash, at, subject from commits where at between ? and ?', int(seconds(ts)) - 1, int(seconds(until)) + 1), plain(command or '')
                those = [x for x in near if any(x[0].startswith(y) for y in printed or ())][:1]
                if not those:
                    those, sure = [x for x in near if plain(x[2])[:50] in said][:1], 'by time and title'
                if not those and len({x[1:] for x in near}) == 1:
                    those, sure = near[:1], 'by time'
            db.execute('delete from joints where n = ?', (n,))      # what nobody can name goes: a commit of another repository, or one that is lost
            copies = [x for x in self.rows('select hash, at, subject from commits where at = ?', those[0][1]) if x[2] == those[0][2] and x != those[0]] if those else []
            for x, how in [(y, sure) for y in those[:1]] + [(y, 'a copy of it on another branch, by time and title') for y in copies]:
                db.execute("insert into joints(agent, rec, ts, how, hash, more) values (?,?,?,'committed',?,?)", (agent, rec, ts, x[0], json.dumps(dict(more, **(dict(sure=how) if how else {}))) if more or how else None))
        launched, by_task, by_who = {}, {}, collections.defaultdict(list)
        for rec, agent, ts, who, more in self.rows("select rec, agent, ts, who, more from joints where how = 'launched' order by ts"):
            more = json.loads(more or '{}')
            launched[more.get('use')] = by_task[more.get('task')] = (rec, agent, who)
            by_who[who].append((ts, rec, agent))
        last = int(self.fact('exported') or 0)
        for n, more in self.rows("select n, more from joints where how = 'got' and who is null and n > ?", last):
            more = json.loads(more or '{}')
            there = launched.get(more.pop('use', None) or '?') or by_task.get(more.get('task') or '?')
            if there:
                db.execute('update joints set who = ?, more = ? where n = ?', (there[2], json.dumps(more), n))
            else:
                db.execute('delete from joints where n = ?', (n,))      # a command in the background ended, no agent
        parts = lenses.chronology(self.base)
        names, name_of = {p.name for p in parts}, dict(self.rows('select n, name from agents'))
        for n, name, folder, kind, run, use, start, part, launch in self.rows('select n, name, folder, kind, run, use, start, part, launch from agents where part is null or launch is null and folder = ?', ''):
            if not launch and not folder:
                own = [launched[use][:2]] if use in launched else self.running(use, start) or ([(rec, agent) for ts, rec, agent in by_who.get(run or name) or () if ts <= (start or '9')][-1:] or [x[1:] for x in by_who.get(run or name) or ()][:1])
                if own:
                    db.execute('update agents set launch = ?, parent = ? where n = ?', (*own[0], n))
                    who = name_of[own[0][1]] if self.one('select kind from agents where n = ?', own[0][1]) != 'coordinator' else None
                    first = db.execute("select n, more from joints where agent = ? and how = 'told' order by n limit 1", (n,)).fetchone()
                    if first and first[0] > last:
                        db.execute('update joints set who = ?, more = ? where n = ?', (who, json.dumps(dict(json.loads(first[1] or '{}'), about=[own[0][0]])), first[0]))
            if part not in names and parts:
                if kind == 'coordinator':
                    continue
                at = run and self.one('select min(start) from agents where run = ?', run) or start or ''
                db.execute('update agents set part = ? where n = ?', (max([p for p in parts if p.start <= at] or parts[:1], key=lambda p: p.start).name, n))

    def running(self, use, start):
        """The call that launched an agent, while it still runs: its result, which names the agent, comes at the end."""
        if use and start and seconds(self.one('select max(end) from agents')) - seconds(start) < 2 * 86400:
            for n, state in self.rows('select n, state from agents where instr(state, ?)', '"%s"' % use):
                call = json.loads(state)['calls'].get(use)
                if call:
                    return [(call['id'], n)]

    def read_commits(self):
        """The commits of all branches but those of the transcripts, with the versions of the files that each one changed."""
        tips = lenses.git('for-each-ref', '--format=%(objectname) %(refname)').stdout.decode().split('\n')
        tips = sorted({x.split()[0] for x in tips if x and not re.search(r'/transcripts\b', x)})
        before = (self.fact('tips') or '').split()
        fresh = [x for x in tips if x not in set(before)]
        if not fresh:
            return
        said = subprocess.run(['git', '-C', lenses.HERE, 'log', '--stdin', '--ignore-missing', '--raw', '--no-abbrev', '--no-renames', '--since=' + SINCE, '--format=@%H %ct %at %s'],
                              input='\n'.join(fresh + ['^' + x for x in before]).encode(), capture_output=True).stdout.decode('utf-8', 'replace')
        commit = None
        commits, versions = [], []
        for line in said.split('\n'):
            if line[:1] == '@':
                commit, ct, at, subject = (line[1:].split(' ', 3) + [''])[:4]
                commits.append((commit, int(ct), int(at), subject))
            elif line[:1] == ':':
                about, path = line.split('\t', 1)
                versions.append((path, commit, *about.split()[2:4]))
        have = {x for x, *_ in commits if self.one('select 1 from commits where hash = ?', x)}
        self.db.executemany('insert or ignore into commits values (?,?,?,?)', commits)
        self.db.executemany('insert into versions values (?,?,?,?)', (x for x in versions if x[1] not in have))
        self.fact('tips', ' '.join(tips))

    # ---- the lens ----

    def export(self):
        """Append to the lens the joints that it does not have yet."""
        last, new = int(self.fact('exported') or 0), self.one('select max(n) from joints') or 0
        parts = {p.name: p for p in lenses.chronology(self.base)}
        for path in glob.glob(self.base + '/flow/*.jsonl'):       # a part of a /clear moves into the session's transcript some hours later
            name = os.path.basename(path)[:-6]
            twin = next((p for p in parts.values() if p.part == name.partition('.')[2]), None)
            if name not in parts and twin:
                there = lenses.lens_file(self.base, 'flow', twin.name)
                lenses.write_lens(self.base, 'flow', twin, (lenses.lines(there)[1:] if os.path.exists(there) else []) + lenses.lines(path)[1:], self.maker, on=())
                os.remove(path)
        out = collections.defaultdict(list)
        for n, name, folder, kind, run, label, part, rec, ts, how, file, who, commit, more in self.rows(
                'select j.n, a.name, a.folder, a.kind, a.run, a.label, a.part, rec, ts, how, file, who, hash, more from joints j join agents a on a.n = j.agent where j.n > ? order by ts, j.n', last):
            if kind == 'coordinator':
                if how in LOADS or how == 'returned':
                    continue        # the lens "files" and the conversation have them
                part = max([p for p in parts.values() if p.start <= ts and p.of == name] or [p for p in parts.values() if p.start <= ts], key=lambda p: p.start, default=None)
                part = part and part.name
            if part not in parts:
                continue
            line = dict(id=rec, **({} if kind == 'coordinator' else dict(agentId=name) if not folder else dict(sessionId=name, folder=folder)), timestamp=ts, how=how)
            line.update({x: y for x, y in dict(file=file, who=who, commit=commit).items() if y}, **json.loads(more or '{}'))
            if how == 'searched':       # one search can bring lines of many files: one line for it
                before, one = out[part][-1] if out[part] else {}, [x for x in (line.get('tree'), file, line.get('part')) if x]
                if before.get('how') == how and before['id'] == rec:
                    before['files'] += [one] if len(before['files']) < 40 else []
                    continue
                line = dict(line, files=[one])
                for x in ('file', 'tree', 'version', 'part', 'cut'):
                    line.pop(x, None)
            out[part].append(line)
        for part, found in out.items():
            path = lenses.lens_file(self.base, 'flow', part)
            if not os.path.exists(path):
                lenses.write_lens(self.base, 'flow', parts[part], [], self.maker, on=())
            conversation.append(path, conversation.encoded(found, lenses.SPACED), parts[part].start, parts[part].end)
        self.fact('exported', str(new))
        self.db.commit()


class Known:
    """The records of an agent that the index has already."""

    def __init__(self, index, agent):
        self.index, self.agent, self.here = index, agent, set()

    def __contains__(self, rec):
        return rec in self.here or self.agent is not None and self.index.one('select 1 from records where rec = ? and agent = ?', rec, self.agent) is not None

    def add(self, rec):
        self.here.add(rec)


def is_ours(files):
    """Whether a transcript is the curator's and the coordinator's: a person typed in it."""
    for p in files:
        with open(p, 'rb') as f:
            if re.search(rb'"kind": ?"human"', f.read(2 << 20)):
                return True
    return False


_history, _seen = None, set()


def _begin():
    global _history
    os.nice(10)
    _history = functools.lru_cache(None)(lenses.History)


def _digest(job):
    if job['agent']['kind'] != 'coordinator' and len(_seen) > 3000000:
        _seen.clear()
    return digest(job, _history, _seen)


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
    size = lambda x: sum(os.path.getsize(os.path.join(d, f)) for d, _, names in os.walk(x) for f in names)
    print('the newest record: %s; %d agents, %d records, %d passages, %d joints, %d commits; the index %d MB, the first container\'s copy %d MB, the lens %d MB' % (
        index.one('select max(end) from agents'), *(index.one('select count(*) from ' + x) for x in ('agents', 'records', 'blocks', 'joints', 'commits')), os.path.getsize(index.path) >> 20,
        size(index.folder + '/first') >> 20, size(index.base + '/flow') >> 20))


if __name__ == '__main__':
    main(*sys.argv[1:])
