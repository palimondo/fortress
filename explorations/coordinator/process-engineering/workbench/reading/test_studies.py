#!/usr/bin/env python3
"""test_studies.py: the two studies from the reading to their pages, on a made-up base, with made-up answers in place of the models, and
the runner of the sessions with a made-up claude. It asks no model. The last line says OK. Run it after each edit of a script here."""
import json,os,re,stat,sys,tempfile,unittest,contextlib,io
HERE=os.path.dirname(os.path.abspath(__file__)); BENCH=os.path.dirname(HERE)
for d in ('reading','failures','understudy'): sys.path.insert(0,os.path.join(BENCH,d))
sys.dont_write_bytecode=True
import study as T, read as R, failures as F, understudy as U, sessions as X
def quiet(f,*a,**k):
    b=io.StringIO()
    with contextlib.redirect_stdout(b),contextlib.redirect_stderr(b): r=f(*a,**k)
    return r,b.getvalue()
class Made:
    """In place of Sessions: an answer for each label, held against the job's own check."""
    def __init__(self,answer): self.answer,self.seen=answer,[]
    def ask(self,jobs):
        out=[]
        for j in jobs:
            self.seen.append(j); v,e=j.check(json.dumps(self.answer(j)))
            if e: raise AssertionError('%s: %s'%(j.label,e[:4]))
            out.append(v)
        return out
