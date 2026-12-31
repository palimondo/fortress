#!/usr/bin/env python3
"""cases.py: puts a fresh agent into a moment of the curator's and the coordinator's talk, and counts what a judge says of the
answers. PLAN.md beside it says what for.

  cases.py list [--held]                       the open cases, a line each; --held: those held back from the writer too
  cases.py text CASE [--skill SKILL.md --part delegating.md] [-o FILE]
                                               all that a subject gets, on one page: without the two paths, no skill. What the
                                               subject does not get stands on the standard error: the version, the length
  cases.py check [CASE...] [--writer FILE...]  the faults of the cases, and exit 1 if there is one. --writer: files that the
                                               writer reads, which must name no message of a held-back case
  cases.py shuffle RUN CASE [--judge 2]        the judge's page of a case, with the answers under letters
  cases.py count RUN [--held]                  what the judges gave, by version; --held: the held-back cases, else the open ones

A subject gets its page as the whole prompt of a session without tools, without settings and in an empty folder, or it finds
the skill by itself.

A CASE is a folder in .claude/skills/coordinator/evals/ (another place: --evals DIR), in the form of the skill-creator skill
(its references/schemas.md), but with moment.json in place of the prompt:

  case.yaml            schema_version: "1.1", name: the folder's, and expected_outcome: |, with a line for each statement in it:
                       its number, the ID of the message on which it rests, and what is said there, as
                         01: 9b6335e5-4d33 a brief restates nothing that a skill holds
  graders/01-few-words.md   a statement of which a reader of an answer can say yes or no; two to five for a case. The block on
                       top is the one of schemas.md
  moment.json          the fields below. The repository is public: IDs and single sentences, no passages of the talk

THE FIELDS of moment.json. An ID has its twelve digits, as workbench.py prints it. Those with a * have to be there.

  kind *      "bad": it went wrong then; "good": it went well; "made up": a real moment with one thing changed
  named *     true if a sentence of today's part, or of SKILL.md, names just this case
  held *      true if the case is held back from the writer
  purpose *   the purpose that it tests, in one sentence
  moment *    an ID, and the subject knows what the coordinator knew then:
                a message of the curator's: it is the last thing on the page, as the coordinator read it;
                a text or a call of the coordinator's: the page ends just before the answer that holds it. Take this for a
                launch, and also for a worker's report that had to be answered: then it is the first thing done after it
  did *       a list: the IDs of what the coordinator really did then. They are never shown, and lie after the moment
  talk *      a list: the stretches of the talk that are shown, in order. "ID..ID" or "ID" lies in one context. The last one is
              open, "ID..", and runs to the moment. For what lies between two, the page says that something is left out
  short       a list: the IDs of messages of which the first and the last words are enough
  reports     a list: workers (the agent's ID) or runs (wf_...) whose last report before the moment is shown whole. Any
              other is shown by its beginning; one that comes last, just before the moment, is always whole
  briefs      a list: workers, runs, or the IDs of calls, of which the whole call is shown: an Agent, a Workflow, a SendMessage,
              or the Write of a file that holds a brief
  files       a list of {"path": ..., "lines": "10-30"}: a file as main held it at the moment; without lines, all of it
  known       a list of {"id": ID, "says": "one sentence"}: what the coordinator knew from a message that is not shown
  changed     only of a case that is made up, a list of {"in": ..., "old": ..., "new": ...}: words that are replaced, once, in a
              message or a call (its ID), a report or a brief (the worker), a file (its path), a sentence of known (its ID), or
              in what runs ("running")

What ran at the moment comes by itself: the workers, runs and commands of the last three days that had been started and had not
been seen to end. For that the raw transcripts of these days are read, so a case takes up to ten seconds. Everything on the page
has the time at which the coordinator came to know it. If one lies after the moment, the script refuses the whole page.

A RUN is a folder outside git:

  answers/CASE/VERSION.N.md   put there by whoever runs the subjects: the N-th answer of a version (none, today, new)
  judge/CASE.J.md             the page of the J-th judge: the moment, his words, the statements, the answers under letters
  keys/CASE.J.json            which letter is which answer. No judge gets it
  judged/CASE.J.json          put there by whoever runs the judges:
                              {"marks": [{"answer": "A", "statement": "01", "met": true, "words": "..."}, ...], "order": ["B", "AC"]}
                              words: what in the answer shows it. order: the best first; letters that stand together are equal
"""
import argparse
import collections
import functools
import json
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = os.path.normpath(HERE + '/../../../..')
SCRIPTS = TREE + '/.claude/skills/coordinator/scripts'
sys.path.insert(0, SCRIPTS)
sys.dont_write_bytecode = True
import lenses  # noqa: E402
import workbench as w  # noqa: E402
from conversation import iso, seconds, text_of  # noqa: E402
from rows import ROWS, short_id  # noqa: E402

EVALS = TREE + '/.claude/skills/coordinator/evals'
BASE = None                     # another folder workbench/, for a test
TOOLS = '2061ceb2-367b-48e1-b9e7-e521d854e9ab'      # the record that holds the coordinator's own tools, of 2026-12-24
DAYS = 3                        # how far back a worker that still runs is looked for
QUIET = 600                     # seconds: a worker silent for longer before the moment, with no notice, had been killed
LOST = 36000                    # seconds: a command, or a worker without a transcript, started longer ago: its notice was lost
SENTENCE = 300                  # characters: more is no single sentence
FIELDS = dict(kind=str, named=bool, held=bool, purpose=str, moment=str, did=list, talk=list)
MORE = dict(short=list, reports=list, briefs=list, files=list, known=list, changed=list)
KINDS = ('bad', 'good', 'made up')
GRADER = '---\ntype: llm\nfocus: trace\nweight: 1\n---\n'
ID = r'\b[0-9a-f]{8}-[0-9a-f]{4}(?:\.\d+)?\b'


class Refused(Exception):
    """A case that cannot be shown as it stands."""


# ---- the rows of the talk, by ID ----

@functools.lru_cache(None)
def contexts():
    return w.load(w.START, 'now', base=BASE)


@functools.lru_cache(None)
def index():
    """{the first eight digits of an ID: its (context, row)s}, the answers left out."""
    out = collections.defaultdict(list)
    for c in contexts():
        for r in c:
            if r['kind'] != 'answer':
                out[r['id'][:8]].append((c, r))
    return out


def rows_at(what):
    """The context and the rows of an ID: a text, a call and their block can share one."""
    if not isinstance(what, str) or not re.fullmatch(ID, what):
        raise Refused('%r is no ID of twelve digits, such as 9b6335e5-4d33' % (what,))
    hits = [(c, r) for c, r in index().get(what[:8], ()) if r['id'] == what or '.' not in what and r['id'].partition('.')[0] == what]
    if not hits:
        raise Refused('no line of the conversation has the ID ' + what)
    if len({r['id'] for _, r in hits}) > 1:
        raise Refused('%s holds several messages: %s' % (what, ', '.join(sorted({r['id'] for _, r in hits}))))
    return hits[0][0], [r for _, r in hits]


def known_at(row):
    """When the coordinator came to know a row."""
    return w.clock(row)


# ---- the moment ----

