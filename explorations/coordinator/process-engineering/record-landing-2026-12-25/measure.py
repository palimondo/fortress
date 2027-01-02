#!/usr/bin/env python3
"""What each stage of the record landing costs: minutes, tokens, and points of the curator's week. For REPORT.md beside it.

    measure.py [BATCH...]          the mean of a stage over these landings; without names, the eleven whole ones from 38c to 44b
    measure.py --rows              every landing since climb batch 24, a line for each stage: the text of stages.tsv

It reads the workbench's lenses "runs" (which run was a landing) and "workers" (tokens of each agent and headless session), and for
the split into model and command time the transcripts under ~/.claude/projects. Dollars are list prices, by week.py's table; points
of the week come from its fit to the curator's usage pages, for a week without the doubled limits. "Written" is input and cache
writes, as spend.py counts; output stands apart. A headless writer is found by its folder (fortress-landing-N) or, in the main tree,
by its start while a driver of the landing ran. It runs with week.py as of commit a9229bdd0b: since 2 January 2027 that file counts otherwise. A driver and its writers share the clock, so only the driver's minutes count.
"""
import collections, datetime, glob, json, os, re, statistics, sys

ROOT = os.path.dirname(os.path.abspath(__file__)).split('/explorations/')[0]
sys.path.insert(0, ROOT + '/.claude/skills/coordinator/scripts')
import week, workbench as w

LENS, LIVE = w.BACKUP + '/workbench/', os.path.expanduser('~/.claude/projects/')
WHOLE = '38c 39b 39c 39d 40 40b 41 42 42c 42d 44b'.split()
STAGES = [('Sort', 'sort'), ('Write', 'write', 'write stream'), ('Check', 'check'), ('Cold read of the entries', 'cold read'),
          ('Fix round', 'fix', 'fix stream'), ('Judge', 'judge'), ('Land', 'land', 'landed'),
          ('Chapter: admission', 'o:admission'), ('Chapter: write and fix', 'o:write', 'o:write stream', 'o:fix', 'o:fix stream'),
          ('Chapter: preservation check', 'o:preserve'), ('Chapter: two cold reads', 'o:cold read', 'o:reread'),
          ('Chapter: quiz', 'o:quiz author', 'o:quiz reader 1', 'o:quiz grade 1', 'o:quiz reader 2', 'o:quiz grade 2'),
          ('Chapter: judge', 'o:judge'), ('Skill: writer', 'skill writer', 'skill writer stream'), ('Skill: cold read', 'skill cold read'),
          ('Skill: fixes', 'skill fixes', 'skill fixes stream'), ('Page of skill changes', 'page'), ('Push', 'push'),
          ('Revival page', 'revival page', 'revival publish')]
OF = {x: s[0] for s in STAGES for x in s[1:]}
DRIVERS = ('write', 'fix', 'o:write', 'o:fix', 'skill writer', 'skill fixes')
at = lambda t: datetime.datetime.fromisoformat(t.replace('Z', '+00:00')).timestamp()


def lines(lens):
    for f in glob.glob(LENS + lens + '/*.jsonl'):
        yield from (d for d in map(json.loads, open(f)) if 'lens' not in d)


