#!/usr/bin/env python3
"""workbench.py: what the curator and the coordinator said to each other, the work in between and its numbers, for a study, a
post-mortem or one question. It joins the conversation and the lenses, and stores nothing.

  workbench.py                               what there is, and how to ask for each part
  workbench.py 2026-12-22T08:01 2026-12-22T09:30         who said what, and when, with the work in between
  workbench.py 2026-12-22T08:01 2026-12-22T09:30 --who both        the same without the work
  workbench.py 16e74bff -C 3                 a message with its three neighbours on both sides
  workbench.py 16e74bff..f2236d16            a stretch of one context; the ID of a context gives all of it
  workbench.py --grep 'nine questions' --short --last 10
  workbench.py 2026-12-22 --calls 'Bash(git commit*),Edit(*.md)'         calls, by the patterns of Claude Code's permissions

  workbench.py --parts 2026-12-22 now        the contexts in order: start, end, how each opened, the tokens before, the last
                                             record of the context before (in brackets where the transcript names none, and
                                             the filter found it), its file
  workbench.py --at 16e74bff now             the state at each: how full the context was, the model and the effort, and since
                                             the context opened: the tokens spent (input and written), messages, turns
  workbench.py --sum 2026-12-22 --by tool    sums of the coordinator's own work: also --by model, context or day, or none of
                                             them; --by worker: of its workers, by their kind and model. Tokens: input,
                                             written, cached, output. Of calls: the characters of their results, the tokens
                                             that these added to the context (measured for each answer, shared out by
                                             length), and the time that the calls took
  workbench.py --week                        how much of the subscription's week is used now, the pace of the last hour by what
                                             spent it, and when it runs out: the last three lines are enough. --hours 3: the
                                             pace over more; --fit: how well it meets the curator's usage pages; --meter COST
                                             [COST]: keep the cost_usd that get_session gives for this session, and for the
                                             probe session, and compare. week.py says what it counts and what it cannot see
  workbench.py --week 2026-12-25 2026-12-31  what a span of time went to, in points of the week and in tokens: the coordinator,
                                             its clones and workers, each workflow and kind of session; by itself the upkeep
                                             of the workbench, what runs without being asked for, with a line for each day.
                                             --grep WORDS: the single jobs with these words in their names, which is where an
                                             estimate for a like job comes from
  workbench.py --transcripts 2027-01-01      each transcript that was at work since then, or from one time to another: its first and its
                                             last record, by the dates inside, so that it holds after a restore from git too; what
                                             it took in that time, and the sum. --grep WORDS: those with these words in their name
                                             or path. Without a time: the timeline of all, by their dates alone, in seconds
  workbench.py --hand 16e74bff --grep POSITIONS          which files' texts had come into that context by then: read, loaded,
                                             given, or by a search. Of a program that opened files by
                                             itself, what it was run for
  workbench.py --hand 2026-12-23T19:07 P-165 Q-715       how near each piece of knowledge was then: in the context, in the
                                             index, in the repository, only in the conversation, or not known yet. A
                                             piece is an entry of the record, a file's path, or words of a line
  workbench.py --page 12bcb268               a context as a page of Markdown, to read on a phone: the work is folded, and a
                                             link with #ID reaches each message
  workbench.py --rows 2026-12-22T08:01       the lines of the conversation as they stand, for a query of your own
  workbench.py --workers 2026-12-22          a row for each worker that ran then, whenever it started; its id is
                                             the call that launched it: over 100 rows for a busy day
  workbench.py --inside a18717b01acbdde99 --short        a worker or a run (wf_...) in the same form
  workbench.py --brief a18717b01acbdde99     what a worker was told; --report: what it gave back
  workbench.py --commit 82a6177fb4 2026-12-23T19:07      where the conversation names a commit; of a moment, or an ID, the
                                             commit at which main stood
  workbench.py --named P-58                  all that the two said about an entry of the record, in order, each place with its
                                             message; also R-307, F-87, Q-719, 'PLAN item 18', 'batch 22c', a commit. The
                                             older forms count too, "row 307" as well as R-307; "perhaps" stands where the
                                             words do not tell. First stands where the entry went, and the calls that give its
                                             text of now, of then, and its history. R-30+ takes in what it was split into or
                                             merged with. A span can follow, then --short: a line for each place, with the
                                             words around it. Where readers have marked the talk (the lens "annotations"),
                                             each place says in which point it stands; --points takes another lens of theirs
  workbench.py --file-at explorations/coordinator/PLAN.md 2026-12-22T08:01        a file as main held it then
  workbench.py --trail explorations/coordinator/FACTS.md 2026-10-10 2026-10-14        the raw trail of a file: how it grew and
                                             shrank in git, day by day, and between that the curator's messages that name
                                             it; --grep for other words than its name, --all for every commit, no time for
                                             all of its history (trail.py). Where the entries have numbers, each day says how
                                             much came with new ones and how much in old ones. --count REGEX gives instead a
                                             line for each day: how many lines of the file held the pattern then
  workbench.py --raw 16e74bff --next 2       the raw record of an ID, a worker's too, and the two after it, in --limit characters
                                             (20000)

  Along the chain from the curator over the coordinator to the workers and back, by an index (flow.py, trace_flow.py).
  "inferred" marks a link that rests on equal words or on the time; any other is recorded. --all leaves nothing out:
  workbench.py --origin 'the brief holds, and it says so where it does'       who first typed a sentence, on whose order, out of
                                             which words, and each later place that took it over, changed or dropped it.
                                             FILE:LINE asks the same of a line on main
  workbench.py --agent a1a922aaa333f8942     what a worker was told and by whom, had in hand, wrote, and where that went; of a
                                             run (wf_...), a line for each agent
  workbench.py --touched explorations/coordinator/batch-roles/rung.md         who wrote a file, or a commit, and who read it
                                             afterwards
  workbench.py --up c503d060                 from words, an ID, an agent, a file or a commit, step by step up to the curator's
                                             message at the top of the chain
  workbench.py --down 45b9e9c7               from the same on to those who received it

  For a study, stage by stage:
  workbench.py --share 12bcb268              a context, or a stretch ID..ID, for a reader who is not to know its date,
                                             model, effort or size; it warns of words that tell them
  workbench.py --take conversation,files 12bcb268        lenses joined, in order of time; also of ID..ID or FROM TO. With
                                             annotations,glosses: what each stretch of a message does, on what topic, and a
                                             reader's sentence on it. What is owed, what a yes covered, what a worker has to know:
                                             annotate/marks.py asks these two
  workbench.py --check lines.jsonl           the faults of what a reader found: an ID, or words, that do not stand there
  workbench.py --put NAME lines.jsonl [PART...] --by 'Sonnet at medium, PROMPT@COMMIT' [--on conversation,files] [--again]
                                             the same check, then stores the lines as the lens NAME, in the files of their
                                             parts and of each PART that was read and gave nothing. "-" reads the lines from
                                             the standard input. --again replaces what the same step had stored
  workbench.py --stale                       the files of lenses whose ground has changed since

  Not for a question:  --read FILE prints a file of conversation/, or a raw transcript, which goes through the filter
  first;  --write DIR brings DIR/workbench up to date from the backup in DIR/projects, as the backup does after each push
  (the caller holds DIR/.backup.lock);  --dates DIR/workbench gives the files their dates again after a checkout.

A TIME is UTC: a day, 2026-12-22T14:05, with seconds, or "now". TO counts whole: a day to its end, a minute to its last
second. Without TO, the span is the day or the minute that FROM names; without FROM, the whole conversation. An ID is the
first twelve digits, with their dash, of the uuid that the transcript itself gives to the record, as 631d76d4-0faf. So a
search for it finds the same record in the raw transcript, in the conversation and in every lens. To ask, its first eight
digits are enough; write all twelve into a file. Options for the text:

  --who curator|coordinator|both, --grep REGEX    only messages: of one, of both, or those that hold REGEX in any letter case
  --final                  without the coordinator's texts between two calls, which the phone folds away
  --last N, --first N      so many of what the other options leave
  -C N, -A N, -B N         neighbours around, after or before; "--" stands where rows are left out
  --short                  one line for each row: its first words [...] its last
  --state                  the state at each message of the curator's, and what each block of work added to the context
  --session ID             one session;  --base DIR: the folder workbench/ in another place, alone

THE TEXT. A line that starts with "§" is the script's, and its second word says what it is. Every other line is a word of
the curator's or the coordinator's, whole and unchanged, up to the next "§" line. (A line of theirs that starts with "§"
gets a space before it.)

  § curator ID TIME typed|queued|page   at the time when it was sent. "read TIME" says when it reached the coordinator, if
                                        later: the texts from then on know it. Messages that waited together reach the
                                        coordinator joined; here each stands alone. A comment on a page has its thread
                                        and its place.
  § coordinator ID TIME                 "interim": between two calls, not the turn's end. "after notice": something else
                                        than a message started the turn: a worker's report, a check-in.
  § work ID TIME                        a block of tool calls: how long it took, up to the next line, the calls by tool, and
                                        what each was for: its description, or the tool and its target. [failed] and
                                        [refused] mark a call.
  § context, § state                    a context's opening; see --state.

THE THREE STAGES, each a file here. conversation.py filters a transcript: the words of both, what each call was for, and
the tokens, in the transcript's own fields, one file for each part between two compactions; its head lists the fields.
lenses.py makes and keeps the lenses, a folder each beside conversation/, with a file of the same name for the same part;
its head gives their lines. grow.py appends to both what a backup brought. This file makes the outputs. All lies in
workbench/ on the branch transcripts-blinded, and the live transcript is read for what is newer. What no file holds, such
as the words of a report or a tool's result, is in the raw transcript: --raw.

A Python script imports this file: load(FROM, TO) gives the contexts, each a list of its rows (rows.py says what a row
holds); states(context), sums(...), workers(...), near(...) and view(...) work on them.
"""
import argparse
import collections
import datetime
import fnmatch
import functools
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import conversation  # noqa: E402
import entries  # noqa: E402
import grow  # noqa: E402
import lenses  # noqa: E402
import week  # noqa: E402
from conversation import iso, seconds, text_of  # noqa: E402
from lenses import RECORD, Lock, chronology, git, say  # noqa: E402
from rows import ROWS, rows_of, short_id, squash, tokens  # noqa: E402