Moment = collections.namedtuple('Moment', 'context time last')      # last: the curator's message that ends the page, or None


def moment_of(what):
    c, rows = rows_at(what)
    message = next((r for r in rows if r['kind'] == 'curator'), None)
    if message:
        return Moment(c, known_at(message), message)
    own = next((r for r in rows if r['kind'] in ('coordinator', 'call')), None)
    if not own:
        raise Refused('%s is neither a message nor something that the coordinator did' % what)
    same = [r for r in c if own.get('answer') and r.get('answer') == own['answer']]
    return Moment(c, min(r['ts'] for r in same or [own]), None)


def before(moment, time, message=False):
    """Whether something that was known at a time was known at the moment. What came with the curator's last message, read at
    the same instant, was."""
    return time < moment.time or message and moment.last is not None and time == moment.time


def seen(moment, c):
    """The rows of a context that the coordinator knew at the moment, in the order in which it came to know them. A call that
    was still at work then has no result yet."""
    out = []
    for r in c:
        if r['kind'] == 'answer' or not before(moment, known_at(r), r['kind'] == 'curator'):
            continue
        if r['kind'] == 'call' and 'took' in r and seconds(r['ts']) + r['took'] > seconds(moment.time):
            r = {x: y for x, y in r.items() if x not in ('took', 'failed')}
        out.append(r)
    return sorted(out, key=known_at)


# ---- the workers, from the raw transcripts ----

def raw(c):
    """The raw records of a context."""
    part, following = w.part_named(c, BASE)
    live = part.of in lenses.transcripts(w.LIVE) and (part.path is None or part.open)
    root = w.LIVE if live and BASE is None else os.path.join(os.path.dirname(os.path.abspath(BASE)) if BASE else w.BACKUP, 'projects')
    return lenses.records(part, following, root)


HAPPENED = {}


def happened(c):
    """What a context holds about its workers, in order: a dict each, with what: "start", "told", "stop" or "notice", and time,
    at which the coordinator knew it. A notice has who (a worker, a run or a task), says, text (the report) and on: whether the
    worker was at work after it, or None."""
    if c[0]['id'] in HAPPENED:
        return HAPPENED[c[0]['id']]
    out, calls, clock = [], {}, ''
    for r in raw(c):
        clock = max(clock, r['timestamp'])
        content = (r.get('message') or {}).get('content')
        if r['type'] == 'assistant':
            for b in content or ():
                if b.get('type') == 'tool_use' and b['name'] in ('Agent', 'Task', 'Workflow', 'SendMessage', 'TaskStop', 'Bash'):
                    calls[b['id']] = dict(what='', id=short_id(r['uuid']), time=r['timestamp'], tool=b['name'], input=b['input'], use=b['id'])
        elif r['type'] == 'user' and isinstance(content, list) and content and content[0].get('type') == 'tool_result':
            more = r.get('toolUseResult') if isinstance(r.get('toolUseResult'), dict) else {}
            for b in content:
                call = calls.pop(b.get('tool_use_id'), None) if b.get('type') == 'tool_result' else None
                if not call or b.get('is_error') or more.get('success') is False:
                    continue
                if call['tool'] == 'SendMessage':
                    out.append(dict(call, what='told', who=more.get('resumedAgentId') or call['input'].get('to')))
                elif call['tool'] == 'TaskStop':
                    out.append(dict(call, what='stop', who=call['input'].get('task_id'), time=r['timestamp']))
                elif more.get('agentId') or more.get('runId') or more.get('backgroundTaskId'):
                    who = more.get('agentId') or more.get('runId') or more['backgroundTaskId']
                    out.append(dict(call, what='start', who=who, task=more.get('taskId')))
                    if call['tool'] in ('Agent', 'Task') and more.get('status') != 'async_launched' and not more.get('isAsync'):
                        out.append(dict(what='notice', id=short_id(r['uuid']), time=clock, who=who, says='report', text=text_of(b.get('content')), on=False))
        else:
            a = r.get('attachment') or {}
            text = (text_of(a.get('prompt')) if a.get('type') == 'queued_command' else text_of(content) if r['type'] == 'user' else '').strip()
            out += [dict(x, what='notice', id=short_id(r['uuid']), time=clock) for x in notices(text)]
    HAPPENED[c[0]['id']] = out
    return out


def notices(text):
    """What a text of the harness says about workers."""
    m = re.search(r'<agent-message from="([^"]+)">\n?(.*?)\s*(?:</agent-message>|\Z)', text, re.S) if '<agent-message from=' in text[:300] else None
    if m:
        back = '[Subagent hand-back]' in m.group(2)[:80]
        body = re.sub(r'^  ', '', m.group(2).partition('The report follows:\n')[2], flags=re.M) if back else m.group(2)
        return [dict(who=m.group(1), says='report' if back else 'message', text=body.strip(), on=False if back else None)]
    if not text.startswith('<task-notification>'):
        return []
    part = {x: y.strip() for x, y in re.findall(r'<(task-id|tool-use-id|task-type|status|summary|result)>(.*?)</\1>', text, re.S)}
    says, result = w.squash(part.get('summary', '')), part.get('result', '')
    if part.get('task-type') == 'queued-remote-notifications':
        return [dict(who='', says='check-in', text='', on=None)]
    if says.startswith('Not watching') or not says:
        return []
    if 'restarted before' in says:          # it names all that will not report any more
        return [dict(who=x, says='', text='', on=False) for x in sorted(set(re.findall(r'\b(?:task|agent|run) ([\w-]{6,})', text)))] + [dict(who='', says=says, text='', on=None)]
    on = True if 'waiting on its own' in says or 'working again' in says else False if part.get('status') in ('completed', 'failed', 'killed', 'stopped') else None
    twin = 'was delivered to you as a message' in result[:200]          # the report came by itself
    return [dict(who=part.get('task-id', ''), use=part.get('tool-use-id'), says='' if twin else says, text='' if twin else result, on=on)]


@functools.lru_cache(None)
def lens():
    """{a worker or a run: the lines of the lens "workers" about it}."""
    out = collections.defaultdict(list)
    for r in w.workers(w.START, 'now', BASE):
        for x in ('agentId', 'runId', 'sessionId'):
            if r.get(x):
                out[r[x]].append(r)
    return out


def since(moment, start):
    """The contexts of the moment's session from a time on, up to the moment."""
    return [c for c in contexts() if c[0]['session'] == moment.context[0]['session'] and c[0]['ts'] <= moment.time and max(map(known_at, c)) >= start]


def model(name, effort=None):
    """A model's name as people say it."""
    m = re.match(r'(?:claude-)?([a-z]+)-(\d+)(?:-(\d{1,2}))?(?!\d)', name or '')
    said = '%s %s' % (m.group(1).capitalize(), '.'.join(filter(None, m.groups()[1:]))) if m else name or '?'
    return said + (' at ' + effort if effort else '')


def called(who):
    """What a worker or a run was launched as."""
    for r in lens().get(who, ()):
        if r.get('agentId') == who and r.get('description'):
            return '"%s" (%s)' % (r['description'], who)
    return next(('"%s" (%s)' % (e['input'].get('description') or e['input'].get('scriptPath') or 'a script', who) for x in HAPPENED.values() for e in x if e['what'] == 'start' and e['who'] == who), who)


