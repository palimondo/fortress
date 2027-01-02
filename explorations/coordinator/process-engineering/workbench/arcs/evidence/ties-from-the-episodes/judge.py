#!/usr/bin/env python3
# A fourth reader, Opus medium, gets each tie that anybody named, with the words of both sides and no word on who named it, and says right, half or wrong.
# What stands in verdicts.json is not asked again. Prints the table.
import os
HERE=os.path.dirname(os.path.abspath(__file__))+"/"; ROOT=HERE.split("/explorations/")[0]+"/"; OUT=ROOT+"tmp/ties-from-the-episodes"     # OUT: the sessions' answers, not in git
import json,random,collections

from trial import *
ans=json.load(open(HERE+'answers.json')); by=collections.defaultdict(set); marks=collections.defaultdict(dict); dup=collections.Counter()
for n,e,g in ans:
    P=cited(e); num={a:i for i,a in enumerate(P,1)}; kn=set(known(P,num)); pairs={tuple(k.split()[::2]) for k in kn}
    for l,k,x in g['ties']:
        if '%d %s %d'%(l,k,x) in kn: dup[n]+=1; continue
        by[(P[l-1],k,P[x-1])].add(n)
    for l,w in g.get('marks',[]):
        if isinstance(l,int) and 0<l<=len(P): marks[P[l-1]][n]=w
import os
for e in ('12-05-what-a-boot-reads','09-20-workers-on-fable'):
    from sessions import object_in
    g=object_in(json.load(open(HERE+'awake-%s.json'%e))['text']); P=cited(e); num={a:i for i,a in enumerate(P,1)}; kn=set(known(P,num))
    for l,k,x in g['ties']:
        if x<l<=len(P):
            if '%d %s %d'%(l,k,x) in kn: dup['awake']+=1; continue
            by[(P[l-1],k,P[x-1])].add('awake')
    for l,w in g.get('marks',[]): marks[P[l-1]]['awake']=w
old={tuple(r[:3]):r[3] for r in json.load(open(HERE+'verdicts.json'))} if os.path.exists(HERE+'verdicts.json') else {}
new=sorted(t for t in by if t not in old); random.Random(7).shuffle(new)
def side(a):
    p=M.points[a]; s='%s, %s, %s: "%s" (%s)'%(M.ts(M.points[a])[:16].replace('T',' '),M.who(a),'+'.join([p['act'],*p['more']]),cut(M.clear(p),500),M.gloss(p))
    to=[x.get('id') for x in p.get('to') or [] if isinstance(x,dict) and x.get('id') in M.points]
    return s+(' [answers: "%s"]'%cut(M.clear(M.points[to[0]]),200) if to else '')
ASK='''Below stand pairs of points out of a long conversation between two people who revive a programming language: the curator, who directs the work, and the coordinator, a model. Readers claim that the later point goes back to the earlier one in the way that is named. Say whether that is true.
'''+KINDS+'''

%s

Answer with one line for each number and nothing else, as one JSON list of lists: [[number, "right" or "half" or "wrong"], ...]. "half": it is a matter of view, or true for a part only. In doubt between right and half, half.'''
def chk(n):
    def c(d):
        got={x[0]:x[1] for x in d if isinstance(x,list) and len(x)==2 and x[1] in('right','half','wrong')}
        return got,['missing: %s'%[i for i in range(1,n+1) if i not in got]]*(len(got)<n)
    return as_json(c)
S=Sessions(OUT,lanes=6); gs=[new[k:k+35] for k in range(0,len(new),35)]
jobs=[Job('judge2:%d'%k,('opus','medium'),ASK%'\n'.join('%d. later: %s\n   %s\n   earlier: %s'%(i,side(t[0]),t[1],side(t[2])) for i,t in enumerate(g,1)),chk(len(g))) for k,g in enumerate(gs)]
ms=sorted(marks)
def ctx(a): return side(a)+'\n   the message around it: "%s"'%cut(text.get(a[:13]) or '',900)
ASKM='''Readers have marked what each point of a long conversation does. Somebody says that the mark of each point below is wrong, and what the point really does. Say for each whether that objection is right, and whether the mark as it stands would mislead somebody who searches by it. The marks: act, then extras behind "+".

%s

Answer with one JSON list: [[number, "right" or "half" or "wrong"], ...]. "right": the mark is wrong and the objection names what the point does.'''
lst=[(a,n,w) for a in ms for n,w in marks[a].items() if n=='awake']
if lst: jobs.append(Job('judge-marks2',('opus','medium'),ASKM%'\n'.join('%d. %s\n   objection: %s'%(i,ctx(a),w) for i,(a,n,w) in enumerate(lst,1)),chk(len(lst))))
got=S.ask(jobs); V=dict(old)
for g,r in zip(gs,got):
    for i,t in enumerate(g,1): V[t]=r.get(i)
json.dump([[*t,V[t],sorted(by[t])] for t in V],open(HERE+'verdicts.json','w'),indent=0)
part=lambda a:X.part(M,M.points[a])
print('already on file, named again:',dict(dup))
for n in ('writer','points-opus','points-sonnet','awake'):
    ts=[t for t in V if n in by[t]]; c=collections.Counter(V[t] for t in ts); fars=[t for t in ts if part(t[0])!=part(t[2])]; cf=collections.Counter(V[t] for t in fars)
    print(n,len(ts),dict(c),'| over a compaction',len(fars),dict(cf),'| kinds right',dict(collections.Counter(t[1] for t in ts if V[t]=='right')))
R={t for t in V if V[t]=='right'}; print('right in all',len(R),'only the writer',sum(by[t]=={'writer'} for t in R),'writer missed',sum('writer' not in by[t] for t in R),'both points readers and not writer',sum(by[t]=={'points-opus','points-sonnet'} for t in R))
if lst:
    r=got[-1]; c=collections.defaultdict(collections.Counter)
    for i,(a,n,w) in enumerate(lst,1): c[n][r.get(i)]+=1
    print('marks',{k:dict(v) for k,v in c.items()})

two={a for e in ('12-05-what-a-boot-reads','09-20-workers-on-fable') for a in cited(e)}
print('the two episodes alone:')
for n in ('awake','writer','points-opus','points-sonnet'):
    ts=[t for t in V if n in by[t] and t[0] in two and t[2] in two]; print(n,len(ts),dict(collections.Counter(V[t] for t in ts)))
R2={t for t in V if V[t]=='right' and t[0] in two and t[2] in two}; print('right in all there',len(R2),'only awake',sum(by[t]=={'awake'} for t in R2),'awake missed',sum('awake' not in by[t] for t in R2))
