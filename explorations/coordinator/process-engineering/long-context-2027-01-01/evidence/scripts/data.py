"""data.py OUT: gathers what count.py counts, into OUT/data.json: every turn that answers a message of the curator's, with the size
of the context, the model, its tool calls, its text and its thinking tokens (the transcript's own field
usage.output_tokens_details.thinking_tokens); every message of his with the readers' marks; the contexts; the mistakes of the
lens "mistakes", each at the text in which it was made. Reads the workbench and the raw transcripts, and changes nothing."""
import collections, glob, json, multiprocessing, os, sys
sys.path.insert(0, '/home/user/fortress/.claude/skills/coordinator/scripts')
import lenses
import workbench as w

LENSES = '/home/user/fortress-transcripts-blinded/workbench/'
ROOTS = ('/root/.claude/projects', '/home/user/fortress-transcripts-blinded/projects')

def thinking(source):
    """Of each record of an answer in a transcript, its message and the thinking tokens of that message."""
    of, much = {}, {}
    for line in (open(source, 'rb') if source != 'first' else lenses.first_lines()):
        if b'"assistant"' not in line:
            continue
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get('type') == 'assistant':
            m = r['message']
            of[r['uuid'][:13]] = m.get('id')
            t = ((m.get('usage') or {}).get('output_tokens_details') or {}).get('thinking_tokens')
            if t is not None:
                much[m.get('id')] = t
    return of, much

def lens(name):
    for f in glob.glob(LENSES + name + '/*.jsonl'):
        with open(f) as lines:
            next(lines)
            for line in lines:
                yield json.loads(line)

def main():
    found = w.load('2026-08-01', '2027-01-01T07:25')
    sessions = {p.of for p in w.everything()[0]}
    files = [p for root in ROOTS for g in sessions for p in lenses.transcripts(root).get(g, [])] + ['first']
    of, much = {}, {}
    with multiprocessing.Pool(3) as pool:
        for a, b in pool.imap_unordered(thinking, sorted(files, key=lambda p: -(os.path.getsize(p) if p != 'first' else 1e9)), chunksize=1):
            of.update(a), much.update(b)
    marks = collections.defaultdict(list)
    for r in lens('annotations'):
        marks[r['id']] += [p['act'] for p in r.get('points', [])]
    liked = {r['id'] for r in lens('pleased') if 'id' in r}
    wrong = [dict(id=r.get('made') or (r.get('about') or [r['id']])[0], kind=r['kind'], what=r['what'], against=r.get('against')) for r in lens('mistakes') if 'kind' in r]
    turns, his, contexts, where = [], [], [], {}
    for c in found:
        rows, texts = sorted(c, key=w.clock), collections.defaultdict(str)
        for r in rows:
            if r['kind'] in ('coordinator', 'curator'):
                where[r['id']] = c[0]['id']
            if r['kind'] == 'coordinator':
                texts[r.get('answer') or r['id']] += r['text'] + '\n'
        answers = [r for r in rows if r['kind'] == 'answer']
        contexts.append(dict(id=c[0]['id'], start=c[0]['ts'], opened=c[0].get('text'), session=c[0]['session'], last=w.size(answers[-1]) if answers else 0))
        cur, full, nth = None, None, 0
        for r in rows:
            if r['kind'] == 'curator':
                nth += 1
                acts = [a for x in marks.get(r['id'], []) for a in x.split('+')]
                his.append(dict(id=r['id'], ts=r['ts'], ctx=c[0]['id'], nth=nth, full=full, model=answers[0]['model'] if answers else None, ask=len(r['text']), text=r['text'][:4000],
                                marked=r['id'] in marks, reproach='negative' in acts, misread='alloNegative' in acts, lost='autoNegative' in acts, liked=r['id'] in liked))
                if r['via'] != 'page':
                    cur = dict(his[-1], think=0, first=None, calls=0, looks=0)
            elif r['kind'] == 'answer':
                full = w.size(r)
                if his and his[-1]['ctx'] == c[0]['id']:
                    his[-1]['model'] = r['model']
                if cur:
                    t = much.get(of.get(r['id'])) or 0
                    cur.update(think=cur['think'] + t, first=t if cur['first'] is None else cur['first'], model=r['model'], last=r['id'])
                    if r.get('stop') and r['stop'] != 'tool_use':
                        turns.append(dict(cur, final=texts.get(r['id'], '')))
                        cur = None
            elif r['kind'] == 'call' and cur:
                cur['calls'] += 1
                cur['looks'] += r['tool'] in ('Read', 'Grep', 'Glob', 'Bash', 'Skill', 'Agent', 'Task', 'Workflow', 'SendMessage')
    with open(os.path.join(sys.argv[1], 'data.json'), 'w') as f:
        json.dump(dict(turns=turns, his=his, contexts=contexts, wrong=wrong, where=where), f, ensure_ascii=False)
    print(len(turns), 'turns', len(his), 'messages', len(contexts), 'contexts', len(wrong), 'mistakes', len(much), 'answers with thinking')

if __name__ == '__main__':
    main()
