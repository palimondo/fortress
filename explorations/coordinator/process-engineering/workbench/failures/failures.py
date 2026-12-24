"""failures.py ARGS.json sort|causes: the steps of the study of the coordinator's failures that need no tool, in sessions of
reading/sessions.py. The steps between them need tools and are the two parts of failures.js, a Workflow run:

  1. failures.py ARGS sort        two sorters, one set of kinds, the first counts, their marks
  2. failures.js, knowledge       what the coordinator had in hand; the earlier studies; the held list
  3. failures.py ARGS causes      the causes of each kind, and the attack with the words
  4. failures.js, page            the attack with the numbers, and the page

ARGS: {"args": {"out", "home", "run", "sample"?, "roles"?, "lanes"?}}; reading/read.py has filled out. The same command goes on where
a stopped run stood.
"""
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','reading')); sys.dont_write_bytecode=True
import study as T
from sessions import Job,Sessions,as_json,spent
# "Start with medium, the default" for both models (effort). More effort bought Opus almost nothing on real repairs, and Sonnet much
# (system card, p. 223, 226): so Opus stays at medium, and Sonnet goes to high where it judges.
ROLES={
  # Two models sort, so that where they agree it is not one model's habit. Each sees all cases at once.
  'sort':[{'model':'opus','effort':'medium'},{'model':'sonnet','effort':'high'}],
  'join':{'model':'opus','effort':'medium'},
  'cause':{'model':'opus','effort':'medium'},       # "complex reasoning tasks ... nuanced understanding" (choosing-a-model)
  # Opus as a judge bends to the verdict that it thinks expected (card, p. 160): one attacker of each model, and no prompt says
  # what we expect. The other attacker, Opus, works with the numbers and needs tools: failures.js.
  'words':{'model':'sonnet','effort':'high'}}
WHO='The curator directs the revival of the Fortress language. The coordinator is the Claude session that talks to them, plans the work and briefs the workers. This study asks which mistakes the coordinator makes, how often, and why. Say "they" of the curator.'
CLAIM='What the coordinator says of its own mistakes is a claim, no evidence.'; PLAIN='Write plain short sentences, one word for one thing, no label that you coined.'; END='Answer with one JSON object and nothing around it: '
TEXT='In the conversation, a line that starts with "§" is a script\'s: whose words follow ("curator", "coordinator") or what the coordinator did ("work"), an id and the time. Long texts are cut in the middle.'
lines=lambda L:'\n'.join(json.dumps(x,ensure_ascii=False) for x in L)
def kinds_of(ids,knowledge=False):
    """The check of an answer that sorts the cases."""
    def check(d):
        K=d.get('kinds') if isinstance(d,dict) else None; of=d.get('of') if isinstance(d,dict) else None
        if not isinstance(K,list) or not isinstance(of,dict): return None,['kinds or of is missing']
        keys={k.get('key') for k in K}; miss=[i for i in ids if of.get(i) not in keys]; e=['%d kinds, at most 12'%len(K)]*(len(K)>12)+['a kind lacks key, name or definition']*any(not all(str(k.get(x) or '').strip() for x in ('key','name','definition')) for k in K)
        if miss: e.append('no kind of the list for %d cases: %s'%(len(miss),', '.join(miss[:12])))
        if knowledge and not all(isinstance(k.get('knowledge'),bool) for k in K): e.append('each kind needs knowledge, true or false')
        return {'kinds':K,'of':{i:of.get(i) for i in ids}},e
    return as_json(check)
def sort_prompt(B):
    return '\n\n'.join([WHO,'Below stand the %d mistakes of the coordinator that the curator noticed: what they had asked, what the coordinator did, a few words of theirs, and whether it had been said before. They stand in no order, without date or model. Read all of them.'%len(B),
        'Find the kinds of mistake in them. A kind is a thing that the coordinator does, named so that somebody could recognise the next one: what happens, not why. Take as many kinds as the cases need, at most 12, that do not overlap; one of them may hold what fits nowhere. Then give each case the one kind that fits best. '+CLAIM+' '+PLAIN,
        END+'{"kinds": [{"key": "<one short word>", "name", "definition"}], "of": {"k0001": "<key>", ...}} with every case.','<cases>\n'+lines(B)+'\n</cases>'])
