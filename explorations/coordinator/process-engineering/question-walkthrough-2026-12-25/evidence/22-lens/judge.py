#!/usr/bin/env python3
"""judge.py NAME REV [--least N]: holds each find of orders.py against all instruction files as they stood at REV. A script brings the passages
that share the rarest words with the order; a larger reader says whether the order is lost, carried elsewhere, overtaken, or misread."""
import sys,os,re,json,subprocess,collections,math,concurrent.futures
sys.argv,argv=['x'],sys.argv
import orders as O
name,rev=argv[1:3]; least=int(argv[argv.index('--least')+1]) if '--least' in argv else 0
G=['git','-C','/home/user/fortress']
paths=[p for p in subprocess.run(G+['ls-tree','-r','--name-only',rev,'.claude/skills','explorations/coordinator/batch-roles','explorations/coordinator/tools','explorations/coordinator/climb-batch-workflow.md','explorations/coordinator/climb-batch-workflow.js','explorations/coordinator/POSITIONS.md','explorations/protocol.md','explorations/coordinator/README.md','CLAUDE.md'],capture_output=True,text=True).stdout.split('\n') if p.endswith(('.md','climb-batch-workflow.js')) and 'sources.md' not in p and 'evidence' not in p]
para=[]
for p in paths:
    for q in re.split(r'\n\s*\n|\n(?=- |\d+\. )',O.git(rev+':'+p)):
        q=O.flat(q)
        if len(q)>60: para.append((p,q[:1500]))
words=lambda t:{w[:6] for w in re.findall(r'[a-z]{4,}',t.lower())}
df=collections.Counter(w for _,q in para for w in words(q)); W=[words(q) for _,q in para]
def near(t,n=22):
    w=words(t); s=sorted(range(len(para)),key=lambda i:-sum(math.log(len(para)/df[x]) for x in w&W[i])/(8+len(W[i]))**.5)
    return [para[i] for i in s[:n]]
M=O.Q.Marks('annotations')
P='''The curator directs a software project; the coordinator, a session, writes the texts by which it and its workers work. A reader held one text against the curator's orders and named the order below as not carried. You see the order in its message, what the message answered, and the passages of ALL instruction files of that day that come nearest to it. The date of the texts: %s.

Decide what is so:
- "lost": the curator wanted this from then on, it was still in force, and no instruction that somebody follows at that step says it, or one goes against it.
- "elsewhere": another passage carries it, for the one who has to follow it.
- "no order": it was for one occasion, a question, a remark, or has been overtaken.
- "misread": the text does carry it, or the reader took the curator's words for something else.

# The curator's message, %s, %s
%s

# What the reader took for the order
%s
The curator's words: "%s"
Where the text goes wrong, by the reader (%s): "%s"
What would go wrong: %s

# The nearest passages of all instruction files
%s

# Your answer
One JSON object in a list and nothing else: [{"verdict": "lost"|"elsewhere"|"no order"|"misread", "where": "the file and at most 15 words that carry it or go against it, or empty", "why": "one plain sentence"}]'''
rows=[f for f in json.load(open(O.OUT+'/'+name+'.json')) if 'error' not in f and f.get('chance',0)>=least]
def go(f):
  try: return go_(f)
  except Exception as e: return dict(f,judge={'error':str(e)[:200]}),0
def go_(f):
    i=f['id'].rsplit('.',1)[0]; msg=O.flat(M.text[i].text)[:3500]
    pas=near(f['order']+' '+f['his']+' '+f['text'])
    v,c=O.ask(P%(subprocess.run(G+['log','-1','--format=%ad','--date=format:%d %B %Y',rev],capture_output=True,text=True).stdout.strip(),f['id'],f['ts'],msg,f['order'],f['his'],f['how'],f['text'],f['then'],'\n'.join('[%s] %s'%x for x in pas)),'claude-opus-5-6','medium')
    return dict(f,judge=(v[0] if v and isinstance(v[0],dict) else {'error':'no answer'})),c
with concurrent.futures.ThreadPoolExecutor(5) as ex: got=list(ex.map(go,rows))
json.dump([g for g,_ in got],open(O.OUT+'/'+name+'.judged.json','w'),ensure_ascii=False,indent=1)
print(name,collections.Counter(g['judge'].get('verdict') for g,_ in got),'dollars',round(sum(c for _,c in got),2))
for g,_ in got: print(g['chance'],g['id'],g['ts'][5:],g['judge'].get('verdict'),'|',g['order'][:170],'|',(g['judge'].get('where') or '')[:130],'|',(g['judge'].get('why') or g['judge'].get('error',''))[:230])
