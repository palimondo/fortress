#!/usr/bin/env python3
"""reading_back.py: when the curator read back, the wall of text spiral, by script alone from the annotations.

The curator asked for it on 24 December 2026 (3d637d92-a077): quotes "would probably be mechanical", and where he dictates, the
annotation of the past talk gives "a precise measure". The readers have linked each point of his to the text that it answers, also
where he only tells it in his own words; this asks those links. BACK is the number of his own messages between that text and his
message; of several texts that one message answers, the newest counts. Comments on pages are left out.

  reading_back.py [FROM [TO]]                the stretches: a message with a BACK of 2 or more that follows, within an hour, another
                                             one that went back begins one, and 90 minutes without one that goes back end it. For
                                             each: its messages, how many went back, the farthest, the characters of the
                                             coordinator's that stood below the first, and who named the spiral in it, if anybody
  reading_back.py --of ID                    the BACK of one message, with the text that it answers
  reading_back.py --hook PATH [FROM [TO]]    what the hook at PATH, which sees only quotes, would have said, against these stretches
  reading_back.py --check                    the links against the 441 messages that the study of 23 December coded by hand

Times as 2026-12-14 or 2026-12-14T08:00, in UTC. What no reader has marked yet is left out, and the last line says from when."""
import collections, datetime, glob, importlib.util, json, re, signal, sys
import blocks as B

HOUR, PAUSE, FAR = 3600, 5400, 2
NAMES = re.compile(r'wall.of.text|spiral|🧱', re.I)
HAND = B.ROOT + '/explorations/coordinator/process-engineering/text-spirals-2026-12-23/evidence/remarks.jsonl'
clock = lambda ts: datetime.datetime.fromisoformat(ts.replace('Z', '+00:00')).timestamp()


class Talk:
    def __init__(self):
        self.chat = sorted((dict(id=r['id'], ts=r['ts'], he=r['kind'] == 'curator', text=r['text']) for p in B.W.everything(None)[0] for r in B.W.rows(p, None)
                            if r['kind'] in ('curator', 'coordinator') and r['via'] != 'page'), key=lambda t: t['ts'])
        self.at, self.links, self.read = {}, collections.defaultdict(set), set()
        for n, t in enumerate(self.chat): self.at.setdefault(B.bare(t['id']), n)
        for f in glob.glob(B.W.BACKUP + '/workbench/annotations/*.jsonl'):
            for line in open(f, encoding='utf-8'):
                d = json.loads(line)
                if 'points' in d:
                    self.read.add(B.bare(d['id'])); self.links[B.bare(d['id'])] |= {B.bare(t.partition('[')[0]) for p in d['points'] for t in p.get('to') or []}

    def back(self, n):
        """(BACK, the number of the text that message n answers), or (0, None)"""
        to = [m for m in (self.at.get(i, n) for i in self.links[B.bare(self.chat[n]['id'])]) if m < n and not self.chat[m]['he']]
        return (sum(t['he'] for t in self.chat[max(to) + 1:n]), max(to)) if to else (0, None)

    def his(self, a='', b='~'):
        return [n for n, t in enumerate(self.chat) if t['he'] and a <= t['ts'] <= b]

    def below(self, n, m): return sum(len(t['text']) for t in self.chat[m + 1:n] if not t['he'])

    def stretches(self, a='', b='~'):
        out, last, open_ = [], None, None      # last: the newest message that went back
        for n in self.his(a, b):
            back, m = self.back(n)
            if not back: continue
            now = clock(self.chat[n]['ts'])
            if last is None or now - clock(self.chat[last]['ts']) > PAUSE: open_ = None
            if open_: open_['gone'].append(n)
            elif back >= FAR and last is not None and now - clock(self.chat[last]['ts']) <= HOUR: out.append(open_ := dict(sign=n, gone=[last, n]))
            last = n
        return out


