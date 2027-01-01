import sys, os, shutil
ROOT='/home/user/fortress'; A=ROOT+'/explorations/coordinator/process-engineering/workbench/accounts'
sys.path.insert(0,A+'/rewrite'); import run
run.T=ROOT+'/tmp/row816/'; run.STATE=run.T+'state.json'; run.STOP=run.T+'stop'; run.state=run.load(run.STATE,{}) 
for d in ('calls','pages','episodes','account','second'): os.makedirs(run.T+d,exist_ok=True)
key=n='10-25-check-weakened-by-a-misreading'; page=run.T+'pages/%s.md'%n; new=run.T+'episodes/%s.yaml'%n; copy=run.T+'account/%s.yaml'%n; second=run.T+'second/%s.md'%n
done=lambda st: st in run.state.get(key,{}).get('steps',{})
days='''Topic: how the export check, which compares an api with its component, came to let a component leave out the members that its api writes `abstract` (gap ledger row 816), so that a compiled call died at run time; the curator's question who had decided that, how the coordinator explained it, and what was decided
Days: 2026-10-20 to 2026-10-26
Where the talk of it lies: 270e6c94-515a (25 October, 19:06 UTC) to 77222243-130e (26 October, 04:28 UTC). The change itself was proposed, planned and built on 20 to 23 October in climb batch 21 and 21b (`workbench.py --workers`, the batch records, git)
Phases of the talk that touch it: 60'''
b=lambda f: 'Read your brief and follow it: %s/rewrite/%s\n\n'%(A,f)
w=run.session_for(key,'reader')
if not done('read'):
    a=run.call(key,'read',b('read.md')+days+'\nYour file: %s\nThe account, for later: there is none. Nobody has written these days down as an episode. So leave out of your report what the brief asks about an old account; the days are your whole task.'%page,w,True); run.mark(key,'read',a)
if not done('anew'):
    a=run.call(key,'anew',b('anew.md')+'Your file: %s\nThere is no old account of these days: it is an episode that was missing.'%new,w,False); run.mend(key,'anew',new,w); run.mark(key,'anew',a)
if not done('second'):
    shutil.copy(new,copy); a=run.call(key,'second',b('read.md')+days+'\nYour file: %s\nThe account, for later: %s'%(second,copy),run.session_for(key,'fresh'),True); run.mark(key,'second',a)
if not done('cut'):
    a=run.call(key,'cut',b('cut.md')+"Your file: %s\nThe reader's report: %s\nWords in your fields of text: %d"%(new,second,run.words(new)),w,False); run.mend(key,'cut',new,w)
    if run.words(new)>run.WORDS: run.put(key,running=None); run.call(key,'cut','The fields of text of %s still have %d words, and some 1,000 can be heard. Cut it to that, by the same brief, and run episode.py on it. Your last message is one line.'%(new,run.words(new)),w,False); run.mend(key,'cut',new,w)
    run.mark(key,'cut',a)
print(run.words(new),run.state[key]['tokens']); print(run.state[key]['answers']['anew']); print(run.state[key]['answers']['cut'])