def base(root,contexts=6,messages=8):
    """A base of one session: each context with messages, answers and calls, in the form of workbench.py."""
    os.makedirs(root+'/conversation'); os.makedirs(root+'/calls'); n=0
    for c in range(contexts+1):
        day='2026-12-%02d'%(c+1); hx=lambda k:'%08x-%04x-%04x'%(c*4096+k+1,c,k); top=hx(0); talk=[dict(id=top,kind='context',context=top,ts=day+'T08:00:00.000Z',session='feed0001',records=9,unparsed=0,text='a compaction')]; calls=[]
        for m in range(messages):
            n+=1; k=10*m+1; t=lambda s:'%sT%02d:%02d:%02d.000Z'%(day,9+m//2,30*(m%2),s)
            talk+=[dict(id=hx(k),kind='curator',context=top,ts=t(0),read=t(1),via='typed',text='Message number %d of the curator: "why, then?" said they.'%n),dict(id=hx(k+1),kind='coordinator',context=top,ts=t(5),text='Answer number %d.'%n,final=False,after='curator'),dict(id=hx(k+2),kind='work',context=top,ts=t(6)),dict(id=hx(k+3),kind='coordinator',context=top,ts=t(20),text='Done, number %d.'%n,final=True,after='curator')]
            for i,stop in ((k+1,'tool_use'),(k+3,'end_turn')): calls.append(dict(id=hx(i),kind='answer',context=top,ts=t(5 if stop=='tool_use' else 20),input=2,written=1000,cached=20000*(m+1),output=100,chars=50,stop=stop,model='opus-5-6' if c%2 else 'opus-5-5',effort='xhigh'))
            calls.append(dict(id=hx(k+2),kind='call',context=top,ts=t(6),block=hx(k+2),answer=hx(k+1),tool='Bash',text='Look',input=dict(command='cat .claude/skills/coordinator/SKILL.md' if m==3 else 'ls'),asked=9,size=10,took=1))
        name='%s.feed0001.%s.jsonl'%(day+'T08-00',top)
        for d,L in (('conversation',talk),('calls',calls)): open('%s/%s/%s'%(root,d,name),'w').write(''.join(json.dumps(r)+'\n' for r in sorted(L,key=lambda r:r['ts'])))
class Studies(unittest.TestCase):
    def test_whole(self):
        with tempfile.TemporaryDirectory() as d:
            base(d+'/base'); out=d+'/out'; args=d+'/args.json'; _,said=quiet(T.prepare,out,'base='+d+'/base','2026-12-01'); L=T.jl(out+'/contexts.json')['contexts']; self.assertEqual([len(L),L[0]['messages']],[6,8],'the last context goes on, so it is left out: '+said)
            T.every.cache_clear(); T.ctx.cache_clear(); a={'out':out,'home':d+'/bench','run':'t','contexts':L,'report':d+'/report','sample':3,'a':4,'b':4,'open':9,'batch':2,'today':['explorations/coordinator/curator-profile/PROFILE.md','.claude/skills/coordinator/SKILL.md#The curator\'s role and decisions']}; json.dump({'args':a},open(args,'w'))
            # ---- the reading
            def reader(j):
                i=j.label.split(':')[1]; c=T.ctx(out,next(x['id'] for x in L if x['id'].startswith(i))); H=T.his(c); w=[r for r in T.said(c) if r['kind']=='work']; case=lambda n:{'id':H[n]['id'][:8],'others':[],'wrong_at':w[n-1]['id'][:8] if n else '','strength':'A','who':'coordinator','asked':'x','did':'did a thing','quote':'said they','known_before':'yes: a rule','cost':'-','admitted':'no'}
                d={'cases':[case(0),case(4),case(5)],'questions':[{'id':H[n]['id'],'quote':'why, then?','asks':'why','topic':'t'} for n in (1,2,6)]}
                return d if j.label.startswith('check') else {**d,'turns':[{'id':h['id'],'asks':'orders work','points':1} for h in H]}
            S=Made(reader); _,said=quiet(lambda:self.run_read(args,S)); self.assertEqual([sum(j.label.startswith(x) for j in S.seen) for x in ('read:','check:')],[6+2,6]); self.assertIn('0 faults',said)
            for j in S.seen: self.assertFalse(re.search(r'2026-|opus-|xhigh',j.prompt),j.label+' tells a date, a model or an effort')
            self.assertIn('MARKED',S.seen[-1].prompt); self.assertIn('THE LINES THAT THE READERS HOLD FOR WRONG',S.seen[-1].prompt); C=T.jl(out+'/cases.json'); self.assertEqual(len(C),18); U_=T.jl(out+'/turns.json'); self.assertEqual([U_[0]['state'][x] for x in ('ctx','nboot','model')],[21002,0,'opus-5-5'])
            # ---- a second run writes no mark over
            with self.assertRaises(SystemExit): quiet(T.marks,out,d+'/bench','t','read','{}')
            # ---- the kinds
            B=[b['id'] for b in T.jl(out+'/blind.json')]; K=[{'key':k,'name':'kind '+k,'definition':'d','knowledge':k!='z'} for k in 'xyz']; of={i:'x' if n<9 else 'y' if n<15 else 'z' for n,i in enumerate(B)}; S1=Made(lambda j:{'kinds':K,'of':of}); _,said=quiet(F.main,args,'sort',S1); self.assertIn('for args.kinds',said); self.assertIn('0 faults',said); self.assertEqual([j.role[0] for j in S1.seen],['opus','sonnet','opus'])
            # ---- what was in hand: a rule read in the fourth turn of each context, an entry never read, and nothing
            X_=[c for c in C if of[c['id']]=='x']; T.jd([{'id':c['id'],'pieces':[{'file':'.claude/skills/coordinator/SKILL.md','words':'Put decisions one at a time'}] if c['wrong_at'] else [],'note':'' if c['wrong_at'] else 'nothing was missing'} for c in X_],out+'/needs/x.json'); _,said=quiet(T.hand,out,'x'); self.assertIn('OK',said)
            for c in X_: self.assertEqual(T.jl(out+'/hand/x.json')[c['id']]['stood'],'nowhere written' if not c['wrong_at'] else 'read',c)
            T.jd([{'id':next(c['id'] for c in C if of[c['id']]=='y'),'pieces':[{'file':'CLAUDE.md','words':'words that never stood there'}]}],out+'/needs/y.json'); self.assertRaises(SystemExit,quiet,T.hand,out,'y'); os.remove(out+'/needs/y.json'); quiet(T.marks,out,d+'/bench','t','hand','{"needs":"Sonnet"}')
            # ---- the causes and their two attacks
            S2=Made(lambda j:{'causes':[{'cause':'c%d'%n,'evidence':'k0001','predicts':'p','replay':'r'} for n in (1,2)]} if j.label.startswith('cause') else {'verdicts':[{'n':1,'verdict':'stands','why':'w'},{'n':2,'verdict':'falls','why':'w'}]}); quiet(F.main,args,'causes',S2); self.assertEqual([j.label for j in S2.seen],['cause:x','cause:y','words:x','words:y'])
            for j in S1.seen+S2.seen: self.assertFalse(re.search('postmortem|HELD|held list',j.prompt),j.label+' hears of the earlier studies')
            self.assertIn('missing_knowledge',S2.seen[0].prompt); self.assertIn('kind x',S2.seen[0].prompt.split('<counts>')[1]); T.jd({'verdicts':[{'n':1,'verdict':'stands','why':'w'},{'n':2,'verdict':'stands','why':'w'}]},out+'/attacks/x.numbers.json'); _,said=quiet(T.settle,out); self.assertIn('kind x: stands; the two attacks disagree\nkind y: not fully attacked; not fully attacked',said); _,said=quiet(T.marks,out,d+'/bench','t','causes','{"cause":"Opus"}'); self.assertIn('0 faults',said)
            # ---- Understudy
            E={}
            def under(j):
                step=j.label.split(':')[0]; E.setdefault(step,[]).append(j)
                if step in ('read-moves','check-moves'): return [{'id':i,'quote':'why, then?','asks':'why','when':'w','then':'','drops':'','reading':''} for i in dict.fromkeys(re.findall(r'§ curator (\S+)',j.prompt))]
                if step in ('draft','one-text','revise'): return {'text':step,'entries':[{'question':'q','messages':list(dict.fromkeys(re.findall(r'"id": "(\S+?)"',j.prompt)))[:3]}]}
                if step=='judge': return {'best':'order','why':'w','take_over':[]}
                if step.startswith('guess'): return {'answers':[{'id':i,'guesses':[j.label.split(':')[2]]} for i in re.findall(r'<passage id="(\w+)">',j.prompt)]}
                if step.startswith('grade'):
                    g=[]
                    for i,x,y,z in re.findall(r'<moment id="(\w+)">[\s\S]*?\nX: (\w+)\nY: (\w+)\nZ: (\w+)',j.prompt): v={'nothing':0,'today':1,'model':2 if step=='grade-B' or i!=first else 1}; g.append({'id':i,'X':v[x],'Y':v[y],'Z':v[z],'spared':[l for l,w in zip('XYZ',(x,y,z)) if w=='model']})
                    return {'grades':g}
                return {'report':'<!-- r -->\nx','page':'p'}
            quiet(T.episodes,out,4,4,9); cut=T.jl(out+'/episodes.json'); first=cut['A'][0]['id']; S3=Made(under); _,said=quiet(U.main,args,S3); res=T.jl(out+'/understudy.json')['tests']; n=len(cut['B'])
            self.assertEqual(res['test_B_final_text'],{'of':n,'nothing':{'met':0,'near':0,'spared':0},'today':{'met':0,'near':n,'spared':0},'model':{'met':n,'near':0,'spared':n}},'the shuffled lists come back to the right worker'); self.assertEqual(res['test_A_first_text']['graders_alike'],1.0); self.assertIn('0 faults',said); self.assertEqual(sorted(os.listdir(d+'/report')),['MODEL.md','PAGE.md','REPORT.md'])
            back={x['id']:open('%s/kept-back/%s.txt'%(out,x['id'])).read().split(':')[0] for k in 'AB' for x in cut[k]}; own={x['id']:'passage id="%s"'%x['id'] for k in 'AB' for x in cut[k]}
            for j in S3.seen:
                step=j.label.split(':')[0]
                if step.startswith('grade') or step=='revise': continue
                told=[i for i,w in back.items() if w+':' in j.prompt and not (step.startswith('guess') and own[i] not in j.prompt)]; self.assertFalse(told,j.label+' is given a word that was kept back')
            self.assertEqual({c for k in 'AB' for x in cut[k] for c in [x['context']]}&{x['context'] for x in cut['open']},set(),'a context goes whole to one side')
            # ---- the key of a trial
            c=L[0]['id']; H=T.his(T.ctx(out,c)); k=lambda n,kind,*m,**w:{'n':n,'context':c,'kind':kind,'messages':[H[i]['id'] for i in m],'at':[],'find':'f','strength':'A','ground':'record','source':'s','shown':True,**w}; open(d+'/key','w').write('\n'.join(map(json.dumps,[k('M1','mistake',0,4),k('M2','mistake',0),k('M3','mistake',7),k('M4','mistake',5,shown=False),k('D1','decision',6),{'kind':'context','context':c},{'kind':'context','context':L[1]['id']}])))
            _,said=quiet(T.score,out,d+'/key'); self.assertRegex(said,r'(?m)^a, 2 contexts: mistakes 2 of 3 .*decisions 1 of 1, with 6 questions marked; marks on no known mistake 4, of them in a calm context 3$')
    def run_read(self,args,S):
        was,R.Sessions=R.Sessions,lambda *a:S; spent,R.spent=R.spent,lambda out:None
        try: R.main(args)
        finally: R.Sessions,R.spent=was,spent
    def test_ids(self):
        c=[dict(id=i,kind=k) for i,k in (('553454e7-aaaa-0001','curator'),('553454e7-aaaa-0001.2','curator'),('77777777-aaaa-0002','coordinator'),('77777777-bbbb-0003','work'))]
        for x,i in (('553454e7','553454e7-aaaa-0001'),('553454e7.2','553454e7-aaaa-0001.2'),('553454e7-aaaa-0001.2','553454e7-aaaa-0001.2'),('77777777-b','77777777-bbbb-0003')): self.assertEqual(T.row(c,x)['id'],i)
        for x in ('77777777','553454','','553454e7.3',None): self.assertIsNone(T.row(c,x))
    def test_a_reader_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            base(d+'/base'); out=d+'/out'; quiet(T.prepare,out,'base='+d+'/base','2026-12-01'); i=T.ids(out)[0]; H=T.his(T.ctx(out,i)); c={'id':H[1]['id'],'others':['00000000'],'wrong_at':H[2]['id'],'strength':'C','who':'coordinator','asked':'','did':'d','quote':'words that nobody wrote'}
            e='\n'.join(T.faults(out,i,{'cases':[c],'questions':[],'turns':[]})); [self.assertIn(x,e) for x in ('not word for word','strength is one of','asked is empty','others names','wrong_at is later')]; e='\n'.join(T.faults(out,i,{'cases':[],'questions':[],'turns':[{'id':H[0]['id'],'asks':'x','points':1}]})); self.assertIn('no line for',e); self.assertIn('asks is not one',e); self.assertIn('turns is missing',T.faults(out,i,{'cases':[],'questions':[]}))
class Runner(unittest.TestCase):
    CLAUDE='''#!/usr/bin/env python3
import sys,json,os
a=sys.argv[1:]; t=sys.stdin.read(); log=open(os.environ['MADE_LOG'],'a'); log.write(json.dumps({'args':a,'headless':os.environ.get('FORTRESS_HEADLESS'),'cwd':os.listdir('.'),'text':t})+'\\n'); log.close(); n=sum(1 for _ in open(os.environ['MADE_LOG']))
u={'input_tokens':2,'cache_creation_input_tokens':100,'cache_read_input_tokens':7,'output_tokens':10}
if 'LOST' in t or 'ONCE' in t and n<2: print(json.dumps({'is_error':True,'result':'overloaded'})); sys.exit(1)
print(json.dumps({'is_error':False,'result':'Here: ```json\\n{"n": %d}\\n```'%(1 if '--resume' in a or 'GOOD' in t or 'ONCE' in t else 0),'usage':u}))
'''
    def go(self,d,prompts,lanes=1):
        p=d+'/claude'; open(p,'w').write(self.CLAUDE); os.chmod(p,stat.S_IRWXU); os.environ['MADE_LOG']=d+'/calls'; S=X.Sessions(d+'/out',lanes,p,0); check=X.as_json(lambda v:(v,[] if v.get('n')==1 else ['n is not 1'])); got,said=quiet(S.ask,[X.Job('step:%d'%i,('sonnet','low'),t,check) for i,t in enumerate(prompts)]); return got,[json.loads(l) for l in open(d+'/calls')] if os.path.exists(d+'/calls') else [],said
    def test_runner(self):
        with tempfile.TemporaryDirectory() as d:
            got,calls,_=self.go(d,['GOOD','BAD']); self.assertEqual(got,[{'n':1}]*2); self.assertEqual(len(calls),3); a=calls[0]['args']; self.assertEqual([calls[0]['headless'],calls[0]['cwd'],a[a.index('--tools')+1],a[a.index('--model')+1],a[a.index('--effort')+1]],['1',[],'','sonnet','low'])
            self.assertEqual(calls[2]['args'][calls[2]['args'].index('--resume')+1],calls[1]['args'][calls[1]['args'].index('--session-id')+1],'the second question goes to the same session'); self.assertIn('n is not 1',calls[2]['text'])
            got,calls,_=self.go(d,['GOOD','BAD']); self.assertEqual([got,len(calls)],[[{'n':1}]*2,3],'what is done is not asked again'); got,calls,_=self.go(d,['GOOD GOOD','BAD']); self.assertEqual(len(calls),4,'a changed prompt is asked anew')
            _,said=quiet(X.spent,d+'/out'); self.assertRegex(said,r'step +sonnet +low +4 calls, 1 of them asked again, 0 failed; +408 new, +40 output, together +448; 28 from')
    def test_lost(self):
        with tempfile.TemporaryDirectory() as d: got,calls,_=self.go(d,['ONCE']); self.assertEqual([got,len(calls)],[[{'n':1}],2],'a call that fails is made once more')
        with tempfile.TemporaryDirectory() as d: got,calls,said=self.go(d,['LOST 1','LOST 2','LOST 3','GOOD']); self.assertEqual([got,len(calls)],[[None]*4,6]); self.assertIn('three sessions in a row',said); self.assertEqual(self.go(d,['GOOD','GOOD 2','GOOD 3','GOOD'])[0],[{'n':1}]*4,'the same command goes on')
if __name__=='__main__': unittest.main(warnings='ignore')