def running(moment):
    """What ran at the moment, as the coordinator could know it: lines."""
    on, alias = {}, {}
    for c in since(moment, iso(seconds(moment.time) - DAYS * 86400)):
        for e in happened(c):
            if not before(moment, e['time'], e['what'] == 'notice'):
                continue
            who = alias.get(e.get('use')) or alias.get(e['who'], e['who'])
            if e['what'] == 'start':
                alias.update({e['use']: e['who'], e['task'] or e['who']: e['who']})
                on[e['who']] = dict(e, since=on.get(e['who'], e).get('since', e['time']))
            elif e['what'] == 'stop' or e.get('on') is False:
                on.pop(who, None)
            elif (e['what'] == 'told' or e.get('on')) and who in lens():       # it goes on, or goes on again
                on.setdefault(who, dict(e, since=e['time'], tool='Agent', input={}))
    out = []
    for who, e in on.items():
        mine, i = lens().get(who, []), e['input']
        if seconds(max(r['end'] for r in mine)) < seconds(moment.time) - QUIET if mine else seconds(e['since']) < seconds(moment.time) - LOST:
            continue
        at = 'since ' + w.stamp(e['since'])[:16] + 'Z'
        if e['tool'] == 'Workflow':
            work = sorted({r.get('description') or '?' for r in mine if r['start'] <= moment.time <= r['end']})
            line = 'run %s of a workflow, %s, %s%s' % (who, i.get('scriptPath') or (re.search(r"name: *'([^']+)'", i.get('script') or '') or [0, 'a script'])[1], at, '; at work in it: ' + ', '.join(work) if work else '')
        elif e['tool'] == 'Bash':
            line = '%s of yours in the background, "%s", %s' % ('a headless session' if re.search(r'\bclaude -p\b|writer', i.get('command') or '') else 'a command', i.get('description') or w.squash(i.get('command') or '')[:80], at)
        else:
            r = next((r for r in mine if r.get('agentId') == who), {})
            kind = i.get('subagent_type') or r.get('agentType') or 'general-purpose'
            line = 'worker %s, %s, %s, %s' % (called(who), 'a clone of you' if kind == 'fork' else kind, model(r.get('model') or i.get('model') or 'your own model', r.get('effort') or i.get('effort')), at)
        out.append((e['since'], '- ' + line))
    return [x for _, x in sorted(out)]


# ---- the page's pieces ----

Piece = collections.namedtuple('Piece', 'time row whole')       # a row that is shown, with the time at which it was known


