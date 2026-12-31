"""sessions.py: asks one model one thing, in a session of its own without tools, for many things at once.

A worker that only reads what a script can hand to it needs no tool. Such a session costs about 4K tokens before its text, an
agent with tools 66K to 77K. It sees nothing but what it is given: no file, no CLAUDE.md, no skill, no hook.

    S = Sessions(OUT)                       OUT: the run's folder, outside the repository
    answers = S.ask([Job(label, (model, effort), prompt, check), ...])      in the order of the jobs; None where one was lost

check(text) gives (value, faults). With faults, the session is asked once more, in the same session. What is done stands in
OUT/sessions/<label>.json, so a run that was stopped goes on where it stood; a job whose prompt has changed is asked anew.
Every call is a line of OUT/log.tsv. "python3 -I sessions.py OUT" prints the tokens by step, a step being a label up to its ":".
"""
import collections,concurrent.futures,datetime,hashlib,json,os,re,signal,subprocess,sys,threading,time,uuid
Job=collections.namedtuple('Job','label role prompt check')
COLUMNS=('time','label','model','effort','session','new','cached','output','seconds','state','dollars')
def object_in(text):
    """The JSON object or list of an answer, also inside a fence or between a few words."""
    m=re.search(r'[{\[]',text)
    if not m: raise ValueError('the answer holds no JSON')
    try: return json.loads(text[m.start():text.rfind({'{':'}','[':']'}[m[0]])+1])
    except ValueError as e: raise ValueError('the JSON does not parse: %s'%e)
def as_json(check):
    """A check of a parsed answer, from one of its text."""
    def of(text):
        try: d=object_in(text)
        except ValueError as e: return None,[str(e)]
        return check(d)
    return of
class Sessions:
    def __init__(self,out,lanes=8,claude='claude',patience=60):
        self.out,self.lanes,self.claude,self.patience=os.path.abspath(out),lanes,claude,patience; self.lock=threading.Lock(); self.running=set(); self.paid={}; self.lost=0; self.stopped=False
        for d in ('sessions','empty'): os.makedirs(self.out+'/'+d,exist_ok=True)
        if threading.current_thread() is threading.main_thread():
            for s in (signal.SIGTERM,signal.SIGINT): signal.signal(s,self.stop)
    def stop(self,*_):
        self.stopped=True
        for p in list(self.running): p.terminate()
        sys.exit('stopped; the same command goes on from here')
    def call(self,label,role,text,session,again=False):
        """One turn of a session: its text, and whether it came."""
        began=time.time(); env={k:v for k,v in os.environ.items() if k not in ('CLAUDE_CODE_SESSION_ID','CLAUDE_EFFORT')}; env.update(FORTRESS_HEADLESS='1',CLAUDE_CODE_MAX_OUTPUT_TOKENS='128000')
        p=subprocess.Popen([self.claude,'-p','--tools','','--strict-mcp-config','--disable-slash-commands','--output-format','json','--model',role[0],'--effort',role[1],'--resume' if again else '--session-id',session],
            stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,cwd=self.out+'/empty',env=env)
        self.running.add(p)
        try: said,err=p.communicate(text)
        finally: self.running.discard(p)
        try: r=json.loads(said); r=r[-1] if isinstance(r,list) else r
        except ValueError: r={'is_error':True,'result':(said+err)[-500:]}
        u=r.get('usage') or {}; good=not r.get('is_error') and p.returncode==0 and bool(str(r.get('result') or '').strip()); row=(datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),label,role[0],role[1],session,
            (u.get('input_tokens') or 0)+(u.get('cache_creation_input_tokens') or 0),u.get('cache_read_input_tokens') or 0,u.get('output_tokens') or 0,round(time.time()-began),'asked again' if again and good else 'answered' if good else 'failed: '+' '.join(str(r.get('result') or err)[:160].split()),round((r.get('total_cost_usd') or 0)-self.paid.get(session,0),4)); self.paid[session]=r.get('total_cost_usd') or 0          # a second call tells the sum of both
        with self.lock:
            with open(self.out+'/log.tsv','a') as f: f.write('\t'.join(map(str,row))+'\n')
        return str(r.get('result') or ''),good
    def one(self,job):
        path='%s/sessions/%s.json'%(self.out,re.sub(r'[^\w.+-]','_',job.label)); key=hashlib.sha1(('%s %s\n'%job.role+job.prompt).encode()).hexdigest()
        if os.path.exists(path):
            old=json.load(open(path))
            if old['key']==key and old['state']=='done': return job.check(old['text'])[0]
        if self.stopped or self.lost>=3: return None
        text,good,session='',False,''
        for n in range(2):          # a call that fails is made once more, after a pause, in a new session
            if n: time.sleep(self.patience)
            session=str(uuid.uuid4()); text,good=self.call(job.label,job.role,job.prompt,session)
            if good or self.stopped: break
        self.lost=0 if good else self.lost+1
        if not good: print('%s: no answer. %s'%(job.label,text[:200]),file=sys.stderr); return None
        value,faults=job.check(text)
        if faults:
            text2,good=self.call(job.label,job.role,'A script refused your answer:\n%s\n\nGive the whole answer again, corrected, in the same form and with nothing around it.'%'\n'.join(faults[:25]),session,True)
            if good:
                value2,faults2=job.check(text2)
                if len(faults2)<=len(faults): text,value,faults=text2,value2,faults2
        state={'label':job.label,'key':key,'model':job.role[0],'effort':job.role[1],'session':session,'state':'faulty' if faults else 'done','faults':faults,'text':text}
        with open(path+'.tmp','w') as f: json.dump(state,f,ensure_ascii=False)
        os.replace(path+'.tmp',path); print('%s: %s'%(job.label,'; '.join(faults[:3]) if faults else 'done'),file=sys.stderr)
        return None if faults else value
    def ask(self,jobs,row=None):
        """row(job): jobs with the same value go one after the other. Two efforts of one model that get the same text do so, and the
        second reads the text from the cache."""
        rows=collections.OrderedDict()
        for n,j in enumerate(jobs): rows.setdefault(row(j) if row else n,[]).append(n)
        with concurrent.futures.ThreadPoolExecutor(self.lanes) as pool: got=dict(x for g in pool.map(lambda L:[(n,self.one(jobs[n])) for n in L],rows.values()) for x in g)
        got=[got[n] for n in range(len(jobs))]
        if self.lost>=3: print('three sessions in a row gave no answer, so no new one was started; the same command goes on from here',file=sys.stderr)
        return got
def spent(out):
    T=collections.OrderedDict()
    for l in open(out+'/log.tsv'):
        r=dict(zip(COLUMNS,l.rstrip('\n').split('\t'))); t=T.setdefault((r['label'].split(':')[0],r['model'],r['effort']),collections.Counter()); t.update(calls=1,again=r['state']=='asked again',failed=r['state'].startswith('failed'),new=int(r['new']),cached=int(r['cached']),output=int(r['output']),cents=round(100*float(r.get('dollars') or 0),2))
    for (step,m,e),t in list(T.items())+[(('all','',''),sum(T.values(),collections.Counter()))]: print('%-12s %-7s %-7s %4d calls, %d of them asked again, %d failed; %9d new, %8d output, together %9d; %d from the cache; $%.2f'%(step,m,e,t['calls'],t['again'],t['failed'],t['new'],t['output'],t['new']+t['output'],t['cached'],t['cents']/100))
if __name__=='__main__': spent(sys.argv[1]) if len(sys.argv)==2 else print(__doc__)
