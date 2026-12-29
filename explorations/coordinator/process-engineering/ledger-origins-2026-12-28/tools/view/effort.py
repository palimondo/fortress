from base import *
import os
th=lambda b: 0 if B.index(b)<=B.index('26') else 1 if B.index(b)<=B.index('37b') else 2 if B.index(b)<=B.index('42c') else 3
R=REPO+'/explorations/compile-ladder/'
sk=json.load(open(HERE+'/sk.json')); fx=collections.Counter((o['rung'][0],o['rung'][1]) for o in sk if o['rung'] and o['k']=='fix' and o['code'])
rows_=[]
for r in RUNGS:
    p=R+r['slug']+'/SKEPTIC.md'
    if not os.path.exists(p): continue
    t=open(p).read(); q=R+r['slug']+'/REPORT.md'; rep=len(open(q).read().split()) if os.path.exists(q) else 0
    prog=len(set(re.findall(r'\b([A-Z]\w+)\.fss',t)))
    rows_.append((th(r['batch']),int(r['patch']),len(t.split()),prog,rep,int(r['java_scala_lines'])+int(r['fortress_lines']),fx[r['batch'],r['rung']],r['batch']))
med=lambda x: sorted(x)[len(x)//2] if x else None
for i in range(4):
    for p in (0,1):
        x=[a for a in rows_ if a[0]==i and a[1]==p]
        print(['11-26','27-37b','38-42c','42d-46'][i],'patched' if p else 'own','n',len(x),'median words of SKEPTIC.md',med([a[2] for a in x]),'mean programs named %.1f'%(sum(a[3] for a in x)/len(x)),'median REPORT words',med([a[4] for a in x]),'median lines',med([a[5] for a in x]),'fixes %.2f'%(sum(a[6] for a in x)/len(x)),'fixes per 100 programs %.1f'%(100*sum(a[6] for a in x)/sum(a[3] for a in x)))
# by size within period
for i in range(4):
    x=sorted((a for a in rows_ if a[0]==i),key=lambda a:a[5]); k=len(x)//3
    print(['11-26','27-37b','38-42c','42d-46'][i],[ (y[0][5],y[-1][5],len(y),round(sum(a[6] for a in y)/len(y),2)) for y in (x[:k],x[k:2*k],x[2*k:])])
# same size band across periods
for lo,hi in ((0,60),(61,150),(151,400),(401,1200),(1201,99999)):
    print('lines',lo,hi,[(len(y),round(sum(a[6] for a in y)/len(y),2) if y else None) for i in range(4) for y in [[a for a in rows_ if a[0]==i and lo<=a[5]<=hi]]])
for lo,hi in ((0,60),(61,150),(151,400),(401,1200),(1201,99999)):
    print('own work only, lines',lo,hi,[(len(y),round(sum(a[6] for a in y)/len(y),2) if y else None) for i in range(4) for y in [[a for a in rows_ if a[0]==i and not a[1] and lo<=a[5]<=hi]]])
