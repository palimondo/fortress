"""base.py: reads the workbench once and keeps, in base.pkl, a row for each text of the coordinator's, each answer, each call and each message
of the curator's, with how full the context was. Reads only; writes base.pkl beside itself."""
import sys, os, pickle, collections
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/fortress/.claude/skills/coordinator/scripts/annotate')
import blocks as B
W = B.W
out = []
for c in W.load('2026-08-01', 'now'):
    size_of = {r['id']: W.size(r) for r in c if r['kind'] == 'answer'}
    outp = {r['id']: r['output'] for r in c if r['kind'] == 'answer'}
    first = None
    for r, s in W.states(c):
        if r['kind'] in ('context', 'work'):
            continue
        d = dict(id=r['id'], kind=r['kind'], ts=r['ts'], read=r.get('read'), ctx=c[0]['id'], opened=c[0]['ts'], how=c[0]['text'], part=c[0]['part'], session=c[0]['session'],
                 before=s['full'], spent=s['spent'], messages=s['messages'], turns=s['turns'], answers=s['answers'], calls=s['calls'], model=s['model'], effort=s['effort'])
        if r['kind'] == 'answer':
            d.update(full=W.size(r), output=r['output'], stop=r['stop'], model=r['model'], effort=r.get('effort'))
        elif r['kind'] in ('coordinator', 'call'):
            d.update(full=size_of.get(r.get('answer'), s['full']), answer=r.get('answer'))
        else:
            d.update(full=s['full'])
        if r['kind'] in ('coordinator', 'curator'):
            d.update(n=len(r.get('text') or ''), text=r.get('text') or '', via=r.get('via'), final=r.get('final'), after=r.get('after'))
        if r['kind'] == 'call':
            d.update(tool=r['tool'], text=r.get('text'), failed=r.get('failed'), worker=r.get('worker'))
        out.append(d)
pickle.dump(out, open('base.pkl', 'wb'))
print(len(out), collections.Counter(d['kind'] for d in out))
