import subprocess,re
def run(a): return subprocess.run(a,capture_output=True,text=True,errors='replace').stdout
P='ProjectFortress/src/com/sun/fortress/'
fs=[f for f in run(['git','diff','--name-only','edd573470','dbfff2dfbe','--',P]).split() if f.endswith(('.java','.scala','.rats')) and '/nodes/' not in f]
norm=lambda l: re.sub(r'\s+','',l)
def comm(s):
    # comment text lines: // lines and block comment lines
    out=[];inb=False
    for l in s.split('\n'):
        t=l.strip(); c=False
        if inb: c=True
        if t.startswith('//'): c=True
        if t.startswith('/*'): c=True; inb=True
        if '*/' in t: inb=False
        out.append((c,norm(l),l))
    return out
now=set()
for f in run(['git','ls-tree','-r','--name-only','dbfff2dfbe','--',P]).split():
    if f.endswith(('.java','.scala')) and f in fs or f.endswith(('ManglingClassWriter.java','ManglingMethodVisitor.java','SignatureParser.java')): now|={norm(l) for l in run(['git','show','dbfff2dfbe:'+f]).split('\n')}
team=set()
for f in run(['git','ls-tree','-r','--name-only','a874948ac','--',P]).split():
    if f.endswith(('.java','.scala')) and '/nodes/' not in f: team|={norm(l) for l in run(['git','show','a874948ac:'+f]).split('\n')}
for f in fs:
    s=run(['git','show','edd573470:'+f])
    if not s: continue
    cl=comm(s); i=0
    while i<len(cl):
        j=i;k=0;runl=[]
        while j<len(cl) and cl[j][0]:
            if len(cl[j][1])>4 and cl[j][1] not in now and cl[j][1] in team: runl.append((j+1,cl[j][2]))
            j+=1
        code=[x for x in runl if re.search(r'[;{}]\s*$|\)\s*$',x[1]) and x[1].strip().startswith('//')]
        if len(code)>=2:
            print('##',f.replace(P,''),runl[0][0],'-',runl[-1][0],len(runl),'lines gone'); 
            for x in runl[:5]: print('     ',x[1].strip()[:150])
        i=max(j,i+1)
