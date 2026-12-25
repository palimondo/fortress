#!/usr/bin/env python3
# judge.py LOG : what many.sh said of generated programs
import sys,re
cur=None; res={}
for l in open(sys.argv[1],errors='replace'):
    l=l.rstrip('\n')
    m=re.match(r'=== (compile|link|walk|run) (\S+)(.*)',l)
    if m: cur=(m[2],"compile" if m[1]=="link" else m[1]); res[cur]=[m[3]]; continue
    if cur: res[cur].append(l)
names=[]
for (n,k) in res:
    if n not in names: names.append(n)
good=refused=0
for n in names:
    c=res.get((n,'compile'),['?'])
    if 'FAILED' in c[0]:
        body=[x.strip() for x in c[1:] if x.strip() and not x.startswith('/')]
        print(n,'NOT COMPILED:',' | '.join(body)[:300])
        continue
    for k in ('walk','run'):
        o=res.get((n,k))
        if o is None: print(n,k,'no word of it'); continue
        if 'REFUSED' in o[0]: refused+=1; continue
        bad=[x for x in o[1:] if (re.match(r'\d+ want (\S+) got (.*)',x) and re.match(r'\d+ want (\S+) got (.*)',x)[1]!=re.match(r'\d+ want (\S+) got (.*)',x)[2])]
        end='END' in o
        if bad or not end: print(n,k,'BAD' if bad else '', '' if end else 'NO END', bad[:6], [] if end else [x for x in o if ' want ' not in x][:4])
        else: good+=1
print('right:',good,'of',2*len(names)-refused,'; refused by walk:',refused)
