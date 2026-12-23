# classify.py: puts each second of an agent's time under one kind of work. A second inside a call goes to the longest open
# call; a second between calls, in which the model answers, goes to the call that follows. A wait goes to the job whose
# log it reads: the job is found by the command that wrote that log, else by the log's name. The kinds, checked by eye
# against the calls of the twelve rungs with a full patch, are good to a few minutes a rung.
import bisect, collections, os, re
from common import T
FN=re.compile(r'wait_for ?\(\) ?\{.*?\n\}|wait_for ?\(\) ?\{[^\n]*\}(?=\s*(\n|;|$|wait_for))',re.S)
def jobkind(t):
    tl=t
    if re.search(r'pdflatex|latexmk|fortress\.log|make[^\n]*spec|spec-?build|Specification/?\S* *&& *(ant|make)|ant [^\n]*spec\b',t): return 'spec'
    if re.search(r'testOnly',t) and not re.search(r'ant [^\n;|]*test(?!Only|Pattern)[A-Z]\w*',t): return 'tests'
    if re.search(r'byte-oracle|oracle\.sh|jarcmp|two-builds|class-diff',tl): return 'oracle'
    if re.search(r'checker-count|distance/|distance\.sh|checker-time|count-stage|smoke-tim',tl): return 'stage'
    if re.search(r'demos?[/.-]|run-demos|demo',tl) and not re.search(r'junit',tl): return 'suite'
    if re.search(r'suite-compiled|run-subset',tl): return 'suite7'
    if re.search(r'ant [^\n;|]*test(?!Only|Pattern)[A-Z]\w*',tl): return 'suite'
    if re.search(r'atomic',tl) and re.search(r'for |seq',tl) : return 'suite'
    if re.search(r'microgpt|MicroGpt|mg-run|run3\.sh|run-c4|run-c5|run-check|f58',tl): return 'gpt'
    if re.search(r'testOnly|junit\.sh|harness-one|old-fortress',tl): return 'tests'
    if re.search(r'ant [^\n;|]*(compileAll|compile\b|clean|jar)|ant compile',tl): return 'build'
    if re.search(r'fortress["\s]+(compile|link|run|walk|typecheck|\S+\.fss)|bin/fortress|\$F\b.*(compile|run)|ladder\.sh|probes?\.sh|r\.sh|javac?\b',tl): return 'tests'
    return None
def scriptkind(t):
    ks=[jobkind(l) for l in t.split('\n')]
    for k in('suite','suite7','oracle','stage','gpt','spec','tests','build'):
        if k in ks: return k
def namekind(n):
    n=n.lower()
    for k,p in (('oracle','oracle|jarcmp|bytes'),('stage','count|dist|stage|timing|checker'),('suite7','listed|step7|suite-comp|suite7|suite-one|suite-prel'),('suite','testfast|testsystem|testquick|quick|system|specdata|spec|onelib|testone|suite|atomic|demo|fast'),('gpt','gpt|c4|c5|apl|^mg'),('build','build|compileall|liborder|library|lib|comp'),('tests','test|junit|probe|base|post|red|green|walk|run|fam|hello')):
        if re.search(p,n): return k
    return None