LIVE = os.path.expanduser('~/.claude/projects')
BACKUP = '/home/user/fortress-transcripts-blinded'
START = '2026-08-18'
TOKENS = ('input', 'written', 'cached', 'output')


# ---- the rows of the conversation ----

def is_id(x):
    return bool(re.fullmatch(r'[0-9a-f]{8}[0-9a-f-]*(\.\d+)?', x)) and not re.match(r'\d{4}-', x)


@functools.lru_cache(None)
def everything(base=None):
    """All parts in order of time, and the lines of those that no file of the base holds yet: the live transcript's last
    part, and what came since. With a base of its own, its files alone."""
    here = os.path.join(BACKUP, 'workbench') if base is None else base
    parts, held = {p.name: p for p in chronology(here)}, {}
    for name, lines, _ in grow.news(here, LIVE, list(parts.values())) if base is None else ():
        held[name] = lines
        parts[name] = lenses.part_of(name, lines[0], lines[-1]['timestamp'])
    if not parts:
        raise SystemExit('workbench.py: no conversation in %s. In a new container: git worktree add %s transcripts-blinded' % (here, BACKUP))
    return sorted(parts.values(), key=lambda p: p.start), held


def lines_of(part, base=None):
    held = everything(base)[1]
    return held[part.name] if part.name in held else lenses.lines(part.path)


@functools.lru_cache(300)
def rows(part, base=None):
    return rows_of(lines_of(part, base), part.of, part.part)


def load(a, b=None, session='', base=None, before=False):
    """The contexts that touch a to b, each a list of its rows in order of time. before: with those read that ended
    before a. base: a folder, to read the base there alone."""
    a, b = span(a, b)
    parts = [p for p in everything(base)[0] if p.start <= b and (before or p.end >= a) and p.of.startswith(session)]
    return [c for c in (rows(p, base) for p in parts) if c]


def part_named(c, base=None):
    """The part of a context, and the one that follows it in its session."""
    every = [p for p in everything(base)[0] if short_id(p.of) == c[0]['session']]
    n = next(n for n, p in enumerate(every) if p.part == c[0]['part'])
    return every[n], (every + [None])[n + 1]


@functools.lru_cache(8)
def raw_details(part, following, base=None):
    """What the raw records of a part tell beyond the conversation (lenses.details)."""
    live = part.of in lenses.transcripts(LIVE) and (part.path is None or part.open)
    root = LIVE if live and base is None else os.path.join(os.path.dirname(os.path.abspath(base)) if base else BACKUP, 'projects')
    return lenses.details(lenses.records(part, following, root))


def has_ended(c, base=None):
    return not part_named(c, base)[0].open


def locate(what, base=None):
    """The context and the row of an ID, or of the first digits of one, eight or more. A page's comment, a joined message
    and a call have their own."""
    if not is_id(what):
        raise SystemExit('workbench.py: an ID is eight digits or more, such as 1a2b3c4d or 1a2b3c4d-5e6f, not ' + what)
    head_, _, n = what.partition('.')
    head_ = short_id(head_)     # a whole uuid is welcome too
    parts, held = everything(base)
    hits = []
    for p in parts:
        if p.name in held:
            text = json.dumps(held[p.name], ensure_ascii=False).replace('": "', '":"')
        else:
            with open(p.path) as f:
                text = f.read()
        if 'id":"' + head_ in text:
            c = rows(p, base)
            hits += [(c, r) for r in c if r['id'].startswith(head_) and (r['id'].endswith('.' + n) if n else True) and r['kind'] != 'answer']
    ids = sorted({r['id'] for _, r in hits})
    if not hits:
        raise SystemExit('workbench.py: no line of the conversation has the ID %s; --raw looks for it in the raw transcripts' % what)
    if len(ids) > 1:
        raise SystemExit('workbench.py: %s fits several rows: %s' % (what, ', '.join('%s (%s of %s)' % (r['id'], r['kind'], stamp(r['ts'])) for _, r in hits)))
    return hits[0]


def clock(row):
    """When the coordinator could know a row: a message of the curator's at its reading."""
    return row.get('read') or row['ts']


def between(found, a, b=None):
    """The rows from a to b, of all the contexts, in order of time."""
    a, b = span(a, b)
    return sorted((r for c in found for r in c if a <= r['ts'] <= b), key=lambda r: r['ts'])


def span(a, b=None):
    """The first and the last instant of FROM to TO."""
    def clean(t):
        if t == 'now':
            return iso(datetime.datetime.now().timestamp())
        t = t.strip().replace(' ', 'T').rstrip('Z')
        if not re.fullmatch(r'\d{4}-\d\d-\d\d(T\d\d(:\d\d(:\d\d(\.\d{1,3})?)?)?)?', t):
            raise SystemExit('workbench.py: a TIME is UTC, such as 2026-12-22 or 2026-12-22T14:05, not ' + t)
        return t
    a, b = clean(a).rstrip('Z'), clean(b or a).rstrip('Z')
    return a + '0000-00-00T00:00:00.000'[len(a):] + 'Z', b + '9999-12-31T23:59:59.999'[len(b):] + 'Z'


# ---- the numbers ----

def size(answer):
    """How full the context was at an answer: its whole input."""
    return answer['input'] + answer['written'] + answer['cached']


def states(context):
    """Each row of a context with the state at that moment, before the row itself, in the order in which the
    coordinator came to know them. The one dict is changed as it goes: copy what you keep."""
    first = next((r for r in context if r['kind'] == 'answer'), {})
    s = dict(opened=context[0]['ts'], full=None, spent=0, output=0, messages=0, turns=0, answers=0, calls=0,
             model=first.get('model'), effort=first.get('effort'))
    for r in sorted(context, key=clock):
        yield r, s
        if r['kind'] == 'curator':
            s['messages'] += 1
        elif r['kind'] == 'answer':
            s.update(full=size(r), spent=s['spent'] + r['input'] + r['written'], output=s['output'] + r['output'], answers=s['answers'] + 1,
                     turns=s['turns'] + (r.get('stop') != 'tool_use'), model=r['model'], effort=r.get('effort'))
        elif r['kind'] == 'call':
            s['calls'] += 1


def state_at(found, what):
    """The state at a time, or at a row: for a text or a call, that of the answer that holds it."""
    if isinstance(what, dict):
        for c in found:
            if any(r is what for r in c):
                row = next((r for r in c if r['kind'] == 'call' and r['id'] == what['id']), what)
                aim, moving = row.get('answer', row['id']), states(c)
                for r, s in moving:
                    if r['id'] == aim and r['kind'] == ('answer' if 'answer' in row else row['kind']):
                        if 'answer' in row:
                            next(moving, None)      # s is the state after the answer now
                        return dict(s, now=clock(row))
        return None
    at = span(what)[0]
    s = None
    for r, s in states(max((c for c in found if c[0]['ts'] <= at), key=lambda c: c[0]['ts'], default=[])[:] or [dict(kind='', ts='')]):
        if clock(r) > at:
            break
    return dict(s, now=at) if s and s['opened'] else None


