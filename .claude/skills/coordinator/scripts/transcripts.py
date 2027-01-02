"""transcripts.py: all transcripts by the dates inside them, and each answer in them once. "workbench.py --transcripts" prints
them as a timeline, and week.py counts with them.

THE DATES come from the first and the last record of a transcript, not from its file. Git keeps no dates, so after a restore every
file carries the day of the restore. The curator asked for this on 24 December 2026 (2bc3c8bf-f4bf), and then it was one line of jq
over the parts of the conversation. It stands here for the raw transcripts, whose first records can lack a time:

  head -qn1 conversation/*.jsonl | jq -r '[.timestamp,.subtype//.type]|@tsv' | sort

A file's own date has one use: a file is never older than its last record, also after a restore. So one that is dated before a
time has nothing of after it, and is not opened.

WHAT IS READ: every session in every project folder of this container, with its clones, its agents and those of its workflows, and
each session that a shell started with claude -p; from the backup, what this container has lost; and the probe session's, from the
branch to which it backs itself up.

AN ANSWER COUNTS ONCE. Its records repeat its tokens, a clone's transcript opens with the answer that launched it, and a session that
was resumed, cloned or woken under another name holds the old answers again. All copies have one ID. The answer goes to the
coordinator if its transcript holds it, and else to the transcript that is no clone's and began first.

~/.cache/fortress-week/transcripts.sqlite keeps what was read, and only what is new in a file is read again. It can be deleted:
then a week takes a minute to read.
"""
import collections
import concurrent.futures
import json
import os
import sqlite3

import lenses

CACHE = os.path.expanduser('~/.cache/fortress-week')
PROBES = CACHE + '/probes'
BLOCK = 1 << 16
Transcript = collections.namedtuple('Transcript', 'first last where folder name files')        # where: here, backup or probe; folder: '' of an agent
Answer = collections.namedtuple('Answer', 'ts model input written hour cached output')          # hour: what of the written lives for an hour


def time_of(line):
    if b'"timestamp"' not in line:
        return None
    try:
        r = json.loads(line)
        return r.get('timestamp') if isinstance(r, dict) and isinstance(r.get('timestamp'), str) else None
    except ValueError:                              # the last line, while it is written
        return None


def ends(path):
    """The times of the first and the last record that has one."""
    with open(path, 'rb') as f:
        first = next((t for t in map(time_of, f) if t), '')
        size = back = f.seek(0, 2)
        while first and back:
            back = max(0, size - 4 * (size - back) - BLOCK)
            f.seek(back)
            lines = f.read(size - back).split(b'\n')
            last = next((t for t in map(time_of, reversed(lines if not back else lines[1:])) if t), None)
            if last:
                return first, max(first, last)
    return first, first


def answers_in(path, start):
    """The answers in a file from a byte on, {ID: Answer}, and the byte up to which its lines are whole."""
    out = {}
    with open(path, 'rb') as f:
        f.seek(start)
        for line in f:
            if not line.endswith(b'\n'):
                break
            start += len(line)
            if b'"usage"' not in line or b'"assistant"' not in line:
                continue
            try:
                r = json.loads(line)
            except ValueError:
                continue
            m = r.get('message')
            u = m.get('usage') if r.get('type') == 'assistant' and isinstance(m, dict) else None
            if u and m.get('id') and r.get('timestamp'):
                n = [u.get(x) or 0 for x in ('input_tokens', 'cache_creation_input_tokens')] + [(u.get('cache_creation') or {}).get('ephemeral_1h_input_tokens') or 0]
                n += [u.get(x) or 0 for x in ('cache_read_input_tokens', 'output_tokens')]
                out[m['id']] = joined(out.get(m['id']), Answer(r['timestamp'], m.get('model') or '', *n))
    return out, start


def joined(a, b):
    """One answer out of two records of it: the later ones know more of its output."""
    return b if a is None else Answer(min(a.ts, b.ts), b.model, *map(max, a[2:], b[2:]))


def files(roots=None):
    """[(where, folder, name, its files)]: this container's, what only the backup holds, and the probe session's."""
    live, backup, probes = roots or (os.path.expanduser('~/.claude/projects'), '/home/user/fortress-transcripts-blinded/projects', PROBES + '/projects')
    here = lenses.worker_files(live)
    out = [('here', *key, tuple(x)) for key, x in here.items()]
    for key, x in lenses.worker_files(backup).items():
        x = tuple(p for p in x if key not in here or '.until-' in p)    # an older copy, with what a cut has taken out of the file since
        out += [('backup', *key, x)] if x else []
    return out + [('probe', *key, tuple(x)) for key, x in lenses.worker_files(probes).items()]