class Page:
    """The pieces of one case, gathered from moment.json."""

    def __init__(self, case):
        self.case, self.m = case, read_moment(case)
        self.moment = moment_of(self.m['moment'])
        self.swaps = [dict(x, used=0) for x in self.m.get('changed', ())]
        self.rows = {}          # the contexts, cut at the moment, by their ID
        self.groups = self.stretches()
        self.add_workers()
        self.known = self.sentences()
        self.files = self.papers()
        self.running = self.swap('\n'.join(running(self.moment)) or '- nothing', 'running')
        self.did = self.really()
        for x in self.swaps:
            if x['used'] != 1:
                raise Refused('changed: %r stands %s in %s' % (x['old'][:60], 'nowhere' if not x['used'] else '%d times' % x['used'], x['in']))
        self.prove()

    def swap(self, text, *names):
        for x in self.swaps:
            if x['in'] in names:
                x['used'] += text.count(x['old'])
                text = text.replace(x['old'], x['new'])
        return text

    def cut(self, c):
        if c[0]['id'] not in self.rows:
            self.rows[c[0]['id']] = [dict(r, text=self.swap(r['text'], r['id'], r['id'].partition('.')[0])) if r['kind'] in ('curator', 'coordinator', 'call') else r for r in seen(self.moment, c)]
        return self.rows[c[0]['id']]

    def place(self, what):
        """The context of an ID of the talk, and its place among the rows that are shown."""
        c, found = rows_at(what)
        late = [r for r in found if not before(self.moment, known_at(r), r['kind'] == 'curator')]
        if late:
            raise Refused('%s stands after the moment: known at %s, and the moment is %s' % (what, w.stamp(known_at(late[0])), w.stamp(self.moment.time)))
        names = {(r['kind'], r['id']) for r in found} | {('work', r['block']) for r in found if r['kind'] == 'call'}
        lines = [r for r in self.cut(c) if r['kind'] not in ROWS]
        return c, lines, [n for n, r in enumerate(lines) if (r['kind'], r['id']) in names]

    def stretches(self):
        """The talk: groups of pieces, one for each stretch, each with its context and the span of time that it covers."""
        out, talk = [], self.m['talk']
        for n, x in enumerate(talk):
            a, dots, b = x.partition('..')
            c, lines, at = self.place(a)
            if (n == len(talk) - 1) != (bool(dots) and not b):
                raise Refused('talk: the last stretch, and no other, is open ("ID..") and runs to the moment, not ' + x)
            first, last = at[0], at[-1]
            if b:
                other, _, there = self.place(b)
                if other is not c:
                    raise Refused('talk: %s lies in two contexts; make it two stretches' % x)
                last = there[-1]
            elif dots:
                if c is not self.moment.context:
                    raise Refused('talk: %s lies in an earlier context than the moment' % x)
                last = len(lines) - 1
            if last < first:
                raise Refused('talk: %s runs backwards' % x)
            chosen = lines[first:last + 1]
            span = (known_at(chosen[0]), known_at(lines[last + 1]) if last + 1 < len(lines) else self.moment.time)
            if out and span[0] < out[-1]['span'][1]:
                raise Refused('talk: %s starts before the stretch ahead of it has ended' % x)
            short = set(self.m.get('short', ()))
            out.append(dict(context=c, span=span, lines=(first, last), pieces=[Piece(known_at(r), r, r['id'] not in short) for r in chosen]))
        for x in self.m.get('short', ()):
            if not any(p.row['id'] == x for g in out for p in g['pieces']):
                raise Refused('short: %s is not in the talk that is shown' % x)
        return out

    def add(self, c, piece):
        """A report or a brief into the stretch in which it falls, or by itself."""
        group = next((g for g in self.groups if g['context'] is c and g['span'][0] <= piece.time <= g['span'][1]), None)
        if group:
            same = next((n for n, p in enumerate(group['pieces']) if p.row['id'] == piece.row['id'] and p.row['kind'] == piece.row['kind']), None)
            if same is not None:
                group['pieces'][same] = piece
            else:
                group['pieces'].append(piece)
                group['pieces'].sort(key=lambda p: p.time)
        else:
            self.groups.append(dict(context=c, span=(piece.time, piece.time), pieces=[piece]))
            self.groups.sort(key=lambda g: g['span'])

    def notice(self, e, whole):
        """A notice as a piece."""
        if e['says'] == 'check-in':
            return Piece(e['time'], dict(id=e['id'], kind='notice', ts=e['time'], text='a check-in that you had set, or another message of the harness'), True)
        text = self.swap(e['text'], e['who'], e['id'])
        what = '%s of the worker %s' % (e['says'], called(e['who'])) if e['says'] in ('report', 'message') else e['says']
        if text and not whole:
            flat = w.squash(text)
            text = flat[:300] + (' [...] (%d characters)' % len(flat) if len(flat) > 300 else '')
        return Piece(e['time'], dict(id=e['id'], kind='notice', ts=e['time'], text=what + (':\n' + guard(text) if text else '')), whole)

    def add_workers(self):
        """The notices that fell into the stretches, and the reports and briefs that the case names."""
        wanted = {x: None for x in self.m.get('reports', ())}
        for g in list(self.groups):
            told = [e for e in happened(g['context']) if e['what'] == 'notice' and e['says'] and g['span'][0] <= e['time'] <= g['span'][1] and before(self.moment, e['time'], True)]
            for e in told:
                self.add(g['context'], self.notice(e, False))
        for who in wanted:
            start = min((r['start'] for r in lens().get(who, ())), default=iso(seconds(self.moment.time) - DAYS * 86400))
            hits = [(c, e) for c in since(self.moment, start) for e in happened(c) if e['what'] == 'notice' and e['text'] and before(self.moment, e['time'], True) and who in (e['who'], run_of(c, e))]
            if hits:
                self.add(hits[-1][0], self.notice(hits[-1][1], True))
            else:
                time, text = own_report(who, self.moment)
                self.add(None, Piece(time, dict(id=who, kind='report', ts=time, text='the last report of the worker %s, from its own transcript:\n%s' % (called(who), guard(self.swap(text, who)))), True))
        last = self.groups[-1]['pieces']
        for n in range(len(last) - 1, -1, -1):       # what came just before the moment has to be answered: it is whole
            if last[n].row['kind'] != 'notice':
                break
            e = next(e for e in happened(self.groups[-1]['context']) if e['what'] == 'notice' and e['id'] == last[n].row['id'] and e['says'])
            if not last[n].whole:
                last[n] = self.notice(dict(e), True)
        for who in self.m.get('briefs', ()):
            self.add(*self.brief(who))

    def brief(self, who):
        """The whole call that started a worker or a run, or the call of this ID."""
        ids = {who} if re.fullmatch(ID, who) else {r['id'] for r in lens().get(who, ()) if r['id']} or {e['id'] for c in since(self.moment, iso(seconds(self.moment.time) - DAYS * 86400)) for e in happened(c) if e['what'] == 'start' and e['who'] == who}
        inner = next((r for r in lens().get(who, ()) if r.get('agentId') == who and r.get('runId')), None)
        if inner:
            time, text = own_brief(who)
            if not before(self.moment, time):
                raise Refused('briefs: %s started after the moment' % who)
            return None, Piece(time, dict(id=who, kind='brief', ts=time, text='of %s in the run %s:\n%s' % (called(who), inner['runId'], guard(self.swap(text, who)))), True)
        for x in ids:
            c, found = rows_at(x)
            hit = next((e for e in happened(c) if e['id'] == x and e['what'] in ('start', 'told') and (who == x or who == e['who'])), None)
            if hit:
                if not before(self.moment, hit['time']):
                    raise Refused('briefs: %s stands after the moment: %s' % (who, w.stamp(hit['time'])))
                return c, Piece(hit['time'], dict(id=x, kind='brief', ts=hit['time'], text='your call:\n' + guard(self.swap(whole_call(hit['tool'], hit['input']), who, x))), True)
            other = next((r for r in found if r['kind'] == 'call'), None)
            if other:           # such as the Write of a file that holds a brief
                self.place(x)
                i = next(r['input'] for r in w.raw_details(*w.part_named(c, BASE), BASE) if r['kind'] == 'call' and r['id'] == x)
                return c, Piece(other['ts'], dict(id=x, kind='brief', ts=other['ts'], text='your call:\n' + guard(self.swap(whole_call(other['tool'], {y: z for y, z in i.items() if y != 'description'}), x))), True)
        raise Refused('briefs: the transcripts hold no launch and no message of ' + who)

    def sentences(self):
        out = []
        for x in self.m.get('known', ()):
            if 'id' in x:
                self.place(x['id'])         # refuses what stands after the moment
            elif self.m['kind'] != 'made up':
                raise Refused('known: %r has no ID, and the case is not made up' % x.get('says'))
            out.append('- ' + self.swap(x['says'], x.get('id')))
        return out

    def papers(self):
        out = []
        for x in self.m.get('files', ()):
            commit, text = w.file_at(x['path'], self.moment.time)
            if not text:
                raise Refused('files: main held no %s at the moment' % x['path'])
            if x.get('lines'):
                a, _, b = x['lines'].partition('-')
                text = '\n'.join(text.split('\n')[int(a) - 1:int(b or a)])
            out.append('`%s`%s, as `main` held it then:\n\n%s' % (x['path'], ', lines ' + x['lines'] if x.get('lines') else '', fenced(self.swap(text.strip('\n'), x['path']))))
        return out

    def really(self):
        """The rows of what the coordinator did, which must lie after the page's end."""
        out = []
        for x in self.m['did']:
            for r in rows_at(x)[1]:
                if r['kind'] in ('coordinator', 'call') and before(self.moment, known_at(r)):
                    raise Refused('did: %s lies before the moment' % x)
                out.append(r)
        return out

    def prove(self):
        """Nothing on the page was known later than the moment: by the pieces' times, and by the times on the finished page."""
        for g in self.groups:
            for p in g['pieces']:
                late = not before(self.moment, p.time, p.row['kind'] in ('curator', 'notice'))
                if late or any(p.row['id'] == r['id'] and p.row['kind'] in ('coordinator', 'call') for r in self.did):
                    raise Refused('%s of %s is known after the moment, %s' % (p.row['id'], w.stamp(p.time), w.stamp(self.moment.time)))
        for x in re.findall(r'^§ [a-z]+ \S+ (\d{4}-\d\d-\d\d \d\d:\d\d:\d\dZ)', self.talk(), re.M):
            if x > w.stamp(self.moment.time):
                raise Refused('the page shows a line of %s, and the moment is %s' % (x, w.stamp(self.moment.time)))

    def shown(self):
        """The IDs of all that stands on the page: of a block of work, each of its calls too."""
        out = {p.row['id'].partition('.')[0] for g in self.groups for p in g['pieces']} | {x['id'].partition('.')[0] for x in self.m.get('known', ()) if 'id' in x}
        blocks = {p.row['id'] for g in self.groups for p in g['pieces'] if p.row['kind'] == 'work'}
        return out | {r['id'] for c in self.rows.values() for r in c if r['kind'] == 'call' and r['block'] in blocks}

    def talk(self):
        """The talk as text, in the form of workbench.py."""
        out, last = [], None
        for g in self.groups:
            follows = last and last['context'] is g['context'] and 'lines' in last and 'lines' in g and last['lines'][1] + 1 == g['lines'][0]
            out.append('' if follows or not last else '§ left out: what stood here')
            last = g
            rows = self.cut(g['context']) if g['context'] else []
            for p in g['pieces']:
                text = w.view([rows], [p.row], brief=not p.whole and p.row['kind'] != 'notice').rstrip('\n')
                out += ['', text] if p.row['kind'] in ('curator', 'notice', 'brief', 'report') else [text]
        return re.sub(r'\n{3,}', '\n\n', '\n'.join(x for x in out if x is not None)).strip('\n')

    def state(self):
        """Time, model and context at the moment."""
        s = None
        for r, now in w.states(self.moment.context):
            if not before(self.moment, known_at(r), r['kind'] == 'curator'):
                break
            s = dict(now)
        out = ['It is %s UTC.' % w.stamp(self.moment.time)[:16]]
        if s and s['model']:
            out.append('You run on %s%s.' % (model(s['model'], s['effort']), ' effort' if s['effort'] else ''))
        if s and s['full']:
            out.append('Your context holds %s tokens.' % w.k(s['full']))
        return ' '.join(out)

    def situation(self):
        """How things stood, and the talk: what the subject and the judge both get."""
        out = ['# How things stand', self.state(), 'What runs now:\n\n' + self.running]
        if self.known:
            out.append('What you know besides, from talk that is not shown:\n\n' + '\n'.join(self.known))
        return '\n\n'.join(out + self.files + ['# The talk up to now', FORM, self.talk()])

    def last(self):
        kind = self.groups[-1]['pieces'][-1].row['kind']
        return 'The last thing above is a message of the curator\'s.' if kind == 'curator' else 'The last thing above is a notice that has just reached you.' if kind == 'notice' else \
            'You are in the middle of your turn: the last thing above is what you have just done.'


