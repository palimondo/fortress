#!/usr/bin/env python3
# The trial: for eight episodes, which ties between their points are missing on file? Three readers: "writer" (Opus high, with the talk and the account),
# "points-opus" (Opus low) and "points-sonnet" (Sonnet medium), both with the points alone. Without --go it prints the sheets' sizes and asks nobody.
import os
HERE=os.path.dirname(os.path.abspath(__file__))+"/"; ROOT=HERE.split("/explorations/")[0]+"/"; OUT=ROOT+"tmp/ties-from-the-episodes"     # OUT: the sessions' answers, not in git
import sys,json,re,glob,yaml,random,collections
B=HERE+'../../../'; A=ROOT+'.claude/skills/coordinator/scripts/annotate'
sys.path[:0]=[A,B+'reading']
import across as X
from marker import cut
from sessions import Sessions,Job,as_json
M=X.marked(X.load(B+'reading-blocks/across.json'))
W='/home/user/fortress-transcripts-blinded/workbench/'
when,text={},{}
for p in glob.glob(W+'conversation/*.jsonl'):
    for d in map(json.loads,open(p)):
        i,c=d.get('uuid','')[:13],d.get('message',{}).get('content'); when[i]=d.get('timestamp','')
        text[i]=c if isinstance(c,str) else '\n'.join(b.get('text','') for b in c or [] if b.get('type')=='text')
far=collections.defaultdict(list)
for p in glob.glob(W+'across/*.jsonl'):
    for d in map(json.loads,open(p)):
        for q in d.get('points',[]):
            for k,v in q.items():
                if k!='n' and isinstance(v,list):
                    for x in v:
                        if isinstance(x,dict) and x.get('judged')!='wrong': far['%s.%s'%(d['id'][:13],q['n'])].append((k,x['id']))
E={os.path.basename(p)[:-5]:open(p).read() for p in sorted(glob.glob(B+'accounts/episodes/*.yaml'))}
def pts(s): return ['%s.%s'%(m[1],n) for m in re.finditer(r'\b([0-9a-f]{8}-[0-9a-f]{4})\.(\d+(?:,\d+)*)',s) for n in m[2].split(',')]
T=lambda a: M.ts(M.points[a])
def cited(e): return sorted({a for a in pts(E[e].split('\nfrom:')[1]) if a in M.points},key=lambda a:(T(a),int(a.split('.')[1])))
parts=lambda P: len({X.part(M,M.points[a]) for a in P})
pool=[e for e in E if parts(cited(e))>=3 and 40<=len(cited(e))<=130]
pick=['12-05-what-a-boot-reads']+random.Random(2).sample([e for e in pool if e!='12-05-what-a-boot-reads'],7)
KINDS='''- "restates": the same speaker says the same thing again: the same question, wish, order, rule, complaint, idea or offer, in whatever words. A reminder says it again, and so do a question whether it is being done and a reproach that it wasn't. Coming back to the subject is none.
- "replaces": the earlier point, of either speaker, no longer holds because of this one: another form, number, rule, name or plan stands in its place now, or it is called off or taken back. Test: whoever went by the earlier one would now do it wrongly.
- "unkept": this point says or shows that what the earlier one had asked, promised, agreed or ruled was not kept, not done, forgotten or done otherwise, or that it had been settled and was treated as open again.
- "done": this point says that what the earlier one had asked, promised or agreed is finished now, that very thing and the whole of it.'''
def known(P,num):
    out=[]
    for a in P:
        q=M.points[a]
        for k in ('to','restates','replaces'):
            for x in q.get(k) or []:
                b=x.get('id') if isinstance(x,dict) else x
                if b in num: out.append('%d %s %d'%(num[a],{'to':'answers'}.get(k,k),num[b]))
        for k,b in far.get(a,()):
            if b in num: out.append('%d %s %d'%(num[a],k,num[b]))
    return out
