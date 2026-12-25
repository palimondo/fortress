#!/usr/bin/env python3
"""past_check.py: the smallest hook that the trial speaks for, as a program to try. It is not registered anywhere.

  past_check.py < HOOK-INPUT       as a Stop hook: takes last_assistant_message from the JSON on its input
  past_check.py --id ID            for a text of the talk, as it would have been then
  options: --log FILE     adds what it found as a line to FILE and says nothing: the way to try it for a week
           --least 50     speaks only from this chance on

For a text of the coordinator's of 200 characters or more, a script fetches what stood in the past beside it (pieces.py: the curator's own
words on the matter, what was ruled or promised for the same purpose, faults of the kind, when the same was put off, the record and the skills), and one bare
session holds the text against it (only.md). It says something only if a piece shows what the text should have said and doesn't. Then the talk
is searched again with the remark's own words, and a second session says whether it still stands (second.md). The words go to the coordinator,
not to the curator: about 150 tokens. The first session costs about 2.5 cents at list price, the second, at every fifth text, about 2."""
import json
import os
import subprocess
import sys
import tempfile
import time
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import pieces as P                          # noqa: E402

KINDS = ('his', 'before', 'fault', 'limit', 'record')       # those that held what the curator asked about; "work" gave false alarms, "names" and "order" little
MODEL, EFFORT = 'claude-opus-5-6', 'low'
SAY = 'Past check, by a script and a fresh reader who saw only your text and what the script found; it can be wrong. You wrote: "%s". %s The question: %s Look it up if you don\'t know. If it holds, put it right in a line; if not, let it go and don\'t mention this.'


def now(text):
    """The moment of a text that is just written: the talk up to it, and the text at its end, whether the transcript has it yet or not."""
    T = P.Past()
    last = next((t for t in reversed(T.L[-6:]) if t.who == 'coordinator' and t.text.strip() == text.strip()), None)
    if not last:
        last = P.B.Text('now', time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime()), 'coordinator', text, T.L[-1].part, {})
        T.place['now'] = len(T.L)
        T.L.append(last)
        T.bags.append(None)
        T.sums.append(T.sums[-1] + len(text))
    return T.at(last.id)


def session(text):
    """One bare session: its answer, and the dollars."""
    env = {k: v for k, v in os.environ.items() if k not in ('CLAUDE_CODE_SESSION_ID', 'CLAUDE_EFFORT')}
    env.update(FORTRESS_HEADLESS='1', DISABLE_PROMPT_CACHING='1')
    with tempfile.TemporaryDirectory() as empty:
        r = subprocess.run(['claude', '-p', '--tools', '', '--strict-mcp-config', '--disable-slash-commands', '--setting-sources', '', '--output-format', 'json', '--model', MODEL, '--effort', EFFORT, '--session-id', str(uuid.uuid4()),
                            '--system-prompt', 'You answer exactly in the form that is asked for.'], input=text, capture_output=True, text=True, cwd=empty, env=env, timeout=120)
    r = json.loads(r.stdout)
    r = r[-1] if isinstance(r, list) else r
    return r['result'], r.get('total_cost_usd') or 0


def filled(name, **parts):
    with open(os.path.join(HERE, name)) as f:
        text = f.read()
    for k, v in parts.items():
        text = text.replace('{{%s}}' % k, v)
    return text


def before(m):
    near = m.P.L[max(0, m.k - 5):m.k]
    first = next((n for n in range(len(near) - 1, -1, -1) if near[n].who == 'curator'), 0)
    return '\n'.join('%s: "%s"' % (x.who, P.cut(P.clean(x.text), 1500 if x.who == 'curator' else 700)) for x in near[first:]) or 'Nothing.'


def ask(m, found):
    """The question of the trial's arm "only": the answer, {letter: kind of piece} and the dollars."""
    shown, key = P.shown(found)
    a, cost = session(filled('only.md', before=before(m), work='%d tool calls.' % sum(r['kind'] == 'call' for r in m.since[1]), text=P.cut(P.clean(m.text), 7000),
                             past='# From the past\n\nA script went through months of the talk and the project\'s record, and matched words with the text. So much of this has nothing to do with it.\n\n%s\n\n' % shown))
    return json.loads(a[a.index('{'):a.rindex('}') + 1]), key, cost


def second(m, q, piece):
    """Does the remark still stand? The talk is searched once more, with the remark's own words and up to the last minute, since a piece can be
    overtaken by a later word. In the trial 23 of 54 remarks fell here."""
    a, cost = session(filled('second.md', text='## r1\n\nThe text: "%s"\n\nThe remark: %s (at the words "%s"; the piece shows: %s)\n\nThe piece:\n%s\n\nThe talk, by the second search:\n%s\n\nThe last of the talk before the text:\n%s' % (
        P.cut(P.clean(m.text), 1800), q['question'], q['sign'], q.get('shows') or '', '\n'.join(piece), '\n'.join(m.again('%s %s %s' % (q['question'], q.get('shows') or '', q['sign']))) or 'nothing', before(m))))
    v = json.loads(a[a.index('['):a.index(']', a.index('[')) + 1])
    return v[1], v[-1], cost


def main(*args):
    o = dict(zip(args[::2], args[1::2]))
    began = time.time()
    if '--id' in o:
        m = P.Past().at(o['--id'])
    else:
        given = json.load(sys.stdin)
        text = given.get('last_assistant_message') or ''
        if given.get('stop_hook_active') or given.get('agent_id') or os.environ.get('FORTRESS_HEADLESS') or len(text) < 200:
            return
        m = now(text)
    found = m.pieces(KINDS)
    fetched = time.time()
    if not found:
        return
    v, key, cost = ask(m, found)
    words, stands = '', ''
    for q in [q for q in v['questions'] if v['chance'] >= int(o.get('--least', 50)) and q.get('strength', 0) >= 2][:1]:
        kind = key.get(str(q['rests'])[:1])
        stands, why, more = second(m, q, found.get(kind, []))
        cost += more
        if stands == 'stands':
            words = SAY % (q['sign'], '%s: %s.' % (P.Moment.HEAD.get(kind, 'The past'), str(q.get('shows') or '').rstrip('.')), q['question'])
    if '--log' in o:
        with open(o['--log'], 'a') as f:
            f.write(json.dumps(dict(at=m.ts, id=m.i, chance=v['chance'], seen=v['seen'], questions=v['questions'], second=stands and [stands, why], said=words, fetch=round(fetched - began, 1), ask=round(time.time() - fetched, 1), dollars=round(cost, 4)), ensure_ascii=False) + '\n')
    elif words:
        print(json.dumps(dict(hookSpecificOutput=dict(hookEventName='Stop', additionalContext=words)), ensure_ascii=False))


if __name__ == '__main__':
    main(*sys.argv[1:])
