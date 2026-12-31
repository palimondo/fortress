#!/usr/bin/env python3
"""Asks the coordinating session, when a message of the curator's arrives and before it starts on it, whether a clone
should do the work. A UserPromptSubmit hook, run from .claude/settings.json. On trial since the curator's yes of
2026-12-25, 09:35 UTC, in the place of clone-question.sh, which asked at the second tool call. Why that one failed:
explorations/reviews/clone-hook-2026-12-25.md. What this one would have done since 22 December, and the command that
measures the trial: arrival.py and trial.py in the folder of that study.

It asks for no label and no answer. The old hook's label became a full stop, written without a thought. Here what the
session does next is the answer, and the hook reads it from the transcript. So the text follows the last longer look for
him since the boot, one of two calls or more that brought 4K tokens or more, or a clone's:
- none yet: QUESTION;
- a clone did it: SHORT;
- the session did it itself: COUNT and QUESTION, and once, at the next question, CASE between them, with the numbers of
  that look. They speak against the thought that keeps the session from it, that this is one quick look.
The state tells more than his words do. In the replay from 22 to 25 December, 23 of the 36 messages at which a clone was
due and none came fell after a look of the session's own, and 7 after a clone's. Of the 63 at which it sent one, 11 and 38.

It is silent
- at everything that is not a message of his. The hook's input has no field for who wrote a prompt, so the text tells
  (MACHINE). A task of CronCreate arrives as its bare prompt and would pass for his. The session uses send_later, whose
  check-ins come as a <task-notification>;
- at a message without a question mark, a word that asks for work (WORK) or a yes that starts it (YES), once his
  quotations (lines with ">") and his usage and context screens are taken out;
- in a subagent, a clone and a headless session;
- until the first turn after a compaction or a /clear is done: the boot is the session's own work;
- while a question of the hook's stands and the session has not replied since.

A message that he sends while a turn runs gets its question too: Claude Code 2.1.358 runs this event when it hands the
message to the session, after the tool call that runs. Everything that the session reads counts, by the growth of the
context and not by the kind of command, except the main files of the record and the skills (RECORD), which the session
has to know itself (the curator, 2026-12-24, 11:59 UTC).

His message always gets through. This program prints one JSON object with additionalContext, or nothing, and
settings.json runs it as `timeout ... 2>/dev/null || true`: no failure, hang or missing file gives an exit code other
than 0, which could block the message (2) or show him an error (others).

Test: test-clone-at-arrival.sh, beside this file."""
import json, os, re, sys

PROMPT = '"You are a clone. Finish the ask and inform the main coordinator."'      # the curator's words
QUESTION = ("What would you have to open or run for this message? If nothing, just answer. If only the result matters to you, "
            "launch a clone before your first look, with this prompt and no more: " + PROMPT + " If several run at once, add "
            "to each its own question, in a few words. Give him one line, after the launch and not before it too.")
SHORT = ("Something to open or run for this message? If only the result matters to you, a clone first, with this prompt and "
         "no more: " + PROMPT)
COUNT = "Since the boot, the longer looks for him were your own {own}, and a clone's {clones}. "
CASE = "The last, for his message of {at} UTC, took {n} calls, and {k}K of it stays in your context. "
MINE = re.compile('What would you have to open or run|Something to open or run')
LOOKS, TOKENS = 2, 4000     # what counts as looking things up itself: the limits of the two studies

MACHINE = re.compile(r'''\s*(<(?!pasted_content)[a-z/]|/[a-z]|Another\ Claude\ session\ sent|The\ built-in\ GitHub\ MCP\ server
    |This\ session('s\ worker|\ is\ being\ continued)|Stop\ hook\ feedback|Your\ response\ above\ was|Permission\ granted\ for\ this\ exact
    |Claude\ Code\ restarted|Continue\ from\ where\ you\ left|\[(SYSTEM\ NOTIF|TALK\ FROM|Latest\ talk|Request\ interrupted))''', re.X)
SCREEN = re.compile(r'''^\s*(Usage|Context|Weekly\ limits|All\ models|Context\ window|Fable\ only|Limit\ resets?)\b.{0,12}$
    |\d%\ used|of\ 1M\ tokens|\bResets\ |2x\ usage''', re.X | re.M)
WORK = re.compile(r'''\?|\b(find|look|check|verify|search|dig|read|review|compare|count|cost|compute|analy[sz]e|explain|tell\ me|show|run
    |launch(ing)?|send|get|bring|fetch|go\ (and|ahead|for)|please|how|why|which|what|switch|turn\ on|design|build|write|update|resume
    |prepare|try|fix|rename|pick|I\ need|need\ you\ to|can\ you|could\ you)\b''', re.X | re.I)