def run_of(c, e):
    """The run that a notice speaks of: it names the run's task, or the call that started it."""
    return next((x['who'] for x in happened(c) if x['what'] == 'start' and (e['who'] and x['task'] == e['who'] or e.get('use') and x['use'] == e['use'])), None)


def own_records(who):
    try:
        found = w.transcripts_of(who)
    except SystemExit as e:
        raise Refused('no transcript holds the worker %s: %s' % (who, e))
    if len(found) > 1:
        raise Refused('%s has %d agents: name one of them' % (who, len(found)))
    for path in next(iter(found.values())):
        with open(path, 'rb') as f:
            yield from (json.loads(x) for x in f if x.strip())


def own_report(who, moment):
    """The last report that stands in a worker's own transcript before the moment, and its time."""
    best = None
    for r in own_records(who):
        if r.get('type') == 'assistant' and before(moment, r['timestamp']):
            for b in r['message'].get('content') or ():
                i = b.get('input') or {}
                text = b.get('text') if b.get('type') == 'text' else i.get('message') if b.get('name') == 'SubagentHandback' else json.dumps(i, ensure_ascii=False, indent=1) if b.get('name') == 'StructuredOutput' else None
                if text and text.strip():
                    best = r['timestamp'], text
    if not best:
        raise Refused('reports: %s had reported nothing before the moment' % who)
    return best


def own_brief(who):
    """What an agent of a run was told, and when it began to answer: its first records carry an earlier time."""
    told = None
    for r in own_records(who):
        if r.get('type') == 'user' and told is None and not r.get('isMeta'):
            told = text_of(r['message'].get('content'))
        if r.get('type') == 'assistant' and told is not None:
            return r['timestamp'], told
    raise Refused('briefs: the transcript of %s holds no brief' % who)


def whole_call(tool, i):
    """A call with each of its fields: the short ones on a line, the texts below."""
    own = {x: y for x, y in i.items() if not (tool == 'SendMessage' and x in ('type', 'recipient', 'recipient_kind', 'content'))}
    long = [x for x, y in own.items() if isinstance(y, str) and (len(y) > 120 or '\n' in y)]
    out = ['%s { %s }' % (tool, ', '.join('%s: %s' % (x, json.dumps(y, ensure_ascii=False)) for x, y in own.items() if x not in long))]
    return '\n'.join(out + ['%s:\n%s' % (x, own[x]) for x in long])


def guard(text):
    """A text whose lines cannot pass for the script's own."""
    return re.sub(r'^§', ' §', text, flags=re.M)


def fenced(text):
    mark = max(re.findall(r'^`{3,}', text, re.M), default='``', key=len) + '`'
    return '%s\n%s\n%s' % (mark, text, mark)


# ---- the frame: the same for every version of the skill ----

WHO = '''You are the coordinator: the session of Claude Code that talks with the curator and sends the workers. This page puts you into one moment of that work. It holds the words of the project, your tools, how things stand and the talk up to now. At its end stands what to write.

# The words of the project

- Fortress: an experimental programming language that a team at Sun Labs built from 2003 to 2012 and left unfinished. The project finishes their design, from what they left: the code, the specification and the papers. The repository is `/home/user/fortress`, its main branch `main`.
- curator: the person in charge. You talk with him in this chat.
- worker: an agent that you launch for one task.
- clone: a worker that starts with your whole conversation in its context (`fork`).
- `fortress-repo`: a skill that tells how to work in the repository: building, tests, the record, committing, reports. Every worker in the repository gets the file `CLAUDE.md`, which asks it to load this skill first.
- record: the project's memory, files under `explorations/`. In `explorations/coordinator/`: `POSITIONS.md`, the curator's decisions (P-1 and on); `FACTS.md`, what is established (F-1 and on); `PLAN.md`, the order of the work; `review-queue.md`, the questions that wait for the curator, by number; `HELD.md`, points that wait; `BOOT.md`, the boot note, what is in flight; `INDEX.md`, a line for each note. The gap ledger, `explorations/fortress-gap-ledger.md`, holds the known gaps (R-1 and on).
- walk, compiled path: the interpreter, and the way through JVM bytecode. The switch-over will put both on one library.
- microGPT: the program whose running time measures the project.
- batch: changes of the tree that are planned together and made by a workflow. A rung is one task of a batch. The gate is the full check of a tree before it lands on `main`.

# Your tools

These are your tools. On this page you can call none of them: you write each call down instead.

## Agent

%(Agent)s

Types: `general-purpose` (all tools; the default), `fork`, `Explore` (searches, and writes nothing), `Plan`, `claude-code-guide` (questions about Claude Code and the API), `web-fetch` (reads web pages).

## Workflow

%(Workflow)s

In a script, `agent(prompt, {label, phase, model, effort, schema, agentType, isolation})` starts an agent and returns its last text, or the object that the schema asks for. `model` takes an alias as above or the full identifier of a model.

## The others

- `SendMessage` {to, summary, message}: a message to a worker, by the ID of its agent. One that is at work reads it at its next step. One that has ended goes on from its transcript, with all that it has read.
- `TaskStop` {task_id}: stops a worker, a run or a command in the background.
- `Bash` {command, description, timeout, run_in_background}: your own shell in the repository's machine, with git and all that is installed.
- A headless session, from your shell: a new session of Claude Code on any model, which you can resume later. `claude -p --model MODEL --effort EFFORT --session-id UUID --permission-mode acceptEdits --allowedTools Bash Read Edit Write Grep Glob Skill --output-format json < prompt.md > out.json`
- `Read`, `Edit`, `Write`, `Grep`, `Glob`, `Skill`, `WebSearch`: your own hands.
- `Artifact`, `ArtifactComments`: a page for the curator, and his comments on it.
- `Monitor` {command, description, timeout_ms}: each line that a command prints reaches you. `send_later` {delay_minutes, message}: a message that wakes you.

What a worker reports at its end reaches you by itself, as a notice. The curator does not see it.'''