def grown(context, found):
    """The share of each call of a context in its growth, in tokens, by the call's ID. Between two answers the context grows
    by the first one's output and by what is new after it. That new part is measured; a call's share of it goes by the
    characters of its result, which the raw records give."""
    answers = [r for r in context if r['kind'] == 'answer']
    chars = {r['id']: r['chars'] for r in found if r['kind'] == 'answer'}
    after = {x['id']: size(y) - size(x) - x['output'] for x, y in zip(answers, answers[1:])}
    new = {x['id']: chars.get(y['id']) or 1 for x, y in zip(answers, answers[1:])}
    much = {r['id']: r.get('size', 0) for r in found if r['kind'] == 'call'}
    return {r['id']: after.get(r.get('answer'), 0) * much.get(r['id'], 0) / new.get(r.get('answer'), 1) for r in context if r['kind'] == 'call'}


def sums(found, a, b, by=None, base=None):
    """The sums from a to b, in all or by tool, model, context or day. The sizes and times of the results come from the
    raw transcripts."""
    a, b = span(a, b)
    out = collections.defaultdict(collections.Counter)
    for c in found:
        more = raw_details(*part_named(c, base), base) if by != 'model' else []
        share, more = grown(c, more), {r['id']: r for r in more if r['kind'] == 'call'}
        for r in c:
            if not a <= r['ts'] <= b:
                continue
            key = dict(tool=r.get('tool'), model='%s at %s' % (r.get('model'), r.get('effort')) if 'model' in r else None, day=r['ts'][:10],
                       context=c[0]['ts'][:16] + ' ' + c[0]['id']).get(by, 'all')
            if key and r['kind'] == 'call':
                x = more.get(r['id'], {})
                out[key].update(calls=1, failed='failed' in r, seconds=x.get('took', 0), characters=x.get('size', 0), grown=share[r['id']])
            elif key and r['kind'] == 'answer':
                out[key].update(answers=1, turns=r.get('stop') != 'tool_use', **{x: r[x] for x in TOKENS})
            elif key and r['kind'] == 'curator':
                out[key].update(messages=1)
    return out


def table(found, by=None):
    """The sums as lines: days and contexts in order of time, the others by what they cost."""
    show = {**{x: k for x in TOKENS + ('characters',)}, 'grown': lambda n: '+' + k(n), 'seconds': took}
    for key, c in sorted(found.items(), key=lambda x: x[0] if by in ('day', 'context') else -(x[1]['written'] or x[1]['grown'] or x[1]['calls'])):
        print('%s: %s' % (key, ', '.join('%s %s' % ({'grown': 'context', 'seconds': 'time'}.get(x, x), show.get(x, str)(c[x])) for x in (
            'messages', 'turns', 'answers', 'calls', 'failed', 'workers', *TOKENS, 'characters', 'grown', 'seconds') if c[x])))


def listing(parts):
    """The parts in order of time, a line each."""
    return '\n'.join('%s to %s  %s%s%s  %s' % (stamp(p.start), stamp(p.end), p.opened, ', %s before it' % k(p.full) if p.full else '', ', after ' + p.after if p.after else '', p.name) for p in parts) + '\n'


# ---- the workers ----

def workers(a, b=None, base=None):
    """The rows of the workers that ran from a to b, from the lens: one for each, whatever it was told later."""
    a, b = span(a, b)
    here = os.path.join(BACKUP, 'workbench') if base is None else base
    found = [r for p in sorted(glob.glob(here + '/workers/*.jsonl')) for r in lenses.lines(p)[1:]]
    return sorted((r for r in lenses.joined(found) if r['start'] <= b and r['end'] >= a), key=lambda r: r['start'])


def transcripts_of(name):
    """The transcripts of a worker, by its id, or of all the agents of a run."""
    for root in (LIVE, os.path.join(BACKUP, 'projects')):
        own = '*/*/subagents/workflows/%s/agent-*.jsonl' % name if name.startswith('wf_') else None
        found = [p for x in ([own] if own else ['*/*/subagents/agent-%s*.jsonl', '*/*/subagents/workflows/*/agent-%s*.jsonl', '*/%s*.jsonl', '*/%s*.jsonl.parts/*.jsonl'])
                 for p in glob.glob(os.path.join(root, x if own else x % name))]
        if found:
            out = collections.defaultdict(list)
            for p in sorted(found):
                out[re.match(r'(?:agent-)?([\w-]+)', os.path.basename(p.split('.jsonl')[0])).group(1)].append(p)
            return out
    raise SystemExit('workbench.py: no transcript of the worker or run ' + name)


def inside(name):
    """The rows inside a worker, or inside each agent of a run, through the filter: its brief stands for the messages."""
    out = []
    for one, files in transcripts_of(name).items():
        found = []
        for r in (json.loads(x) for p in files for x in open(p, 'rb') if x.strip()):
            text = conversation.text_of((r.get('message') or {}).get('content') if r.get('type') == 'user' else '')
            told = r.get('type') == 'user' and not r.get('isMeta') and not r.get('origin') and text and not text.startswith(('<', '['))
            found.append(json.dumps(dict(r, isSidechain=False, promptSource=None, **(dict(origin=dict(kind='human')) if told else {}))))
        for part, lines in conversation.Filter().parts(found):
            out.append([dict(r, kind='brief') if r.get('via') == 'typed' else r for r in rows_of(lines, one, part)])
    return [c for c in out if c]


def brief_and_report(name):
    """What a worker was told, and what it gave back."""
    for one, files in transcripts_of(name).items():
        briefs, report, worked = [], '', False
        for p in files:
            with open(p, 'rb') as f:
                for r in map(json.loads, f):
                    content = (r.get('message') or {}).get('content')
                    if r.get('type') == 'user' and not worked and not r.get('isMeta') and 'tool_result' not in str([b.get('type') for b in content if isinstance(b, dict)] if isinstance(content, list) else ''):
                        briefs.append(text_of(content))
                    elif r.get('type') == 'assistant':
                        for b in content or []:
                            given = b.get('input') or {}
                            if b.get('type') == 'text' and b['text'].strip():
                                report = b['text']
                            elif b.get('name') == 'SubagentHandback':
                                report = given.get('message') or ''
                            elif b.get('name') == 'StructuredOutput':
                                report = json.dumps(given, ensure_ascii=False, indent=1)
                        worked = worked or any(b.get('type') == 'tool_use' and b.get('name') not in ('Agent', 'Task') or b.get('type') == 'text' for b in content or [])
        yield one, '\n\n'.join(briefs), report


# ---- what the coordinator had in hand ----

def files_until(c, moment, base=None, programs=False):
    """The lines of the lens "files" of a context up to a moment, each with its time; of a part that no file holds yet, made on
    the spot. programs: also each call that ran a program whose files its command does not show, as the raw transcript tells."""
    part, following = part_named(c, base)
    path = lenses.lens_file(os.path.join(BACKUP, 'workbench') if base is None else base, 'files', part.name)
    found = lenses.lines(path)[1:] if os.path.exists(path) and (part.path and not part.open or base) else lenses.files_of(raw_details(part, following, base), history())
    time = {r['id']: r['ts'] for r in c if r['kind'] == 'call'}
    found = [dict(r, timestamp=r.get('timestamp') or time[r['id']]) for r in found if r.get('timestamp') or r['id'] in time]     # the live transcript can have grown since c was read
    if programs:
        found = sorted(found + [dict(id=r['id'], timestamp=r['ts'], file=None, how='program') for r in raw_details(part, following, base) if r['kind'] == 'call' and lenses.hidden(r, history())], key=lambda r: r['timestamp'])
    return [r for r in found if r['timestamp'] <= moment]


@functools.lru_cache(None)
def history():
    return lenses.History()


@functools.lru_cache(None)
def main_at(moment):
    return git('rev-list', '-1', '--first-parent', '--before=' + moment, 'main').stdout.decode().strip()


def lines_with(text, piece):
    """The numbers of the lines on which a piece of knowledge stands: an entry's, or those that hold its words, which may
    run over a line's end."""
    if re.fullmatch(r'[FPRQ]-\d+', piece):
        return [n for n in [lenses.entry_lines(text).get(piece, (0,))[0]] if n]
    every, words = text.split('\n'), squash(piece)
    return [n for n, x in enumerate(every, 1) if words in squash(x) or words in squash(' '.join(every[n - 1:n + 3])) and words not in squash(' '.join(every[n:n + 3]))]


