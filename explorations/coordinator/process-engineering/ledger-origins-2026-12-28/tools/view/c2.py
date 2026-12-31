from klass import *
T=pickle.load(open(HERE+'/times.pkl','rb'))
T=[t for t in T if t[4]]
pi=lambda b: B.index(b) if b in B else -1
late=lambda t: pi(t[4][0])>=B.index('36b')
free=lambda n: V[n].get('open_because') in('order','unplanned')
scope=re.compile(r"section|beyond|X3|own mechanism|another subject|outside|its brief|six steps|none of|not among|not this rung|not its|no row|not the emitter|triage class|as another|changes no behaviour|no behaviour|not touch",re.I)
K=[t for t in T if t[1]['how']=='kept']; M=[t for t in T if t[1]['how']=='missed']
print('kept times',len(K),'since 36b',sum(map(late,K)),'whose reason is the scope of the rung',sum(bool(scope.search(t[1]['why'])) for t in K if late(t)),'before',sum(bool(scope.search(t[1]['why'])) for t in K if not late(t)),'of',sum(not late(t) for t in K))
op=lambda X:{t[0] for t in X if t[0] in opens}
m_all=op(M); m_late=op([t for t in M if late(t)]); k_late=op([t for t in K if late(t)]); ks=op([t for t in K if late(t) and scope.search(t[1]['why'])])
print('open rows missed ever',len(m_all),'since 36b',len(m_late),'free',sum(map(free,m_late)))
print('open rows kept since 36b',len(k_late),'for scope',len(ks),'free',sum(map(free,ks)))
u=m_late|ks; print('open rows missed or left for scope since 36b',len(u),'free',len([n for n in u if free(n)]), collections.Counter(verdict(V[n]) for n in u if free(n)))
A=m_all|op(K); print('open rows worked beside at all',len(A),'since 36b',len(m_late|k_late))
n_times=collections.Counter(t[0] for t in T if t[0] in opens); print('rungs that worked beside one open row and left it: rows with 1,2,3,4,5+',[sum(v==k for v in n_times.values()) for k in(1,2,3,4)],sum(v>=5 for v in n_times.values()), n_times.most_common(12))
mt=collections.Counter(t[0] for t in M if t[0] in opens); print('missed more than once',sum(v>1 for v in mt.values()),mt.most_common(8))
# periods, distinct rungs
for lab,a,b in (('11-36',0,B.index('36')),('36b-42d',B.index('36b'),B.index('42d')),('43-46',B.index('43'),B.index('46'))):
    m=[t for t in M if a<=pi(t[4][0])<=b]; k=[t for t in K if a<=pi(t[4][0])<=b]; r=sum(size[x][0] for x in B[a:b+1])
    rm=len({(t[4][0],t[4][1]) for t in m})
    print(lab,'rungs',r,'missed',len(m),'kept',len(k),'share missed %d%%'%(100*len(m)/(len(m)+len(k))),'a rung %.2f'%(len(m)/r),'rungs that missed one',rm,'| scope reasons',sum(bool(scope.search(t[1]['why'])) for t in k))
S_=[t for t in M if t[4][0] in('43','44','44b','45','46')]
print('43-46 without the consolidations (44 D, 44 C, 46):',sum(1 for t in S_ if t[4][0]!='46' and (t[4][0],t[4][1].strip('~')) not in(('44','D'),('44','C'))),'kept',sum(1 for t in K if t[4][0] in('43','44','44b','45') and (t[4][0],t[4][1].strip('~')) not in(('44','D'),('44','C'))))
# union with C1, C3
known={n for n in FOUND if n in opens and free(n)}; forms={n for n in ESC if n in opens and CL[n] in FORMS}
print('known free',len(known),'forms open',len(forms),'left beside free',len([n for n in u if free(n)]),'union',len(known|forms|{n for n in u if free(n)}))
print('overlaps known&beside',len(known&u),'forms&beside',len(forms&u))
json.dump(dict(u=sorted(u),known=sorted(known),forms=sorted(forms),m_late=sorted(m_late),ks=sorted(ks)),open(HERE+'/sets.json','w'))
