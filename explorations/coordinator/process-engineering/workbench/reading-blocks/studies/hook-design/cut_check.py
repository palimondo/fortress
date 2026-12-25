#!/usr/bin/env python3
"""cut_check.py: what would be lost when the coordinating session's context is cut. A fresh session reads the talk since the last cut beside
what went into files in that time, and lists what was promised, said to be recorded, or asked for, and stands in no file. A program to try: it
is registered nowhere. The replay over old talk, and what it can't show: README.md beside this file.

  cut_check.py --from 2026-12-23T03:19 --to 2026-12-23T09:14      the list as it would have been then, by the files of main at that moment
  cut_check.py --now                                              the list for the talk that goes on, by the files on the disk
  as a hook, with the hook's input on the standard input:
  cut_check.py start       PreCompact, and SessionEnd at a /clear: starts the reading in a process of its own and returns at once. It took 20 to
                           30 seconds in the replay, and a compaction of this session takes 75 to 160
  cut_check.py show        SessionStart with compact or clear: prints the list as added context. If it isn't ready, it names the file where
                           it will stand
  cut_check.py --log       each list that was made, and which of its lines came back in the list after it

Each list stands in ~/.claude/cut-check/, one JSON file for each cut. The coordinator gets a line of 30 words for each thing, ten at most.
Nothing is stopped, nobody waits, and the curator sees nothing but the line that the coordinator writes him. A subagent and a headless
session are left alone. Whatever fails, the exit code is 0 and nothing is printed: a hook of PreCompact that exits with 2 would stop the
compaction."""
import glob
import json
import os
import subprocess
import sys
import tempfile
import time
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get('RECORD') or '/home/user/fortress'
sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get('SCRIPTS') or REPO + '/.claude/skills/coordinator/scripts')
OUT = os.environ.get('CUT_CHECK') or os.path.expanduser('~/.claude/cut-check')
RECORD = 'explorations/coordinator/'
FILES = [RECORD, 'explorations/fortress-gap-ledger.md', '.claude/skills', 'CLAUDE.md']
MODEL, EFFORT = 'claude-sonnet-5-6', 'medium'       # Claude Sonnet 5.6. Opus named nearly the same things in the replay, for twice the price
MOST = 90000                                        # characters of what was written; the newest are kept
SAY = '''When your context was cut, a script had a fresh reader hold the talk since the cut before against the files. By its reading, these things stood only in the talk. It saw of the files what had changed in that time, the held list and the boot note, so about one in five is held after all, or is done.
%s
For each, look into the file that should hold it. If it isn't there, write it where the work will start from, with his words where they are his. `workbench.py ID` shows the message. Then give him one line that names what went in, and nothing if nothing did.'''
LATER = 'A reader holds the talk before the cut against the files, for what would be lost. Its list comes within a minute in %s, one JSON object for each thing. Read it before you end the boot, look into the file that should hold each thing, and write down what isn\'t there.'


def git(*args):
    return subprocess.run(['git', '-C', REPO, *args], capture_output=True).stdout.decode('utf-8', 'replace')


def talk(a, b):
    """What both said from a to b, each text whole with its ID, and between them what was launched, sent and written."""
    import workbench as W
    out = []
    for r in W.between(W.load(a, b), a, b):
        if r['kind'] in ('curator', 'coordinator'):
            out.append('[%s, %s, %s]\n%s' % (r['id'], r['ts'][5:16].replace('T', ' '), r['kind'], r['text']))
        elif r['kind'] == 'call' and r['tool'] in ('Agent', 'Workflow', 'SendMessage', 'send_later', 'create_trigger', 'Write', 'Edit'):
            out.append('[%s: %s]' % (r['tool'], r['text'][:140]))
    return '\n\n'.join(out)


def written(a, b=None):
    """The lines that came into the record and the skills on main from a to b, and without b also those that are not committed yet."""
    log = git('log', 'main', '--first-parent', '-m', '-p', '--no-color', '--unified=0', '--since=' + a + 'Z', *(['--until=' + b + 'Z'] if b else []), '--format=@@@ %h %s', '--', *FILES)
    if not b:
        log = '@@@ not committed yet\n' + git('diff', 'HEAD', '--no-color', '--unified=0', '--', *FILES) + '\n' + log
    out = []
    for line in log.split('\n'):
        if line.startswith('@@@ '):
            out.append('\nCOMMIT ' + line[4:])
        elif line.startswith('+++ '):
            out.append('  in ' + line[6:])
        elif line.startswith('+') and len(line) > 12:
            out.append(line[1:1500])
    text = '\n'.join(out)
    return text if len(text) <= MOST else text[:MOST] + '\n[older lines are left out]'         # git gives the newest first


def held(name, b=None):
    if b:
        return git('show', '%s:%s%s' % (git('rev-list', '-1', '--first-parent', '--before=' + b + 'Z', 'main').strip(), RECORD, name))
    with open(os.path.join(REPO, RECORD, name)) as f:
        return f.read()