def in_lens(found, path, piece, text):
    """The nearest way in which these lines of "files" held a piece: 3 whole, 2 perhaps, 1 only another part of its file, 0
    not at all; and the line."""
    at, best = lines_with(text, piece) if piece else [1, len(text.split('\n'))], (0, None)
    for r in found:
        if piece and piece in r.get('entries', ()):
            n = 3
        elif r['file'] != path:
            continue
        elif 'part' not in r:
            n = 2 if r.get('cut') or r.get('at') else 3
        else:
            m = re.fullmatch(r'(\d+-\d+(?: \d+-\d+)*)(, filtered)?', r['part'])
            there = m and all(any(int(p.split('-')[0]) <= x <= int(p.split('-')[1]) for p in m.group(1).split()) for x in at)
            n = 2 if not m or there and (m.group(2) or r.get('cut')) else 3 if there else 1
        if n > best[0]:
            best = n, r
    return best


CASES = ('in the context', 'perhaps in the context', 'the index led to it', 'in the repository', 'only in the conversation', 'nobody knew it yet')


def near(c, moment, piece, path=None, base=None):
    """How near a piece of knowledge was at a moment of a context: a dict with one of CASES as "stood", and what shows it;
    "before" names a call that had read it in the context before, which the compaction then closed. A piece is an entry of the record (P-165), or words, in the file of this path or in any; or a path alone."""
    commit = main_at(moment)
    text = lambda p: (history().text('%s:%s' % (commit, p)) or ('',))[0]
    if re.fullmatch(r'[FPRQ]-\d+', piece or ''):
        places = [RECORD[piece[0]]]
    elif path or piece and history().text('%s:%s' % (commit, piece)):
        places, piece = [path or piece], piece if path else None
    else:
        places = [x.split(':', 1)[1] for x in git('grep', '-lF', '--full-name', '-e', piece, commit, '--', ':/').stdout.decode('utf-8', 'replace').split('\n') if x]
    places = [p for p in places if text(p) and (not piece or lines_with(text(p), piece))]
    if not places:
        said = [r for x in load(START, moment, base=base) for r in x if piece and r['kind'] in ('curator', 'coordinator') and clock(r) <= moment and squash(piece).lower() in squash(r['text']).lower()]
        return dict(stood=CASES[4], by=said[0]['id'], timestamp=said[0]['ts']) if said else dict(stood=CASES[5])
    found = files_until(c, moment, base)
    n, r, p = max(((*in_lens(found, p, piece, text(p)), p) for p in places), key=lambda x: x[0])
    if n > 1:
        return dict(stood=CASES[3 - n], file=p, commit=commit, by=r['id'], timestamp=r['timestamp'], how=r['how'], **({'part': r['part']} if 'part' in r else {}))
    index = text('explorations/coordinator/INDEX.md')
    named = lambda p: p in RECORD.values() or p.startswith('.claude/skills/') or any(x in index for x in (p, re.sub('^explorations/(coordinator/)?', '', p)))
    p = next((p for p in places if named(p)), places[0])
    out = dict(stood=CASES[2 if named(p) else 3], file=p, commit=commit)
    seen = next((r for r in found if r['file'] == p), None)
    if seen:        # another part of the same file was there
        out.update(by=seen['id'], timestamp=seen['timestamp'], how=seen['how'], part=seen.get('part', ''))
    every = [x for x in everything(base)[0] if x.of == part_named(c, base)[0].of and x.start < c[0]['ts']]
    earlier = rows(every[-1], base) if every else []
    n, r = max((in_lens(files_until(earlier, '9', base), p, piece, text(p)) for p in places), key=lambda x: x[0]) if earlier else (0, None)
    return dict(out, before=r['id']) if n > 2 else out


def told_of(commit, base=None):
    """The messages and calls that name a commit, with their rows."""
    here = os.path.join(BACKUP, 'workbench') if base is None else base
    for path in glob.glob(here + '/commits/*.jsonl'):
        ids = {r['id'] for r in lenses.lines(path)[1:] if r['commit'] == commit}
        if ids:
            part = next(p for p in everything(base)[0] if p.name == os.path.basename(path)[:-6])
            yield from (r for r in rows(part, base) if r['id'] in ids and r['kind'] in ('curator', 'coordinator', 'call'))


def show_commit(what, base=None):
    """A commit with the places in the conversation that name it, or its merge into main; if nobody names it, what stands
    in the conversation just before its time. Of a moment, the commit at which main stood."""
    about = lambda x: git('show', '-s', '--format=%H %cI %s', x).stdout.decode('utf-8', 'replace').strip()
    if '-' in what or what == 'now':
        moment = clock(locate(what, base)[1]) if is_id(what) else span(what)[1 if what == 'now' else 0]
        return '%s: main stood at %s' % (what, about(main_at(moment)))
    full = git('rev-parse', '--verify', '--quiet', what + '^{commit}').stdout.decode().strip()
    if not full:
        return '%s: git knows no such commit' % what
    out, found = [about(full)], list(told_of(full, base))
    line = git('rev-list', '--first-parent', '--ancestry-path', '--boundary', full + '..main').stdout.decode().split()
    if not found and line and '-' + full not in line:
        out.append('nobody names it; it came to main with ' + about(line[-1].strip('-') if line[-1][0] != '-' else next(x for x in reversed(line) if x[0] != '-')))
        found = list(told_of(out[-1].split()[8], base))
    if not found:
        at = iso(int(git('show', '-s', '--format=%ct', full).stdout))
        out.append('nobody names it; before it stand')
        found = [r for c in load(at, at, base=base) for r in c if r['kind'] in ('curator', 'coordinator') and r['text'] != '.' and r['ts'] <= at][-3:]
    return '\n'.join(out + ['%s %s' % (head(r), short(r['text'])) for r in sorted(found, key=lambda r: r['ts'])])


# ---- what the talk names of the record ----

def places(found, asked, base=None, points=None):
    """{the ID of a message: its places that name one of these entries, or this commit}, from the lens "entries", and made on
    the spot where the lens lacks a part or is behind. Where readers have marked the talk, each says in which points it stands;
    points: their lens, if not "annotations", or its folder."""
    out, here = {}, os.path.join(BACKUP, 'workbench') if base is None else base
    commit = git('rev-parse', '--verify', '--quiet', asked[0] + '^{commit}').stdout.decode().strip() if re.fullmatch(r'[0-9a-f]{7,40}', asked[0]) else None
    want = {x.casefold() for x in asked}
    for c in found:
        part = part_named(c, base)[0]
        path = lenses.lens_file(here, 'commits' if commit else 'entries', part.name)
        lines = lenses.lines(path) if os.path.exists(path) else [{'on': {}}]
        if part.open or not part.path or lines[0]['on'].get('conversation') != lenses.hash_of(part.path):
            lines = [None] + (lenses.commits_of(lines_of(part, base), part.part) if commit else lenses.entries_of(lines_of(part, base), part.part, history()))
        text = {r['id']: r['text'] for r in c if r['kind'] in ('curator', 'coordinator')}
        for r in lines[1:]:
            if commit and r['commit'] == commit and r['id'] in text:
                out.setdefault(r['id'], []).extend(dict(at=[m.start(), m.end()], entry=r['hash']) for m in re.finditer(r['hash'] + r'(?![0-9a-f])', text[r['id']]))
            elif not commit and want & {x.casefold() for x in [r['entry'], *r.get('or', ())]}:
                out.setdefault(r['id'], []).append(r)
        if points or os.path.isdir(here + '/annotations'):
            add_points(out, '%s/%s' % (here, points or 'annotations') if '/' not in (points or '') else points, part, base)
    return out


def add_points(found, folder, part, base=None):
    """Tell each place the points that hold it, as "ID.n act". A point's range counts in the text of its whole record, in which
    several messages can stand joined; a message's own range starts after those before it."""
    if not os.path.isdir(folder):
        raise SystemExit('workbench.py: there is no folder ' + folder)
    path, shift = '%s/%s.jsonl' % (folder, part.name), {}
    held = {r['id']: r['points'] for r in lenses.lines(path)[1:]} if os.path.exists(path) else {}
    joined = {x.partition('.')[0] for x in found if '.' in x}
    for r in lines_of(part, base) if joined else ():
        if short_id(r['uuid']) in joined and r['type'] == 'user':
            whole, at = text_of(r['message']['content']).strip(), 0
            for n, (_, size) in enumerate((r.get('workbench') or {}).get('sent') or [], 1):
                shift['%s.%d' % (short_id(r['uuid']), n)] = at
                at += len(whole[at:]) - len(whole[at:][size:].strip())
    for one, those in found.items():
        for p in held.get(one.partition('.')[0], ()):
            for x in those:
                a, b = (y + shift.get(one, 0) for y in x['at'])
                if p['at'][0] < b and a < p['at'][1]:
                    x['points'] = x.get('points', []) + ['%s.%d %s' % (one.partition('.')[0], p['n'], p.get('act', ''))]


