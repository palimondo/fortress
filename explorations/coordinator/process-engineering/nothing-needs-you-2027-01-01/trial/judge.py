import json,random,subprocess,sys,os,concurrent.futures as f,time
import words as w, wide
model=sys.argv[1]; n=int(sys.argv[2]); random.seed(7); os.makedirs('empty',exist_ok=True)
c=[i for i in w.cases if w.cases[i][1]=='C']; rest=[i for i in w.msgs if i not in w.cases and len(w.msgs[i][1])>40]; hard=[i for i in rest if wide.wide(w.msgs[i][1])]
S={'clear':random.sample(c,n),'hard':random.sample(hard,n),'any':random.sample(rest,n)}; prompt=open('judge.txt').read()
def ask(a):
    g,i=a; t=time.time(); env=dict(os.environ,FORTRESS_HEADLESS='1')
    p=subprocess.run(['claude','-p','--model',model,'--effort','low','--tools','','--strict-mcp-config','--disable-slash-commands','--setting-sources','','--no-session-persistence','--system-prompt',prompt,'--output-format','json'],input='The message:\n\n'+w.msgs[i][1],capture_output=True,text=True,cwd='empty',env=env,timeout=90)
    try: d=json.loads(p.stdout); return g,i,d['result'].strip(),time.time()-t,d.get('total_cost_usd',0)
    except Exception as e: return g,i,'ERR '+p.stdout[:100]+p.stderr[:100],time.time()-t,0
t0=time.time()
with f.ThreadPoolExecutor(10) as x: R=list(x.map(ask,[(g,i) for g in S for i in S[g]]))
json.dump(R,open('judged-%s.json'%model,'w'))
for g in S:
    r=[x for x in R if x[0]==g]; print(model,g,'YES',sum(x[2].upper().startswith('YES') for x in r),'NO',sum(x[2].upper().startswith('NO') for x in r),'of',len(r))
ts=sorted(x[3] for x in R); print('seconds: median %.1f, 90th %.1f, max %.1f; all in %.0f s; $%.2f'%(ts[len(ts)//2],ts[int(len(ts)*.9)],ts[-1],time.time()-t0,sum(x[4] for x in R)))
