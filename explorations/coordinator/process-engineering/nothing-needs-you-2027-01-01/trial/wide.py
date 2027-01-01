import re,sys
import words as w
src=open('/home/user/fortress/explorations/coordinator/process-engineering/nothing-needs-you-2027-01-01/sweep.py').read(); ns={}
exec(src[src.index('WORDINGS = ['):src.index("held = {")],{'re':re},ns); W=[re.compile(x,re.I) for x in ns['WORDINGS']]
def wide(t): t=t.replace('\u2019',"'"); return any(f.search(s) for s in re.split(r'(?<=[.!?:])\s+|\n+',t) for f in W)
if __name__=='__main__':
    c=[i for i in w.cases if w.cases[i][1]=='C']; print('wide: clear',sum(wide(w.msgs[i][1]) for i in c),'of',len(c),'all messages',sum(wide(m[1]) for m in w.msgs.values()),'of',len(w.msgs))
