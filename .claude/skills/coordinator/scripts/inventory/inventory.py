#!/usr/bin/env python3
"""inventory.py: takes the inventory, the list of what stands open in the talk. A fresh session, the reader, goes over the talk since the last
inventory and the workers' reports in it. It lists each question of the curator's without an answer, each order of theirs that isn't carried
out, each promise of the coordinator's, and each trouble that somebody named, with the place in the files where it gets taken care of, or
"none". A script then looks whether that place is there, and for a thing without one searches the lists for its words.

  inventory.py --now                                              for the talk since the last inventory, by the files on the disk; it counts
  inventory.py --from 2026-12-25T22:53 --to 2026-12-26T08:29      for a stretch, by the files of main at its end; it doesn't count
  inventory.py --log                                              the inventories: when, from where on, how many things, how many without a home

  as a hook, registered in .claude/settings.json, with the hook's input on the standard input:
  inventory.py start       PreCompact, and SessionEnd at a /clear: starts the reader in a process of its own, returns at once
  inventory.py show        SessionStart with compact or clear: gives the list to the new context, or names the file where it will stand
  inventory.py arrival     UserPromptSubmit, with "asyncRewake": runs beside the turn. At the curator's first message after BREAK hours it
                           takes the inventory and hands the list to the session with exit code 2. At every other message it ends at once

Each inventory is a JSON file in ~/.claude/inventory/. What it found without a home goes to the reader of the next one, and comes back until a
file holds it. Nothing is stopped and nobody waits. A subagent and a headless session are left alone. Whatever fails, the hook is silent and
its exit code is 0, since 2 from PreCompact would stop the compaction.

Where it comes from: `cut_check.py` on the branch wip/hook-design, with its replay over December. README.md beside this file."""
import datetime
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get('RECORD') or '/home/user/fortress'
TALK = os.environ.get('TRANSCRIPTS') or os.path.expanduser('~/.claude/projects/-home-user-fortress')
OUT = os.environ.get('INVENTORY') or os.path.expanduser('~/.claude/inventory')
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
MODEL, EFFORT = 'claude-sonnet-5-6', 'medium'       # Claude Sonnet 5.6, as the curator said. Opus named nearly the same things for twice the price
BREAK = 3               # hours between two messages of the curator's that count as a long break: some 39 of them in 25 days of December
LITTLE = 3000           # characters of new talk and reports under which there is nothing to take stock of
A_DAY = 12              # inventories in 24 hours at most, against a loop
C = 'explorations/coordinator/'
LEDGER = 'explorations/fortress-gap-ledger.md'
LISTS = {C + 'PLAN.md': 500, C + 'review-queue.md': 500, LEDGER: 260, C + 'POSITIONS.md': 200}         # characters that are shown of a changed line
SKILLS = [':(glob).claude/**/*.md', ':(exclude,glob)**/sources.md', C + 'batch-roles', C + 'climb-batch-workflow.md', ':(glob)' + C + 'tools/**/*.md', 'CLAUDE.md']


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime())


def git(*args):
    return subprocess.run(['git', '-C', REPO, *args], capture_output=True).stdout.decode('utf-8', 'replace')


# What the reader gets ----------------------------------------------------------------------------------------------------------------------

