#!/usr/bin/env python3
"""reasons.py OLD NEW: what the harness printed for each case of two junit logs, compared: the expected failures of the
start commit against the prelude, and those of the branch against the one library.  A case is a step and a program."""
import re, sys
def parse(p):
    out={}; key=None
    for l in open(p,errors='replace'):
        l=l.rstrip('\n')
        m=re.match(r'^[FE]*\.?F?\s?(?:\. )?\s*(compile|link|run|typecheck|parse|disambiguate|desugar|grammar|unparse|api) (?:\.\./tmp/start/)?((?:compiler|parser|library|other_compiler|prelude|one_library)_tests/\S+)(.*)$',l)
        if m: key=(m.group(1),m.group(2)); out[key]=[m.group(3)]; continue
        if re.match(r'^(Time:|OK \(|FAILURES|There w)',l): key=None
        if key: out[key].append(l)
    r={}
    for k,v in out.items():
        t='\n'.join(v)
        t=re.sub(r'(?:ProjectFortress/)?(?:\.\./)?tmp/start/','ProjectFortress/',t)
        t=re.sub(r'\(time = \d+ms\)|\(\d+ms\)','',t)
        t=re.sub(r'Picked up _JAVA_OPTIONS.*','',t)
        t=re.split(r'\n?\s*(?:Saw expected failure|Saw failure, but did not satisfy|OK Saw expected exception|OK\b|Passed|Failed to satisfy)',t)[0]
        t=re.sub(r'\n[FE.]+$','',t)
        r[k]=re.sub(r'\s+',' ',t).strip()
    return r
if __name__=='__main__':
    a,b=parse(sys.argv[1]),parse(sys.argv[2])
    same=[k for k in a if k in b and a[k]==b[k]]; diff=[k for k in a if k in b and a[k]!=b[k]]
    print(len(a),len(b),'same',len(same),'differ',len(diff),'only old',len(set(a)-set(b)),'only new',len(set(b)-set(a)))
    print('only old',sorted(set(a)-set(b))); print('only new',sorted(set(b)-set(a)))
    n=lambda t:re.sub(r':\d+(:\d+)?(-\d+(:\d+)?)?',':#',t)
    pos=[k for k in diff if n(a[k])==n(b[k])]
    print('positions only',len(pos))
    for k in diff:
        if k in pos: continue
        print('##',*k); print('  old:',a[k][:300]); print('  new:',b[k][:300])
