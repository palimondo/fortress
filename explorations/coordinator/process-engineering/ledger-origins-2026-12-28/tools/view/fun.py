from klass import *
import datetime as dt, math
beh=('wrong','dies','refuses','accepts')
P={(r['batch'],r['rung']):int(r['patch']) for r in RUNGS}
filed={int(r['row']):r['filed'] for r in csv.DictReader(open(S+'/evidence/rows.tsv'),delimiter='\t')}
land={}
for l in open(S+'/evidence/flow.txt'):
    m=re.match(r'batch (\w+)\s+(\S+)\s+opened',l)
    if m: land[m[1]]=m[2]
ths=('11-26','27-37b','38-46'); W_=('17','42c','42d','43','44','44b','45','46','13','24','35')
print('BEHAVIOUR faults by finder and third of the batches (as listed, not raised)')
steps=('skeptic','judge','gather','merged-review','gate','post-review','later')
for t in ths+('all',):
    f=[x for x in faults if x['weight'] in beh and (t=='all' or third(x['batch'])==t)]
    c=collections.Counter(x['found_by'] for x in f); esc=[n for n in ESC if O[n][0] in B and (t=='all' or third(O[n][0])==t)]
    we=round(sum(map(wt,esc))); pre=sum(c[s] for s in steps[:5]); raised=sum(1 if x['batch'] in W_ else 1/.857 for x in f if x['found_by'] in steps[:5])
    r=len([x for x in RUNGS if t=='all' or third(x['batch'])==t])
    kn=[n for n in FOUND if O[n][0] in B and (t=='all' or third(O[n][0])==t)]
    print(t,'rungs',r,dict(c),'| escaped rows judged',len(esc),'weighted',we,'| share caught, raised %.0f%%'%(100*raised/(raised+we)),'| skeptic stopped %d of %d'%(c['skeptic'],len(f)+we),'| after the skeptic %d, stopped by judge, gather, review, gate %d'%(len(f)+we-c['skeptic'],pre-c['skeptic']),'| escaped a rung %.2f'%(we/r),'| known at landing, weighted',round(sum(map(wt,kn))))
print('by kind of rung')
for p in(0,1):
    for t in ths+('all',):
        rr=[x for x in RUNGS if int(x['patch'])==p and (t=='all' or third(x['batch'])==t)]; L=sum(int(r['java_scala_lines'])+int(r['fortress_lines']) for r in rr)
        esc=[n for n in ESC if O[n][0] in B and O[n][2]==p and (t=='all' or third(O[n][0])==t)]; kn=[n for n in FOUND if O[n][0] in B and O[n][2]==p and (t=='all' or third(O[n][0])==t)]
        f=[x for x in faults if x['weight'] in beh and x['rung'] and P[x['batch'],x['rung']]==p and (t=='all' or third(x['batch'])==t)]
        we=sum(map(wt,esc)); wk=sum(map(wt,kn))
        print('patched' if p else 'own work',t,'rungs',len(rr),'lines',L,'caught',len(f),'%.2f'%(len(f)/len(rr)),'escaped judged',len(esc),'open',sum(n in opens for n in esc),'weighted %.0f, %.2f a rung, %.1f per 1000'%(we,we/len(rr),1000*we/L),'known put off judged',len(kn),'weighted %.0f %.2f'%(wk,wk/len(rr)))
D=lambda s: dt.date.fromisoformat(s)
print('ESCAPED filed within N days of the landing of the batch that wrote them')
end=D('2026-12-28')
for N in (7,14,21,28):
    for t in ths:
        bs=[b for b in B if third(b)==t and (end-D(land[b])).days>=N]; r=sum(size[b][0] for b in bs)
        e=[n for n in ESC if O[n][0] in bs and n in filed and filed[n] and 0<=(D(filed[n])-D(land[O[n][0]])).days<=N]
        print(N,t,'rungs',r,'judged',len(e),'weighted %.0f'%sum(map(wt,e)),'a rung %.2f'%(sum(map(wt,e))/r) if r else '')
lag=sorted((D(filed[n])-D(land[O[n][0]])).days for n in ESC if O[n][0] in B and filed.get(n)); print('lag in days, quartiles',lag[len(lag)//4],lag[len(lag)//2],lag[3*len(lag)//4], 'none filed',sum(not filed.get(n) for n in ESC))
print('who found the escaped',collections.Counter(who.get(n) for n in ESC))
