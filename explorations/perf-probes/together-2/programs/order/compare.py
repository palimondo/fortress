#!/usr/bin/env python3
"""compare.py SEED NAMES DIR [FORMS [MOST [GENERIC]]]: makes the sets of order_sets.py, runs them compiled, and prints each call
whose answer is not the specification's.  A name that the checker refuses, or at which the program dies, is printed with the
message and left out of the next try.  The environment is that of a compiled run on the one library, FORTRESS_HOME in it."""
import os,re,subprocess,sys
here=os.path.dirname(os.path.abspath(__file__)); seed,out=sys.argv[1],sys.argv[3]
home=os.environ['FORTRESS_HOME']; prog='%s/O%s'%(out,seed); skip=[]
def run(*a): return subprocess.run(a,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
def sets(): return {int(m.group(1)):l.rstrip('\n').split('\t') for l in open(prog+'.want') for l in [l] for m in [re.match(r'(\d+)\t',l)]}
for _ in range(12):
    os.environ['SKIP']=' '.join(map(str,skip))
    subprocess.run([sys.executable,here+'/order_sets.py']+sys.argv[1:],check=True)
    far='%s/P%s.fss'%(out,seed); split=bool(os.environ.get('SPLIT')); want=sets()
    text={c:open(f).read().split('\n') for c,f in [('O',prog+'.fss')]+[('P',far)]*split}
    if split:
        r=run(home+'/bin/fortress','link',far)
        if r.returncode: print('the imported component: '+r.stdout[:2000])
    r=run(home+'/bin/fortress','link',prog+'.fss')
    if r.returncode:
        lines=[(c,int(n)) for c,n in re.findall(r'/([OP])%s\.fss:(\d+):'%seed,r.stdout)]
        names={re.match(r'\s*([fgm]\d+)[(\[]',text[c][n-1]) for c,n in lines if c in text}; names={int(m.group(1)[1:]) for m in names if m}
        for m in re.findall(r'overload set not rejected for \S*?\.?([fgm])(\d+)\b',r.stdout): names.add(int(m[1]))
        if not names-set(skip): print(r.stdout[:3000]); break
        for n in sorted(names):
            print('REFUSED %d: %s'%(n,next((w[3] for w in want.values() if re.search(r'[fgmyn]%d\b'%n,w[2])),'?')))
        print('   '+'\n   '.join(l.strip()[:260] for l in r.stdout.split('\n') if l.strip() and not l.startswith('Picked'))[:900])
        skip+=names; continue
    r=run(home+'/bin/fortress','run','O'+seed); open(prog+'.out','w').write(r.stdout)
    if '\nEND' in r.stdout: break
    got={int(l.split()[0]) for l in r.stdout.split('\n') if re.match(r'\d+ \d+ \d+$',l)}
    first=want[min(set(want)-got)]; n=int(re.search(r'(?:[fgm]|any|within)(\d+)(?=x|\()',first[2]).group(1))
    print('DIES %d: %s  {%s}'%(n,first[2],first[3]))
    print('   '+next((l for l in r.stdout.split('\n') if 'Caused by' in l or 'Exception' in l or 'Error' in l),'?')[:330])
    skip.append(n)
subprocess.run([sys.executable,here+'/order_sets.py','check',prog+'.want',prog+'.out'])
