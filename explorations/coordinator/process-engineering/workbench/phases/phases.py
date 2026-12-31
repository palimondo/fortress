#!/usr/bin/env python3
"""phases.py: the lens "phases": which episodes of the talk belong together as one phase of the building work, or as one round of work on the
way of working; what set each off, where it turned, how it ended. It stands above the episodes that the annotations hold, and its reader
sees these and never the talk. map.py leads down from a phase to its episodes, their messages and what was built.

  phases.py --prompt FROM TO         the question for a span, as a reader gets it
  phases.py --plan FROM TO           how many episodes, questions and characters a span has
  phases.py --read OUT READER EFFORT FROM TO     asks, by sessions without tools; READER is a model's name. The answer: OUT/phases.json
  phases.py --rounds OUT READER EFFORT           the level above, over OUT/phases.json: which phases are one stage or round. OUT/rounds.json
  phases.py --score OUT KEY          an answer against a key
  phases.py --store OUT              puts the answer, with the rounds if there are any, beside the other lenses, on trial

FROM and TO are days. A span of more than SIZE episodes is asked in pieces, each with the phases found so far before it, so that a phase
goes on over the cut. The lens: phases/phases.json, a list: {"track", "name", "from", "to", "began", "open", "off": what set it off, "found": aim
or cause, "turns": [{"episode", "what"}], "closed": {"episode", "how"}}; an episode is named by its first point, as the annotations do.
"""
import collections, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = HERE.split('/explorations/')[0]
sys.path[:0] = [HERE, REPO + '/.claude/skills/coordinator/scripts/annotate', REPO + '/explorations/coordinator/process-engineering/workbench/reading']
import annotations as A                                                   # noqa: E402
import events                                                             # noqa: E402
from instruction import WHO                                               # noqa: E402
from marks import Marks                                                   # noqa: E402
from sessions import Job, Sessions, as_json, spent                        # noqa: E402

LENS = events.LENSES + 'phases/phases.json'
SIZE, HOW = 300, ('content', 'let go', 'overtaken')
ASK = '''Below stand the episodes of a long talk between two people who revive a programming language, in the order in which they began, one a line: its number, what the curator wanted, what came of it, and in brackets how many times the curator found fault in it. ''' + WHO + ''' A line with a dash says what was launched or landed just then. A batch is a set of changes to the language's code that workers make side by side.

Say which stretches of this talk belong together as one phase, on two tracks that run side by side:

- "work": what the building of the language is aimed at. A new phase begins where the aim or the order of the building changes: what is built next, what is put behind it, what must be true before something else may start. A batch or a task is no phase by itself.
- "way": a round in which the two work on how they work: on the process, on the texts and programs that steer the workers and the coordinator, on the records, on their talk. A round begins with a complaint, a doubt or a question of the curator's that is followed up over several episodes, and it ends when it is closed, let go, or when another takes its place. Several rounds can run at once.

For each phase:
- "name": what it was about, in at most ten plain words, as somebody would name it who was there.
- "from", "to": the numbers of its first and last episode in this list. "began": true if it was under way before the list begins. "open": true if it goes on after the list ends.
- "off": the one to four episodes in which the curator said what set it off.
- "found": one sentence. For "work" the aim, for "way" the cause that the two named. "" if none was named.
- "turns": up to six pairs [number, sentence]: the moments at which its direction changed, something was settled that later work followed, or a remedy came into force.
- "closed": [number, "content" or "let go" or "overtaken"]: the episode in which the curator was content with it, dropped it, or turned to something else that took its place. null if the list does not show it.

Somebody goes from each number to the words that were said, so a number has to hold what you say of it. Leave out what you can't tie to a number, and don't fill a gap with what seems likely. A matter that was settled within two or three episodes is no phase. A hundred episodes seldom hold more than two phases of the track "work" and four of the track "way".
%s
Answer with JSON alone: {"work": [...], "way": [...]}

%s'''
ROUNDS = '''Below stand the phases of a long talk between two people who revive a programming language, in the order in which they began, one a line: its number, its track, its name, its aim or the cause that was named, and what the curator wanted when it was set off. ''' + WHO + '''

Put them together as somebody would who tells of these months in ten minutes:
- "work": the stages of the project, each with one aim of the building.
- "way": the rounds of work on how the two work. Phases belong to one round if the same trouble of the curator's set them off, or if one took up what another had found. They can run side by side or lie apart.

For each give "name", at most twelve plain words; "phases", the numbers that belong to it; "trouble", one sentence: for "way" what the curator complained of or doubted, for "work" what was to be reached. Each phase belongs to one stage or round. A small one that fits none stands alone. If a round takes up the trouble of an earlier round again, give "again": the place of that round in your own list, from 1, else null.

Answer with JSON alone: {"work": [{"name": ..., "phases": [...], "trouble": ..., "again": null}, ...], "way": [...]}

%s'''
BEFORE = '''
Phases that were still open when this list begins. If one goes on here, give it again under the very same name, with "began": true and the numbers of this list.
%s
'''


