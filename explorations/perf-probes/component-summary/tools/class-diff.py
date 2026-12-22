"""class-diff.py A.jar B.jar: disassembles each class that differs between two jars and counts the lines that differ, by their form (constants and numbers left out)."""
import sys,re,subprocess,zipfile,collections
a,b=sys.argv[1:3]
za,zb=zipfile.ZipFile(a),zipfile.ZipFile(b)
import os,tempfile
tally=collections.Counter(); n=0
def dis(z,name):
    d=tempfile.mkdtemp(dir=os.environ.get('TMPDIR')); p=os.path.join(d,'X.class'); open(p,'wb').write(z.read(name))
    o=subprocess.run(['javap','-p','-c',p],capture_output=True,text=True).stdout.splitlines()
    out=[]
    for l in o:
        l=re.sub(r'^\s*\d+: ','',l); l=re.sub(r'#\d+(, +\d+)?','#',l); l=re.sub(r'(if\w+|goto)\s+\d+',r'\1',l); out.append(l.strip())
    return out
import difflib
for name in za.namelist():
    if name.endswith('.class') and za.read(name)!=zb.read(name):
        n+=1
        for l in difflib.unified_diff(dis(za,name),dis(zb,name),lineterm='',n=0):
            if l[:3] in('---','+++') or l.startswith('@@'): continue
            l=re.sub(r'%\d+','%N',l); l=re.sub(r'(iconst_|bipush +|sipush +|ldc2?_?w? +|lconst_|dconst_).*',r'\1K',l); l=re.sub(r'\s+',' ',l)
            tally[l[:150]]+=1
print(n,'classes differ')
for k,v in tally.most_common(400): print(v,k)
