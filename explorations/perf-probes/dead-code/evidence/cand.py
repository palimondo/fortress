import re,subprocess,collections,sys
R='/home/user/fortress-place-45b'
def run(c): return subprocess.run(c,shell=True,capture_output=True,text=True,errors='replace').stdout
W=re.compile(r'[A-Za-z_$][A-Za-z_0-9$]*')
def strip(s):
    # comments out, strings kept
    return re.sub(r'"(?:\\.|[^"\\\n])*"|//[^\n]*|/\*.*?\*/',lambda m:m.group(0) if m.group(0)[0]=='"' else ' ',s,flags=re.S)
code=collections.Counter(); fss=collections.Counter(); perf=collections.defaultdict(collections.Counter)
for f in run("cd %s; git ls-files ProjectFortress/src ProjectFortress/src-one ProjectFortress/astgen bin build.xml ProjectFortress/build.xml"%R).split():
    try: s=open(R+'/'+f,errors='replace').read()
    except: continue
    if '/fortress/nodes/' in f: continue
    c=collections.Counter(W.findall(strip(s) if f.endswith(('.java','.scala','.rats')) else s)); code.update(c); perf[f.split('/')[-1]].update(c)
for f in run("cd %s; git ls-files '*.fss' '*.fsi' '*.test'"%R).split():
    try: fss.update(set(W.findall(open(R+'/'+f,errors='replace').read())))
    except: pass
who=sys.argv[1]
for l in open('now.flt'):
    p=l.rstrip('\n').split('\t')
    if p[0]!=who: continue
    k,src,cl,m,n=p[2:7]
    nm=m.split('(')[0].split(' ')[0] if m else cl.split('/')[-1].split('$')[-1]
    if src=='FortressAst.scala' or 'constant' in n and 'private' in n: continue
    if fss[nm]: continue
    if nm.startswith('encoded_') or nm.startswith('p_encl'): continue
    print(k,src,cl,m[:110],n,'code',code[nm],'here',perf[src][nm],sep='\t')