def ask(text):
    """One bare session: its answer, the dollars at list price and the seconds."""
    env = {k: v for k, v in os.environ.items() if k not in ('CLAUDE_CODE_SESSION_ID', 'CLAUDE_EFFORT')}
    env.update(FORTRESS_HEADLESS='1', DISABLE_PROMPT_CACHING='1')
    began = time.time()
    with tempfile.TemporaryDirectory() as empty:
        r = subprocess.run(['claude', '-p', '--tools', '', '--strict-mcp-config', '--disable-slash-commands', '--setting-sources', '', '--output-format', 'json', '--model', MODEL, '--effort', EFFORT, '--session-id', str(uuid.uuid4()),
                            '--system-prompt', 'You answer exactly in the form that is asked for.'], input=text, capture_output=True, text=True, cwd=empty, env=env, timeout=600)
    r = json.loads(r.stdout)
    r = r[-1] if isinstance(r, list) else r
    a = r['result']
    return json.loads(a[a.index('['):a.rindex(']') + 1]), r.get('total_cost_usd') or 0, time.time() - began


def check(a, b=None, until='now'):
    """The list for the talk from a to b, by the files of main at b. Without b, for the talk up to until, by the files on the disk."""
    with open(os.path.join(HERE, 'cut-check.md')) as f:
        text = f.read()
    said = talk(a, b or until)
    if said.count(', curator]') < 3:            # hardly a word was said
        return dict(at=a, to=b, things=[], dollars=0, seconds=0)
    for k, v in dict(talk=said, written=written(a, b), held=held('HELD.md', b), boot=held('BOOT.md', b)).items():
        text = text.replace('{{%s}}' % k, v)
    things, dollars, seconds = ask(text)
    return dict(at=a, to=b or (until if until != 'now' else time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime())), characters=len(text), things=things, dollars=round(dollars, 3), seconds=round(seconds))


def opened(session, before):
    """When the context of a session opened that was cut at a moment. The next one can have opened by now."""
    import workbench as W
    mine = [c for c in W.load('2026-12-01', 'now') if session.startswith(c[0]['session']) and c[0]['ts'][:19] < before]
    return mine[-1][0]['ts'][:19]


def lines(things):
    return '\n'.join('- %s (%s, `%s`: "%s")' % (x['lost'], x['who'], x['id'], x['words']) for x in things)


def mine(d):
    """Whether the hook's input is the coordinating session's. A headless session's process began in another session's shell."""
    if d.get('agent_id') or d.get('agent_type') or os.environ.get('FORTRESS_HEADLESS'):
        return False
    try:
        with open('/proc/%s/environ' % os.environ.get('CLAUDE_PID', 'none'), 'rb') as f:
            return b'\0CLAUDECODE=' not in b'\0' + f.read()
    except OSError:
        return True


def main(*args):
    if args[:1] == ('--from',):
        a, b = args[1], args[3]
        r = check(a + '2026-12-22T00:00:00'[len(a):], b + '2026-12-22T00:00:00'[len(b):])
        print(lines(r['things']) or 'Nothing would be lost.')
        print('%d characters read, %d seconds, %.2f dollars' % (r.get('characters', 0), r['seconds'], r['dollars']))
    elif args[:1] == ('--now',):
        import workbench as W
        r = check(W.load('2026-12-01', 'now')[-1][0]['ts'][:19])
        print(lines(r['things']) or 'Nothing would be lost.')
        print('%d characters read, %d seconds, %.2f dollars' % (r.get('characters', 0), r['seconds'], r['dollars']))
    elif args[:1] == ('--log',):
        before = set()
        for p in sorted(glob.glob(OUT + '/*.json')):
            with open(p) as f:
                r = json.load(f)
            now = {x['id'] for x in r['things']}
            print('%s: %d things, %d of them there before, %s dollars' % (r['to'], len(now), len(now & before), r['dollars']))
            before = now
    elif args[:1] == ('start',):
        d = json.load(sys.stdin)
        if mine(d) and (d['hook_event_name'] != 'SessionEnd' or d.get('reason') == 'clear'):
            os.makedirs(OUT, exist_ok=True)
            path = '%s/%s.json' % (OUT, time.strftime('%Y-%m-%dT%H%M%S', time.gmtime()))
            with open(OUT + '/last', 'w') as f:
                f.write(path)
            now = time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime())
            subprocess.Popen([sys.executable, os.path.abspath(__file__), 'read', d['session_id'], path, now], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    elif args[:1] == ('read',):
        r = check(opened(args[1], args[3]), until=args[3])
        with open(args[2] + '.new', 'w') as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
        os.rename(args[2] + '.new', args[2])
    elif args[:1] == ('show',):
        d = json.load(sys.stdin)
        if not mine(d):
            return
        with open(OUT + '/last') as f:
            path = f.read()
        if time.time() - os.path.getmtime(OUT + '/last') > 900:        # that cut is long gone
            return
        if not os.path.exists(path):
            text = LATER % path
        else:
            with open(path) as f:
                things = json.load(f)['things']
            text = SAY % lines(things) if things else ''
        if text:
            print(json.dumps(dict(hookSpecificOutput=dict(hookEventName='SessionStart', additionalContext=text)), ensure_ascii=False))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    if sys.argv[1:2] in (['start'], ['show'], ['read']):
        try:
            main(*sys.argv[1:])
        except Exception:
            pass
    else:
        main(*sys.argv[1:])