def place_of(x):
    """A place in the script's own words: the range, how the entry was written if not in today's form, whether that is sure, and
    in which points it stands."""
    return ', '.join(filter(None, ('%d:%d' % tuple(x['at']), x.get('form'), 'unsure' in x and 'perhaps: %s%s' % (x['unsure'], ''.join(', or ' + y for y in x.get('or', ()))), *(
        'point ' + y for y in x.get('points', ())))))


def around(text, at):
    """The words around a place, in its own line."""
    a, b = max(text.rfind('\n', 0, at[0]) + 1, at[0] - 110), min([y for y in [text.find('\n', at[1])] if y >= 0] + [len(text), at[1] + 130])
    return '%s%s«%s»%s%s' % ('…' if a and text[a - 1] != '\n' else '', text[a:at[0]], text[at[0]:at[1]], text[at[1]:b], '…' if text[b:b + 1] not in ('', '\n') else '')


def about_entry(key):
    """Where an entry of the record went, and the calls that give its text of now, of then and its history."""
    out, went = [], entries.moves(key, lambda p: git('show', 'main:' + p).stdout.decode('utf-8', 'replace'))
    tool, there = 'explorations/coordinator/tools/facts-extract.sh', "workbench.py --file-at %s TIME | grep -E '%s'"
    n = re.search(r'\d*$', key).group()
    if went:
        out.append('§ entry %s: %s' % (key, '; '.join(went)))
    if re.fullmatch(r'[FPR]-\d+', key):
        out.append("§ entry %s: now and before, %s '%s' 'history:%s'; at a time, %s" % (key, tool, key, key, there % (RECORD[key[0]], r'^\| %s \|' % n if key[0] == 'R' else '^- %s ' % key)))
    elif re.fullmatch(r'Q-\d+', key):
        out.append('§ entry %s: at a time, now too, %s' % (key, there % (RECORD['Q'], r'^(- )?(\*\*)?%s[.,]' % n)))
    elif key.startswith('PLAN item'):
        out.append('§ entry %s: at a time, now too, %s' % (key, there % ('explorations/coordinator/PLAN.md', r'^ *%s\. ' % n)))
    return out


# ---- shares and lenses ----

def stretch(what, base=None):
    """The context of an ID or of ID..ID, and the rows that it names: of a part's own ID, all of them."""
    a, _, b = what.partition('..')
    c, row = locate(a, base)
    end = locate(b, base) if b else (c, row)
    if end[0][0]['id'] != c[0]['id']:
        raise SystemExit('workbench.py: the two IDs stand in two contexts: ' + what)
    found = [r for r in c if r['kind'] not in ROWS]
    row, end = (next(r for r in found if r['id'] == x.get('block', x['id']) and r['kind'] == ('work' if x['kind'] == 'call' else x['kind'])) for x in (row, end[1]))
    return c, found if row['kind'] == 'context' and not b else found[found.index(row):found.index(end) + 1]


def share(what, base=None):
    """A context, or a stretch ID..ID of one, for a reader who is not to know its date, model, effort or size: the text, and
    the words in it that tell them all the same."""
    c, found = stretch(what, base)
    if not has_ended(c, base):
        raise SystemExit('workbench.py: the context %s has not ended, so a share of it would change' % c[0]['id'])
    text = view([c], found, blind=c[0]['ts'])
    return text, collections.Counter(re.findall(r'\b(?:Opus|Fable|Sonnet|Haiku)(?: \d(?:\.\d)?)?\b|\b20\d\d-\d\d-\d\d\b|\bxhigh\b|\b\d{2,3}K tokens\b', text))


def take(names, found, wanted, base=None):
    """These lenses of these rows joined, in order of time: after each line of the text the lines of the lenses about it."""
    here, out = os.path.join(BACKUP, 'workbench') if base is None else base, []
    for c in found:
        part, mine = part_named(c, base)[0], [r for r in wanted if r['context'] == c[0]['id']]
        if not mine:
            continue
        order, last = {x: r for r in reversed(c) for x in (r['id'].partition('.')[0], r['id'])}, ''        # a lens can name a record that holds several messages
        lines = [(r['ts'], 0, view([c], [r]).strip('\n')) for r in mine] if 'conversation' in names else []
        a, b = mine[0]['ts'], max(r['ts'] for r in c) if mine[-1] is [r for r in c if r['kind'] not in ROWS][-1] else mine[-1]['ts']
        whole = mine[0]['kind'] == 'context'
        for name in names:
            path = lenses.lens_file(here, name, part.name)
            for r in lenses.lines(path)[1:] if name != 'conversation' and os.path.exists(path) else ():
                last = r.get('timestamp') or (order.get(r['id']) or {}).get('ts') or last
                blocks = {x['block'] for x in c if x['kind'] == 'call' and x['id'] == r['id']}
                if whole or a <= last <= b or blocks & {x['id'] for x in mine}:
                    said = {x: y for x, y in r.items() if x not in ('id', 'timestamp')}
                    lines.append((last, 1, '§ %s %s %s %s' % (name, r['id'], stamp(last), '; '.join('%s: %s' % (x, y if isinstance(y, str) else json.dumps(y, ensure_ascii=False)) for x, y in said.items()))))
        out += [x[2] for x in sorted(lines, key=lambda x: x[:2])]
    return '\n'.join(x for x in out if x) + '\n'


def file_at(path, t):
    """A file of the repository as main held it at a time, and the commit."""
    top = git('rev-parse', '--show-toplevel').stdout.decode().strip()
    commit = git('rev-list', '-1', '--first-parent', '--before=' + span(t)[0], 'main').stdout.decode().strip()
    return commit, git('-C', top, 'show', '%s:%s' % (commit, path)).stdout.decode('utf-8', 'replace')


# ---- the text ----

def k(n):
    return '?' if n is None else '%.1fM' % (n / 1e6) if abs(n) >= 1e6 else '%dK' % round(n / 1000)


def stamp(ts):
    return ts[:19].replace('T', ' ') + 'Z'


