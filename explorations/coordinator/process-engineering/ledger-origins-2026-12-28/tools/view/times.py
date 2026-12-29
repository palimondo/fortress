from base import *
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from orig import res,ci,batch_of,R8
T=G['times']; print('times',len(T), collections.Counter(x['how'] for _,x,e in T))
filed={int(r['row']):r['filed'] for r in csv.DictReader(open(S+'/evidence/rows.tsv'),delimiter='\t')}
out=[]
for n,x,e in T:
    i=ci(x['commit']) if re.fullmatch(r'[0-9a-f]{7,40}',x['commit']) else None
    r=None
    if i:
        r=batch_of(i[0],i[1])
    out.append((n,x,e,i,r))
pickle.dump(out,open(HERE+'/times.pkl','wb'))
for h in('missed','kept'):
    o=[t for t in out if t[1]['how']==h]
    print(h,len(o),'rows',len({t[0] for t in o}),'no commit',sum(t[3] is None for t in o))
    print('  by rung kind',collections.Counter('early' if t[4] and t[4][0]=='early' else '?' if not t[4] or t[4][0]=='?' else 'rung~' if t[4][1].startswith('~') else 'rung' for t in o))
    print('  in the list by script',sum(bool(t[2]) for t in o),'added by judge',sum(not t[2] for t in o))
    print('  before the row was filed?',sum(bool(t[3]) and filed.get(t[0]) and t[3][1][:10]<filed[t[0]] or False for t in o), 'same day', sum(bool(t[3]) and filed.get(t[0]) and t[3][1][:10]==filed[t[0]] or False for t in o))