SK=re.compile(r'skills/|facts-extract|SKILL\.md')
def analyse(d):
    calls=[c for c in d['calls']]
    logs={}; scripts={}
    res=[]
    for c in calls:
        txt=c[3] if c[2]=='Bash' else ''
        txt=FN.sub('',txt); txt=re.sub(r'/home/user/fortress[\w-]*','/T',txt)
        s=T(c[0]); e=T(c[1]) if c[1] else s
        # register scripts written by heredoc
        for m in re.finditer(r'cat ?>+ ?"?(\S+?\.sh)"? <<[ ]?[-\'"\\]*(\w+)[\'"]?[^\n]*\n(.*?)\n\2\b',txt,re.S):
            scripts[os.path.basename(m.group(1))]=scripts.get(os.path.basename(m.group(1)),'')+m.group(3)
        # register logs
        for m in re.finditer(r'>>?\s*"?\\?"?([^\s"\';&|)<>]+\.(?:txt|log|out))',txt):
            name=os.path.basename(m.group(1)); seg=txt[max(0,m.start()-1500):m.start()]
            seg=re.split(r'nohup|setsid|&\s*\n|\nstep |2>&1 *&',seg)[-1]
            k=jobkind(seg)
            if not k or k=='tests':
                for n in re.findall(r'([\w.-]+\.sh)',seg):
                    if n in scripts:
                        k=scriptkind(scripts[n]) or k
            if k and (name not in logs or 'EXIT' not in seg[-60:]): logs[name]=k
        for m in re.finditer(r'step \S*?([\w.-]+\.(?:txt|log)) ([^\n]+)',txt):
            k=jobkind(m.group(2)); 
            if k: logs[m.group(1)]=k
        cat=None; dur=e-s
        iswait=bool(re.search(r'wait_for\b|sleep [0-9]; ?n=|while \S* ?!|while ! ?grep|until |while kill -0|while pgrep|for i in \$\(seq[^\n]*(sleep|break)|tail --pid|\bsleep [0-9]{2,}',txt))
        if c[2]=='Bash' and iswait and dur>8:
            m=re.search(r'wait_for(?:_\w+)? +"?([^\s;"&|]+)',txt)
            names=[os.path.basename(m.group(1))] if m else []
            full=(m.group(1) if m else '')
            if re.search(r'/count/|/dist|/cc-',full): cat='stage'
            if re.search(r'spec[\w-]*\.txt$|/pdf|tex',os.path.basename(full)): cat='spec'
            names+= [os.path.basename(x) for x in re.findall(r'[\w./$\{\}-]+\.(?:txt|log|out)',txt)]
            if not cat:
              for n in names:
                if n in logs: cat=logs[n]; break
            if not cat:
                for n in names[:3]:
                    if re.search(r'count|dist',n): cat='stage'; break
            if not cat:
                cat=jobkind(txt)
            if not cat:
                for n in names:
                    cat=namekind(n)
                    if cat: break
            cat=cat or 'tests'
            if re.search(r'free -g \| *awk[^\n]*(-ge|-lt)|-lt [0-9]+ \][^\n]*free|free -g[^\n]*\) *-lt',txt) and re.search('sleep',txt): cat='memory'
        elif c[2]=='Bash' and dur>15:
            cat=jobkind(txt) or 'tests'
        if not cat:
            if c[2]=='StructuredOutput': cat='report'
            elif c[2]=='Skill': cat='skills'
            elif c[2] in('Edit','Write','NotebookEdit'):
                p=c[3][:400]
                cat='report' if re.search(r'REPORT|record\.md|SKEPTIC|explorations/(?!run-c|apl)',p) else 'edit'
            elif c[2]=='Read' : cat='skills' if SK.search(c[3]) else 'reading'
            elif c[2]=='Bash':
                if re.search(r'git apply',txt): cat='apply'
                elif re.search(r'seed-worktree|worktree add',txt): cat='setup'
                elif re.search(r'nohup|setsid',txt) or c[4]: cat=jobkind(txt) or 'tests'
                elif re.search(r'(cat|tee) ?>+ ?"?\S*(REPORT|record|SKEPTIC)|REPORT\.md.*(write|sed -i)|record\.md|SKEPTIC\.md|ledger\.py',txt): cat='report'
                elif re.search(r'sed -i|write_text|open\([^)]*,\s*[\'"]w|cat > |tee ',txt): cat='report' if re.search(r'REPORT|record|SKEPTIC',txt) and not re.search(r'ProjectFortress|Library/',txt) else 'edit'
                elif SK.search(txt): cat='skills'
                elif re.search(r'git (commit|push|add)',txt): cat='report'
                elif dur>4 and jobkind(txt) in('tests','build'): cat=jobkind(txt)
                else: cat='reading'
            else: cat='other'
        res.append([s,e,cat,iswait])
    # sweep
    first,last=T(d['first']),T(d['last'])
    pts=sorted({first,last}|{x for r in res for x in r[:2]})
    tool=collections.Counter(); model=collections.Counter()
    starts=[r[0] for r in res]
    big=0
    for a,b in zip(pts,pts[1:]):
        op=[r for r in res if r[0]<=a and r[1]>=b and r[1]>r[0]]
        if op:
            r=max(op,key=lambda r:r[1]-r[0]); tool[r[2]]+=b-a
        else:
            i=bisect.bisect_left(starts,b); cat=res[i][2] if i<len(res) else 'report'
            if b-a>150: big+=b-a
            model[cat]+=b-a
    return d,tool,model,big
