# An episode as the order of moves in it: every point of the curator's with its words, and between them what the coordinator brought,
# each as one sentence of the marks. No model.   python3 -I episode.py READER ID [ID ...] ; without an ID, the list.
import json,glob,sys
sys.dont_write_bytecode=True
sys.path.insert(0,'/home/user/fortress-reading/explorations/coordinator/process-engineering/workbench/reading-blocks')
import blocks as B
TR='/tmp/claude-0/s/942566632896/scratchpad/reading-trial'; R=sys.argv[1]
L=list(B.texts()); T={t.id:t for t in L}; N={t.id:k for k,t in enumerate(L)}
ORD={}
for f in sorted(glob.glob(f'{TR}/episodes-{R}/*.jsonl')):
    for k,l in enumerate(open('/home/user/fortress-transcripts-blinded/workbench/conversation/'+f.split('/')[-1])):
        u=json.loads(l).get('uuid')
        if u: ORD[u[:13]]=(f,k)
def rd(n):
    d={}
    for f in sorted(glob.glob(f'{TR}/{n}-{R}/*.jsonl')):
        for l in open(f):
            o=json.loads(l)
            if 'id' in o: d.setdefault(o['id'],o)
    return d
P={k:v for k,v in rd('points').items() if v.get('kind')!='none'}; I=rd('ties'); E=rd('episodes')
def show(e):
    a,b=ORD[e['id'][:13]],ORD[e['to'][:13]]
    out=[f"# Episode {e['id']}: {e['subject']}, {next((T[p[:13]].ts[:10] for p in P if p[:13] in T and p[:13] in ORD and ORD[p[:13]][0]==a[0]),'')}",'',f"Wanted: {e.get('wanted','')}",f"Came of it: {e.get('came','')}",'']
    for p in sorted((p for p in P if p[:13] in T and p[:13] in ORD and ORD[p[:13]][0]==a[0] and a[1]<=ORD[p[:13]][1]<=b[1]),key=lambda p:(N[p[:13]],P[p]['at'][0])):
        t=T[p[:13]]; o=P[p]; tie=I.get(p,{})
        if t.who=='curator':
            w=t.text[o['at'][0]:o['at'][1]].replace('\n',' ')
            out.append(f"- **Curator** {p} [{o['kind']}, {tie.get('tie','-')}] {o['says']} — \"{w[:420]}\"")
        else: out.append(f"    - coordinator [{o['kind']}] {o['says']}")
    return '\n'.join(out)
for spec in sys.argv[2:]:
    name,ids=spec.split('=')
    txt='\n'.join(show(next(e for k,e in E.items() if k.startswith(i)))+'\n' for i in ids.split('+'))
    open('episodes/'+name+'.md','w').write(txt); print(name,len(txt),txt.count('- **Curator**'))
if len(sys.argv)<3:
    for e in E.values(): print(e['id'],e['subject'])