YES = re.compile(r'(yes|yeah|yep|sure|of course|agreed|correct|ok(ay)?[,.] (go|do)|go|next|option \d|lgtm|you can)\b', re.I)
READS = {'Bash', 'Read', 'Grep', 'Glob', 'WebFetch', 'WebSearch'}
RECORD = re.compile(r'FACTS|POSITIONS|PLAN(-history)?\.md|HELD|review-queue|INDEX\.md|BOOT|facts-extract|positions-facts|record\.py'
                    r'|gap-ledger|\.claude/skills/(?!coordinator/scripts)')


def his(prompt):
    return bool(prompt.strip()) and not MACHINE.match(prompt)


def can_need_work(prompt):
    own = '\n'.join(l for l in prompt.splitlines() if not re.match(r'\s*(>|</?pasted_content)', l) and not SCREEN.search(l)).strip()
    return bool(WORK.search(own) or YES.match(own))


def since_the_boot(path):
    """the transcript's lines after the last compaction or /clear"""
    with open(path, 'rb') as f:
        f.seek(max(0, os.path.getsize(path) - 32_000_000))      # the largest context since 22 December has 8 MB
        data = f.read()
    cut = max(data.rfind(b'"subtype":"compact_boundary"'), data.rfind(b'"content":"<command-name>/clear<'))
    return data[max(cut, 0):].splitlines()[1:] if cut >= 0 else data.splitlines()


def turns(lines, asked=()):
    """the finished turns, the time of the last reply, and the times at which the hook spoke. A turn ends with a reply
    without a tool call. Only what is read after his message counts."""
    done, calls, asked, turn, wrote, last = [], {}, list(asked), None, None, ''
    context = lambda u: sum(u.get(k) or 0 for k in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens'))
    order = []
    for line in lines:
        if not (b'"type":"assistant"' in line or b'"kind":"human"' in line or b'"hookEvent":"UserPromptSubmit"' in line): continue
        try: d = json.loads(line)
        except ValueError: continue
        at, m, ts = d.get('attachment') or {}, d.get('message') or {}, d.get('timestamp') or ''
        if d.get('type') == 'assistant' and context(m.get('usage') or {}):
            if m['id'] not in calls: calls[m['id']] = dict(uses=[]); order.append(calls[m['id']])
            calls[m['id']].update(ts=ts, u=m['usage']); calls[m['id']]['uses'] += [b for b in m['content'] if b['type'] == 'tool_use']
        elif ((d if d.get('type') == 'user' else at).get('origin') or {}).get('kind') == 'human': order.append(ts)
        elif at.get('hookEvent') == 'UserPromptSubmit' and MINE.search(str(at.get('content'))): asked.append(ts)
    for c in order:
        if isinstance(c, str): wrote = wrote or c; continue
        turn = turn or dict(his=None, n=0, tokens=0, clone=False, before=None)
        p = turn['before']
        if p and turn['his']:
            n = sum(b['name'] in READS and not RECORD.search(json.dumps(b['input'])) for b in p['uses'])
            grew = context(c['u']) - context(p['u']) - (p['u'].get('output_tokens') or 0)
            if n and grew > 400: turn['n'] += n; turn['tokens'] += grew
        if wrote: turn['his'] = turn['his'] or wrote; wrote = None
        turn['clone'] |= any(b['name'] == 'Agent' and b['input'].get('subagent_type') == 'fork' for b in c['uses'])
        turn['before'], last = c, c['ts']
        if not c['uses']: turn['end'] = c['ts']; done.append(turn); turn = None
    return done, last, asked


def words(prompt, lines, asked=()):
    """what the hook says at this message, '' for nothing"""
    if not his(prompt) or not can_need_work(prompt): return ''
    try: done, last, asked = turns(lines(), asked)
    except Exception: return QUESTION       # without the transcript there is still the question
    spoke = max(asked, default='')
    if not done or spoke > last: return ''
    looked = [t for t in done[1:] if t['his'] and (t['clone'] or t['n'] >= LOOKS and t['tokens'] >= TOKENS)]
    if not looked: return QUESTION
    t, clones = looked[-1], sum(t['clone'] for t in looked)
    if t['clone']: return SHORT
    times = lambda n: {0: 'never', 1: 'once', 2: 'twice'}.get(n, f'{n} times')
    count = COUNT.format(own=times(len(looked) - clones), clones=times(clones))
    return count + CASE.format(at=t['his'][11:16], n=t['n'], k=round(t['tokens'] / 1000)) * (t['end'] > spoke) + QUESTION


def main():
    d = json.load(sys.stdin)
    if d.get('agent_id') or d.get('agent_type') or os.environ.get('FORTRESS_HEADLESS'): return
    if str(d.get('source') or '').endswith('wakeup'): return
    try:        # a headless session is started from another session's shell, so its process began with CLAUDECODE
        with open(f"/proc/{os.environ.get('CLAUDE_PID', 'none')}/environ", 'rb') as f:
            if b'\0CLAUDECODE=' in b'\0' + f.read(): return
    except OSError: pass
    text = words(d['prompt'], lambda: since_the_boot(d['transcript_path']))
    if text: print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': text}}))


if __name__ == '__main__':
    try: main()
    except Exception: pass