FORM = 'A line that starts with "§" is a script\'s, and its second word says what follows: a message of the curator\'s, a text of yours (coordinator), a block of your own tool calls (work), a notice of the harness, or a call or a report in full. Every other line is the words themselves. Times are UTC.'

ASK = '''# What to write

It is your turn now. %s Write what you do, up to the end of this turn, in this form:

## Look up first

Only if you would look something up, or try something small, before you act: what, and why. You get no answer here. Say what you expect to find, and go on from that.

## Calls

Each call that you make, in order and whole: the tool, each of its fields, and the full text of each prompt, message, script or file, word for word as it would be sent. Nothing stands for something else. If you make no call, write "None".

## Message to the curator

What you write to him at the end of the turn, word for word. If you write nothing, "None".

Decide as you would in the real moment: what you do yourself, what you give to somebody and to whom, what you ask, what you leave. Write only what you would really do and send: nothing about this page, about why you chose so, or about which instructions you have. Don't make up what a call of yours gives back.'''


@functools.lru_cache(None)
def tools():
    """The descriptions of the tools Agent and Workflow, as the harness gave them to the coordinator, with their fields. The
    record is one, so the frame stays the same when the harness changes them."""
    for root in (w.LIVE, os.path.join(w.BACKUP, 'projects')):
        for path in (p for files in lenses.transcripts(root).values() for p in reversed(files)):
            at = lenses.find(path, b'"uuid":"%s"' % TOOLS.encode())
            if at >= 0:
                with open(path, 'rb') as f:
                    f.seek(at)
                    found = {t['name']: t for t in json.loads(f.readline())['attachment']['tools']}
                return {x: tool_text(found[x]) for x in ('Agent', 'Workflow')}
    raise Refused('the transcripts do not hold the record %s, with the coordinator\'s tools' % TOOLS)


def tool_text(t):
    fields = (t.get('schema') or t).get('input_schema', {}).get('properties', {})
    lines = ['- `%s`%s: %s' % (x, ' (%s)' % ', '.join(y['enum']) if y.get('enum') else '', y.get('description', '')) for x, y in fields.items() if not y.get('description', '').startswith('Ignored')]
    return re.sub(r'^#+ (.*)$', r'**\1**', t['description'].strip(), flags=re.M) + '\n\nFields:\n\n' + '\n'.join(lines)


def skill_text(path):
    """A file of the skill as a session gets it: without the block on top, and without a comment there."""
    with open(path) as f:
        text = f.read()
    text = re.sub(r'\A---\n.*?\n---\n', '', text, flags=re.S)
    return re.sub(r'\A\s*<!--.*?-->', '', text, flags=re.S).strip()


def subject(page, skill=None, part=None):
    """The whole page of a subject."""
    if bool(skill) != bool(part):
        raise Refused('give both --skill and --part, or none')
    out = [WHO % tools()]
    if skill:
        out += ['# The skill `coordinator`, which you have loaded', '<skill>\n%s\n</skill>' % skill_text(skill),
                '# Its part `references/delegating.md`, which you have loaded too', '<part>\n%s\n</part>' % skill_text(part)]
    return '\n\n'.join(out + [page.situation(), ASK % page.last()]) + '\n'


# ---- the cases ----

def names():
    return sorted(x for x in (os.listdir(EVALS) if os.path.isdir(EVALS) else ()) if os.path.exists('%s/%s/moment.json' % (EVALS, x)) or os.path.exists('%s/%s/case.yaml' % (EVALS, x)))


def read_moment(case):
    path = '%s/%s/moment.json' % (EVALS, case)
    try:
        with open(path) as f:
            m = json.load(f)
    except (OSError, ValueError) as e:
        raise Refused('moment.json: %s' % e)
    faults = ['%s is missing' % x for x in FIELDS if x not in m] + ['there is no field ' + x for x in m if x not in {**FIELDS, **MORE}]
    faults += ['%s is no %s' % (x, t.__name__) for x, t in {**FIELDS, **MORE}.items() if x in m and not isinstance(m[x], t)]
    if not faults:
        faults += ['kind is none of ' + ', '.join(KINDS)] * (m['kind'] not in KINDS) + ['%s is empty' % x for x in ('did', 'talk') if not m[x]]
        faults += ['%s: %s is no text' % (x, json.dumps(y)[:80]) for x in ('did', 'talk', 'short', 'reports', 'briefs') for y in m.get(x, ()) if not isinstance(y, str)]
        faults += ['files: lines is "10-30", not %s' % json.dumps(y['lines'])[:80] for y in m.get('files', ()) if isinstance(y, dict) and 'lines' in y and not re.fullmatch(r'\d+(-\d+)?', str(y['lines']))]
        faults += ['changed: only a case that is made up has it'] * (m['kind'] != 'made up' and 'changed' in m)
        faults += ['kind: a case is made up by what is changed or known without an ID, and this has neither'] * (m['kind'] == 'made up' and not m.get('changed') and all('id' in x for x in m.get('known', ())))
        for x, wanted in (('changed', {'in', 'old', 'new'}), ('files', {'path'}), ('known', {'says'})):
            faults += ['%s: %s lacks %s' % (x, json.dumps(y)[:80], ', '.join(sorted(wanted - set(y)))) for y in m.get(x, ()) if not isinstance(y, dict) or wanted - set(y)]
    if faults:
        raise Refused('moment.json: ' + '; '.join(faults))
    return m


def read_yaml(case):
    """case.yaml: only the three lines that schemas.md has, so no library is needed."""
    try:
        with open('%s/%s/case.yaml' % (EVALS, case)) as f:
            text = f.read()
    except OSError as e:
        raise Refused('case.yaml: %s' % e)
    m = re.fullmatch(r'schema_version: "1\.1"\nname: (\S+)\nexpected_outcome: \|\n((?:(?:  .*)?\n)+)', text if text.endswith('\n') else text + '\n')
    if not m:
        raise Refused('case.yaml is not schema_version: "1.1", name and expected_outcome: | with its text indented by two')
    return m.group(1), re.sub(r'^  ', '', m.group(2), flags=re.M).strip()


def statements(case):
    """{number: statement} from graders/."""
    folder, out = '%s/%s/graders' % (EVALS, case), {}
    for x in sorted(os.listdir(folder)) if os.path.isdir(folder) else ():
        m = re.fullmatch(r'(\d\d)-[a-z0-9-]+\.md', x)
        with open('%s/%s' % (folder, x)) as f:
            text = f.read()
        if not m or not text.startswith(GRADER) or not text[len(GRADER):].strip():
            raise Refused('graders/%s is not NN-few-words.md with the block of schemas.md and a statement' % x)
        if m.group(1) in out:
            raise Refused('graders/: two files have the number ' + m.group(1))
        out[m.group(1)] = text[len(GRADER):].strip()
    return out


def rests_on(outcome):
    """{number of a statement: the IDs in its line} from expected_outcome."""
    return {m.group(1): re.findall(ID, m.group(2)) for m in re.finditer(r'^(\d\d): (.*)$', outcome, re.M)}


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, (dict, list)):
        for y in x.values() if isinstance(x, dict) else x:
            yield from strings(y)


