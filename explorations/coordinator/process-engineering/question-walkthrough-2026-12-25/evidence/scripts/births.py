import subprocess,re,json
R='/home/user/fortress';P='explorations/coordinator/FACTS.md'
g=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True).stdout
cs=[l.split('|',2) for l in g('log','--first-parent','--reverse','--since=2026-12-04T15:05:30Z','--format=%H|%cI|%s','--',P).splitlines()]
base='d5fba17b2f'
def ents(c): return dict((m[1],m[0]) for m in re.finditer(r'^- (F-\d+) .*$',g('show',f'{c}:{P}'),re.M))
prev=ents(base);seen=set(prev);born={};out={}
import datetime
for h,t,s in cs:
    e=ents(h)
    t=datetime.datetime.fromisoformat(t).astimezone(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M')
    for k in e:
        if k not in seen: born[k]=dict(t=t,c=h[:10],s=s,line=e[k]);seen.add(k)
    for k in prev:
        if k not in e: out[k]=dict(t=t,c=h[:10],s=s)
    prev=e
for k,v in born.items(): v['gone']=out.get(k); v['now']=prev.get(k)
json.dump(born,open('born.json','w'),ensure_ascii=False,indent=0)
import collections
print(len(born),collections.Counter(v['t'][:10] for v in born.values()))
