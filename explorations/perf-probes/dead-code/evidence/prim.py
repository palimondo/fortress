import re,subprocess,collections
def run(a): return subprocess.run(a,capture_output=True,text=True,errors='replace').stdout
def scan(c):
    P='ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/'
    names={}
    for f in run(['git','ls-tree','-r','--name-only',c,'--',P]).split():
        if not f.endswith('.java'): continue
        s=run(['git','show',c+':'+f]); b=f.split('/')[-1][:-5]
        s2=re.sub(r'/\*.*?\*/',' ',s,flags=re.S); s2=re.sub(r'//[^\n]*',' ',s2)
        for m in re.finditer(r'((?:public|private|protected|static|final|abstract)\s+)+class\s+(\w+)(?:<[^{]*?>)?\s+extends\s+([\w.]+)',s2):
            if 'abstract' in m.group(0): continue
            names[b+'$'+m.group(2) if m.group(2)!=b else b]=m.group(3)
    t=run(['git','grep','-h','-I','glue.prim',c,'--','*.fss','*.fsi'])
    bound=set(re.findall(r'glue\.prim\.([\w$]+)',t))
    return names,bound
nt,bt=scan('a874948ac'); nn,bn=scan('dbfff2dfbe')
print('team: classes',len(nt),'bound',len([x for x in nt if x in bt])); print('now: classes',len(nn),'bound',len([x for x in nn if x in bn]))
lost=[x for x in nn if x in nt and x in bt and x not in bn]
print('the team bound it, no library or test binds it now:',len(lost)); g=collections.defaultdict(list)
for x in lost: g[x.split('$')[0]].append(x.split('$')[-1])
for k in g: print('  ',k,len(g[k]),' '.join(sorted(g[k])))
never=[x for x in nn if x in nt and x not in bt and x not in bn and '$' in x]
print('unbound in the team tree too:',len(never)); g=collections.defaultdict(list)
for x in never: g[x.split('$')[0]].append(x.split('$')[-1])
for k in g: print('  ',k,len(g[k]),' '.join(sorted(g[k])))
rev=[x for x in nn if x not in nt and x not in bn and '$' in x]; print('the revival wrote, unbound:',rev)