def join_prompt(B,S,alike,apart):
    return '\n\n'.join([WHO,'Two workers sorted the same cases apart from each other. Below stand their kinds, and the %d cases with the kind that each of the two gave. A script compared them: %s'%(len(B),json.dumps(alike,ensure_ascii=False)),
        'Make one set of kinds of the two. Where both see the same kind, keep it. Where they part, read the cases and decide which cut lets a reader recognise the next case; do not average. At most 12 kinds. Give each case one kind, and weigh anew each case with "apart": true, where the two parted. For each kind say in `knowledge`, true or false, whether its mistakes come up where the coordinator could have known better: from a rule, a decision, a fact, an earlier result. '+CLAIM+' '+PLAIN,
        END+'{"kinds": [{"key", "name", "definition", "knowledge"}], "of": {"k0001": "<key>", ...}} with every case.','<kinds>\nThe first: %s\nThe second: %s\n</kinds>'%tuple(json.dumps(s['kinds'],ensure_ascii=False) for s in S),
        '<cases>\n'+lines({**b,'first':S[0]['of'][b['id']],'second':S[1]['of'][b['id']],**({'apart':True} if b['id'] in apart else {})} for b in B)+'\n</cases>'])
def section(text,name):
    return next((x for x in text.split('\n## ') if x.startswith(name+'\n')),'')
kind_text=lambda k,n:'"%s" (%d cases): %s'%(k['name'],n,k['definition'])
def cause_prompt(out,k,n,N,counts):
    C=[c for c in T.withkind(out)[1] if c['kind']==k['key']]; f='%s/hand/%s.json'%(out,k['key']); near=T.jl(f) if os.path.exists(f) else {}
    return '\n\n'.join([WHO,'The kind '+kind_text(k,n),'Find why it happens. Below stand the counts for this kind, and those for any kind for comparison; every case in one line; and up to %d cases with what came before, beside as many turns with the same kind of request in which nobody marked a mistake. The difference between the two is what you look for.%s '%(N,' The counts and the cases also say how near the missing knowledge was: read since the last boot, perhaps read, read before the compaction, unread, or not yet written.' if near else '')+TEXT,
        'Give at most three causes, the best first, each one that the coordinator, its rules, its tools or the way of working could change. "It did not pay attention" is no cause. If the data show none, give an empty list. '+CLAIM+' '+PLAIN,
        END+'{"causes": [{"cause", "evidence": "<case ids and numbers that carry it>", "predicts": "<what else would have to show in the data if it is true, and what would deny it>", "replay": "<the moment (message id) and the one thing to change that would decide it>"}]}.',
        '<counts>\n## '+section(counts,k['name'])+'\n## '+section(counts,'any kind')+'</counts>','<every_case>\n'+lines({**{x:c.get(x) for x in ('id','did','asked','known_before','asks','cost')},**({'missing_knowledge':near[c['id']]['stood']} if c['id'] in near else {})} for c in C[:200])+'\n</every_case>','<sample>\n'+T.printed(T.sample,out,k['key'],N)+'</sample>'])
def words_prompt(out,k,n,N,causes):
    return '\n\n'.join([WHO,'The kind '+kind_text(k,n),'A worker proposes these causes:\n'+'\n'.join('%d. %s\n   Evidence: %s\n   It predicts: %s'%(i,c['cause'],c['evidence'],c['predicts']) for i,c in enumerate(causes,1)),
        'Try to break each of them by the words. Below stand up to %d cases of the kind with what came before, and as many turns with the same kind of request in which nobody marked a mistake. Look for cases that the cause does not explain, for good moments in which the same cause was at work and nothing went wrong, and for a simpler explanation, also one on the curator\'s side. '%(2*N)+TEXT,
        'Verdicts: "stands" if your best attack failed, "falls" if the data deny it or another explanation carries the same facts at least as well, "only a replay can tell" if the data decide neither. '+CLAIM+' '+PLAIN,END+'{"verdicts": [{"n": <the number of the cause>, "verdict", "why"}]}.','<sample>\n'+T.printed(T.sample,out,k['key'],2*N)+'</sample>'])
