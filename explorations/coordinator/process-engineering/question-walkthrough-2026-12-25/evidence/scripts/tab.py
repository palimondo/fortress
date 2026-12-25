import pickle,json,re,collections
B=json.load(open('born.json'));CO={k:v for k,v in B.items() if v['t']<'2026-12-15'}
D=pickle.load(open('ev.pkl','rb'))
RECW=re.compile(r'record|landing|FACTS|facts|clarity|consolid|skill|ledger|INDEX|queue|PLAN|orientation|page|Page|quote|scout|transcript|workbench|annot|mark|study|Study|title|words|wording|index|hook|his |curator|clone|message|spiral|week|usage|token|spend|reads? the|boot|Boot|chat|talk|process',re.I)
def kind(v):
    r=v['row']; d=r['description'] or ''
    if r.get('runId'): return re.sub(':.*','',d)
    return 'REC' if RECW.search(d) else 'single'
T={}
for k in CO: T[k]=dict(shown=set(),named=set(),brief=set())
for a,v in D.items():
    kd=kind(v)
    if kd in('REC',): continue
    for e in v['ev']:
        k=e[0]
        if v['row']['start'][:16]<=CO[k]['t']: continue
        if e[1]=='shown' and e[4]>=250: T[k]['shown'].add(a)
        if e[1] in('input','text'): T[k]['named'].add(a)
        if e[1]=='brief': T[k]['brief'].add(a)
if __name__=='__main__':
    n0=sum(not t['shown'] for t in T.values()); n1=sum(not t['named'] for t in T.values())
    print('cohort',len(T),'never shown',n0,'never named',n1)
    for k,t in sorted(T.items(),key=lambda x:int(x[0][2:])): 
        v=CO[k];print(k,v['t'][5:],'gone' if v['gone'] else '',len(t['shown']),len(t['named']),len(t['brief']),re.search(r'\*\*(.*?)\*\*',v['line'])[1][:95])
    c=collections.Counter((v['row']['description'] or '')[:60] for v in D.values() if kind(v)=='REC'); print(len(c),list(c)[:40])
    c=[v['row']['description'][:50] for v in D.values() if kind(v)=='single']; print(len(c),c[:150])
