#!/usr/bin/env python3
"""Makes the table of LIST.md from cases.txt: list.py [--check]. Each quotation is looked up in its message, and each answer in a message
of the curator's that came after it; a wrong one stops the script. The time and the count of open items are added here: the
items of the review queue as main held the file at that moment. Takes some ten seconds. The words, the class and the judgement
of each case are a reader's, and stand in cases.txt."""
import calendar
import collections
import glob
import json
import os
import re
import subprocess
import sys
import time

REPO = '/home/user/fortress'
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = REPO + '/.claude/skills/coordinator/'
sys.path.insert(0, SKILL + 'scripts')
import workbench                                                                        # noqa: E402

QUEUE = 'explorations/coordinator/review-queue.md'
RULE = '2026-12-24T23:06'       # ebfa86725b, the rule's commit
FIRST = '2026-11-24T13:03'      # his first "strictly false"


def git(*a):
    return subprocess.run(['git', '-C', REPO, *a], capture_output=True, text=True).stdout


def stamp(ts):
    return calendar.timegm(time.strptime(ts[:16], '%Y-%m-%dT%H:%M'))


def queue():
    out = []
    for line in git('log', '--reverse', '--format=%H %ct', 'main', '--', QUEUE).split('\n'):
        if not line:
            continue
        commit, at = line.split()
        text = git('show', commit + ':' + QUEUE)
        whole = re.search(r'\*\*Counts\*\*, (\d+) open item', text)
        m = whole or re.search(r'(\d+) open entries in all', text)
        b, c = re.search(r'\(b\) Consequential: (\d+)', text), re.search(r'\(c\) Routine[^:]*: (\d+)', text)
        n = int(b.group(1)) + int(c.group(1)) if b and c and not whole else int(m.group(1)) if m else None
        if n is not None:
            out.append((int(at), n))
    return sorted(out)


def squash(t):
    return ' '.join(t.replace('\u2019', "'").replace('**', '').replace('`', '').split())


def pushes():
    """The notices to his phone: their texts stand only in the raw transcript."""
    found = {}
    base = '/home/user/fortress-transcripts-blinded/projects/-home-user-fortress/'
    for f in glob.glob(base + 'fe616d40*') + glob.glob(base + 'fe616d40*/*.jsonl'):
        if not os.path.isfile(f):
            continue
        for line in open(f, errors='replace'):
            if '"PushNotification"' not in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            for b in (d.get('message') or {}).get('content') or []:
                if isinstance(b, dict) and b.get('name') == 'PushNotification':
                    found[d['uuid'][:8]] = dict(id=d['uuid'][:13], ts=d['timestamp'], text=b['input'].get('message', ''))
    return found


def main():
    talk, his = pushes(), []
    for c in workbench.load('2026-08-18', 'now'):
        for r in (c if isinstance(c, list) else c['rows']):
            if r['kind'] == 'coordinator':
                talk.setdefault(r['id'][:8], r)
            elif r['kind'] == 'curator':
                his.append(r)
    q, cases, bad = queue(), [], 0
    for line in open(HERE + '/cases.txt'):
        if line.startswith('#') or not line.strip():
            continue
        f = line.rstrip('\n').split('|')
        if len(f) != 8:
            print('fields:', line[:80]); bad += 1; continue
        k, kind, how, true, words, about, state, answer = f
        r = talk.get(k)
        if not r or squash(words) not in squash(r['text']):
            print('not there:', k, words); bad += 1; continue
        reply = None
        if answer:
            reply = next((h for h in his if h['ts'] > r['ts'] and squash(answer) in squash(h['text'])), None)
            if not reply:
                print('no such answer:', k, answer); bad += 1; continue
        n = next((x for t, x in reversed(q) if t <= stamp(r['ts'])), None)
        cases.append(dict(id=r['id'], ts=r['ts'], kind=kind, how=how, true=true[0], default='d' in true, words=words, about=about, state=state,
                          answer=answer, reply=reply, open=n))
    if len({c['id'] for c in cases}) != len(cases):
        print('twice:', [k for k, v in collections.Counter(c['id'] for c in cases).items() if v > 1]); bad += 1
    if bad:
        sys.exit('%d faults' % bad)
    cases.sort(key=lambda c: c['ts'])
    clear = [c for c in cases if c['kind'] in 'CP']
    chat = [c for c in clear if c['kind'] == 'C']
    count = lambda key, of=clear: dict(collections.Counter(key(c) for c in of))             # noqa: E731
    facts = dict(clear=len(clear), chat=len(chat), push=len(clear) - len(chat), doubtful=len(cases) - len(clear),
                 months=count(lambda c: c['ts'][:7]), true=count(lambda c: c['true']), how=count(lambda c: c['how']),
                 default=sum(c['default'] for c in clear), default_true=count(lambda c: c['true'], [c for c in clear if c['default']]),
                 true_how=count(lambda c: c['true'] + c['how']), chat_true=count(lambda c: c['true'], chat),
                 since_first=sum(c['ts'] >= FIRST for c in clear), since_rule=[(c['id'], c['ts'][:16], c['true'], c['words']) for c in clear if c['ts'] >= RULE],
                 doubtful_since_rule=sum(c['ts'] >= RULE for c in cases if c['kind'] in 'DQ'), between=sum('2026-12-24T10:26' <= c['ts'] < RULE for c in clear),
                 queue_least=min(n for _, n in q), queue_most=max(n for _, n in q), answers=sum(bool(c['answer']) for c in clear),
                 false_in_queue=sum(c['true'] == 'F' and c['open'] is not None for c in clear), days=len({c['ts'][:10] for c in clear}))
    print(json.dumps(facts, indent=1, ensure_ascii=False))
    if '--check' in sys.argv:
        return

    def table(some, number=True):
        rows = []
        for i, c in enumerate(some, 1):
            open_ = '; '.join(filter(None, ['%d in the queue' % c['open'] if c['open'] else '', c['state']])) if c['kind'] in 'CP' else c['state']
            rows.append('| %d | %s | `%s`%s | "%s" | %s | %s | %s | %s | %s |' % (
                i, c['ts'][5:16].replace('T', ' '), c['id'], ' (phone)' if c['kind'] in 'PQ' else '', c['words'], c['about'],
                '-' if c['kind'] in 'DQ' else {'F': '**no**', 'N': 'of that alone'}[c['true']] + (', default' if c['default'] else ''), open_.replace('|', '/') or '-',
                {'A': 'asked', 'S': 'status asked', 'O': 'offered'}[c['how']], '"%s" (`%s`)' % (c['answer'], c['reply']['id']) if c['answer'] else '-'))
        return '\n'.join(['| | Time, UTC | Message | The words | About | True? | What was open | Asked? | His answer |', '|---|---|---|---|---|---|---|---|---|'] + rows)
    head = open(HERE + '/head.md').read() if os.path.exists(HERE + '/head.md') else ''
    with open(HERE + '/LIST.md', 'w') as f:
        f.write(head + '\n## The clear cases, %d\n\n' % len(clear) + table(clear) + '\n\n## The doubtful cases, %d\n\nFor these, the column "What was open" says why the case is doubtful.\n\n' % (
            len(cases) - len(clear)) + table([c for c in cases if c['kind'] in 'DQ']) + '\n')


main()