def took(n):
    return '%dh%02dm' % (n // 3600, n % 3600 // 60) if n >= 3600 else '%dm%02ds' % (n // 60, n % 60) if n >= 60 else '%ds' % n


def state_line(s):
    return 'context %s, %s after it opened; %s spent since then; %d messages of the curator\'s and %d turns before; %s at %s' % (
        k(s['full']), took(max(0, seconds(s['now']) - seconds(s['opened']))), k(s['spent']), s['messages'], s['turns'], s['model'] or '?', s['effort'] or '?')


def head(r, blind=None):
    """The head line of a row; blind: the time from which its own is counted."""
    page, how = r.get('via') == 'page', []
    if page:
        how.append('page ' + r['thread'])
    elif r['kind'] == 'curator':
        how.append(r['via'])
    elif r['kind'] == 'coordinator':
        how += ['interim'] * (not r['final']) + ['after notice'] * (r['after'] == 'notice')
    if r['kind'] == 'curator' and seconds(r['read']) - seconds(r['ts']) >= 5:
        how.append('read ' + stamp(r['read'])[0 if r['read'][:10] != r['ts'][:10] else 11:])
    if r['kind'] == 'curator' and r.get('page'):
        how.append('at ' + r['page'])
    if blind:
        return ' '.join(filter(None, ('§', r['kind'], r['id'], '+' + took(max(0, seconds(r['ts']) - seconds(blind))), ', '.join(x for x in how if not x.startswith('read ')))))
    return ' '.join(filter(None, ('§', r['kind'], r['id'],
                                  stamp(r['ts']), ', '.join(how))))


def doing(block, calls):
    """What a block of tool calls was: how long it took and its calls by tool, and what each call was for."""
    said = []
    for c in calls:
        what = (dict(Agent='Agent %s: ' % c.get('worker')).get(c['tool'], '') + c['text']) + (' [%s]' % c['failed'] if c.get('failed') else '')
        if said and said[-1][0] == what:
            said[-1][1] += 1
        else:
            said.append([what, 1])
    end = max(seconds(c['ts']) + c.get('took', 0) for c in calls)
    return '%s, %d call%s (%s)' % (took(end - seconds(block['ts'])), len(calls), 's' * (len(calls) > 1),
                                   ', '.join('%s %d' % t for t in collections.Counter(c['tool'] for c in calls).most_common())
                                   ), [w + (' x%d' % n if n > 1 else '') for w, n in said]


def work(block, calls, grew, blind=None):
    """One line for a block of tool calls."""
    much, said = doing(block, calls)
    return '%s %s%s: %s' % (head(block, blind), much, ', context %+dK' % round(grew / 1000) if grew is not None and not blind else '', '; '.join(said))


def marked(text, lines=False):
    """Words as Markdown that GitHub shows whole: "<" stays a character outside code, a fence ends with its message, and
    with lines each line stays one."""
    out, fence = [], ''
    for x in text.split('\n'):
        mark = re.match(r' {0,3}(```+|~~~+)', x)
        if mark and not fence:
            fence = mark.group(1)
        elif fence:
            fence = '' if mark and mark.group(1).startswith(fence) and x.strip() == mark.group(1) else fence
        else:
            x = ''.join(y if n % 2 else y.replace('<', '&lt;') for n, y in enumerate(re.split(r'(`+[^`]+`+)', x))) + '  ' * lines
        out.append(x)
    return '\n'.join(out + [fence] * bool(fence))


def page(context):
    """One context as a page for GitHub, to be read on a phone: each message under a heading, the work folded."""
    calls, out, day = collections.defaultdict(list), [], ''
    for r in context:
        if r['kind'] == 'call':
            calls[r['block']].append(r)
    for r in sorted((r for r in context if r['kind'] not in ROWS), key=lambda r: r['ts']):
        kind, one, date, time, how = (head(r).split(' ', 5) + [''])[1:6]
        if r.get('text') == '.' and kind == 'coordinator':
            continue
        if date != day:
            day = date
            out.append('## ' + day)
        name = '<a id="%s"></a>%s %s' % (one, kind, time)
        if kind == 'work':
            much, said = doing(r, calls[one])
            out.append('<details><summary>%s %s</summary>\n\n%s\n\n</details>' % (name, much, '\n'.join('- ' + marked(x) for x in said)))
        elif kind in ('curator', 'coordinator'):
            out.append('%s %s <sub>%s</sub>' % ('###' if kind == 'curator' else '####', name, marked(', '.join(filter(None, (one, how))))))
            out.append(marked(r['text'], kind == 'curator'))
        else:
            out.append('<sub>%s of session %s, opened by %s</sub>' % (name, r['session'], r['text']))
    return '\n\n'.join(out) + '\n'


def chosen(rows, hits, before=0, after=0):
    """The hits with their neighbours; None where rows are skipped."""
    places = {id(r): n for n, r in enumerate(rows)}
    wanted = sorted({m for h in hits for m in range(max(0, places[id(h)] - before), min(len(rows), places[id(h)] + after + 1))})
    out = []
    for n, m in enumerate(wanted):
        if n and wanted[n - 1] != m - 1 and (before or after):
            out.append(None)
        out.append(rows[m])
    return out


def short(text):
    lines = [x for x in text.split('\n') if x.strip()] or ['']
    first, last = lines[0][:140], lines[-1][-60:] if len(lines) > 1 else ''
    return first + (' [...] ' + last if last else '…' if len(lines[0]) > 140 else '')


def view(found, wanted=None, states_too=False, blind=None, brief=False, named=None):
    """The contexts as text, or these rows of them. states_too: with the state at each message of the curator's and what each
    block of work added to the context. brief: one line for each row. blind: a time from which every other is counted; no
    date, model, effort or size of the context stands in the script's lines then. named: places() of the messages; brief, each
    has a line of its own then."""
    calls, grew, moment = collections.defaultdict(list), {}, {}
    for c in found:
        answers = [r for r in c if r['kind'] == 'answer']
        place = {r['id']: n for n, r in enumerate(answers)}
        for r in c:
            if r['kind'] == 'call':
                calls[r['block']].append(r)
        for r in c if states_too else ():
            if r['kind'] == 'work':
                x, y = place.get(calls[r['id']][0].get('answer')), place.get(calls[r['id']][-1].get('answer'), len(answers)) + 1
                if x is not None and y < len(answers):
                    grew[r['id']] = size(answers[y]) - size(answers[x])
        if states_too:
            moment.update({r['id']: state_line(dict(s, now=clock(r))) for r, s in states(c) if r['kind'] == 'curator'})
    wanted = sorted((r for c in found for r in c if r['kind'] not in ROWS), key=lambda r: r['ts']) if wanted is None else wanted
    out = []
    for r in wanted:
        kind = r and r['kind']
        if r is None:
            out.append('--')
        elif kind == 'work':
            line = work(r, calls[r['id']], grew.get(r['id']), blind)
            out.append(short(line) if brief else line)
        elif kind == 'call':
            i = r.get('input') or {}
            out.append('%s %s: %s | %s' % (head(r, blind), r['tool'], r['text'], squash(str(i.get('command') or next(iter(i.values()), '')))[:400]))
        elif kind == 'context':
            out.append('%s opened by %s' % (head(r, blind) if blind else '%s of session %s,' % (head(r), r['session']), r['text']))
        elif kind not in ('curator', 'coordinator', 'brief'):
            out.append(head(r, blind) + ' ' + r['text'])
        elif brief and r['id'] in (named or ()):
            out += ['%s [%s] %s' % (head(r, blind), place_of(x), around(r['text'], x['at'])) for x in named[r['id']]]
        elif kind != 'coordinator' or r['text'] != '.':
            out.append(('\n' if kind == 'curator' and not brief else '') + head(r, blind) + (' ' + short(r['text']) if brief else ''))
            if r['id'] in moment:
                out.append('§ state ' + moment[r['id']])
            if r['id'] in (named or ()):
                out.append('§ named ' + '; '.join('%s [%s]' % (x['entry'], place_of(x)) for x in named[r['id']]))
            if not brief:
                out.append(re.sub(r'^§', ' §', r['text'], flags=re.M))
    return '\n'.join(out).strip('\n') + '\n' if out else ''


def is_call(row, patterns):
    """Whether a call fits one of the patterns, in the form of Claude Code's permissions: Edit, Bash(git commit*), Read(*.md)."""
    i = row.get('input') or {}
    texts = [re.sub(r'^/home/user/fortress/', '', str(y)) for y in i.values()]
    if row['tool'] == 'Bash':
        texts += [x.strip() for x in re.split(r'[;&|\n]+', i.get('command') or '')]
    for tool, _, inner in re.findall(r'([\w*]+)(\(((?:[^()]|\([^()]*\))*)\))?', patterns):
        if fnmatch.fnmatchcase(row['tool'], tool) and (not inner or any(fnmatch.fnmatchcase(x, inner.replace(':*', '*')) for x in texts)):
            return True
    return False


def with_inputs(c, base=None):
    """A context with the whole inputs of its calls, commands too, from the raw records."""
    whole = {r['id']: r['input'] for r in raw_details(*part_named(c, base), base) if r['kind'] == 'call'}
    return [dict(r, input={x: y for x, y in whole[r['id']].items() if x not in ('content', 'new_string', 'old_string', 'prompt', 'script', 'description')}) if r['kind'] == 'call' and r['id'] in whole else r for r in c]


def overview(base=None):
    """What there is, and the call that shows each part."""
    found = load(START, 'now', base=base)
    c, count = found[-1], collections.Counter(r['kind'] for x in found for r in x)
    return '\n'.join([
        '%d contexts from %s to %s, in %d sessions     --parts lists them' % (len(found), stamp(found[0][0]['ts']), stamp(max(map(clock, c))), len({x[0]['session'] for x in found})),
        '  %d messages of the curator\'s     --who curator' % count['curator'],
        '  %d texts of the coordinator\'s    --who coordinator; --final for those that ended a turn' % count['coordinator'],
        '  %d blocks of work, %d calls       --calls "Bash(git commit*)"' % (count['work'], count['call']),
        'The current context: %s, since %s     workbench.py %s, or --at now' % (c[0]['id'], stamp(c[0]['ts']), c[0]['id']),
        'Its last messages     --last 5', '--help shows every call.']) + '\n'


# ---- the raw records ----

def raw_record(one, more, limit):
    """Print the raw record of an ID, and the records after it: every long string is cut."""
    if not is_id(one):
        raise SystemExit('workbench.py: an ID is eight digits or more, such as 1a2b3c4d or 1a2b3c4d-5e6f, not ' + one)
    needles = [b'"%s":"%s' % (x, one.partition('.')[0].encode()) for x in (b'uuid', b'id')]       # a record's, or a page's comment's
    found = []
    for needle in needles:
        for root in (LIVE, os.path.join(BACKUP, 'projects')):
            for path in (p for files in lenses.transcripts(root).values() for p in files):
                at = lenses.find(path, needle)
                if at >= 0:
                    with open(path, 'rb') as f:
                        f.seek(at)
                        found = [(path, x) for x, _ in zip(f, range(more + 1))]
                    break
            if found:
                break
        if not found:
            n = next((n for n, x in enumerate(lenses.first_lines()) if needle in x), None)
            found = [('%s, the first session' % lenses.FIRST, x) for x in lenses.first_lines()[n:n + more + 1]] if n is not None else []
        if found:
            break
    if not found:       # a worker's: the index of the chain knows where it stands
        import flow
        import trace_flow
        t = trace_flow.Trace(flow.Index().open()) if os.path.exists(flow.Index().path) else None
        there = t and t.record(one.partition('.')[0]) and t.place_of(t.record(one.partition('.')[0]))
        if there:
            with open(there[0], 'rb') as f:
                f.seek(there[1])
                found = [(there[0], x) for x, _ in zip(f, range(more + 1))]
    for path, line in found:
        if limit <= 0:
            break
        text = json.dumps(cut(json.loads(line), max(200, limit // 10)), ensure_ascii=False, indent=1)
        print('--- %s\n%s' % (path, text if len(text) <= limit else text[:limit] + '\n(cut: --limit N shows more)'))
        limit -= len(text)
    if not found:
        print('%s: no record in the transcripts that this clone holds' % one)


def cut(v, size):
    if isinstance(v, str):
        return v if len(v) <= size else '%s… (%d characters more)' % (v[:size], len(v) - size)
    if isinstance(v, dict):
        return {x: cut(y, size) for x, y in v.items()}
    return [cut(y, size) for y in v] if isinstance(v, list) else v


def read_file(path):
    """The contexts of a file of the conversation, or of a raw transcript, which goes through the filter first."""
    with open(path, 'rb') as f:
        whole = f.read().split(b'\n')
    guid = re.search(r'([0-9a-f]{8}-[0-9a-f]{4})?', os.path.basename(path)).group(0) or 'a file'
    if not any(b'"sessionId"' in x[:3000] for x in whole[:20]):
        return [rows_of([json.loads(x) for x in whole if x], guid, (os.path.basename(path).split('.') + ['start'])[1])]
    return [c for c in (rows_of(lines, guid, name) for name, lines in conversation.Filter().parts(whole)) if c]


# ---- the command line ----

# What each command takes besides what it looks at; anything else beside it is refused, since it would do nothing.
SHOWN = {'who', 'grep', 'calls', 'final', 'last', 'first', 'around', 'after', 'before', 'short', 'state', 'session', 'base'}
TAKES = dict(parts={'session', 'base'}, at={'session', 'base'}, sum={'by', 'session', 'base'}, rows={'session', 'base'}, workers={'base'}, raw={'next', 'limit'},
             take={'session', 'base'}, named=SHOWN - {'calls', 'state'} | {'points'}, share={'base'}, page={'base'}, hand={'grep', 'session', 'base'}, commit={'base'}, brief=set(), report=set(), file_at=set(), trail={'grep', 'all', 'base', 'count'},
             put={'by', 'on', 'again', 'base'}, check={'base'}, stale={'base'}, dates=set(), write=set(),
             origin={'all', 'base'}, agent={'all', 'base'}, touched={'all', 'base'}, up={'all', 'base'}, down={'all', 'base'},
             inside=SHOWN - {'session', 'base'}, read=SHOWN - {'session', 'base'}, week={'hours', 'fit', 'meter', 'grep'}, transcripts={'grep'})


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, usage='workbench.py [COMMAND] [TIME [TIME] | ID | ID..ID | FILE] [OPTIONS]')
    p.format_help = lambda: __doc__     # argparse's own list of the options would name them without a word on them
    p.add_argument('what', nargs='*')
    for name in TAKES:
        p.add_argument('--' + name.replace('_', '-'), action='store_true')
    p.add_argument('--who', choices=('curator', 'coordinator', 'both'))
    for name, meta in (('--by', 'WHAT'), ('--on', 'LENSES'), ('--grep', 'REGEX'), ('--calls', 'PATTERNS'), ('--session', 'ID'), ('--base', 'DIR'), ('--points', 'FOLDER'), ('--count', 'REGEX')):
        p.add_argument(name, metavar=meta)
    p.add_argument('--hours', type=float, metavar='N')
    p.add_argument('--meter', nargs='+', metavar='COST')
    for name in ('--final', '--short', '--state', '--again', '--fit', '--all'):
        p.add_argument(name, action='store_true')
    for flags in (('--last',), ('--first',), ('-C', '--around'), ('-A', '--after'), ('-B', '--before'), ('--next',), ('--limit',)):
        p.add_argument(*flags, type=int, metavar='N')
    o = p.parse_args()
    given = {x for x, y in vars(o).items() if y not in (None, False, []) and x != 'what'}
    commands = sorted(given & set(TAKES))
    if len(commands) > 1:
        p.error('give one command: --' + ' or --'.join(commands))
    command = commands[0] if commands else None
    idle = given - {command} - (TAKES[command] if command else SHOWN)
    if idle:
        p.error('%s does nothing with %s' % (', '.join('--' + x for x in sorted(idle)), '--' + command.replace('_', '-') if command else 'the text'))
    if o.calls and (o.who or o.grep or o.final):
        p.error('--calls shows calls, --who, --grep and --final show messages: give one of the two')
    if o.last and o.first:
        p.error('give --last or --first')
    if o.who == 'curator' and o.final:
        p.error('--final is about the coordinator\'s texts, --who curator leaves them out')
    if o.sum and o.by not in (None, 'tool', 'model', 'context', 'day', 'worker'):
        p.error('--sum --by tool, model, context, day or worker')
    os.nice(10)
    here = o.base or os.path.join(BACKUP, 'workbench')
    if command and not o.what and command not in ('parts', 'stale', 'week', 'transcripts'):
        p.error('--%s needs a TIME, an ID or a FILE' % command.replace('_', '-'))
    if command in ('origin', 'agent', 'touched', 'up', 'down'):
        import trace_flow
        for x in o.what:
            print('\n'.join(trace_flow.ask(command, x, o.base, o.all)))
    elif o.week:
        a = [span(x) for x in o.what]
        week.main(sys.modules[__name__], o.hours or 1, o.fit, o.meter or (), (a[0][0], min(a[-1][1], span('now')[0])) if a else (), o.grep)
    elif o.transcripts:
        a = [span(x) for x in o.what]
        week.fetched()
        week.timeline(sys.modules[__name__], *((a[0][0], a[-1][1] if a[1:] else span('now')[1]) if a else ()), words=o.grep)
    elif o.write:
        grow.write(o.what[0])
    elif o.dates:
        with Lock(o.what[0]):
            print('%d files written anew, the oldest part first in each folder' % lenses.set_dates(o.what[0]))
    elif o.put or o.check:
        store(p, o, here)
    elif o.stale:
        print('\n'.join(lenses.stale(here)) or 'no lens is stale')
    elif o.raw:
        for one in o.what:
            raw_record(one, o.next or 0, o.limit or 20000)
    elif o.share:
        for x in o.what:
            text, told = share(x, o.base)
            sys.stdout.write(text)
            say('the words themselves tell: ' + ', '.join('%s x%d' % t for t in told.most_common(12)) if told else 'no model, effort or date in the words')
    elif o.page:
        for x in o.what:
            sys.stdout.write(page(locate(x, o.base)[0]))
    elif o.commit:
        print('\n'.join(show_commit(x, o.base) for x in o.what))
    elif o.file_at:
        if len(o.what) != 2:
            p.error('--file-at PATH TIME')
        commit, text = file_at(*o.what)
        say('main stood at %s then' % commit[:10])
        sys.stdout.write(text)
    elif o.trail:
        if len(o.what) > 3:
            p.error('--trail PATH [FROM [TO]]')
        import trail
        path, a, b = (o.what + [None] * 2)[:3]
        end = b or (a if a and len(a) == 10 and len(o.what) == 2 else 'now')
        sys.stdout.write(trail.counted(sys.modules[__name__], path, o.count, a, end) if o.count else trail.trail(sys.modules[__name__], path, a, end, o.grep, o.all, o.base))
    elif o.brief or o.report:
        for x in o.what:
            for one, brief, report in brief_and_report(x):
                print('§ %s of %s\n%s\n' % ('brief' if o.brief else 'report', one, brief if o.brief else report))
    elif o.at or o.hand:
        moments = [x for x in o.what if is_id(x) or re.match(r'\d{4}-\d\d|now$', x)]
        for x in moments:
            if is_id(x):
                c, row = locate(x, o.base)
                found, moment = [c], clock(row)
            else:
                found, row, moment = load(x, x, o.session or '', o.base, before=True), x, span(x)[0]
            c = max((c for c in found if c[0]['ts'] <= moment), key=lambda c: c[0]['ts'], default=None)
            if o.at:
                s = state_at(found, row)
                print('%s: %s' % (x, 'at %s, %s' % (stamp(s['now']), state_line(s)) if s else 'nothing before it'))
            elif len(moments) < len(o.what):
                for piece in [y for y in o.what if y not in moments]:
                    r = near(c, moment, piece, base=o.base)
                    print('%s: %s%s' % (piece, r.pop('stood'), ''.join('; %s %s' % (y, stamp(z) if y == 'timestamp' else z[:10] if y == 'commit' else z) for y, z in r.items())))
            else:
                said = {r['id']: r['text'] for r in c or () if r['kind'] == 'call'}
                for r in files_until(c, moment, o.base, programs=True) if c else ():
                    line = '%s %s %s %s' % (r['id'], stamp(r['timestamp']), r['how'], (r['file'] or said.get(r['id'], '')) + ''.join('; %s %s' % (y, z if isinstance(z, str) else ' '.join(z) if isinstance(z, list) else 'yes') for y, z in r.items() if y not in ('id', 'timestamp', 'how', 'file')))
                    if not o.grep or re.search(o.grep, line, re.I):
                        print(line[:1500])
    else:
        show(p, o, command)


def store(p, o, here):
    """--put NAME LINES [PART...], and --check LINES."""
    if o.put and (len(o.what) < 2 or not o.by):
        p.error('--put NAME LINES [PART...] --by "MODEL at EFFORT, PROMPT@COMMIT"')
    try:
        with sys.stdin if o.what[-1 if o.check else 1] == '-' else open(o.what[0 if o.check else 1]) as f:
            found = [json.loads(x) for x in f if x.strip()]
    except ValueError as e:
        raise SystemExit('workbench.py: a line is no JSON: %s' % e)
    if o.check:
        faults, wrote = lenses.check(here, found)[0], None
    else:
        with Lock(here):
            faults, wrote = lenses.put(here, o.what[0], found, o.by, tuple((o.on or 'conversation').split(',')), o.what[2:], o.again)
    print('\n'.join(faults + ['%d lines, %d faults%s' % (len(found), len(faults), '; nothing written' if faults and o.put else '')]))
    if wrote is not None and not faults:
        print('%s: %d files written; the lens is %s' % (o.what[0], len(wrote), 'permanent: the next backup keeps it' if lenses.is_permanent(here, o.what[0]) else
              'on trial, on this machine only. A line "!/%s/" in workbench/.gitignore makes it permanent' % o.what[0]))
    sys.exit(bool(faults))


def show(p, o, command):
    """The commands that take a span: the text, the lines, the lenses, the sums, the workers."""
    base, a, b, hits, names, marks = o.base, None, None, None, [], None
    if o.named:
        asked = o.what.pop(0)
        key = re.sub(r'\+$', '', asked)
        key = key.upper() if re.fullmatch(r'[fprq]-\d+', key) else key
        told = about_entry(key)
        others = sorted(set(re.findall(r'\b[FPR]-\d+', told[0])) - {key}) if asked.endswith('+') and told and key[1] == '-' else []
    if o.take:
        names = o.what.pop(0).split(',')
        for x in names:
            if x != 'conversation' and not os.path.isdir('%s/%s' % (base or os.path.join(BACKUP, 'workbench'), x)):
                p.error('there is no lens ' + x)
    if o.read:
        found = [c for x in o.what for c in read_file(x)]
    elif o.inside:
        found = [c for x in o.what for c in inside(x)]
    elif o.what and is_id(o.what[0].partition('..')[0]):
        if len(o.what) > 1:
            p.error('give one ID, or ID..ID')
        c, hits = stretch(o.what[0], base)
        found = [c]
        a, b = min(r['ts'] for r in c)[:19], max(map(clock, c))[:19]        # a message can have been sent before its context opened
    else:
        if len(o.what) > 2:
            p.error('give FROM and TO, no more')
        a, b = (o.what + o.what)[:2] if len(o.what) == 1 else o.what or (START, 'now')
        if o.parts:
            x, y = span(a, b)
            return sys.stdout.write(listing([p for p in everything(base)[0] if p.start <= y and p.end >= x and p.of.startswith(o.session or '')]))
        if not o.what and not (command or o.grep or o.who or o.calls or o.final or o.last or o.first or o.state):
            return sys.stdout.write(overview(base))
        found = load(a, b, o.session or '', base)
    if o.workers or o.by == 'worker':
        ran = workers(a, b, base)
        if o.workers:
            return print('\n'.join(json.dumps(r, ensure_ascii=False) for r in ran))
        by = collections.defaultdict(collections.Counter)
        for r in ran:
            kind = 'headless' if 'sessionId' in r else 'workflow' if 'runId' in r else 'clone' if r.get('agentType') == 'fork' else r.get('agentType')
            by['%s, %s at %s' % (kind, r['model'].replace('claude-', ''), r.get('effort'))].update(workers=1, answers=r['answers'], calls=r['calls'], **tokens(r['usage']))
        return table(by)
    if not found:
        raise SystemExit('workbench.py: nothing there')
    if o.sum:
        return table(sums(found, a, b, o.by, base), o.by)
    if o.rows:
        x, y = span(a, b)
        return print('\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for c in found for r in lines_of(part_named(c, base)[0], base) if x <= r['timestamp'] <= y))
    if o.calls:
        found = [with_inputs(c, base) for c in found] if not (o.read or o.inside) else found
    kinds = [r for r in (between(found, a, b) if a else [r for c in found for r in c]) if r['kind'] != 'answer']
    if o.take:
        return sys.stdout.write(take(names, found, [r for r in kinds if r['kind'] != 'call' and (hits is None or any(r is h for h in hits))], base))
    shown = sorted((r for r in kinds if r['kind'] != 'call' and (r['kind'] != 'work' or not o.calls) or r['kind'] == 'call' and o.calls), key=lambda r: r['ts'])
    ids = None if hits is None else {(h['kind'], h['id']) for h in hits}
    hits = [r for r in shown if ids is None or (r['kind'], r['id']) in ids or r['kind'] == 'call' and ('work', r['block']) in ids]
    if o.calls:
        hits = [r for r in hits if r['kind'] == 'call' and is_call(r, o.calls)]
    elif o.who or o.grep:
        hits = [r for r in hits if r['kind'] in ('curator', 'coordinator') and o.who in (None, 'both', r['kind']) and (not o.grep or re.search(o.grep, r['text'], re.I))]
    if o.named:
        marks = places(found, [key, *others], base, o.points)
        hits = [r for r in hits if r['id'] in marks and r['kind'] in ('curator', 'coordinator')]
        told += [y for x in others for y in about_entry(x)]
        print(*told, sep='\n', end='\n' * bool(told))
    if o.final:
        hits = [r for r in hits if r.get('final', True)]
    if o.last or o.first:
        messages = hits if o.calls or o.who or o.grep or o.named else [r for r in hits if r['kind'] in ('curator', 'coordinator')]
        messages = messages[-o.last:] if o.last else messages[:o.first]
        hits = messages if messages and (o.calls or o.who or o.grep or o.named) else [r for r in hits if messages and messages[0]['ts'] <= r['ts'] <= messages[-1]['ts']]
    sys.stdout.write(view(found, chosen(shown, hits, o.before or o.around or 0, o.after or o.around or 0), states_too=o.state, brief=o.short, named=marks))
    say('shown: ' + (', '.join('%d %s' % (n, x) for x, n in collections.Counter({'curator': 'messages of the curator\'s', 'coordinator': 'texts of the coordinator\'s'}.get(r['kind'], r['kind']) for r in hits).most_common()) or 'nothing'))


if __name__ == '__main__':
    sys.stdout.reconfigure(errors='replace')
    try:
        main()
    except BrokenPipeError:
        os.dup2(os.open(os.devnull, os.O_WRONLY), 1)
