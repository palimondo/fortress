#!/usr/bin/env python3
"""Tells the coordinating session, when a message of the curator's arrives, which older text of its own that message answers, and
when he has begun to read back, the wall of text spiral. A UserPromptSubmit hook, a line of .claude/settings.json, on since
2 January 2027 at his word, "Turn on the hook." (03:53 UTC, a comment on the page old against new, thread 627a66af-055b).

His words: "Add also a distance measure of how far back (in terms of user turns [...]) am I quoting from. This should indicate to
you whether you should activate the holding pattern to help me recover from wall of text spiral" (23 December 2026,
a2c29a11-b6d8), and "The hope was that you write this as you detect this failure mode of mine" (2 January 2027, of the sign).

What it finds: his lines after ">", each looked up word for word in the session's own texts; the last text that has them is the
source. BACK is the number of his own messages between that text and this one.
What it says:
- at BACK of 2 or more: PLACE, the time of that text, BACK, and how much text of the session's stands below it. One message of
  his, 2 back, was once taken for the answer to a newer question, and a batch was launched on it (1b393451-54e0);
- the first time in a stretch that such a message follows another one that went back, within an hour: START as well.
It never says that the session has to be silent. The study of ten days (text-spirals-2026-12-23/REPORT.md) found that silence
would have been wrong at 73 of 83 such messages: most wanted an act and one line, or five lines.

It is silent at everything that is no message of his, in a subagent, a clone and a headless session (clone-at-arrival.py has the
tests for that), at a message without a quote, and at a quote of something else than a text of the session's, such as a page.
It does not see him when he dictates, for then he tells a passage in his own words. A search for five equal words in a row was
tried: of 12 messages that it found beyond the quotes, 4 answered the text that it named.

How often it would have spoken: reading_back.py --hook PATH, in .claude/skills/coordinator/scripts/annotate/, holds it against the
readers' links between his words and the text that they answer. From 11 December to 1 January the sign 27 times, 26 of them in a
stretch of reading back, and in 25 of the 37 stretches.
Test: test_reads_back.py, beside this file.
To switch it off: take out its command in UserPromptSubmit of .claude/settings.json, in the form of clone-at-arrival.py's:
  timeout -k 1 5 /home/user/fortress/.claude/hooks/reads-back.py 2>/dev/null || true"""
import datetime, importlib.util, json, os, re, sys

PLACE = "With the lines that he quotes he answers your text of {at}, {back} of his messages back; {k}K characters of yours stand below it. So this is no answer to what you asked after it. "
START = ("He has gone back more than once within the hour: he is reading back, the wall of text spiral. Write 🧱📚🌀 in this reply, unless you wrote it already since you began to hold, and hold "
         "until he says that he is done, as your skill says under \"When he reads back\": do at once what he orders, stops or sets right, give each "
         "point a line, or five where he needs an answer, and open nothing new.")
FAR, HOUR, STRETCH = 2, 3600, 5400      # from how far back it speaks; the time between two that go back; the pause that ends a stretch
QUOTE = re.compile(r'^[ \t]*>[ \t>]*(.*)$', re.M)
LINK = re.compile(r'\]\((?:[^()\s]|\([^()\s]*\))*\)')      # the address of a link, which a copy from the phone lacks
WORD = re.compile(r'[^\W_]+')
words = lambda text: [w.lower() for w in WORD.findall(LINK.sub('] ', text))]
joined = lambda ws: ' ' + ' '.join(ws) + ' '
clock = lambda ts: datetime.datetime.fromisoformat(ts.replace('Z', '+00:00')).timestamp()


class Talk:
    """texts: [(ts, 'he' or 'I', text)], in order of time"""
    def __init__(self, texts):
        self.texts, self.flat = texts, {}

    def source(self, line, before):
        """the last text of the session's, of those before a number, that has the words of a quoted line"""
        w = words(line)[:60]
        for w in [w, w[1:-1]] if len(w) >= 8 else [w] if len(w) >= 3 else []:        # a selection on the phone can begin and end inside a word
            for n in range(before - 1, -1, -1):
                if self.texts[n][1] == 'I':
                    if n not in self.flat: self.flat[n] = joined(words(self.texts[n][2]))
                    if joined(w) in self.flat[n]: return n

    def back(self, message, before):
        """(how many of his messages lie between, the text that he answers): of several quotes, the newest counts"""
        found = [n for n in (self.source(l, before) for l in QUOTE.findall(message)) if n is not None]
        return (sum(t[1] == 'he' for t in self.texts[max(found) + 1:before]), max(found)) if found else (0, None)


def says(message, now, texts, told=()):
    """what the hook says at this message, '' for nothing. told: the times at which it said START"""
    talk, here = Talk(texts), len(texts)
    back, n = talk.back(message, here)
    if back < FAR: return ''
    day = '' if texts[n][0][:10] == now[:10] else ' on ' + texts[n][0][5:10]
    out = PLACE.format(at=texts[n][0][11:16] + ' UTC' + day, back=back, k=round(sum(len(t[2]) for t in texts[n + 1:] if t[1] == 'I') / 1000))
    last, before = clock(now), []              # the messages of this stretch that went back, the newest first
    for m in range(here - 1, -1, -1):
        ts, who, text = texts[m]
        if last - clock(ts) > STRETCH: break
        if who == 'he' and talk.back(text, m)[0]: before.append(last := clock(ts))
    if before and clock(now) - before[0] <= HOUR and not any(clock(t) >= before[-1] for t in told): out += START
    return out.strip()


def transcript(path, size=96_000_000):         # some ten days, read in a third of a second
    with open(path, 'rb') as f:
        f.seek(max(0, os.path.getsize(path) - size)); lines = f.read().splitlines()
    texts, told = [], []
    plain = lambda c: c if isinstance(c, str) else '\n'.join(b.get('text') or '' for b in c or () if b.get('type') == 'text')
    for line in lines:
        if not (b'"type":"assistant"' in line and b'"type":"text"' in line or b'"kind":"human"' in line or b'the wall of text spiral. Write' in line): continue
        try: d = json.loads(line)
        except ValueError: continue
        at, ts = d.get('attachment') or {}, d.get('timestamp') or ''
        if d.get('isSidechain'): continue
        if d.get('type') == 'assistant': texts.append((ts, 'I', plain(d['message']['content'])))
        elif at.get('hookEvent') == 'UserPromptSubmit': told.append(ts)
        elif (at.get('origin') or {}).get('kind') == 'human': texts.append((ts, 'he', plain(at.get('prompt'))))
        elif (d.get('origin') or {}).get('kind') == 'human': texts.append((ts, 'he', plain(d['message']['content'])))
    return texts, told


def main():
    spec = importlib.util.spec_from_file_location('arrival', os.path.dirname(os.path.abspath(__file__)) + '/clone-at-arrival.py')
    arrival = importlib.util.module_from_spec(spec); sys.dont_write_bytecode = True; spec.loader.exec_module(arrival)
    d = json.load(sys.stdin)
    if d.get('agent_id') or d.get('agent_type') or os.environ.get('FORTRESS_HEADLESS') or str(d.get('source') or '').endswith('wakeup'): return
    if not arrival.his(d['prompt']) or not QUOTE.search(d['prompt']): return
    texts, told = transcript(d['transcript_path'])
    if texts and texts[-1][1] == 'he' and texts[-1][2].strip() == d['prompt'].strip(): texts.pop()        # this message itself
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    text = says(d['prompt'], os.environ.get('READS_BACK_NOW') or now, texts, told)
    if text: print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': text}}))


if __name__ == '__main__':
    try: main()
    except Exception: pass