def who_named(T, s):
    a, b = s['gone'][0], s['gone'][-1]
    return next((('he' if t['he'] else 'the coordinator') + ', ' + t['ts'][11:16] for t in T.chat[max(0, a - 1):b + 3] if NAMES.search(B.own(t['text']) if t['he'] else t['text'][:200])), '')


def main(*what):
    T = Talk(); show = lambda n: T.chat[n]['ts'][5:16].replace('T', ' ')
    if what[:1] == ('--of',):
        n = T.at[B.bare(what[1])]; back, m = T.back(n)
        return print('%s goes back by %d of his messages' % (T.chat[n]['id'], back) + (', to %s of %s: %s' % (T.chat[m]['id'], show(m), ' '.join(T.chat[m]['text'].split())[:200]) if m is not None else ': no link to a text'))
    if what[:1] == ('--check',):
        hand, by, c = collections.defaultdict(list), {T.chat[n]['ts'][:19]: n for n in reversed(T.his())}, collections.Counter()
        for line in open(HAND, encoding='utf-8'):
            r = json.loads(line); hand[r['day'] + 'T' + r['time'][:8]] += [r['back']] * (r['back'] is not None)
        for ts, backs in hand.items():
            if backs and ts in by: c[min(backs) >= FAR, T.back(by[ts])[0] >= FAR] += 1
        return print('%d messages; 2 or more back by hand: %d, of these by the links: %d; by the links alone: %d' % (sum(c.values()), c[True, True] + c[True, False], c[True, True], c[False, True]))
    hook = None
    if what[:1] == ('--hook',):
        spec = importlib.util.spec_from_file_location('hook', what[1]); hook = importlib.util.module_from_spec(spec); spec.loader.exec_module(hook); what = what[2:]
    a, b = (what + ('', '~'))[0] if what else '', what[1] if len(what) > 1 else '~'
    S, his = T.stretches(a, b), T.his(a, b)
    gone = [T.back(n)[0] for n in his]
    print('%d messages of his in the chat; %d went back, %d by 2 or more; %d stretches of reading back' % (len(his), sum(g >= 1 for g in gone), sum(g >= FAR for g in gone), len(S)))
    told, place = [], []
    if hook:
        texts = [(t['ts'], 'he' if t['he'] else 'I', t['text']) for t in T.chat]
        for n in his:
            if len(T.chat[n]['text']) > 12000: continue
            lo = max(0, n - 2000); said = hook.says(T.chat[n]['text'], T.chat[n]['ts'], texts[lo:n], [T.chat[t]['ts'] for t in told])
            if said: place.append(n)
            if hook.START in said: told.append(n)
    for s in S:
        f = s['gone'][0]; backs = [T.back(n)[0] for n in s['gone']]; near = [n for n in told if f <= n <= s['gone'][-1]]
        print('  %s to %s  %2d of his %2d messages went back, by up to %d; %dK below the first; named by %s%s' % (show(f), T.chat[s['gone'][-1]]['ts'][11:16], len(backs), sum(t['he'] for t in T.chat[f:s['gone'][-1] + 1]), max(backs),
              T.below(f, T.back(f)[1]) / 1000, who_named(T, s) or 'nobody', '; the hook at ' + T.chat[near[0]]['ts'][11:16] if near else '; no word of the hook' if hook else ''))
    if hook:
        inside = lambda n: any(s['gone'][0] <= n <= s['gone'][-1] for s in S)
        print('the hook: the place at %d messages, %d of them in a stretch; the sign at %d, %d in a stretch; stretches with a sign: %d of %d; of the others: %s' % (len(place), sum(map(inside, place)), len(told), sum(map(inside, told)),
              sum(any(s['gone'][0] <= n <= s['gone'][-1] for n in told) for s in S), len(S), ', '.join(show(n) for n in told if not inside(n)) or 'none'))
    unread = [n for n in his if B.bare(T.chat[n]['id']) not in T.read]
    if unread: print('not marked by a reader yet, and left out: %d messages, the first of %s' % (len(unread), show(unread[0])))


if __name__ == '__main__':
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)      # cut by head
    main(*sys.argv[1:])
