import json,re,collections
from scan import calls
A=json.load(open('scan.json'))
OPT=re.compile(r'--(topic|topics|about|kind|became|back|context|owed|yes|offers|unanswered)\b')
def skip(a):
    k=a['kind']; d=a['desc'] or ''
    if d.startswith(('Clone: how much we','Timeline of the proc')): return True
    return False
def classify(cmd):
    r=set()
    if re.search(r'(?<![\w])marks\.py',cmd) and 'test_marks' not in cmd:
        r.add('marks-query' if OPT.search(cmd) else 'marks-look')
    if re.search(r"annotations/(\*|topics|[0-9a-f*])|/annotations['\"/]|--take [^ ]*annotations|'annotations'",cmd): r.add('annotation-files')
    if re.search(r'workbench\.py',cmd) or re.search(r'W=[^\n]*workbench',cmd):
        if '--grep' in cmd: r.add('wb-grep')
        elif re.search(r'--(brief|report|inside|workers|raw|week|at|commit|file-at|help|sum|parts)',cmd): r.add('wb-other')
        else: r.add('wb-read')
        if '--named' in cmd: r.add('wb-named')
    if re.search(r'projects/|conversation/|--rows|rows\.jsonl|\.jsonl',cmd) and re.search(r're\.(search|findall|compile|finditer)|grep',cmd) and re.search(r'fe616d40|-home-user-fortress/|conversation|rows\.jsonl|transcripts-blinded',cmd): r.add('own-word-search')
    return r
if __name__=='__main__':
    tot=collections.defaultdict(collections.Counter)
    for a in sorted(A,key=lambda a:a['first']):
        if skip(a): continue
        c=collections.Counter()
        for d in calls(a['file']):
            if a['kind']=='coordinator' and d.get('isSidechain'): continue
            m=(d.get('message') or {}).get('content')
            if d.get('type')!='assistant' or not isinstance(m,list): continue
            for b in m:
                if b.get('type')=='tool_use' and b['name']=='Bash':
                    for k in classify(b['input'].get('command','')): c[k]+=1
        a['ann']=dict(c)
        if c and a['first']>'2026-12-26T04:30' or c.get('marks-query') or c.get('annotation-files'): print(a['first'][5:16],a['kind'][:22],'|',(a['desc'] or '')[:52],dict(c))
    json.dump(A,open('scan2.json','w'))