def episodes(M):
    """[{id, ts, end, wanted, came, faults, points, mine}] in order of time."""
    of = collections.defaultdict(list)
    for p in M.points.values():
        if p.get('episode') in M.episodes:
            of[p['episode']].append(p)
    out = []
    for i, L in of.items():
        e, mine = M.episodes[i], [p for p in L if M.who(p['id']) == 'curator']
        out.append(dict(id=i, ts=min(map(M.ts, L)), end=max(map(M.ts, L)), wanted=e.get('wanted') or e['subject'], came=e.get('came') or '', subject=e['subject'], points=L,
                        faults=sum(p['act'] == 'reject' or 'negative' in p['more'] for p in mine), mine=mine))
    return sorted(out, key=lambda e: e['ts'])


def span(E, a, b):
    return [e for e in E if a <= e['ts'][:len(a)] and e['ts'][:len(b)] <= b]


def listed(E):
    ev = [e for e in events.stored() if e['event'] != 'changed' and E[0]['ts'] <= e['timestamp'] <= E[-1]['end']]
    out, k = [], 0
    for n, e in enumerate(E, 1):
        while k < len(ev) and ev[k]['timestamp'] <= e['ts']:
            out.append('- %s: %s' % (ev[k]['event'], ev[k]['of']))
            k += 1
        out.append('%d. %s | %s%s' % (n, e['wanted'], e['came'], ' [%d]' % e['faults'] if e['faults'] else ''))
    return '\n'.join(out + ['- %s: %s' % (x['event'], x['of']) for x in ev[k:]])


def checker(E):
    def check(d):
        bad, N = [], len(E)
        ok = lambda n: isinstance(n, int) and 1 <= n <= N
        for track in ('work', 'way'):
            if not isinstance(d.get(track), list):
                bad.append('"%s" is no list' % track)
                continue
            for p in d[track]:
                who = '%s "%s"' % (track, p.get('name'))
                if not p.get('name') or len(p['name'].split()) > 14:
                    bad.append(who + ': a name of at most ten words')
                if not (ok(p.get('from')) and ok(p.get('to')) and p['from'] <= p['to']):
                    bad.append(who + ': "from" and "to" are numbers of the list, 1 to %d' % N)
                    continue
                turns, off, c = p.get('turns') or [], p.get('off') or [], p.get('closed')
                if not all(isinstance(t, list) and len(t) == 2 and ok(t[0]) and isinstance(t[1], str) for t in turns) or len(turns) > 6:
                    bad.append(who + ': "turns" holds up to six pairs [number, sentence]')
                elif not all(p['from'] <= t[0] <= p['to'] for t in turns):
                    bad.append(who + ': a turn lies outside its phase')
                if not all(map(ok, off)) or len(off) > 4:
                    bad.append(who + ': "off" holds one to four numbers of the list')
                if c is not None and not (isinstance(c, list) and len(c) == 2 and ok(c[0]) and c[1] in HOW):
                    bad.append(who + ': "closed" is [number, one of %s] or null' % ', '.join(HOW))
        return d, bad
    return as_json(check)


def named(E, d):
    """The answer with episodes in place of numbers."""
    at = lambda n: E[n - 1]['id']
    return [dict(track=track, name=p['name'], **{'from': at(p['from']), 'to': at(p['to'])}, began=bool(p.get('began')), open=bool(p.get('open')), off=[at(n) for n in p.get('off') or []], found=p.get('found') or '',
                 turns=[{'episode': at(n), 'what': w} for n, w in p.get('turns') or []], closed={'episode': at(p['closed'][0]), 'how': p['closed'][1]} if p.get('closed') else None)
            for track in ('work', 'way') for p in d[track]]