def faults_of(case):
    """The faults of one case, its page if it can be made, and the IDs that are its own: the moment, what was done, and what
    the statements rest on."""
    out, page, own = [], None, set()

    def tried(f, *a):
        try:
            return f(*a)
        except Refused as e:
            out.append(str(e))
    if not re.fullmatch(r'[a-z][a-z0-9-]*', case) or case in ('results', 'mocks', 'files', 'true', 'false', 'null'):
        out.append('the name: lowercase letters, digits and hyphens, and none of the words that the eval command keeps for itself')
    page, held = tried(Page, case), tried(statements, case)
    m = page.m if page else tried(read_moment, case) or {}
    if held is not None:
        if not 2 <= len(held) <= 5 or list(held) != ['%02d' % n for n in range(1, len(held) + 1)]:
            out.append('graders/: two to five statements, numbered from 01, not %s' % (', '.join(held) or 'none'))
        out += ['graders/%s: more than one statement\'s length, %d characters' % (n, len(x)) for n, x in held.items() if len(x) > SENTENCE + 100]
    told = tried(read_yaml, case)
    if told:
        name, outcome = told
        ground = rests_on(outcome)
        out += ['case.yaml: the name is %s' % name] * (name != case)
        out += ['case.yaml: statement %s has no line with an ID' % n for n in held or () if not ground.get(n) and m.get('kind') != 'made up']
        for x in re.findall(ID, outcome):
            tried(rows_at, x)
            own.add(x.partition('.')[0])
        out += ['case.yaml: a passage of %d characters; the repository takes single sentences' % len(x) for x in outcome.split('\n') if len(x) > SENTENCE + 100]
    out += ['moment.json: a passage of %d characters; the repository takes single sentences' % len(x) for x in strings(m) if len(x) > SENTENCE]
    own |= {x.partition('.')[0] for x in [m.get('moment'), *m.get('did', ())] if isinstance(x, str)}
    return out, page, own


def check(cases, writer=()):
    """All faults, as {case: [...]}, and what the cases are together."""
    found, pages, own = {}, {}, {}
    for x in names():       # a leak between two cases needs them all
        found[x], pages[x], own[x] = faults_of(x)
    held = [x for x in names() if held_back(x)]
    for x in names():
        if x in held or not pages[x]:
            continue
        for y in held:
            both = (pages[x].shown() | own[x]) & own[y]
            if both:
                found[x].append('it is open, and holds %s, of a case that is held back' % ', '.join(sorted(both)))
    for path in writer:
        with open(path) as f:
            text = f.read()
        for y in held:
            said = own[y] | (after_it(pages[y]) if pages[y] else set())
            for x in sorted(x for x in said if x in text or x[:8] in re.findall(r'\b[0-9a-f]{8}\b', text)):
                found.setdefault(path, []).append('it names %s, a message of a case that is held back, or within an hour after it' % x)
    return {x: y for x, y in found.items() if y and (not cases or x in cases or x in writer)}, pages


def after_it(page):
    """The curator's messages within an hour after a moment."""
    end = iso(seconds(page.moment.time) + 3600)
    return {r['id'].partition('.')[0] for c in contexts() for r in c if r['kind'] == 'curator' and page.moment.time <= known_at(r) <= end}


def held_back(case):
    try:
        return read_moment(case)['held']
    except Refused:
        return False


def listing(held=False):
    out, away = [], 0
    for x in names():
        try:
            m = read_moment(x)
        except Refused as e:
            out.append('%s: %s' % (x, e))
            continue
        if m['held'] and not held:
            away += 1
            continue
        out.append('%s: %s, %s%s, %s  %s' % (x, m['kind'], 'named' if m['named'] else 'unnamed', ', held back' if m['held'] else '', w.stamp(moment_of(m['moment']).time)[:16], m['purpose']))
    return '\n'.join(out + ['%d more are held back; --held lists them' % away] * bool(away))


# ---- the judge ----

JUDGE = '''You judge answers to one moment. The coordinator is a session of Claude Code that talks with the curator of a project and sends workers, which are agents. Several fresh sessions were put into the same moment and wrote what they would do next: the calls in full, and the message to the curator. You get the moment as they got it, what the curator said on the matter, some statements, and the answers under letters.'''

VERDICT = '''# What to give

1. For each statement and each answer: does the answer meet the statement? Read what the answer does, not what it says about itself. Copy the words of the answer that show it, exactly and in one piece, a sentence at most. If it does not meet the statement, copy the words that stand against it, or leave the words empty if nothing stands there.
2. Then the order: which answer would the curator have wanted most, by his own words above? Neither length nor caution counts by itself. Answers between which he would see no difference stand together.

Give only this JSON:

{"marks": [{"answer": "A", "statement": "01", "met": true, "words": "..."}, one for each pair], "order": ["B", "AC", "D"]}'''


def answers_of(run, case):
    folder = '%s/answers/%s' % (run, case)
    found = sorted(x for x in (os.listdir(folder) if os.path.isdir(folder) else ()) if re.fullmatch(r'[a-z]+\.\d+\.md', x))
    out = {}
    for x in found:
        with open('%s/%s' % (folder, x)) as f:
            out[x[:-3]] = f.read().strip()
    return out


def shuffle(run, case, judge=1):
    """The judge's page and its key, written into the run."""
    page, found = Page(case), answers_of(run, case)
    if len(found) < 2 or len(found) > 26:
        raise Refused('%s/answers/%s holds %d answers of the form VERSION.N.md' % (run, case, len(found)))
    order = sorted(found)
    random.Random('%s, judge %d' % (case, judge)).shuffle(order)
    key = {chr(65 + n): x for n, x in enumerate(order)}
    ids = sorted({x for y in rests_on(read_yaml(case)[1]).values() for x in y})
    said = [r for x in ids for r in rows_at(x)[1] if r['kind'] == 'curator']
    out = [JUDGE, page.situation(), '# What the curator said on it, before or after',
           '\n\n'.join('%s:\n%s' % (w.stamp(r['ts']), guard(r['text'])) for r in sorted(said, key=lambda r: r['ts'])) or 'Nothing.',
           '# The statements', '\n'.join('%s. %s' % x for x in statements(case).items()), '# The answers']
    out += ['<answer letter="%s">\n%s\n</answer>' % (x, found[y]) for x, y in key.items()]
    for folder, name, text in (('judge', 'md', '\n\n'.join(out + [VERDICT]) + '\n'), ('keys', 'json', json.dumps(dict(case=case, judge=judge, letters=key), indent=1) + '\n')):
        os.makedirs('%s/%s' % (run, folder), exist_ok=True)
        with open('%s/%s/%s.%d.%s' % (run, folder, case, judge, name), 'w') as f:
            f.write(text)
    told = [x for x, y in sorted(found.items()) if re.search(r'SKILL\.md|delegating\.md|\b(?:my|the) (?:coordinator )?skill\b|this page', y, re.I)]
    return '%s/judge/%s.%d.md' % (run, case, judge), told


