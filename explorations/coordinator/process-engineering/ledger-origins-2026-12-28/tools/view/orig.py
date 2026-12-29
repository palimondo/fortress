"""origin of each bug of ours: the first commit named in the judge's `seen` that is ours and is not named as the fix; its rung by rungs.tsv or by ancestry"""
from base import *
our=sorted(n for n in judged if ours(n))
info={}
def ci(h):
    if h not in info:
        o=git('log','-1','--format=%H%x09%cI%x09%s',h).strip().split('\t')
        info[h]=o if len(o)==3 else None
    return info[h]
R8={r['commit'][:8]:r for r in RUNGS}
# rung commits by batch: for ancestry
rc=[(r['commit'],r) for r in RUNGS]
full={r['commit']:ci(r['commit']) for r in RUNGS}
anc={}
def rung_of(H):
    if H[:8] in R8: r=R8[H[:8]]; return r['batch'],r['rung'],int(r['patch'])
    return None
res={}
for n in our:
    s=V[n]['seen']
    cand=[]
    for m in re.finditer(r'\b[0-9a-f]{7,40}\b',s):
        h=m[0]
        if not(re.search(r'\d',h) and (re.search('[a-f]',h) or len(h)>=9)): continue
        i=ci(h)
        if not i or i[0].startswith('75cca6683'): continue
        pre=s[max(0,m.start()-45):m.start()].lower(); 
        fix=bool(re.search(r'fixed by|fixed it|closed it|mended|cured|repaired by',pre)) or bool(re.match(r'\S*\s+(fixed|closed|added the cases|mended|cured)',s[m.end():m.end()+30]))
        at=bool(re.search(r'\bat $|\bat filing|\(at |on $|main $|base $',pre[-12:]))
        cand.append((h,i[1][:10],rung_of(i[0]),fix,at,i[2][:60],i[0]))
    ok=[c for c in cand if not c[3] and not c[4]] 
    res[n]=(ok[0] if ok else None,cand)
HAND={400:'batch 4 rung N',436:'d846e3644c',480:'batch 7R',489:'079f54ea91',490:'079f54ea91',515:'8dc1a74d97',864:'24 W',893:'26 W',979:'955cad76df',1114:'32 S',1130:'?',1232:'36 N',
 1277:'53a6074ed7',1315:'53a6074ed7',1362:'0856f3e6a9',1369:'39b S',1390:'1821603602',1558:'b190b8eb25',1583:'9dac09d54e',1628:'b190b8eb25',1655:'8dc1a74d97',1672:'8f7e183d49',1705:'b190b8eb25',1755:'3f297441c3',1769:'b190b8eb25'}
RB={(r['batch'],r['rung']):r for r in RUNGS}
DATES={r['commit']:ci(r['commit'])[1] for r in RUNGS}
def batch_of(H,date):
    if H[:8] in R8: r=R8[H[:8]]; return r['batch'],r['rung'],int(r['patch'])
    if date<'2026-10-08': return ('early',date[:10],0)
    near=sorted((DATES[r['commit']],i) for i,r in enumerate(RUNGS) if date<=DATES[r['commit']]<=date[:8]+'99' )
    for d,i in near[:60]:
        if subprocess.run(['git','-C',REPO,'merge-base','--is-ancestor',H,RUNGS[i]['commit']]).returncode==0 :
            r=RUNGS[i]; return r['batch'],'~'+r['rung'],int(r['patch'])
    return ('?',date[:10],0)
ORIG={}
for n,(o,c) in res.items():
    if not o:
        h=HAND.get(n)
        if not h or h=='?': ORIG[n]=('?','',0); continue
        m=re.match(r'(\d+\w?) (\w)$',h)
        if m: ORIG[n]=(m[1],m[2],int(RB[m[1],m[2]]['patch'])); continue
        if h.startswith('batch'): ORIG[n]=('early',h,0); continue
        i=ci(h); ORIG[n]=batch_of(i[0],i[1])
    else: ORIG[n]=batch_of(o[6],ci(o[0])[1])
for n,v in {682:('13','N'),717:('15','B'),718:('15','B'),787:('19','P'),1007:('32','C'),1012:('32','C'),1017:('32','N'),1044:('31','V'),1131:('36','N'),1270:('38','W'),1297:('38b','T'),1307:('38c','D'),1308:('38c','D'),1445:('40b','W1'),1552:('42','W1'),1571:('42c','D3')}.items():
    ORIG[n]=(v[0],v[1],int(RB[v]['patch']))
pickle.dump(ORIG,open(HERE+'/orig.pkl','wb'))
if __name__=='__main__':
    print(collections.Counter(v[0] for v in ORIG.values()))
    print({n:v for n,v in ORIG.items() if v[0]=='?' or str(v[1]).startswith('~')})
if __name__=='__main__':
    print(sum(v[0] is not None for v in res.values()),'of',len(our))
    print(sum(v[0] is not None and v[0][2] is not None for v in res.values()),'with a rung')
    for n,(o,c) in res.items():
        if not o: print(n,[(x[0],x[3],x[4]) for x in c], V[n]['seen'][:200].replace('\n',' '))
    print()
    for n,(o,c) in res.items():
        if o and not o[2]: print(n,o[:2],o[5])
