import json, sys, collections
sys.path.insert(0,'.')
from markers import MARKERS
rows = json.load(open('commits.json'))
CORE = ['fragment','so_open','semicolon','long25','clause_stack','noun_of','possessive']
out=[]
for r in rows:
    W=0; S=0; m=collections.Counter(); files=[]
    for f,v in r['files'].items():
        if f.endswith('references/sources.md'): continue
        W+=v['words']; S+=v['sents']; m.update(v['m'])
        if v['words']: files.append(f.split('skills/')[1])
    core=sum(m[k] for k in CORE)
    out.append((r['hash'], r['date'][:16], W, S, core, 1000*core/W if W else 0, dict(m), r['subject'][:110], files))
sel = sys.argv[1] if len(sys.argv)>1 else 'top'
if sel=='ste':
    for h in ['075e55d447','c13db03228','03449ec9f4','8de47c11c9','073d3f6070','8f307941e5','fd02879ad2','24af7743b6','9a9c30d954','7b434aae52','f6bc1aa753']:
        for o in out:
            if o[0]==h: print(o[0],o[1],'words',o[2],'w/s %.1f'%(o[2]/max(1,o[3])),'core',o[4],'rate %.1f'%o[5], o[7][:70])
    # pooled
    W=sum(o[2] for o in out if o[0] in ['075e55d447','c13db03228','03449ec9f4','8de47c11c9','073d3f6070','24af7743b6','7b434aae52']); C=sum(o[4] for o in out if o[0] in ['075e55d447','c13db03228','03449ec9f4','8de47c11c9','073d3f6070','24af7743b6','7b434aae52'])
    S=sum(o[3] for o in out if o[0] in ['075e55d447','c13db03228','03449ec9f4','8de47c11c9','073d3f6070','24af7743b6','7b434aae52'])
    print('pooled STE pass: words',W,'core',C,'rate %.1f'%(1000*C/W),'w/s %.1f'%(W/S))
elif sel=='top':
    after=[o for o in out if o[1]>='2026-10-14']
    print('by count of core markers:')
    for o in sorted(after,key=lambda o:-o[4])[:20]:
        print(o[0],o[1],'words',o[2],'core',o[4],'rate %.1f'%o[5],'w/s %.1f'%(o[2]/max(1,o[3])), o[7]); 
    print('by rate (>=300 words):')
    for o in sorted([o for o in after if o[2]>=300],key=lambda o:-o[5])[:20]:
        print(o[0],o[1],'words',o[2],'core',o[4],'rate %.1f'%o[5],'w/s %.1f'%(o[2]/max(1,o[3])), o[7])