def cut(text, n):
    return text if len(text) <= n else text[:n * 2 // 3] + ' [...] ' + text[-(n // 3):]


def reports(a, b):
    """What workers, clones and runs brought back to the coordinator from a to b, by the time of arrival."""
    found = {}
    for path in glob.glob(TALK + '/*.jsonl'):
        if os.path.getmtime(path) < datetime.datetime.fromisoformat(a + '+00:00').timestamp():
            continue
        with open(path, 'rb') as f:
            for line in f:
                if b'<task-notification>' not in line and b'<agent-message' not in line:
                    continue
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if d.get('type') != 'user' or not a <= (d.get('timestamp') or '')[:19] < b:
                    continue
                c = d['message']['content']
                text = c if isinstance(c, str) else '\n'.join(x.get('text') or '' for x in c if isinstance(x, dict))
                for name, said in re.findall(r'<summary>(.*?)</summary>.*?<result>(.*?)</result>', text, re.S) + [('a worker', x) for x in re.findall(r'<agent-message[^>]*>(.*?)</agent-message>', text, re.S)]:
                    said = said.split('The report follows:')[-1].replace('\\n', '\n').strip()       # the frame of a hand-back is always the same
                    if len(said) > 200 and 'It is not repeated here' not in said and 'it is not repeated here' not in said:
                        found.setdefault(said[:300], (d['timestamp'][:19], d['uuid'][:13], name, said))
    return sorted(found.values())


def talk(a, b):
    """What both said from a to b, each text whole with its ID, and between them what was launched, and what came back."""
    import workbench as W
    out = []
    for r in W.between(W.load(a, b), a, b):
        if r['kind'] in ('curator', 'coordinator'):
            who = r['kind'] + (', folded away' if r['kind'] == 'coordinator' and not r.get('final') else '')         # a text between two calls
            out.append((r['ts'][:19], '[%s, %s, %s]\n%s' % (r['id'], r['ts'][5:16].replace('T', ' '), who, r['text'])))
        elif r['kind'] == 'call' and r['tool'] in ('Agent', 'Workflow', 'SendMessage', 'send_later'):
            out.append((r['ts'][:19], '[%s: %s]' % (r['tool'], r['text'][:140])))
    for ts, id, name, said in reports(a, b if b != 'now' else now()):
        out.append((ts, '[%s, %s, report to the coordinator: %s]\n%s' % (id, ts[5:16].replace('T', ' '), name[:90], cut(said, 5000))))
    return '\n\n'.join(t for _, t in sorted(out, key=lambda x: x[0]))


def written(a, b=None):
    """What came into the files on main from a to b: each commit's subject, and each new or changed line of the lists and the skills, once, as it
    stands last. Without b also what is not committed yet."""
    span = ['main', '--first-parent', '--since=' + a + 'Z', *(['--until=' + b + 'Z'] if b else [])]
    out = ['COMMITS, the newest first'] + [x[:260] for x in git('log', *span, '--format=%h %s').split('\n')]
    for paths, short in [([p], n) for p, n in LISTS.items()] + [(SKILLS, 260)]:
        log = git('log', *span, '-m', '-p', '--no-color', '--unified=0', '--format=', '--', *paths)
        if not b:
            log = git('diff', 'HEAD', '--no-color', '--unified=0', '--', *paths) + '\n' + log
        seen, here = {}, ''
        for line in log.split('\n'):                    # git gives the newest first
            if line.startswith('+++ '):
                here = line[6:]
            elif line.startswith('+') and len(line) > 30:
                key = re.match(r'\+(- F-\d+|- P-\d+|\| \d+|- \*\*\d+|\d+\. )|', line)[0] or line[:60]
                seen.setdefault((here, key), line[1:][:short])
        last = None
        for (path, _), line in list(seen.items())[:400]:
            if path != last:
                out.append('\nNEW OR CHANGED IN ' + path)
                last = path
            out.append(line)
    return '\n'.join(out)


def held(name, b=None):
    if b:
        return git('show', '%s:%s' % (git('rev-list', '-1', '--first-parent', '--before=' + b + 'Z', 'main').strip(), name))
    with open(os.path.join(REPO, name)) as f:
        return f.read()


def batch_log(a, b):
    """The check-in file of a batch, which holds what comes up while its gather merges: its lines, if it was written since a."""
    logs = [p for p in glob.glob('/tmp/claude-0/s/*/scratchpad/batch*/checkins.txt') if os.path.getmtime(p) > datetime.datetime.fromisoformat(a + '+00:00').timestamp()]
    if not logs:
        return 'none'
    with open(max(logs, key=os.path.getmtime)) as f:
        return f.read()[-24000:]


# The reader and what is checked of its answer ------------------------------------------------------------------------------------------------

def ask(text):
    """One bare session, without tools: its answer, the dollars at list price and the seconds."""
    env = {k: v for k, v in os.environ.items() if k not in ('CLAUDE_CODE_SESSION_ID', 'CLAUDE_EFFORT')}
    env.update(FORTRESS_HEADLESS='1', DISABLE_PROMPT_CACHING='1')
    began = time.time()
    with tempfile.TemporaryDirectory(prefix='upkeep-inventory-') as empty:     # by this name week.py counts what it costs
        r = subprocess.run(['claude', '-p', '--tools', '', '--strict-mcp-config', '--disable-slash-commands', '--setting-sources', '', '--output-format', 'json', '--model', MODEL, '--effort', EFFORT,
                            '--session-id', str(uuid.uuid4()), '--system-prompt', 'You answer exactly in the form that is asked for.'], input=text, capture_output=True, text=True, cwd=empty, env=env, timeout=600)
    r = json.loads(r.stdout)
    r = r[-1] if isinstance(r, list) else r
    a = r['result']
    return json.loads(a[a.index('['):a.rindex(']') + 1]), r.get('total_cost_usd') or 0, time.time() - began


def plain(text):
    return ' '.join(re.sub(r'\W+', ' ', text.lower()).split())


def look(things, b=None):
    """Whether each home is there, and for a thing without one the places that hold its words. A model names a number too easily."""
    files = {p: held(p, b) for p in (C + 'PLAN.md', C + 'review-queue.md', C + 'HELD.md', LEDGER)}
    for x in things:
        home = str(x.get('home') or 'none')
        rows = re.findall(r'\bR-(\d+)', home)
        there = home.lower() != 'none' and (all(re.search(r'^\| *%s *\|' % n, files[LEDGER], re.M) for n in rows) if rows else True)
        for n in re.findall(r'(?:item|queue)\D{0,6}(\d{3})\b', home):
            there = there and re.search(r'\b%s\.' % n, files[C + 'review-queue.md']) is not None
        for name, start in re.findall(r'\b(PLAN|HELD|BOOT|LOG): *([^;]+)', home):
            start = plain(start)
            start = (re.search(r'\d\d \d\d', start) or ['a time'])[0] if name == 'HELD' else start[:28]
            text = '' if name == 'LOG' and b else batch_log(now()[:10] + 'T00:00:00', None) if name == 'LOG' else files.get(C + name + '.md') or held(C + name + '.md', b)
            there = there and start in plain(text)
        if home.lower() != 'none' and not there:
            x['said'], home = home, 'none'
        x['home'] = 'none' if home.lower() == 'none' else home
        if x['home'] == 'none':
            words = [w.lower() for w in x.get('search') or []][:4]
            hits = []
            for p, text in files.items():
                for n, line in enumerate(text.split('\n'), 1):
                    if len(words) > 1 and '`FIXED`' not in line[:400] and all(w in line.lower() for w in words):
                        row = re.match(r'\| *(\d+) *\|', line)
                        hits.append('R-' + row[1] if row else '%s:%d' % (os.path.basename(p), n))
            if 0 < len(hits) <= 4:
                x['perhaps'] = hits
    return things


def take(a, b=None, until='now', before=()):
    """The inventory of the talk from a to b, by the files of main at b. Without b, up to until, by the files on the disk."""
    with open(os.path.join(HERE, 'reader.md')) as f:
        text = f.read()
    said = talk(a, b or until)
    r = dict(at=a, to=b or (until if until != 'now' else now()), characters=0, things=[], dollars=0, seconds=0)
    if len(said) < LITTLE and not before:
        return r
    old = '\n'.join('- %s (%s, `%s`: "%s")' % (x['what'], x['who'], x['id'], x['words']) for x in before) or 'none'
    for k, v in dict(before=old, talk=said, written=written(a, b), log='' if b else batch_log(a, b), held=held(C + 'HELD.md', b), boot=held(C + 'BOOT.md', b)).items():
        text = text.replace('{{%s}}' % k, v)
    things, dollars, seconds = ask(text)
    r.update(characters=len(text), things=look(things, b), dollars=round(dollars, 3), seconds=round(seconds))
    return r


# The inventories that were taken -------------------------------------------------------------------------------------------------------------

def taken():
    out = []
    for p in sorted(glob.glob(OUT + '/*.json')):
        with open(p) as f:
            out.append(json.load(f))
    return out


def opened(before):
    """When the context opened that was the last at a moment: where the first inventory begins."""
    import workbench as W
    return [c for c in W.load('2026-12-01', 'now') if c[0]['ts'][:19] < before][-1][0]['ts'][:19]


def next_one(until='now', path=None):
    """Takes the inventory of the talk since the last one, and keeps it."""
    past = taken()
    last = past[-1] if past else None
    r = take(last['to'] if last else opened(until if until != 'now' else now()), until=until, before=[x for x in last['things'] if x['home'] == 'none'] if last else [])
    os.makedirs(OUT, exist_ok=True)
    path = path or '%s/%s.json' % (OUT, r['to'].replace(':', ''))
    with open(path + '.new', 'w') as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    os.rename(path + '.new', path)
    return r


def lines(things):
    out = []
    for x in things:
        where = '' if x['home'] != 'none' else ' It named %s, and that is not there.' % x['said'] if x.get('said') else ' Perhaps %s.' % ', '.join(x['perhaps']) if x.get('perhaps') else ''
        out.append('- %s: %s (%s, `%s`: "%s")%s' % (x['kind'], x['what'], x['who'], x['id'], x['words'], where))
    return '\n'.join(out)


def say(r):
    """What the session is told, '' if nothing stands open."""
    with open(os.path.join(HERE, 'session.md')) as f:
        text = f.read().split('\n---\n')
    none, some = [x for x in r['things'] if x['home'] == 'none'], [x for x in r['things'] if x['home'] != 'none']
    out = []
    if none:
        out.append(text[1].strip().replace('{{none}}', lines(none)))
    if some:
        out.append(text[2].strip().replace('{{some}}', '\n'.join('- %s: %s (`%s`). %s' % (x['kind'], x['what'], x['id'], x['home']) for x in some)))
    return '\n\n'.join([text[0].strip().replace('{{from}}', r['at'][:16].replace('T', ' ')).replace('{{to}}', r['to'][:16].replace('T', ' '))] + out) if out else ''


# The hooks ----------------------------------------------------------------------------------------------------------------------------------

def mine(d):
    """Whether the hook's input is the coordinating session's. A headless session's process began in another session's shell."""
    if d.get('agent_id') or d.get('agent_type') or os.environ.get('FORTRESS_HEADLESS'):
        return False
    try:
        with open('/proc/%s/environ' % os.environ.get('CLAUDE_PID', 'none'), 'rb') as f:
            return b'\0CLAUDECODE=' not in b'\0' + f.read()
    except OSError:
        return True


def begin():
    """Marks that an inventory begins, and gives the file where it will stand. None if one began a moment ago, or today's are used up."""
    os.makedirs(OUT, exist_ok=True)
    if time.time() - max([os.path.getmtime(p) for p in glob.glob(OUT + '/last')] or [0]) < 600 or sum(time.time() - os.path.getmtime(p) < 86400 for p in glob.glob(OUT + '/*.json')) >= A_DAY:
        return None
    path = '%s/%s.json' % (OUT, now().replace(':', ''))
    with open(OUT + '/last', 'w') as f:
        f.write(path)
    return path


def after_a_break(d):
    """Whether this message is the curator's, and the first after a long break."""
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), '../../../hooks'))
    machine = __import__('importlib').import_module('clone-at-arrival').MACHINE
    if not d['prompt'].strip() or machine.match(d['prompt']) or str(d.get('source') or '').endswith('wakeup'):
        return False
    with open(d['transcript_path'], 'rb') as f:
        f.seek(max(0, os.path.getsize(d['transcript_path']) - 64_000_000))
        his = re.findall(rb'"timestamp":"([^"]{19})', b'\n'.join(x for x in f if b'"kind":"human"' in x))
    age = [time.time() - datetime.datetime.fromisoformat(x.decode() + '+00:00').timestamp() for x in his]
    earlier = [x for x in age if x > 60]            # his message can stand in the transcript already
    return bool(earlier) and min(earlier) > BREAK * 3600


