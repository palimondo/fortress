import json,glob,re,os
P={'38':'a51f87327d68598b5','39':'a8e35864a59a862cd','40':'a2189350a9967ab39','41':'a2238b7d6853f04c1','42':'a829b84d331f6a509','42u':'a518ab698a5054005','43':'a1a922aaa333f8942','44':'af6edbbbdeb51869c','45':'ac2d1b546fa1e3c59','46':'a1cc610c1396e73d1'}
R=['/root/.claude/projects','/home/user/fortress-transcripts-blinded/projects']
for b,a in P.items():
    f=None
    for r in R:
        g=glob.glob(f'{r}/**/agent-{a}*.jsonl',recursive=True)
        if g: f=max(g,key=os.path.getsize);break
    if not f: print(b,'none');continue
    seen={};calls=0;q=[];brief=''
    for l in open(f):
        try:d=json.loads(l)
        except:continue
        m=d.get('message',{});c=m.get('content')
        if d.get('type')=='user' and isinstance(c,str) and not brief: brief=c
        if not isinstance(c,list):continue
        for x in c:
            if x.get('type')=='text' and d.get('type')=='user' and not brief: brief=x['text']
            if x.get('type')=='tool_use':
                calls+=1;s=json.dumps(x['input'])
                if re.search(r'facts-extract|FACTS\.md|positions-facts',s):q.append(s[:200])
            if x.get('type')=='tool_result':
                t=x.get('content');t=t if isinstance(t,str) else ' '.join(y.get('text','') for y in t if isinstance(y,dict)) if t else ''
                for n,body in re.findall(r'- (F-\d+) (\*\*[^\n]*)',t):
                    seen[n]=max(seen.get(n,0),len(body))
    op=sum(v<450 for v in seen.values());
    print(b,'calls',calls,'record queries',len(q),'facts seen',len(seen),'opening/cut',op,'longer',len(seen)-op,'| brief says FACTS:',bool(re.search('FACTS|facts',brief)),'positions-facts:',any('positions-facts' in s for s in q))
    i=[m.start() for m in re.finditer(r'FACTS|facts',brief)][:3]
    for k in i: print('     brief: ...'+brief[max(0,k-160):k+160].replace('\n',' '))
