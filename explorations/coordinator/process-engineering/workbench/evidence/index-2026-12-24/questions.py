# All questions of the curator's out of the marks, with their words, their subject and the passage that set them off.
#   python3 -I questions.py READER > questions.jsonl      READER: one of the trial's readers, such as "one"
import json,glob,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode=True
sys.path.insert(0,'/home/user/fortress-reading/explorations/coordinator/process-engineering/workbench/reading-blocks')
import blocks as B
T={t.id:t for t in B.texts()}
def rd(n):
    r={}
    for f in sorted(glob.glob(f'reading-trial/{n}-{sys.argv[1]}/*.jsonl')):
        for l in open(f):
            o=json.loads(l)
            if 'id' in o: r.setdefault(o['id'],o)
    return r
P,I=rd('points'),rd('ties')
for i,o in P.items():
    t=T.get(i[:13])
    if o.get('kind')!='question' or not t or t.who!='curator': continue
    a,b=o['at']; e=I.get(i,{}); src=(e.get('about') or [None])[0]; at=e.get('about_at'); s=T.get(src[:13]) if src else None
    print(json.dumps({'id':i,'at':o['at'],'words':t.text[a:b],'says':o['says'],'subject':o['subject'],'tie':e.get('tie'),'to':src,'to_words':s.text[max(0,at[0]-100):at[1]+100] if s and at else None},ensure_ascii=False))
