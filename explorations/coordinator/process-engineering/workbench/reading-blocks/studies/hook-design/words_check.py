#!/usr/bin/env python3
"""words_check.py: does a text of the coordinator's meet what the curator had just said? A fresh session holds a finished text against the
curator's last five messages, and names at most one thing that is unmet or gone against. A program to try: it is registered nowhere. The
replay over old talk, and what it can't show: README.md beside this file.

  words_check.py --id ID                  for a text of the talk, as it would have been then
  words_check.py --some 70 FROM TO SEED   for that many texts that answer the curator, drawn by chance
  words_check.py --log FILE < INPUT       as a Stop hook that says nothing: it adds a line to FILE. The way to try it first
  words_check.py < INPUT                  as a Stop hook with "asyncRewake": true: runs behind the turn's end, and wakes the session with exit code 2
                                          if it found something. It took 3 to 5 seconds in the replay

It is silent at a text of less than 200 characters, at one that no message of the curator's set off, in a subagent and in a headless session."""
import json
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cut_check as K       # noqa: E402

LEAST = 30          # from this chance on it speaks: of 60 texts with a known fault it spoke at 17, of 60 without one at 4
K_MODEL, K_EFFORT = 'claude-opus-5-6', 'medium'     # Claude Opus 5.6
SAY = '''A fresh reader held your last text against his last messages; it saw nothing else, and is wrong in about half of the cases. He said: "%s". Your text: "%s". Its finding: %s If it holds, do now what he asked, or tell him in a line what holds instead. If it doesn't, let it go and don't mention this.'''


def clean(text):
    return ' '.join(re.sub(r'\*\*|^#+ |^> ?', '', re.sub(r'\]\([^)\s]*\)', ']', text), flags=re.M).split())


def cut(text, n):
    return text if len(text) <= n else text[:n * 2 // 3] + ' [...] ' + text[-(n // 3):]


def question(rows, text):
    """The question for a text, by the rows of the context before it; None if no message of his set it off."""
    his = [n for n, r in enumerate(rows) if r['kind'] == 'curator' and r.get('via') != 'page']
    if not his:
        return None
    out = []
    for r in rows[his[-5:][0]:]:
        if r['kind'] == 'curator':
            out.append('THE CURATOR: "%s"' % cut(clean(r['text']), 1800))
        elif r['kind'] == 'coordinator' and r['text'].strip() != text.strip():
            out.append('the coordinator%s: "%s"' % ('' if r.get('final') else ', between two calls', cut(clean(r['text']), 600)))
    deeds = [r for r in rows[his[-1]:] if r['kind'] == 'call']
    with open(os.path.join(HERE, 'words-check.md')) as f:
        q = f.read()
    return q.replace('{{talk}}', '\n\n'.join(out)).replace('{{deeds}}', '%d. %s' % (len(deeds), '; '.join('%s: %s' % (r['tool'], cut(clean(r['text']), 90)) for r in deeds[-14:]) or 'none')).replace('{{text}}', cut(clean(text), 7000))


def ask(q):
    K.MODEL, K.EFFORT = K_MODEL, K_EFFORT
    # K.ask wants a list
    found, dollars, seconds = K.ask(q + '\nPut the object into a list: [{...}]')
    return found[0], dollars, seconds


def upto(c, i):
    """The rows that the coordinator knew when it wrote a text: a message counts from when it was read."""
    r = next(r for r in c if r['id'] == i and r['kind'] == 'coordinator')
    return sorted((x for x in c if (x.get('read') or x['ts']) <= r['ts'] and x is not r and x['kind'] != 'answer'), key=lambda x: x.get('read') or x['ts']), r


def main(*args):
    if args[:1] in (('--id',), ('--some',)):
        import workbench as W
        if args[0] == '--id':
            c, r = W.locate(args[1])
            some = [(c, r['id'])]
        else:
            pool = [(c, r['id']) for c in W.load(args[2], args[3]) for r in c if r['kind'] == 'coordinator' and r.get('final') and r.get('after') == 'curator' and len(r['text']) >= 200]
            some = random.Random(int(args[4])).sample(pool, int(args[1]))
        import concurrent.futures
        jobs = []
        for c, i in some:
            rows, r = upto(c, i)
            jobs.append((i, r['ts'][:16], question(rows, r['text'])))
        with concurrent.futures.ThreadPoolExecutor(10) as ex:
            found = list(ex.map(lambda j: ask(j[2]) if j[2] else ({'chance': 0, 'finding': ''}, 0, 0), jobs))
        for (i, ts, _), (v, _, _) in zip(jobs, found):
            if v['chance'] >= LEAST and v['finding']:
                print('%s %s, %d: %s\n    he: "%s"  the text: "%s"' % (i, ts, v['chance'], v['finding'], v['his'], v['text']))
        print('%d texts, spoke at %d, %.2f dollars' % (len(jobs), sum(v['chance'] >= LEAST and bool(v['finding']) for v, _, _ in found), sum(d for _, d, _ in found)))
        return 0
    d = json.load(sys.stdin)
    text = d.get('last_assistant_message') or ''
    if not K.mine(d) or d.get('stop_hook_active') or len(text) < 200:
        return 0
    import workbench as W
    c = [c for c in W.load('2026-12-01', 'now') if d['session_id'].startswith(c[0]['session'])][-1]
    rows = sorted((r for r in c if r['kind'] != 'answer'), key=lambda x: x.get('read') or x['ts'])
    before = [r for r in rows if r['text'].strip() != text.strip()]
    last = next((r for r in reversed(before) if r['kind'] == 'curator' or r['kind'] == 'coordinator' and r.get('final')), None)
    if not last or last['kind'] != 'curator':       # a worker's report or a check-in set the text off
        return 0
    v, dollars, seconds = ask(question(before, text))
    if args[:1] == ('--log',):
        with open(args[1], 'a') as f:
            f.write(json.dumps(dict(v, at=last['ts'], message=last['id'], start=text[:80], dollars=round(dollars, 4), seconds=round(seconds)), ensure_ascii=False) + '\n')
    elif v['chance'] >= LEAST and v['finding']:
        print(SAY % (v['his'], v['text'], v['finding']), file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    if sys.argv[1:2] in (['--id'], ['--some']):
        main(*sys.argv[1:])
    elif len(sys.argv) > 1 and sys.argv[1] != '--log':
        sys.exit(__doc__)
    else:
        try:
            code = main(*sys.argv[1:])
        except Exception:
            code = 0
        sys.exit(code)
