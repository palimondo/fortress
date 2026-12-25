import subprocess,re,statistics as st,json
R='/home/user/fortress'
def g(*a): return subprocess.run(['git','-C',R]+list(a),capture_output=True,text=True).stdout
def at(d):
    c=g('rev-list','-1','--first-parent','--before='+d,'main').strip()
    F=g('show',c+':explorations/coordinator/FACTS.md'); P=g('show',c+':explorations/coordinator/POSITIONS.md')
    fs={};op={}
    for l in F.split('\n'):
        m=re.match(r'- (F-\d+) (\*\*.+?\*\*)',l)
        if m: fs[m[1]]=len(l); op[m[1]]=len('- '+m[1]+' '+m[2])
    want=set(re.findall(r'(?<![A-Za-z0-9_])F-\d+',P))&set(fs)
    ps={}
    for l in P.split('\n'):
        m=re.match(r'- (P-\d+) ',l)
        if m: ps[m[1]]=(len(l),set(re.findall(r'(?<![A-Za-z0-9_])F-\d+',l)))
    return dict(c=c[:10],n=len(fs),full=len(F),fs=fs,op=op,want=want,ps=ps,P=len(P))
D=['2026-11-24T23:00','2026-12-01T00:00','2026-12-05T14:00','2026-12-10T00:00','2026-12-15T00:00','2026-12-20T00:00','2026-12-23T00:00','2026-12-25T16:00']
S={d:at(d+'+00:00') for d in D}
print('date  facts full  allOpen medOpen | cited citedK medCited | restOpenK bootFactsK | P n  PK')
for d,s in S.items():
    w=s['want']; ck=sum(s['fs'][f] for f in w); ro=sum(v for f,v in s['op'].items() if f not in w)
    print(d[5:10],s['n'],round(s['full']/1e3),round(sum(s['op'].values())/1e3,1),st.median(s['op'].values()),'|',len(w),round(ck/1e3,1),st.median([s['fs'][f] for f in w]),'|',round(ro/1e3,1),round((ck+ro)/1e3,1),'|',len(s['ps']),round(s['P']/1e3))
def dec(a,b):
    A,B=S[a],S[b]; wa,wb=A['want'],B['want']
    both=wa&wb; new=wb-wa; gone=wa-wb
    old=[f for f in new if f in A['fs']]; born=[f for f in new if f not in A['fs']]
    print('\n',a,'->',b)
    print('cited both',len(both),'body growth',sum(B['fs'][f]-A['fs'][f] for f in both), 'from',sum(A['fs'][f] for f in both))
    print('newly cited, existed',len(old),sum(B['fs'][f] for f in old),'; newly cited, born since',len(born),sum(B['fs'][f] for f in born))
    print('no longer cited',len(gone),-sum(A['fs'][f] for f in gone))
    np=[p for p in B['ps'] if p not in A['ps']]
    byp=set().union(*[B['ps'][p][1] for p in np]) if np else set()
    print('new decisions',len(np),'; newly cited facts that a new decision cites',len(new&byp),'; only by older ones',len(new-byp))
    ro=lambda s:{f:v for f,v in s['op'].items() if f not in s['want']}
    a1,b1=ro(A),ro(B)
    print('openings: kept',len(a1.keys()&b1.keys()),'growth',sum(b1[f]-a1[f] for f in a1.keys()&b1.keys()),'; added',len(b1.keys()-a1.keys()),sum(b1[f] for f in b1.keys()-a1.keys()),'; left',len(a1.keys()-b1.keys()),sum(a1[f] for f in a1.keys()-b1.keys()))
    if both: print(sorted(((B['fs'][f]-A['fs'][f],f,B['fs'][f]) for f in both),reverse=True)[:8])
dec('2026-12-05T14:00','2026-12-25T16:00'); dec('2026-11-24T23:00','2026-12-05T14:00')
s=S[D[-1]]; x=sorted(((s['fs'][f],f,[p for p in s['ps'] if f in s['ps'][p][1]]) for f in s['want']),reverse=True)
print('\nlargest cited now:',x[:12]); t=sum(v[0] for v in x); print('top 12 share',sum(v[0] for v in x[:12])/t, 'top20',sum(v[0] for v in x[:20])/t)