def workers(many):
    return concurrent.futures.ProcessPoolExecutor(4) if many else concurrent.futures.ThreadPoolExecutor(1)


class Index:
    def __init__(self, path=CACHE + '/transcripts.sqlite', roots=None):
        if os.path.dirname(path):
            os.makedirs(os.path.dirname(path), exist_ok=True)
        self.roots, self.db = roots, sqlite3.connect(path, timeout=120)
        self.db.executescript('''
            create table if not exists file (n integer primary key, path text unique, size int, changed int, first text, last text, done int);
            create table if not exists answer (file int, id text, ts text, model text, input int, written int, hour int, cached int, output int, primary key (file, id)) without rowid;
            create index if not exists by_time on answer (ts);''')

    def timeline(self, a='', b='9999'):
        """The transcripts that have a record from a to b, by their first record."""
        known, out, new = {r[0]: r[1:] for r in self.db.execute('select path, size, changed, first, last from file')}, [], []
        every, since = files(self.roots), lenses.seconds(a) if a else 0
        for *_, paths in every:
            for p in paths:
                s = os.stat(p)
                if s.st_mtime >= since and known.get(p, ())[:2] != (s.st_size, s.st_mtime_ns):
                    new.append((p, s.st_size, s.st_mtime_ns))
        with workers(len(new) > 500) as pool:
            for (p, size, changed), (first, last) in zip(new, pool.map(ends, [x[0] for x in new], chunksize=50)):
                again = p in known and (size < known[p][0] or first != known[p][2])         # another file under the old name
                self.db.execute('insert into file (path, size, changed, first, last, done) values (?, ?, ?, ?, ?, 0) on conflict (path) do update set size = ?2, changed = ?3, first = ?4, last = ?5' + ', done = 0' * again, (p, size, changed, first, last))
                known[p] = size, changed, first, last
        self.db.commit()
        for where, folder, name, paths in every:
            there = [known[p] for p in paths if p in known and known[p][2]]
            if there and min(x[2] for x in there) < b and max(x[3] for x in there) >= a:
                out.append(Transcript(min(x[2] for x in there), max(x[3] for x in there), where, folder, name, paths))
        return sorted(out)

    def answers(self, a, b, first_of=lambda t: 1):
        """[(transcript, answer)] from a to b, each answer once. first_of ranks the transcripts that hold one answer: the least gets it."""
        found = self.timeline(a, b)
        of = {p: t for t in found for p in t.files}
        known = {r[0]: r[1:] for r in self.db.execute('select path, size, done, n from file')}
        todo = [(p, known[p][1] or 0) for p in of if p in known and known[p][0] != known[p][1]]
        for start in {p for p, done in todo if not done}:
            self.db.execute('delete from answer where file = ?', (known[start][2],))
        with workers(sum(known[p][0] - done for p, done in todo) > 1 << 26) as pool:
            for (p, done_before), (new, done) in zip(todo, pool.map(answers_in, *zip(*todo), chunksize=8) if todo else ()):
                n = known[p][2]
                held = {r[0]: Answer(*r[1:]) for r in self.db.execute('select id, ts, model, input, written, hour, cached, output from answer where file = ?', (n,))} if done_before else {}
                self.db.executemany('insert or replace into answer values (?, ?, ?, ?, ?, ?, ?, ?, ?)', [(n, one, *joined(held.get(one), x)) for one, x in new.items()])
                self.db.execute('update file set done = ? where path = ?', (done, p))
        self.db.commit()
        best, rank = {}, {}
        for one, p, *x in self.db.execute('select id, path, ts, model, input, written, hour, cached, output from answer join file on n = file where ts >= ? and ts < ?', (a, b)):
            t = of.get(p)
            if t is None:                           # a file that is gone, of a folder that somebody has deleted
                t = of[p] = lost(p)
            if t not in rank:
                rank[t] = first_of(t), t.first, t.last, t.name
            old = best.get(one)
            best[one] = (t if old is None or rank[t] < rank[old[0]] else old[0], joined(old and old[1], Answer(*x)))
        return list(best.values())


def lost(path):
    at = path.split('/projects/')[-1].split('/')
    name = at[-1].split('.')[0]
    return Transcript('~', '~', 'here', '' if 'subagents' in at else at[0], name[6:] if name.startswith('agent-') else name, (path,))
