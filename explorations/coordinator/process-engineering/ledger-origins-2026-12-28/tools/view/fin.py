from klass import *
s=json.load(open(HERE+'/sets.json')); free=lambda n: V[n].get('open_because') in('order','unplanned')
T=[t for t in pickle.load(open(HERE+'/times.pkl','rb')) if t[4]]
d=collections.defaultdict(set)
for t in T:
    if t[0] in opens: d[t[0]].add((t[4][0],t[4][1].strip('~')))
three=[n for n in d if len(d[n])>=3]; print('open rows that three or more rungs passed',len(three),'free',sum(map(free,three)),collections.Counter(verdict(V[n]) for n in three))
b={n for n in s['u'] if free(n)}; k=set(s['known']); f=set(s['forms']); print('known|beside',len(k|b),'known|beside|forms',len(k|b|f))
print('m_late free',sum(map(free,s['m_late'])),'ks free',sum(map(free,s['ks'])))
print('decision',sum(V[n].get('open_because')=='decision' for n in OPEN),'hard',sum(V[n].get('open_because')=='hard' for n in OPEN))
for k_ in C: print(k_,' '.join(f'R-{n}' for n in sorted(C[k_])))
print('FOUND open free',' '.join(f'R-{n}' for n in sorted(k))); print('FOUND other',' '.join(f'R-{n}' for n in sorted(set(FOUND)-k)))
print('beside free',' '.join(f'R-{n}' for n in sorted(b)))