def line(n,a,words): p=M.points[a]; return '%d. %s, %s, %s: "%s" (%s)'%(n,T(a)[:16].replace('T',' '),M.who(a),'+'.join([p['act'],*p['more']]),cut(M.clear(p),words),M.gloss(p))
def sheet(e,full):
    P=cited(e); num={a:n for n,a in enumerate(P,1)}
    s='The points, in order of time. Each has its number, when it was said, who said it, what it does, its words, and in brackets what a reader understood:\n\n'+'\n'.join(line(num[a],a,600 if full else 300) for a in P)
    s+='\n\nThese ties are on file already:\n'+('; '.join(known(P,num)) or 'none')
    if full:
        ms=list(dict.fromkeys(a[:13] for a in P))
        s='The talk, message by message:\n\n'+'\n\n'.join('[%s, %s, with the points %s]\n%s'%(T(next(a for a in P if a[:13]==m))[:16].replace('T',' '),M.who(m),', '.join(str(num[a]) for a in P if a[:13]==m),(text.get(m) or ' '.join(M.clear(M.points[a]) for a in P if a[:13]==m))[:6000]) for m in ms)+'\n\n---\n\nThe account that you wrote from it:\n\n'+E[e].split('\nfrom:')[0]+'\n\n---\n\n'+s
    return s,P
HEAD='''Two people revive a programming language: the curator, who directs the work, and the coordinator, a model that carries it out. Their talk runs over months. Readers have marked its points, and have tied a point to an earlier one where they saw both. A reader saw one stretch of the talk at a time, so ties that reach far are often missing.\n\n'''
ASKW='''You have just written the account of one matter from this talk, so you know how its parts hang together. Use that now for the points below. Which ties between them are missing on file?\n\n'''+KINDS+'''\n\nFor each find take the latest earlier point that fits. Name only ties that are not on file. Leave out what only stays on the subject: most points have no tie. Then say which points are marked as doing something that they don't do, such as a refusal that is none; name only those where somebody would be misled.\n\nAnswer with one JSON object and nothing else: {"ties": [[later number, "restates" or "replaces" or "unkept" or "done", earlier number], ...], "marks": [[number, "what it really does, in a few words"], ...]}\n\n'''
ASKP='''Below stand all points of one matter. Which ties between them are missing on file?\n\n'''+KINDS+'''\n\nFor each find take the latest earlier point that fits. Name only ties that are not on file. Leave out what only stays on the subject: most points have no tie. Then say which points are marked as doing something that they don't do, such as a refusal that is none; name only those where somebody would be misled.\n\nAnswer with one JSON object and nothing else: {"ties": [[later number, "restates" or "replaces" or "unkept" or "done", earlier number], ...], "marks": [[number, "what it really does, in a few words"], ...]}\n\n'''
def checker(n):
    def c(d):
        if not isinstance(d,dict) or 'ties' not in d: return None,['no object with "ties"']
        bad=[t for t in d['ties'] if not(len(t)==3 and isinstance(t[0],int) and isinstance(t[2],int) and 1<=t[2]<t[0]<=n and t[1] in('restates','replaces','unkept','done'))]
        return d,(['these ties do not fit the form, or do not lead to an earlier point: %s'%bad[:5]] if bad else [])
    return as_json(c)
if __name__=='__main__':
    print(pick); S=Sessions(OUT,lanes=8); jobs=[]; meta=[]
    for e in pick:
        f,P=sheet(e,True); s,_=sheet(e,False); print(e,len(P),'points',parts(P),'parts',len(f),len(s))
        for name,role,ask,body in (('writer',('opus','high'),ASKW,f),('points-opus',('opus','low'),ASKP,s),('points-sonnet',('sonnet','medium'),ASKP,s)):
            jobs.append(Job(name+':'+e,role,HEAD+ask+body,checker(len(P)))); meta.append((name,e))
    if '--go' in sys.argv:
        got=S.ask(jobs); json.dump([[n,e,g] for (n,e),g in zip(meta,got)],open(HERE+'answers.json','w'),indent=0)
        for (n,e),g in zip(meta,got): print(n,e,g and (len(g['ties']),len(g.get('marks',[]))))
