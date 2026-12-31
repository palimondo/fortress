import json,re,statistics as st
R='/home/user/fortress/explorations/coordinator/'
F={}
sec=None;S={}
for l in open(R+'FACTS.md'):
    if l.startswith('## '): sec=l[3:].strip()
    m=re.match(r'- (F-\d+) (.*)',l)
    if m: F[m.group(1)]=m.group(2).strip(); S[m.group(1)]=sec
P=open(R+'POSITIONS.md').read()
cited=set(re.findall(r'F-\d+',P))
o=json.load(open('ways/out.json'))
W={22}
writer=('12-24 00:58','12-25 02:41')
def grp(x):
    if x['k']=='landing': return 'landing'
    if x['k']=='code' or x['ad'] in writer: return 'batch'
    return 'side'
G={x['n']:grp(x) for x in o if x['n'] in F}
X={x['n']:x for x in o}
side=[n for n in G if G[n]=='side']; un=[n for n in side if not X[n]['landchg']]; tou=[n for n in side if X[n]['landchg']]
bat=[n for n in G if G[n]=='batch']; bl=[n for n in bat if X[n]['landchg']]
old=[n for n in F if n not in G]
def feat(n):
    t=F[n]; m=re.match(r'\*\*(.*?)\*\*\s*(.*)',t); op,b=(m.group(1),m.group(2)) if m else ('',t)
    return dict(len=len(t),op=len(op),body=len(b),
     op_sent=len(re.findall(r'[.;:] ',op)), op_num=bool(re.search(r'\b[FRP]-\d+',op)), op_measure=bool(re.search(r'\d',re.sub(r'(RR|ZZ|NN|CC|QQ)\d+|JDK \d+|C[45]','',op))),
     date=bool(re.search(r'2026-|\bon \d+ (Dec|Nov)|\d\d:\d\d UTC',t)),
     commit=len(re.findall(r'`[0-9a-f]{8,10}`',t)), fileline=len(re.findall(r'\.(?:java|scala|fss|fsi|tex|rats|js):\d+',t)),
     skill=bool(re.search(r'skill',t)), detail='Detail:' in t, evidence=bool(re.search(r'Evidence|[Oo]bserved|[Mm]easured|[Rr]ead in|Gated|Tests?:|inferred',t)),
     tests=len(re.findall(r'compiler_tests/|tests/|JUTest',t)), choice=bool(re.search(r'choice a later worker|choices? .{0,30}wrong',t)),
     wchoice='curator has not decided' in t, plan=bool(re.search(r'PLAN|review-queue|item \d{3}|\bBuilt\b|climb batch',t)), paths=len(re.findall(r'`[^`]*REPORT\.md`|reviews/[^`]*\.md',t)), cited=n in cited)
def show(name,ns):
    f=[feat(n) for n in ns]; k=len(f)
    if not k: return
    pc=lambda key:round(100*sum(bool(x[key]) for x in f)/k)
    md=lambda key:round(st.median(x[key] for x in f))
    print(f"{name:26} n={k:3} total={sum(x['len'] for x in f):6} len med={md('len')} mean={round(st.mean(x['len'] for x in f))} max={max(x['len'] for x in f)} >600={sum(x['len']>600 for x in f)} | op med={md('op')} mean={round(st.mean(x['op'] for x in f))} >250={sum(x['op']>250 for x in f)} | %: ")
    print('      ',{key:pc(key) for key in('op_num','op_measure','date','commit','fileline','skill','detail','evidence','choice','wchoice','plan','cited')},'file:line/entry',round(st.mean(x['fileline'] for x in f),1),'commits/entry',round(st.mean(x['commit'] for x in f),1))
if __name__=='__main__':
    show('side, never by a landing',un); show('side, touched by landing',tou); show('batch, by a landing',bl); show('batch, not',[n for n in bat if n not in bl]); show('landing born',[n for n in G if G[n]=='landing']); show('older than 12-04',old); show('all',list(F))
    from collections import Counter
    print(Counter(S[n] for n in un)); print(Counter(S[n] for n in tou))
    print(' '.join(un)); print('touched',' '.join(tou))
    print('cited among untouched',[n for n in un if n in cited],sum(len(F[n]) for n in un if n in cited))
    print('cited among touched',[n for n in tou if n in cited])
