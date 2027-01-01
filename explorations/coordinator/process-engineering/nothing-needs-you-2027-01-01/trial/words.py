import sys,re,collections,json,random
sys.path.insert(0,'/home/user/fortress/.claude/skills/coordinator/scripts'); import workbench
N=r"(nothing|none|no (open |new |further )?(question|decision|ask|item|call|answer|action|part|one)s?|neither|nobody)"
P=[N+r"\b[^.!?\n]{0,60}\b(wait|waits|waiting|pending|owed|blocked|blocks|hangs|depends|needs?|needed|requires?|required|wants?|asks?|calls? for)\b[^.!?\n]{0,30}\b(you|your|yours)\b",
 r"\b(nothing|no (open |new |further |more )?(questions?|decisions?|asks?|items?))\b[^.!?\n]{0,40}\b(from|for|of|on) (you|yours)\b",
 r"\bnothing (to (do|decide|read|answer|check|review|approve)|(is |stands |remains )?(waiting|open|owed|blocked|pending|held))\b",
 r"\byou (do not|don't|needn't|need not|won't|will not)( have| need| want)?( to)? ?(need|have|read|look|check|decide|answer|do|review|worry|act|approve|touch|open|watch|follow|care|bother|wait|stay|reply|be)\b",
 r"\b(no need (to|for you)|no (action|reply|answer|decision|input|word)( is)?( needed| required| from you))\b",
 r"\b(don't|do not|doesn't|does not|won't|isn't|aren't|is not|are not|needn't|no longer) (\w+ ){0,2}?(need|require|wait|waiting|depend|hang)\w* (\w+ ){0,3}?(you|your|yours)\b",
 r"\bno decision of yours\b|\bwithout (a word|an answer|anything|a decision) (from|of) (you|yours)\b|\byou('re| are) not needed\b|\b(leave it|leave that|leave this) (to|with) me\b|\bI (can|will|'ll) (decide|settle|take) (it|that|this|them|these|those|the rest)\b|\bmine to (decide|settle|take|answer)\b"]
fits=[re.compile(p,re.I) for p in P]
def hit(t): t=t.replace('\u2019',"'"); return [s.strip() for s in re.split(r'(?<=[.!?:])\s+|\n+',t) if any(f.search(s) for f in fits)]
msgs={}
for c in workbench.load('2026-08-01','2027-01-01T08:36'):
    for r in (c if isinstance(c,list) else c['rows']):
        if r['kind']=='coordinator': msgs[r['id'][:8]]=(r['ts'],r['text'])
cases={l.split('|')[0]:l.rstrip('\n').split('|') for l in open('/home/user/fortress/explorations/coordinator/process-engineering/nothing-needs-you-2027-01-01/cases.txt') if not l.startswith('#') and l.strip()}
if __name__=='__main__':
    clear=[i for i in cases if cases[i][1]=='C']; doubt=[i for i in cases if cases[i][1]=='D']
    hc=[i for i in clear if hit(msgs[i][1])]; hd=[i for i in doubt if hit(msgs[i][1])]
    other=[i for i in msgs if i not in cases and hit(msgs[i][1])]
    print('messages',len(msgs),'clear',len(hc),'of',len(clear),'doubtful',len(hd),'of',len(doubt),'others',len(other))
    dec=[i for i in msgs if msgs[i][0]>='2026-12-01']; print('December on: messages',len(dec),'clear',sum(i in clear and bool(hit(msgs[i][1])) for i in dec),'of',sum(i in clear for i in dec),'others',sum(i in set(other) for i in dec))
    mis=[i for i in clear if i not in hc]; random.seed(1)
    print('MISSED'); [print(' ',cases[i][4][:110]) for i in random.sample(mis,min(14,len(mis)))]
    print('OTHERS'); [print(' ',i,hit(msgs[i][1])[0][:170]) for i in random.sample(other,25)]