def read(out, reader, effort, E):
    S, found = Sessions(out, 1), []
    for k in range(0, len(E), SIZE):
        part = E[k:k + SIZE]
        going = [p for p in found if p['open']]
        before = BEFORE % '\n'.join('- %s, "%s": %s' % (p['track'], p['name'], p['found']) for p in going) if going else ''
        d = S.ask([Job('phases:%d' % (k // SIZE), (reader, effort), ASK % (before, listed(part)), checker(part))])[0]
        if d is None:
            sys.exit('piece %d was not answered; the same command goes on from here' % (k // SIZE))
        for p in named(part, d):
            old = next((q for q in going if p['began'] and q['name'] == p['name'] and q['track'] == p['track']), None)
            if old:
                old.update(to=p['to'], open=p['open'], closed=p['closed'], found=p['found'] or old['found'], turns=old['turns'] + p['turns'])
            else:
                found.append(p)
        for q in going:
            q['open'] = q['open'] and any(p['name'] == q['name'] for p in named(part, d))
    json.dump(found, open(out + '/phases.json', 'w'), ensure_ascii=False, indent=1)
    spent(out)


def rounds(out, reader, effort, M, E):
    L, at = json.load(open(out + '/phases.json')), {e['id']: e for e in E}
    L.sort(key=lambda p: at[p['from']]['ts'])
    text = '\n'.join('%d. %s | %s | %s | %s' % (n, p['track'], p['name'], p['found'] or '-', ' / '.join(at[i]['wanted'] for i in p['off'][:3]) or '-') for n, p in enumerate(L, 1))

    def check(d):
        bad = []
        for t in ('work', 'way'):
            have = [n for r in d.get(t) or [] for n in r.get('phases') or []]
            want = [n for n, p in enumerate(L, 1) if p['track'] == t]
            if sorted(have) != want:
                bad.append('"%s": each phase of the track once; missing %s, too much %s' % (t, [n for n in want if n not in have], [n for n in have if have.count(n) > 1 or n not in want]))
        return d, bad
    S = Sessions(out, 1)
    d = S.ask([Job('rounds:0', (reader, effort), ROUNDS % text, as_json(check))])[0] or sys.exit('no answer')
    json.dump(d, open(out + '/rounds.json', 'w'), ensure_ascii=False, indent=1)
    for t in ('work', 'way'):
        for n, r in enumerate(d[t], 1):
            print('%s %d. %s: %s%s\n     %s' % (t, n, r['name'], '; '.join(L[k - 1]['name'] for k in r['phases']), ' (again %s)' % r['again'] if r.get('again') else '', r['trouble']))
    spent(out)


def score(M, E, L, key):
    n, where = {e['id']: k for k, e in enumerate(E)}, collections.defaultdict(set)
    for e in E:
        for p in e['points']:
            where[p['id'].split('.')[0]].add(e['id'])

    def held(track, i):
        """How a message of the key stands in the answer: it set something off or is a turn, it closes, it lies within a phase, or nowhere."""
        best = (0, 'nowhere' if where[i] else 'in no episode', '')
        for p in (p for p in L if p['track'] == track):
            for w in where[i]:
                r = 3 if w in p['off'] or w in {t['episode'] for t in p['turns']} else 2 if p['closed'] and p['closed']['episode'] == w else 1 if n[p['from']] <= n[w] <= n[p['to']] else 0
                if r > best[0]:
                    best = (r, ('', 'within', 'closes', 'set off or turned')[r], p['name'])
        return best
    got = collections.Counter()
    for track, items in (('way', [(r['name'] + ', trigger', i) for r in key['way'] for i in r['triggers']] + [(r['name'] + ', came back', i) for r in key['way'] for i in r['came back']]), ('work', [(t['turn'], t['message']) for t in key['work']])):
        for what, i in items:
            r, how, name = held(track, i)
            got[track, how] += 1
            print('%s  %-18s %s %s -> %s' % (track, how, i, what[:64], name))
    print(dict(got))
    said = {}                                                             # what a message that nobody picked would reach
    for e in E:
        for p in e['mine']:
            i = p['id'].split('.')[0]
            said[i] = max(said.get(i, 0), len(M.text[i].text))
    for size in (0, 200, 800):
        L_ = [i for i, k in said.items() if k >= size]
        hit = [(held('way', i)[0] == 3, held('work', i)[0] == 3) for i in L_]
        print("of the curator's %d messages of %d characters and more, %d in 100 set off or turned a phase of either track; way %d, work %d" % (len(L_), size, *(100 * sum(x) // len(L_) for x in (map(any, hit), (a for a, b in hit), (b for a, b in hit)))))


def store(out):
    """The phases, in order of time, and the rounds where they were asked for: these name a phase by its place in that order, from 1."""
    at = {e['id']: e['ts'] for e in episodes(Marks(A.lens()))}
    L = sorted(json.load(open(out + '/phases.json')), key=lambda p: at[p['from']])
    R = json.load(open(out + '/rounds.json')) if os.path.exists(out + '/rounds.json') else None
    os.makedirs(os.path.dirname(LENS), exist_ok=True)
    log = open(out + '/log.tsv').read().split('\n')[0].split('\t')
    json.dump({'lens': 'phases', 'on': ['annotations', 'events'], 'by': '%s at %s, workbench/phases/phases.py@%s' % (log[2], log[3], events.git('log', '-1', '--format=%h', '--', os.path.abspath(__file__)).strip()), 'phases': L, 'rounds': R}, open(LENS, 'w'), ensure_ascii=False, indent=1)
    print(len(L), 'phases and', sum(map(len, R.values())) if R else 'no', 'rounds in', LENS)


def main(*a):
    if a[:1] == ('--store',):
        return store(a[1])
    if not a or a[0] not in ('--prompt', '--plan', '--read', '--rounds', '--score'):
        sys.exit(__doc__)
    M = Marks(A.lens())
    E = episodes(M)
    if a[0] == '--score':
        return score(M, E, json.load(open(a[1] + '/phases.json')), json.load(open(a[2])))
    if a[0] == '--rounds':
        return rounds(a[1], a[2], a[3], M, E)
    E = span(E, *a[-2:])
    if a[0] == '--prompt':
        print(ASK % ('', listed(E[:SIZE])))
    elif a[0] == '--plan':
        n = sum(len(ASK) + len(listed(E[k:k + SIZE])) for k in range(0, len(E), SIZE))
        print('%d episodes, %d questions one after the other, %d characters, about %d tokens to read' % (len(E), -(-len(E) // SIZE), n, n / 3.6))
    else:
        read(a[1], a[2], a[3], E)


if __name__ == '__main__':
    main(*sys.argv[1:])
