import json,re,collections
from scan import docs,calls
A=json.load(open('scan2.json')) if True else 0
S='explorations/coordinator/process-engineering/'
TOOLDOC=re.compile(r'skills-writing-principles\.md|record-growth/|positive-rows\.tsv|MEASURES\.md|SCHEME\.md|skill-principles/')
def group(a):
    d=a['desc'] or ''; k=a['kind']; t=a['first']
    if k=='coordinator': return '0 coordinator'
    if d.startswith(('Clone: how much we','Timeline of the proc')): return 'x now'
    if a['calls']==0: return 'x no tools'
    if t<'2026-12-26T04:30' and not (k=='clone' and False): return 'a batch 46 aftermath and the night'
    if re.match(r'(pilot|second|whole)-(sonnet|opus)|pilot-opus-again|batches \d',d): return 'c judges of rows and of faults'
    if k.startswith('headless'): return 'd skill writer and cold reads'
    if k=='clone': return 'e clones'
    if k=='worker': return 'f fresh workers'
    return 'g workflow agents (reviews of the plan, report, readers)'
G=collections.defaultdict(list)
for a in A: G[group(a)].append(a)
for g in sorted(G):
    L=G[g]; n=len(L)
    def topical(a,h='open'): return [p for p in a[h] if docs.get(p) in('proc','walk') and not TOOLDOC.search(p) and len(a[h])<200]
    op=[a for a in L if topical(a)]
    nm=sum(1 for a in L for p in topical(a) if p in a['briefdocs'])
    alld=set(p for a in L for p in topical(a))
    ix=[a for a in L if any(q.startswith('index:') and not q.startswith('index:|') or 'question*' in q for t,q in a['index'])]
    mk=[a for a in L if (a.get('ann') or {}).get('marks-query') or (a.get('ann') or {}).get('annotation-files')]
    past=[a for a in L if set(a.get('ann') or {})&{'wb-read','wb-grep','own-word-search','wb-named','marks-query','annotation-files'}]
    print(g,'| agents',n,'| opened an earlier one',len(op),'| documents',len(alld),'named in brief',nm,'| asked INDEX',len(ix),'| looked into past talk',len(past),'| by annotations',len(mk))
    if g[0] in '0efgd':
        for a in L: 
            t=topical(a)
            if t: print('     ',a['first'][5:16],(a['desc'] or '')[:48],len(t),sorted({(re.sub(r'explorations/(coordinator/)?(process-engineering/)?(reviews/)?','',p)).split('/')[0] for p in t})[:6])
b=0;tot=0
for a in G['e clones']+G['f fresh workers']+G['g workflow agents (reviews of the plan, report, readers)']:
    tot+=1; br=a['brief']
    if a['kind']=='clone':
        i=br.rfind('Your directive:'); br=br[i:] if i>0 else br
    e=[p for p in a['briefdocs'] if docs.get(p) in('proc','walk')]
    w=re.search(r'INDEX|index:|earlier (stud|report|search|post)|post-mortem',br); an=re.search(r'annotation|marks\.py',br)
    if e or w or an: b+=1; print('brief:',a['first'][5:16],(a['desc'] or '')[:46],'| docs',len(e),'| earlier/INDEX:',bool(w),'| annotations:',bool(an))
print(b,'of',tot)
