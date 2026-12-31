#!/usr/bin/env python3
"""pleased.py: the lens "pleased": where the curator says that something went well, and what. The annotations mark fault ("negative") and have
no word for the other side, so "when did it work?" and "what made you say go on?" had no answer by script.

  pleased.py --plan FROM TO                    how many points and questions
  pleased.py --read OUT READER EFFORT FROM TO  asks. The answer: OUT/pleased.jsonl
  pleased.py --store OUT                       puts it beside the other lenses, on trial, without the part of the talk that still goes on
  pleased.py [way|work] [FROM TO]              the lens, in order of time, with the episode of each; or only what was said of the way of working,
                                               or of the building
A line: {"id": message, "n": point, "words": the curator's, "with": what pleased them, at most ten words}. A script leaves out what finds fault or refuses.
"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events, phases                                                     # noqa: E402,E401
from phases import A, Marks, Job, Sessions, WHO, as_json, spent           # noqa: E402
SIZE = 250
ASK = '''Below stand things that the curator said in a long talk with the coordinator about reviving a programming language, one a line: its number, the words, and behind "|" what they go back to. ''' + WHO + '''

Which of them say that something was good? It counts if the curator praises what was done, made or found, says that a way of working works or that they are content with it, or is glad or relieved about how something came out. Name what pleased them.
It doesn't count if they only agree or give a go ("yes", "do it"), thank out of habit, want something to be good later, or say it with irony. If one line holds praise and a complaint, the praise counts.

Answer with JSON alone, a list of pairs, [] if there is none: [[number, "what pleased them, in at most ten words"], ...]

%s'''


def lines(M, a, b):
    out = []
    for e in phases.span(phases.episodes(M), a, b):
        for p in e['mine']:
            if p['act'] not in ('reject', 'question', 'retract', 'promise') and 'negative' not in p['more'] and len(M.words(p)) > 12:
                back = next((M.gloss(q) or M.words(q) for q in M.leads(p) if q['id'] in M.points), '')
                out.append((p, back))
    seen = set()
    return [x for x in sorted(out, key=lambda x: M.ts(x[0])) if not (x[0]['id'] in seen or seen.add(x[0]['id']))]


def store(out):
    import subprocess
    parts = phases.A.B.W.everything()[0]
    goes_on = {t.id for t in phases.A.B.texts() if parts[t.part].open}
    L = [l for l in open(out + '/pleased.jsonl') if json.loads(l)['id'] not in goes_on]
    log = open(out + '/log.tsv').readline().split('\t')
    subprocess.run([sys.executable, events.REPO + '/.claude/skills/coordinator/scripts/workbench.py', '--put', 'pleased', '-', '--on', 'annotations', '--by', '%s at %s, workbench/phases/pleased.py@%s' % (
        log[2].capitalize(), log[3], events.git('log', '-1', '--format=%h', '--', os.path.abspath(__file__)).strip())], input=''.join(L), text=True)


def main(*a):
    if a[:1] == ('--store',):
        return store(a[1])
    track, a = (a[0], a[1:]) if a[:1] in (('way',), ('work',)) else (None, a)
    if a and a[0] in ('-h', '--help') or a and a[0] not in ('--plan', '--read') and len(a) != 2:
        return print(__doc__)
    M = Marks(A.lens())
    if not a or a[0] not in ('--plan', '--read'):
        E = {p['id']: e for e in phases.episodes(M) for p in e['points']}
        R = [r for f in glob.glob(events.LENSES + 'pleased/*.jsonl') for r in map(json.loads, list(open(f))[1:])]
        for r in sorted(R, key=lambda r: M.text[r['id']].ts):
            t, i = M.text[r['id']].ts, '%s.%s' % (r['id'], r['n'])
            if track and (M.points.get(i, {}).get('topic', ('',))[0] in events.WAY) != (track == 'way'):
                continue
            if not a or a[0] <= t[:len(a[0])] and t[:len(a[1])] <= a[1]:
                print('%s %s with %s: "%s"%s' % (t[5:16].replace('T', ' '), i, r['with'], ' '.join(r['words'].split())[:200], ' | episode %s %s' % (E[i]['id'], E[i]['subject']) if i in E else ''))
        return
    L = lines(M, *a[-2:])
    Q = [L[k:k + SIZE] for k in range(0, len(L), SIZE)]
    text = lambda q: ASK % '\n'.join('%d. %s%s' % (n, ' '.join(M.words(p).split())[:400], ' | ' + back[:160] if back else '') for n, (p, back) in enumerate(q, 1))
    if a[0] == '--plan':
        return print('%d points in %d questions, %d characters' % (len(L), len(Q), sum(len(text(q)) for q in Q)))

    def checker(q):
        return as_json(lambda d: (d, [] if isinstance(d, list) and all(isinstance(x, list) and len(x) == 2 and isinstance(x[0], int) and 1 <= x[0] <= len(q) and isinstance(x[1], str) for x in d) else ['a list of pairs [number, words], numbers 1 to %d' % len(q)]))
    got = Sessions(a[1], 6).ask([Job('pleased:%d' % k, (a[2], a[3]), text(q), checker(q)) for k, q in enumerate(Q)])
    with open(a[1] + '/pleased.jsonl', 'w') as f:
        for q, d in zip(Q, got):
            for n, w in d or []:
                p = q[n - 1][0]
                i, _, k = p['id'].partition('.')
                f.write(json.dumps({'id': i, 'n': int(k), 'words': M.words(p), 'with': w}, ensure_ascii=False) + '\n')
    spent(a[1])


if __name__ == '__main__':
    main(*sys.argv[1:])
