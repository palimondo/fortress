#!/usr/bin/env python3
# sum.py <start-ts> <end-ts> <file>...: tokens written (input+cache_creation) and read, messages whose timestamp is in [start,end), dedup by message id
import json,sys
a,b=sys.argv[1],sys.argv[2]
for f in sys.argv[3:]:
    seen={};ts=[]
    for l in open(f,errors='replace'):
        try:r=json.loads(l)
        except: continue
        t=r.get('timestamp'); 
        if t: ts.append(t)
        m=r.get('message')
        if t and a<=t<b and isinstance(m,dict) and 'usage' in m: seen[m.get('id') or id(m)]=m['usage']
    w=sum(u.get('input_tokens',0)+u.get('cache_creation_input_tokens',0) for u in seen.values())
    rd=sum(u.get('cache_read_input_tokens',0) for u in seen.values())
    print(f.split('/')[-1][:30],min(ts) if ts else '',max(ts) if ts else '',len(seen),f"written={w/1e3:.1f}K read={rd/1e6:.2f}M")
