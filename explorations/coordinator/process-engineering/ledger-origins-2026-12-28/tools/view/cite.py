from klass import *
s=json.load(open(HERE+'/sets.json'))
T=[t for t in pickle.load(open(HERE+'/times.pkl','rb')) if t[4] and t[1]['how']=='missed']
pi=lambda b: B.index(b) if b in B else -1
fc={}
def files(H):
    if H not in fc:
        p=git('log','-1','--format=%P',H).split(); fc[H]={os.path.basename(x) for x in git('diff','--name-only',H+'^1',H).split() if not x.startswith('explorations')}
    return fc[H]
for lab,f in (('all',lambda t:True),('since 36b',lambda t:pi(t[4][0])>=B.index('36b')),('43-46',lambda t:pi(t[4][0])>=B.index('43'))):
    X=[t for t in T if f(t)]; y=0;z=0
    for t in X:
        c=now.get(t[0]); txt=' '.join(c) if c else ''
        if not c: z+=1
        y+=any(re.search(r'\b'+re.escape(x)+r'\b',txt) for x in files(t[3][0]))
    print(lab,'missed',len(X),'row cites a file that the change edited',y,'rows not in the last ledger read',z)
ow=[n for n in OPEN if ours(n)]; u=set(s['u']); free=lambda n: V[n].get('open_because') in('order','unplanned')
k=set(s['known']); fo=set(s['forms']); b={n for n in u if free(n)}
print('our open bugs',len(ow),'known&free',len(k),'forms',len(fo),'left beside & free',len(b&set(ow)),'any',len((k|fo|b)&set(ow)),'known or forms',len(k|fo))
th=[n for n in OPEN if theirs(n)]; mi=[n for n in OPEN if V[n]['kind']=='missing']; print("the team's",len(th),'beside&free',len(b&set(th)),'missing',len(mi),len(b&set(mi)))
print('unplanned open by verdict',collections.Counter(verdict(V[n]) for n in OPEN if V[n].get('open_because')=='unplanned'))
el=[('29','C'),('32','N'),('29','N'),('29b','A'),('33b','G'),('13','N'),('29','F'),('39b','W'),('17','A'),('39b','N'),('17','L')]
x=[n for n in ESC if (O[n][0],O[n][1].strip('~')) in el]; print('eleven rungs: forms',sum(CL[n] in FORMS for n in x),'of',len(x),'open',sum(n in opens for n in x))
e=[n for n in ESC if third(O[n][0])=='early']; print('before batch 11',len(e),'forms',sum(CL[n] in FORMS for n in e), collections.Counter(res0 for res0 in (O[n][1] for n in e)))
