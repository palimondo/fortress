# The wrong words of the real dictated and swiped messages (wrong-words.tsv), and which general means help the search there:
# the words around, how recent a text is, the place that the message before it answered, the words of the message before it, a match by sound.
import re,json,collections,bisect,math,statistics as st
import find as F
from analyse import rows,spans,msgs,NOT
D='/tmp/claude-0/s/942566632896/scratchpad/spiral-study/'; W=F.W; idf=F.idf
L=[l.rstrip('\n').split('\t') for l in open(D+'wrong-words.tsv')]; Hx={f"{d[5:]} H{e['n']}":(d,e) for d,E in spans.items() for e in E if e['k']=='H' and (d,e['n']) not in NOT}
own=lambda x:'\n'.join(l for l in x.split('\n') if not l.lstrip().startswith('>'))
words=sum(len(W(own(e['x']))) for d,e in Hx.values()); wm={p[0] for p in L}
def sdx(w):
    c={**dict.fromkeys('bfpv','1'),**dict.fromkeys('cgjkqsxz','2'),**dict.fromkeys('dt','3'),'l':'4',**dict.fromkeys('mn','5'),'r':'6'}
    if not w or not w[0].isalpha(): return w
    o=w[0]; p=c.get(w[0],'')
    for ch in w[1:]:
        k=c.get(ch,'')
        if k and k!=p: o+=k
        if ch not in 'hw': p=k
    return (o+'000')[:4]
T=[p for p in L if p[3]=='term']; one=[(W(p[1]),W(p[2])) for p in T]; one=[(a[0],b[0]) for a,b in one if len(a)==1==len(b) and a!=b]
rare=n=0
for p in L:
    d,e=Hx.get(p[0],(None,None))
    if not e: continue
    q=sorted(set(W(own(e['x']))),key=lambda w:-idf(w)); top=set(q[:max(1,round(.2*len(q)))]); n+=1; rare+=any(w in top for w in W(p[1]))
def repair(key,x):      # the most that any repair could bring: a reader puts the meant words back
    for p in L:
        if p[0]==key and p[2]: x=re.sub(r'(?<!\w)'+re.escape(p[1])+r'(?!\w)',p[2],x)
    return x
sk={}
def psound(i):
    if i not in sk: sk[i]=[{sdx(w) for w in ws if len(w)>3} for ws,_ in F.paras(i)]
    return sk[i]
sdf=collections.Counter()
for i in range(len(F.A)): sdf.update({sdx(w) for w in set(F.An[i].split()) if len(w)>3})
def rank(x,ts,sound=0,tau=None,lo=3,back=60,place=None,prev='',pw=.5,flat=0):
    q=W(x); s={w for w in q if idf(w)>lo}; b={p for p in zip(q,q[1:]) if idf(p[0])+idf(p[1])>lo+2}; ss={sdx(w) for w in s if len(w)>3}; pv={w for w in W(prev) if idf(w)>lo}-s
    hi=bisect.bisect_left(F.At,ts); I=[]
    for i in range(hi-1,-1,-1):
        if len(F.A[i][1])>=120: I.append(i)
        if len(I)>=back: break
    at=next((k for k,i in enumerate(I) if F.A[i][0]==place),None); r=[]
    for k0,i in enumerate(I):
        v=0
        for (ws,bs),k in zip(F.paras(i),psound(i) if sound else [()]*10**4):
            z=sum(idf(w) for w in s&ws)+2*sum(min(idf(p[0]),idf(p[1])) for p in b&bs)+pw*sum(idf(w) for w in pv&ws)
            if sound: z+=sound*sum(math.log(1+F.N/(1+sdf[c])) for c in (ss&k)-{sdx(w) for w in s&ws})
            v=max(v,z)
        f=(1-.004*k0)
        if tau: f=math.exp(-k0/tau)
        if at is not None and k0<=at: f=max(f,.9*math.exp(-(at-k0)/4))   # the text answered last, or one of the next below it
        r.append(((v+flat)*f,F.A[i][0]))
    return [t for _,t in sorted(r,reverse=True)[:3]]