def gather():
    """Every agent and headless session of a landing: batch, stage, start, end, tokens, dollars."""
    runs = {d['runId']: d['name'].split('batch ')[1] for d in lines('runs') if d.get('kind') == 'landing'}
    known = {(d.get('agentId') or d.get('sessionId'), d['start']): d for d in lines('workers')}
    out, seen = [], collections.Counter()

    def row(d, batch, stage, hour):
        u = [d['usage'].get(x) or 0 for x in ('input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens', 'output_tokens')]
        out.append(dict(batch=batch, stage=stage, start=at(d['start']), end=at(d['end']), written=u[0] + u[1], read=u[2], output=u[3],
                        cost=week.price(d['model'], *u, hour), run=d.get('runId'), id=d.get('agentId') or d['sessionId'], agent=not hour))
    for d in known.values():
        if d.get('runId') in runs:
            name, phase = d.get('description') or '', d.get('workflowPhase') or ''
            child = 'orientation' in phase or name in ('admission', 'preserve', 'reread') or name.startswith('quiz')
            row(d, runs[d['runId']], ('o:' if child else '') + name, False)
    drivers = [x for x in out if x['stage'] in DRIVERS]
    for d in sorted((d for d in known.values() if 'folder' in d), key=lambda d: d['start']):
        m, main = re.fullmatch(r'-home-user-fortress-landing-(\w+?)(?:-replay)?', d['folder']), d['folder'] == '-home-user-fortress'
        over = [x for x in drivers if x['start'] - 5 <= at(d['start']) <= x['end'] + 5
                and (x['batch'] == m[1] if m else main and x['stage'] not in ('write', 'fix'))]
        if over:
            first = {'fix': 'write', 'o:fix': 'o:write', 'skill fixes': 'skill writer'}
            stage, seen[d['sessionId']] = first.get(over[0]['stage'], over[0]['stage']), seen[d['sessionId']] + 1
            if seen[d['sessionId']] > 1 or over[0]['stage'] in first:                    # the second task of a stream is its fix round
                stage = {v: k for k, v in first.items()}[stage]
            row(d, over[0]['batch'], stage + ' stream', True)
    return out


def clock(x):
    """Minutes in which the model wrote, and in which a command ran, in one agent's transcript."""
    p = [0., 0.]
    for f in glob.glob(LIVE + '-home-user-fortress/*/subagents/workflows/%s/agent-%s.jsonl' % (x['run'], x['id'])):
        last = None
        for d in map(json.loads, open(f)):
            if d.get('type') in ('assistant', 'user') and d.get('timestamp'):
                t = at(d['timestamp'])
                if last:
                    p[d['type'] == 'user'] += (t - last) / 60
                last = t
    return p


def main(names):
    rows, good = gather(), week.fits(week.lately(week.points(w)))[0]
    part = lambda cost: week.told(good, cost, 1)[0]
    if '--rows' in names:
        print('batch\tstage\tminutes\twritten\toutput\tread\tdollars\tpoints_of_a_plain_week')
        order = sorted({x['batch'] for x in rows}, key=lambda b: min(x['start'] for x in rows if x['batch'] == b))
        for b in order:
            for s in STAGES:
                y = [x for x in rows if x['batch'] == b and x['stage'] in s[1:]]
                if y:
                    c = [sum(x['cost'][i] for x in y) for i in range(3)]
                    print('\t'.join([b, s[0], '%.1f' % sum((x['end'] - x['start']) / 60 for x in y if x['agent'])]
                                    + [str(sum(x[k] for x in y)) for k in ('written', 'output', 'read')] + ['%.2f' % sum(c), '%.3f' % part(c)]))
        return
    names = names or WHOLE
    n, total = len(names), [0.] * 8
    print('%-28s %7s %9s %8s %8s %8s %7s %7s %7s' % ('mean of %d landings' % n, 'minutes', 'written K', 'output K', 'read M', 'dollars', 'points', 'model', 'command'))
    for s in STAGES:
        y = [x for x in rows if x['batch'] in names and x['stage'] in s[1:]]
        c, t = [sum(x['cost'][i] for x in y) / n for i in range(3)], [sum(v) / n for v in zip(*[clock(x) for x in y if x['agent']] or [(0, 0)])]
        v = [sum((x['end'] - x['start']) / 60 for x in y if x['agent']) / n, *(sum(x[k] for x in y) / n / q for k, q in (('written', 1e3), ('output', 1e3), ('read', 1e6))), sum(c), part(c), *t]
        total = [a + b for a, b in zip(total, v)]
        print('%-28s %7.1f %9.0f %8.0f %8.1f %8.2f %7.2f %7.1f %7.1f' % (s[0], *v))
    print('%-28s %7.1f %9.0f %8.0f %8.1f %8.2f %7.2f %7.1f %7.1f' % ('sum (some run side by side)', *total))
    wall = [(max(x['end'] for x in rows if x['batch'] == b) - min(x['start'] for x in rows if x['batch'] == b)) / 60 for b in names]
    print('from the first agent to the last: %.0f minutes, %.0f to %.0f' % (statistics.mean(wall), min(wall), max(wall)))


main(sys.argv[1:])
