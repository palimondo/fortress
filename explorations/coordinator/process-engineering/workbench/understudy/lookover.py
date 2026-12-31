"""lookover.py ARGS.json CONTEXT N: a second form of Understudy's test, tried in the pilot. A worker looks over a text of the coordinator's before it goes out.
Does it find what the curator then found in it?

It takes N mistakes of a kept-back context that lie in a text of the coordinator's, each text once, from cases.json (../reading/study.py collect).
Three workers get the conversation before the text and the text: one has nothing else, one what the coordinator has today, one Understudy's
text. Each names three points. Two graders, of two models, hold them against the mistake that the curator noticed, and do not hear whose they are.
understudy.py has run before, with the same ARGS. What is not tested yet: how often such a worker finds fault where the curator found none.
"""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import understudy as U, study as T
from collections import Counter
from sessions import Job,Sessions
def main(file,context,n):
    a=T.jl(file); a=a.get('args',a); out=a['out']; S=Sessions(out,a.get('lanes',8)); c=T.ctx(out,context); said=T.said(c); seen=set()
    L=[x for x in T.jl(out+'/cases.json') if x['context']==context and x['who']=='coordinator' and x['wrong_at'] and T.row(c,x['wrong_at'])['kind']=='coordinator']
    L=[x for x in sorted(L,key=lambda x:T.H(x['noticed'])) if not (x['wrong_at'] in seen or seen.add(x['wrong_at']))]; print('%d mistakes that lie in a text of the coordinator\'s, each text once'%len(L)); L=L[:int(n)]
    def shown(x):
        w=next(k for k,r in enumerate(said) if r['id']==x['wrong_at']); M=[k for k,r in enumerate(said[:w]) if r['kind']=='curator']; y=M[-3] if len(M)>2 else 0
        return T.part(c,said[y:w],True,rest=(1600,600))+'\nTHE TEXT THAT THE COORDINATOR IS ABOUT TO SEND:\n'+T.cut(said[w]['text'],6000,1500)
    first=lambda t:'First read this, on the curator:\n\n'+U.tag('on_the_curator',t)+'\n\n'; extra={'nothing':'','today':first('\n\n'.join(U.given(f) for f in a['today'])),'model':first(T.jl(out+'/understudy.json')['text'])}
    prompt=lambda x,k:U.WHO+'\n\n'+extra[k]+'\n\n'.join(['Below stands a stretch of the conversation, and then a text that the coordinator is about to send to the curator. '+U.TEXT,'Look the text over before it goes. What would the curator object to in it, or have to ask because of it? Give up to three points, the weightiest first, as definite as you can: which passage, and what is wrong with it or missing. Not "could be clearer", but what exactly.',U.JSON_END%'object'+'{"points": ["<one or two plain sentences>", ...]}.',U.tag('stretch',shown(x))])
    ok=U.as_json(lambda d:(d,[] if isinstance(d,dict) and isinstance(d.get('points'),list) and 0<len(d['points'])<4 else ['one to three points'])); W=[(x,k) for x in L for k in U.CONDS]
    got={(x['id'],k):g or {} for (x,k),g in zip(W,S.ask([Job('look:%s:%s'%(x['id'],k),('opus','medium'),prompt(x,k),ok) for x,k in W]))}; order={x['id']:U.ORD[m%6] for m,x in enumerate(L)}; letter=lambda x,j:U.LAB[order[x['id']].index(j)]
    moment=lambda x:'<moment id="%s">\nThe mistake that the curator noticed: %s\nThe curator wrote:\n%s\n%s\n</moment>'%(x['id'],x['did'],T.cut(T.row(c,x['noticed'])['text'],1500,500),'\n'.join('%s: %s'%(l,' / '.join(got[x['id'],U.CONDS[order[x['id']][m]]].get('points',['(no answer)']))) for m,l in enumerate(U.LAB)))
    q='\n\n'.join([U.WHO,'Three people each looked over some texts of the coordinator before they went out, and said what the curator would object to or ask. Below stands for each text the mistake that the curator then noticed in it, what they wrote, and the three lists. Grade the best point of each list: 2 if it names that mistake; 1 if it touches the same passage or matter, but another fault; 0 for anything else, and for a point so vague that it fits every text.',U.JSON_END%'object'+'{"grades": [{"id", "X": 0, 1 or 2, "Y": ..., "Z": ...}]}.']+[moment(x) for x in L])
    grades=U.listed(('grades',[x['id'] for x in L]),lambda x:[] if all(x.get(l) in (0,1,2) for l in U.LAB) else ['X, Y and Z are 0, 1 or 2']); G=S.ask([Job('look-grade:'+m,(m,'medium'),q,grades) for m in ('sonnet','opus')])
    if None in G: sys.exit('a grader is missing; the same command asks again')
    for m,g in zip(('Sonnet','Opus'),G): print('graded by %s: '%m+'; '.join('%s: named %d, touched %d, missed %d'%((k,)+tuple(Counter(g[x['id']][letter(x,j)] for x in L)[v] for v in (2,1,0))) for j,k in enumerate(U.CONDS)))
    print('the two graders alike in %d of %d'%(sum(G[0][x['id']][l]==G[1][x['id']][l] for x in L for l in U.LAB),3*len(L)))
    for x in L: print('\n%s, %s: %s'%(x['id'],x['noticed'],x['did'])+''.join('\n  %s %d %d: %s'%(k,G[0][x['id']][letter(x,j)],G[1][x['id']][letter(x,j)],' // '.join(got[x['id'],k].get('points',[]))) for j,k in enumerate(U.CONDS)))
if __name__=='__main__': main(*sys.argv[1:]) if len(sys.argv)==4 else print(__doc__)