def main(*args):
    if args[:1] == ('--from',):
        whole = lambda x: x + '2026-12-22T00:00:00'[len(x):]
        r = take(whole(args[1]), whole(args[3]))
    elif args[:1] == ('--now',):
        r = next_one()
    elif args[:1] == ('--log',):
        for r in taken():
            print('%s, from %s: %d things, %d without a home, %d seconds, %.2f dollars' % (r['to'], r['at'], len(r['things']), sum(x['home'] == 'none' for x in r['things']), r['seconds'], r['dollars']))
        return
    elif args[:1] == ('start',):
        d = json.load(sys.stdin)
        path = mine(d) and (d['hook_event_name'] != 'SessionEnd' or d.get('reason') == 'clear') and begin()
        if path:
            subprocess.Popen([sys.executable, os.path.abspath(__file__), 'read', path, now()], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        return
    elif args[:1] == ('read',):
        next_one(args[2], args[1])
        return
    elif args[:1] == ('show',):
        d = json.load(sys.stdin)
        if mine(d) and time.time() - os.path.getmtime(OUT + '/last') < 900:         # else that cut is long gone
            with open(OUT + '/last') as f:
                path = f.read()
            if os.path.exists(path):
                with open(path) as f:
                    text = say(json.load(f))
            else:
                with open(os.path.join(HERE, 'session.md')) as f:
                    text = f.read().split('\n---\n')[3].strip().replace('{{path}}', path)
            if text:
                print(json.dumps(dict(hookSpecificOutput=dict(hookEventName='SessionStart', additionalContext=text)), ensure_ascii=False))
        return
    elif args[:1] == ('arrival',):
        d = json.load(sys.stdin)
        path = mine(d) and after_a_break(d) and begin()
        text = path and say(next_one(now(), path))
        if text:
            print(text, file=sys.stderr)
            sys.exit(2)
        return
    else:
        sys.exit(__doc__)
    print(say(r) or 'Nothing stands open.')
    print('\n%d characters read, %d seconds, %.2f dollars' % (r['characters'], r['seconds'], r['dollars']))


if __name__ == '__main__':
    if sys.argv[1:2] in (['start'], ['show'], ['read'], ['arrival']):
        try:
            main(*sys.argv[1:])
        except Exception as e:
            try:
                with open(OUT + '/failed', 'a') as f:
                    f.write('%s %s: %r\n' % (now(), sys.argv[1], e))
            except OSError:
                pass
    else:
        main(*sys.argv[1:])
