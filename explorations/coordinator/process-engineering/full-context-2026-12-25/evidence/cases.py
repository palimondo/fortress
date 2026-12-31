"""cases.py: runs the case-making half of studies/mistakes/mistakes.py (is_fault, the joining, wrong) over the marks as they are stored, for
any span, and keeps in cases-NAME.pkl for each case: its points, who found it, and each place that was faulted. Changes nothing in the repository.
  cases.py NAME FROM TO [TAG]"""
import sys, pickle, re
name, FROM_, TO_ = sys.argv[1:4]
tag = sys.argv[4] if len(sys.argv) > 4 else 'annotations'
src = open('/home/user/fortress/explorations/coordinator/process-engineering/workbench/reading-blocks/studies/mistakes/mistakes.py').read()
src = src[:src.index('def place_of(L):')]
src = src.replace("TAG = 'talk+extras-talk.small+claims-talk.small+again-talk.middle+topics-talk.large'", 'TAG = %r' % tag)
src = re.sub(r"IDS = \{.*", "IDS = {str(r.get('model') or '') for c in CONTEXTS for r in c if r['kind'] == 'answer'}", src)
sys.argv = ['mistakes.py', '--from', FROM_, '--to', TO_]
g = {'__name__': 'm', '__file__': '/home/user/fortress/explorations/coordinator/process-engineering/workbench/reading-blocks/studies/mistakes/mistakes.py'}
exec(compile(src, 'mistakes-half', 'exec'), g)
M, cases, wrong, found_by, WHERE, bare, who, ts, words, clean = (g[x] for x in 'M cases wrong found_by WHERE bare who ts words clean'.split())
out = []
for n, L in enumerate(cases, 1):
    places = []
    for p, t, x in wrong(L):
        i = bare(x[0]) if x[0] else ''
        places.append(dict(id=x[0], bare=i, who=x[1], words=x[2][:1200], known=bool(i and i in WHERE), by=p['id'], link='retracts' if who(p) != 'curator' else 'to'))
    out.append(dict(n=n, found=found_by(L), places=places, points=[dict(id=p['id'], who=who(p), act=p['act'], more=list(p['more']), ts=ts(p), words=words(p, 1500), says=M.gloss(p), topic=p.get('topic'), subject=p.get('subject')) for p in L]))
pickle.dump(out, open('cases-%s.pkl' % name, 'wb'))
# every point too, for exposure by kind of statement
P = [dict(id=p['id'], who=who(p), act=p['act'], more=list(p['more']), ts=ts(p), at=p['at'], topic=p.get('topic'), subject=p.get('subject'), ground=p.get('ground'), to=[t.get('id') for t in p.get('to', ())]) for p in M.points.values() if FROM_ <= ts(p) < TO_]
pickle.dump(P, open('points-%s.pkl' % name, 'wb'))
print(name, len(out), 'cases', sum(any(x['known'] for x in c['places']) for c in out), 'with a place;', len(P), 'points')
