import pickle,statistics as sta,datetime as dt
days,st,cite=pickle.load(open('lag.pkl','rb')); D=list(days)
CL={'FIXED','RETIRED','DUPLICATE'}
def o(d): m,x=d.split('-'); return dt.date(2026,int(m),int(x)).toordinal()
for name,sel in (('revival-changes.md',lambda c:'revival-changes.md' in c),('any part',lambda c:bool(c))):
    ev=[];ling=[];born=[]
    rows=set(r for d in D for r in cite[d] if sel(cite[d][r]))
    for r in rows:
        cd=[d for d in D if sel(cite[d].get(r,set()))]
        cl=next((d for i,d in enumerate(D) if st[d].get(r) in CL and all(st[e].get(r,'FIXED') in CL for e in D[i:])),None)
        now=D[-1] in cd
        first=cd[0]
        if cl is None:
            continue
        before=[d for d in cd if o(d)<o(cl)]
        if not before:
            if now: born.append((r,first,cl))
            continue
        gone=next((d for d in D if o(d)>=o(cl) and not sel(cite[d].get(r,set()))),None)
        # gone for good or first absence
        lag=(o(gone)-o(cl)) if gone else None
        ev.append((r,first,cl,gone,lag))
        if now: ling.append((r,first,cl,st[D[-1]][r],sorted(cite[D[-1]][r])))
    l=[e[4] for e in ev if e[4] is not None]
    print('==',name,'rows ever cited',len(rows),'; cited before close and closed later',len(ev))
    print(' left the skill after close, days: n',len(l),'same day',sum(x==0 for x in l),'<=1',sum(x<=1 for x in l),'<=7',sum(x<=7 for x in l),'>7',sum(x>7 for x in l),'median',sta.median(l) if l else None,'max',max(l) if l else None)
    print(' still cited today though closed (cited before the close):',len(ling),[(a[0],a[2],a[3]) for a in ling])
    print(' cited today, first cited after close:',born)
    cur=[r for r in cite[D[-1]] if sel(cite[D[-1]][r])]
    import collections
    print(' cited today',len(cur),collections.Counter(st[D[-1]].get(r) for r in cur))
    # since 12-04
    for a,b in (('10-04','11-06'),('11-07','12-03'),('12-04','12-25')):
        k=[e for e in ev if a<=e[2]<=b]; m=[e[4] for e in k if e[4] is not None]
        print('  closed',a,b,len(k),'gone same day',sum(x==0 for x in m),'<=1',sum(x<=1 for x in m),'2-7',sum(1<x<=7 for x in m),'>7',sum(x>7 for x in m),'still',sum(e[4] is None for e in k))
