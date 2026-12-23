# Print coded lines compactly with the time, the distance in the curator's messages, and the replies' length
import json,sys,re
D='/tmp/claude-0/s/942566632896/scratchpad/spiral-study/'
def load(day):
    E=json.load(open(D+f'spans/{day}.json')); C={}; H={}; order=[]
    for e in E:
        if e['k']=='C': C[e['n']]=e; order.append(('C',e['n']))
        if e['k']=='H': H[e['n']]=e; order.append(('H',e['n']))
    return C,H,order
def num(x): m=re.match(r'\D*(\d+)',str(x)); return int(m.group(1)) if m else None
if __name__=='__main__':
    day=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 1; b=int(sys.argv[3]) if len(sys.argv)>3 else 999
    C,H,o=load(day); pos={x:i for i,x in enumerate(o)}
    for l in open(D+f'coded/{day}.jsonl'):
        d=json.loads(l); n=num(d['h'])
        if not a<=n<=b: continue
        t=d['to']; back='-'
        if re.match(r'C\d+$',t) and num(t) in C: back=sum(1 for x in o[pos[('C',num(t))]:pos[('H',n)]] if x[0]=='H')
        g=[num(x) for x in d['got'] if num(x) in C]; ln=sum(len(C[x]['x']) for x in g)
        print(f"""{d['h']} {H[n]['sent'][11:16]} {t}({back}) {d['how']}{d['sure']} | {d['says']} | {d['does']} | needs {d['needs']}/{d['when']} | got {','.join(map(str,d['got']))}={ln} | op:{d['opened'][:60]} | wk:{d['work'][:50]} | stale:{d['stale']} | over:{d['overturns']} | again:{d['again']} moots:{d['moots']} | ENOUGH {d['enough']}""")