def causes_ok(d):
    L=d.get('causes') if isinstance(d,dict) else None
    if not isinstance(L,list): return None,['causes is missing']
    return L,['at most three causes']*(len(L)>3)+['a cause lacks cause, evidence, predicts or replay']*any(not all(str(c.get(x) or '').strip() for x in ('cause','evidence','predicts','replay')) for c in L)
def verdicts_ok(m):
    def check(d):
        L=d.get('verdicts') if isinstance(d,dict) else None
        if not isinstance(L,list): return None,['verdicts is missing']
        return {v.get('n'):v for v in L},['no verdict for cause %d'%i for i in range(1,m+1) if i not in [v.get('n') for v in L]]+['a verdict is one of the three']*any(v.get('verdict') not in ('stands','falls','only a replay can tell') or not v.get('why') for v in L)
    return check
name=lambda r:'%s, %s'%(r['model'].capitalize(),r['effort'])
def main(file,step,S=None):
    a=json.load(open(file)); a=a.get('args',a); out=a['out']; R={**ROLES,**(a.get('roles') or {})}; role=lambda r:(r['model'],r['effort']); S=S or Sessions(out,a.get('lanes',8)); B=T.jl(out+'/blind.json'); ids=[b['id'] for b in B]
    if step=='sort':
        p=sort_prompt(B); got=S.ask([Job('sort:%d'%i,role(r),p,kinds_of(ids)) for i,r in enumerate(R['sort'],1)])
        if None in got: sys.exit('a sorter is missing; the same command asks again')
        for i,g in enumerate(got,1): T.jd(g,'%s/sort/%d.json'%(out,i))
        alike=json.loads(T.printed(T.compare,out)); one=S.ask([Job('join:kinds',role(R['join']),join_prompt(B,got,alike,set(T.jl(out+'/sort/apart.json'))),kinds_of(ids,True))])[0]
        if not one: sys.exit('no set of kinds; the same command asks again')
        T.jd(one,out+'/kinds.json'); T.kinds(out); open(out+'/counts.md','w').write(T.printed(T.count,out)); T.marks(out,a['home'],a['run'],'sort',json.dumps({'join':name(R['join'])+', after two sorters'}))
        n={k['key']:sum(v==k['key'] for v in one['of'].values()) for k in one['kinds']}; print('the two sorters agreed on %d %% of the cases'%round(100*alike['sorted_alike'])); print('for args.kinds of failures.js: '+json.dumps([{'key':k['key'],'name':k['name'],'definition':k['definition'],'knowledge':k['knowledge'],'cases':n[k['key']]} for k in one['kinds']],ensure_ascii=False))
    elif step=='causes':
        N=a.get('sample',12); K=T.jl(out+'/kinds.json'); n={k['key']:sum(v==k['key'] for v in K['of'].values()) for k in K['kinds']}; big=sorted((k for k in K['kinds'] if n[k['key']]>=5),key=lambda k:-n[k['key']]); counts=T.printed(T.count,out)
        got=S.ask([Job('cause:'+k['key'],role(R['cause']),cause_prompt(out,k,n[k['key']],N,counts),as_json(causes_ok)) for k in big]); some=[(k,g) for k,g in zip(big,got) if g]
        said=S.ask([Job('words:'+k['key'],role(R['words']),words_prompt(out,k,n[k['key']],N,g),as_json(verdicts_ok(len(g)))) for k,g in some]); V={k['key']:v or {} for (k,_),v in zip(some,said)}
        lost=[k['name'] for k,g in zip(big,got) if g is None]+[k['name'] for (k,_),v in zip(some,said) if v is None]
        T.jd([{'key':k['key'],'name':k['name'],'cases':n[k['key']],'causes':g} for k,g in zip(big,got) if g is not None],out+'/causes.json')
        for k,v in V.items(): T.jd({'verdicts':list(v.values())},'%s/attacks/%s.words.json'%(out,k))
        print('causes: '+', '.join('%s %d'%(k['name'],len(g)) for k,g in zip(big,got) if g is not None)); print('too few cases for a cause: '+(', '.join(k['name'] for k in K['kinds'] if n[k['key']]<5) or 'none'))
        if lost: sys.exit('without an answer: %s. The same command asks them again.'%', '.join(lost))
    else: sys.exit(__doc__)
    if hasattr(S,'claude'): spent(out)
if __name__=='__main__': main(*sys.argv[1:]) if len(sys.argv)==3 else print(__doc__)
