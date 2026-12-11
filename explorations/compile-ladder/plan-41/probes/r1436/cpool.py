# cpool.py <jar> <word>...: print the UTF8 constants of the jar's classes that hold every word
# A probe of R-1436 (plan-41/probes/r1436): the constants of a compiled jar that name a call's template.
import sys,struct,zipfile
def utf8s(b):
    out=[]; i=10; n=struct.unpack('>H',b[8:10])[0]; k=1
    while k<n:
        t=b[i]
        if t==1:
            l=struct.unpack('>H',b[i+1:i+3])[0]; out.append(b[i+3:i+3+l].decode('utf-8','replace')); i+=3+l
        elif t in (3,4): i+=5
        elif t in (5,6): i+=9; k+=1
        elif t in (7,8,16,19,20): i+=3
        elif t in (9,10,11,12,17,18): i+=5
        elif t==15: i+=4
        else: raise Exception('tag %d'%t)
        k+=1
    return out
z=zipfile.ZipFile(sys.argv[1]); words=sys.argv[2:]
for e in z.namelist():
    if e.endswith('.class'):
        for s in utf8s(z.read(e)):
            if all(w in s for w in words): print(e[:120], '::', s[:400])