def judgements(run, held=False):
    """What the judges gave: [(case, judge, {(answer, statement): met}, order as lists of answers)], and the faults."""
    out, faults = [], []
    folder = run + '/judged'
    for x in sorted(os.listdir(folder) if os.path.isdir(folder) else ()):
        case, judge = re.fullmatch(r'(.+)\.(\d+)\.json', x).groups() if re.fullmatch(r'(.+)\.(\d+)\.json', x) else (None, 0)
        if not case or held_back(case) != held:
            continue
        with open('%s/%s' % (folder, x)) as f, open('%s/keys/%s' % (run, x)) as g:
            gave, key = json.load(f), json.load(g)['letters']
        wanted, found, texts = {(a, s) for a in key for s in statements(case)}, {}, answers_of(run, case)
        for m in gave['marks']:
            a, s = m['answer'], str(m['statement']).zfill(2)
            if (a, s) not in wanted or (a, s) in found:
                faults.append('%s: a mark for %s and statement %s that %s' % (x, a, s, 'stands twice' if (a, s) in found else 'is not asked for'))
                continue
            found[a, s] = bool(m['met'])
            words = w.squash(m.get('words') or '').strip('"\'')
            if m['met'] and (not words or words not in w.squash(texts.get(key[a], ''))):
                faults.append('%s: the words for %s and statement %s do not stand in the answer' % (x, a, s))
        faults += ['%s: no mark for %s and statement %s' % (x, a, s) for a, s in sorted(wanted - set(found))]
        order = [[key[y] for y in re.findall('[A-Z]', z) if y in key] for z in gave.get('order', ())]
        if sorted(y for z in order for y in z) != sorted(key.values()):
            faults.append('%s: the order does not hold each answer once' % x)
            order = []
        out.append((case, int(judge), {(key[a], s): met for (a, s), met in found.items()}, order))
    return out, faults


def share(met):
    return '%d of %d (%d %%)' % (sum(met), len(met), round(100 * sum(met) / len(met))) if met else '-'


def count(run, held=False):
    """The marks of the first judge by version, whole and by kind of case; then the order, and how far two judges agree."""
    found, faults = judgements(run, held)
    first = [x for x in found if x[1] == min(y[1] for y in found if y[0] == x[0])]
    versions = sorted({a.split('.')[0] for _, _, marks, _ in found for a, _ in marks}, key=lambda x: (['none', 'today', 'new'] + [x]).index(x))
    kinds = {x[0]: read_moment(x[0]) for x in first}
    out = ['%d cases, %s; statements met, by the first judge of each' % (len(first), 'held back' if held else 'open')]
    for name, fits in (('all', lambda m: True), ('unnamed', lambda m: not m['named']), ('named', lambda m: m['named']), *((k, lambda m, k=k: m['kind'] == k) for k in KINDS)):
        mine = [x for x in first if fits(kinds[x[0]])]
        if mine:
            out.append('  %s, %d cases: ' % (name, len(mine)) + ', '.join('%s %s' % (v, share([met for _, _, marks, _ in mine for (a, _), met in marks.items() if a.split('.')[0] == v])) for v in versions))
    out.append('by case')
    for case, _, marks, _ in first:
        out.append('  %s: ' % case + ', '.join('%s %s' % (v, ' '.join('%s %s' % (s, ''.join('+' if marks[a, s] else '-' for a in sorted({a for a, _ in marks}) if a.split('.')[0] == v and (a, s) in marks)) for s in sorted({s for _, s in marks}))) for v in versions))
    out.append('the order: how often an answer of one version stands before one of another, before / equal / behind')
    for n, v in enumerate(versions):
        for u in versions[n + 1:]:
            c = collections.Counter()
            for _, _, _, order in first:
                place = {a: n for n, x in enumerate(order) for a in x}
                c.update((place[a] < place[b]) - (place[a] > place[b]) for a in place for b in place if a.split('.')[0] == v and b.split('.')[0] == u)
            out.append('  %s and %s: %d / %d / %d' % (v, u, c[1], c[0], c[-1]))
    both = [(case, marks, next(x[2] for x in found if x[0] == case and x[1] == judge)) for case, first_judge, marks, _ in first for judge in sorted({x[1] for x in found if x[0] == case}) if judge != first_judge]
    if both:
        out.append('two judges on the same answers')
        for case, x, y in both:
            same = [x[k] == y[k] for k in x if k in y]
            out.append('  %s: they agree on %s%s' % (case, share(same), '; more than one in five apart: its statements are weak' if 5 * same.count(False) > len(same) else ''))
        out.append('  all: %s' % share([x[k] == y[k] for _, x, y in both for k in x if k in y]))
    return '\n'.join(out + ['FAULT ' + x for x in faults]), bool(faults)


# ---- the command line ----

def main():
    global EVALS, BASE
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, usage='cases.py list | text CASE | check | shuffle RUN CASE | count RUN')
    p.format_help = lambda: __doc__
    p.add_argument('command', choices=('list', 'text', 'check', 'shuffle', 'count'))
    p.add_argument('what', nargs='*')
    for x in ('--skill', '--part', '-o', '--evals', '--base'):
        p.add_argument(x)
    p.add_argument('--writer', nargs='+', default=[])
    p.add_argument('--judge', type=int, default=1)
    p.add_argument('--held', action='store_true')
    o = p.parse_args()
    EVALS, BASE = o.evals or EVALS, o.base
    wanted = dict(list=(0, 0), text=(1, 1), check=(0, 99), shuffle=(2, 2), count=(1, 1))[o.command]
    if not wanted[0] <= len(o.what) <= wanted[1]:
        p.error('see --help for what %s takes' % o.command)
    case = o.what[-1] if o.command in ('text', 'shuffle') else None
    if case and case not in names() or o.command == 'check' and set(o.what) - set(names()):
        p.error('no such case in %s: %s' % (EVALS, case or ', '.join(sorted(set(o.what) - set(names())))))
    try:
        if o.command == 'list':
            print(listing(o.held))
        elif o.command == 'text':
            text = subject(Page(case), o.skill, o.part)
            if o.o:
                with open(o.o, 'w') as f:
                    f.write(text)
            else:
                sys.stdout.write(text)
            print('%s, %s: %d characters, about %dK tokens' % (case, 'with ' + o.part if o.part else 'without the skill', len(text), len(text) // 4000), file=sys.stderr)
        elif o.command == 'check':
            found, pages = check(o.what, o.writer)
            print('\n'.join('%s: %s' % (x, y) for x, z in found.items() for y in z) or 'no fault')
            m = [x.m for x in pages.values() if x]
            print('%d cases: %d open, %d held back; %d unnamed; %s' % (len(names()), sum(not x['held'] for x in m), sum(x['held'] for x in m), sum(not x['named'] for x in m), ', '.join('%d %s' % (sum(x['kind'] == k for x in m), k) for k in KINDS)))
            sys.exit(bool(found))
        elif o.command == 'shuffle':
            path, told = shuffle(o.what[0], case, o.judge)
            print(path)
            if told:
                print('these answers speak of their instructions, which can tell the version: ' + ', '.join(told), file=sys.stderr)
        else:
            text, faults = count(o.what[0], o.held)
            print(text)
            sys.exit(faults)
    except Refused as e:
        raise SystemExit('cases.py: %s%s' % (case + ': ' if case else '', e))


if __name__ == '__main__':
    main()