if __name__=='__main__':
    print('messages',len(Hx),'own words',words,'| wrong',len(L),f'= {1000*len(L)/words:.1f} in 1000 words, in {len(wm)} messages | surely (2 or 3)',sum(p[4]>='2' for p in L),'| the meant word is a term',len(T),'| changes the meaning',sum(p[5]=='yes' for p in L))
    print('one term for one word:',len(one),'| same sound key',sum(sdx(a)==sdx(b) for a,b in one)); print('the wrong word stands among the rarest fifth of its message',rare,'of',n)
    q=lambda r:[x['ts'] for x in F.out[f"{r['day']} H{r['n']}"]['quotes'] if x['ts']]
    rest=[r for r in rows if r['tts'] and r['tts'] not in q(r)]
    order={d:sorted(m for (x,m) in msgs if x==d) for d in spans}
    def before(d,m):    # the text that the message before answered, and that message's words
        for p in reversed([y for y in order[d] if y<m]):
            t=[r['tts'] for r in msgs[d,p] if r['tts']]
            if t: return t[-1]
        return None
    txt={}
    for r in rest:
        d,m=r['day'],r['n']; k=order[d].index(m); pv=own(Hx[f'{d[5:]} H{order[d][k-1]}'][1]['x']) if k else ''
        txt[d,m]=(own(Hx[f'{d[5:]} H{m}'][1]['x']),r['ts'],f'{d[5:]} H{m}',before(d,m),pv)
    er={p[0] for p in T}
    def score(name,prep=lambda k,x:x,place=0,prev=0,**kw):
        R={k:rank(prep(key,x),ts,place=pl if place else None,prev=pv if prev else '',**kw) for k,(x,ts,key,pl,pv) in txt.items()}
        def pct(S): return f"{100*sum(R[r['day'],r['n']][:1]==[r['tts']] for r in S)//len(S)}/{100*sum(r['tts'] in R[r['day'],r['n']] for r in S)//len(S)}"
        G=[rest,[r for r in rest if r['back']==0],[r for r in rest if (r['back'] or 0)>=1],[r for r in rest if r['how']=='near'],[r for r in rest if f"{r['day'][5:]} H{r['n']}" in er],[r for r in rest if int(r['day'][-2:])%2]]
        print(f"  {name:52}"+' | '.join(pct(g) for g in G)); return [len(g) for g in G]
    print('% right, first / among three: all | newest text | looks back | inexact words | message with a wrong term | odd days only'); print('   counts',score('as written'))
    score('a reader repairs the wrong words',repair); score('match by sound added',sound=.3)
    score('the common words around count too',lo=1.5); score('recent texts favoured',tau=10); score('recent texts favoured strongly',tau=4)
    score('the place answered last, and the next below',place=1,tau=10); score('the words of the message before',prev=1); 
    score('around + recent',lo=1.5,tau=10,flat=3); score('around + recent + place',lo=1.5,tau=10,place=1,flat=3); score('around + recent + place + message before',lo=1.5,tau=10,place=1,prev=1,pw=.3,flat=3); score('the same, wrong words repaired by a reader',repair,lo=1.5,tau=10,place=1,prev=1,pw=.3,flat=3)
    sh=[]
    ix={a[0]:i for i,a in enumerate(F.A)}
    for r in rest:
        x,ts,key,_,_=txt[r['day'],r['n']]; i=ix.get(r['tts'])
        if i is None: continue
        s={w for w in W(x) if idf(w)>3}; m={w for w in W(repair(key,x)) if idf(w)>3}; t=set(F.An[i].split()); sh.append((len(s),len(s&t),len(m&t)))
    print('telling words of a message, median',st.median(a for a,_,_ in sh),'| of them in the answered text, median',st.median(b for _,b,_ in sh),'| none',sum(b==0 for _,b,_ in sh),'one',sum(b==1 for _,b,_ in sh),'of',len(sh),'| a repair adds a shared one in',sum(c>b for _,b,c in sh))
