#!/usr/bin/env python3
"""Counts, for each api and the component that exports it, the methods of the api's traits and
objects that the api declares (a) without `abstract` and the component declares without a body,
(b) with `abstract` and the component restates without a body.  Heuristic line scanner, not a parser.
usage: bodiless-export-636-count.py ROOT OUT.json [OUT.tsv]
ROOT holds a tree's .fsi and .fss files, made by: mkdir ROOT; git archive REV | tar -x -C ROOT --wildcards '*.fsi' '*.fss'
(explorations/, research/ and .claude/ under ROOT are skipped).  Class A: api member not abstract, component's
member without a body.  Class B: api member abstract, component's member without a body.  A component member
written `abstract` is counted by its own column.  Written for review-queue item 636; a heuristic line scanner,
checked by reading samples, not a Fortress parser."""
import os, re, sys, json, collections

MODS = {'abstract','private','hidden','settable','test','var','static','value','io','atomic','wrapped','transient','getter','setter'}
OPEN = {'do','if','case','typecase','try','label','object','trait'}  # object/trait only mid-line (expressions)

def strip(text):
    out=[];i=0;n=len(text)
    while i<n:
        c=text[i]
        if text.startswith('(*)',i):
            j=text.find('\n',i); j=n if j<0 else j
            i=j; continue
        if text.startswith('(*',i):
            d=1;i+=2
            while i<n and d>0:
                if text.startswith('(*)',i):   # line comment inside comment: skip to eol
                    j=text.find('\n',i); i=n if j<0 else j; continue
                if text.startswith('(*',i): d+=1;i+=2
                elif text.startswith('*)',i): d-=1;i+=2
                else:
                    if text[i]=='\n': out.append('\n')
                    i+=1
            continue
        if c=='"':
            out.append('""');i+=1
            while i<n and text[i]!='"':
                if text[i]=='\\': i+=1
                if i<n and text[i]=='\n': out.append('\n')
                i+=1
            i+=1; continue
        if c=="'" and i+2<n and text[i+2]=="'" :
            out.append("'x'"); i+=3; continue
        out.append(c);i+=1
    return ''.join(out)

TOK=re.compile(r"[A-Za-z_][\w']*|[^\sA-Za-z_]")
def toks(line): return TOK.findall(line)

def bal(s):
    b=0
    for ch in s:
        if ch in '([{': b+=1
        elif ch in ')]}': b-=1
    return b

def has_body(stmt):
    """true if a body `=` stands at bracket depth 0 after the name part"""
    s=stmt
    # blank operator names: opr followed by the operator token up to '(' or ' (' 
    s=re.sub(r"\bopr\b\s*(\[[^\]]*\]\s*:?=?|[^\s(\[A-Za-z]+|juxtaposition|BIG\s*[^\s(]+|[A-Za-z]+)\s*(?=\()", "opr X", s)
    d=0
    for i,ch in enumerate(s):
        if ch in '([{': d+=1
        elif ch in ')]}': d-=1
        elif ch=='=' and d==0:
            prev=s[i-1] if i>0 else ' '; nxt=s[i+1] if i+1<len(s) else ' '
            if prev in '<>=!/\\:~|+-*^&' or nxt in '=>': continue
            return True
    return False

def parse_file(path):
    text=strip(open(path,encoding='utf-8',errors='replace').read())
    lines=text.split('\n')
    containers=[]  # dict(name,kind,header,members=[])
    stack=[]  # 'T' for type body (ref to container), 'X' other
    cur=None; buf=[]; bstart=[0]; xdepth=0; hdr=None
    i=0
    def finish_stmt():
        nonlocal buf
        st=' '.join(buf).strip(); buf=[]
        if st and cur is not None: cur['stmts'].append((st,bstart[0]))
    while i<len(lines):
        raw=lines[i]; i+=1
        line=raw.strip()
        if not line: continue
        tk=toks(line)
        # header continuation
        if hdr is not None:
            if bal(hdr['text'])>0 or re.match(r'(extends|comprises|excludes|where|throws)\b',line) or hdr['text'].rstrip().endswith(('extends','comprises','excludes',',')):
                hdr['text']+=' '+line
                # one-line end
                if re.search(r'(^|\s)end(\s|$)',line) and bal(hdr['text'])==0 and hdr['text'].split()[-1]=='end' :
                    hdr['text']=re.sub(r'\bend\s*\w*\s*$','',hdr['text']); hdr=None; cur=stack.pop()[1] if False else cur
                    # a one-line `trait T end`: close
                    if stack and stack[-1][0]=='T' and stack[-1][1] is cur: stack.pop(); cur=stack[-1][1] if stack and stack[-1][0]=='T' else None
                continue
            hdr=None
        # type opener at statement start (no open statement)
        if not buf and xdepth==0 and (cur is None or True):
            m=re.match(r"((?:(?:value|private|test|abstract|hidden)\s+)*)(trait|object)\s+([A-Za-z_][\w'.]*)(.*)$",line)
            if m and not (cur is not None and False):
                kind=m.group(2); name=m.group(3)
                c={'name':name,'kind':kind,'value':'value' in m.group(1),'header':m.group(0),'stmts':[]}
                containers.append(c)
                stack.append(('T',c)); cur=c
                hdr=c_h={'text':m.group(0)}
                c['hdr']=hdr
                # one-line close?
                if re.search(r'\bend\b\s*[\w.]*\s*$',line) and bal(m.group(0))==0:
                    hdr=None; stack.pop(); cur=stack[-1][1] if stack and stack[-1][0]=='T' else None
                continue
        # end of a type body
        if cur is not None and xdepth==0 and not buf and tk and tk[0]=='end':
            stack.pop(); cur=stack[-1][1] if stack and stack[-1][0]=='T' else None
            continue
        if cur is None:
            continue
        # accumulate member statement
        if not buf: bstart[0]=i
        buf.append(line)
        for t in tk:
            if t in ('do','if','case','typecase','try','label'): xdepth+=1
            elif t in ('object',): xdepth+=1
            elif t=='end': xdepth=max(0,xdepth-1)
        st=' '.join(buf)
        nxt=''
        j=i
        while j<len(lines) and not lines[j].strip(): j+=1
        if j<len(lines): nxt=lines[j].strip()
        cont = bal(st)!=0 or xdepth>0 or re.search(r'(=|,|->|:|\bthen|\belse|\bof|\bdo)\s*$',st) \
               or re.match(r'(=[^=>]|where\b|throws\b|requires\b|ensures\b|provided\b)',nxt)
        if not cont: finish_stmt()
    return containers

def classify(stmt):
    toks_=stmt.split()
    mods=set(); k=0
    while k<len(toks_) and toks_[k] in ('abstract','private','hidden','test','static','io','atomic'):
        mods.add(toks_[k]); k+=1
    rest=' '.join(toks_[k:])
    m=re.match(r"(getter|setter)\s+([^\s(\[]+)\s*(.*)",rest)
    if m:
        kind=m.group(1); name=m.group(2); tail=m.group(3)
    elif rest.startswith('opr'):
        kind='opr'; name='opr'; tail=rest[3:]
        m2=re.match(r"\s*(.*?)\s*\(",tail) 
        name='opr '+(m2.group(1) if m2 else tail.split()[0] if tail.split() else '')
    else:
        m3=re.match(r"([A-Za-z_][\w']*)\s*(\[\\.*?\\\])?\s*\(",rest)
        if not m3: return None
        kind='fn'; name=m3.group(1); tail=rest[m3.start(0)+len(m3.group(1)):]
    # arity: count top-level commas in first paren group
    ar=None
    p=tail.find('(')
    if p>=0:
        d=0;c=0;empty=True
        for ch in tail[p:]:
            if ch in '([{': d+=1
            elif ch in ')]}':
                d-=1
                if d==0: break
            elif ch==',' and d==1: c+=1
            elif d>=1 and not ch.isspace() and not (ch=='(' and d==1): empty=False
        ar=0 if empty else c+1
    hdrtxt=re.sub(r'\s+','',tail)
    # header key: strip body
    body=has_body(rest)
    key=hdrtxt.split('=')[0] if body else hdrtxt
    return dict(kind=kind,name=name,arity=ar,mods=mods,body=body,key=key,text=rest)

def comprises_of(header):
    m=re.search(r'\bcomprises\s*\{',header)
    if not m: return None
    i=m.end(); d=1; cur=''; out=[]
    while i<len(header) and d>0:
        ch=header[i]
        if ch in '{([': d+=1
        elif ch in '})]': d-=1
        if d==0: break
        if ch==',' and d==1: out.append(cur); cur=''
        else: cur+=ch
        i+=1
    out.append(cur)
    res=[]
    for x in out:
        x=x.strip()
        x=re.sub(r'\[\\.*?\\\]','',x).strip()
        if x: res.append(x)
    return res

def load(root):
    apis={}; comps={}
    for dp,_,fs in os.walk(root):
        if dp.startswith(os.path.join(root,'explorations')) or dp.startswith(os.path.join(root,'research')) or dp.startswith(os.path.join(root,'.claude')): continue
        for f in fs:
            p=os.path.join(dp,f)
            if f.endswith('.fsi'): apis.setdefault(f[:-4],[]).append(p)
            elif f.endswith('.fss'): comps[p]=None
    return apis,comps

def exports_of(path):
    t=strip(open(path,encoding='utf-8',errors='replace').read())
    m=re.search(r'^\s*component\s+[\w.]+(.*?)(?=\n\s*(?:import|export)\b|\n\s*[a-z]\w*\s*\(|\n)',t,re.S|re.M)
    ex=[]
    for mm in re.finditer(r'^\s*export\s+(\{[^}]*\}|[\w.]+(?:\s*,\s*[\w.]+)*)',t,re.M):
        g=mm.group(1).strip('{} \n')
        ex+= [x.strip() for x in g.split(',') if x.strip()]
    return ex

def main(root):
    apis,comps=load(root)
    res=[]; npairs=0; nconts=0
    cache={}
    def members(path):
        if path in cache: return cache[path]
        cs=parse_file(path); d={}
        for c in cs:
            ms=[]
            for st,ln in c['stmts']:
                cl=classify(st)
                if cl: cl['line']=ln; ms.append(cl)
            c['members']=ms
            d.setdefault(c['name'],[]).append(c)
        cache[path]=d; return d
    for cp in sorted(comps):
        try: ex=exports_of(cp)
        except Exception as e: continue
        for a in ex:
            cands=apis.get(a,[])
            if not cands: continue
            ap=[x for x in cands if os.path.dirname(x)==os.path.dirname(cp)] or cands
            ap=sorted(ap)[0]
            npairs+=1
            am=members(ap); cm=members(cp)
            for cname,alist in am.items():
                if cname not in cm: continue
                ac=alist[0]; cc=cm[cname][0]
                nconts+=1
                comp_clause=comprises_of(ac['header'])
                if comp_clause is not None and '...' in comp_clause:
                    comp_clause=comprises_of(cc.get('hdr',{}).get('text','')) or comprises_of(cc['header'])
                if comp_clause is None: comp_clause=comprises_of(cc.get('hdr',{}).get('text','')) or comprises_of(cc['header'])
                for mem in ac['members']:
                    if mem['kind'] not in('fn','opr','getter','setter'): continue
                    # find in component
                    cands=[m for m in cc['members'] if m['kind']==mem['kind'] and m['name']==mem['name'] and 'private' not in m['mods']]
                    ex_=[m for m in cands if m['key']==mem['key']]
                    if not ex_: ex_=[m for m in cands if m['arity']==mem['arity']]
                    if not ex_: continue
                    cm_=ex_[0]
                    if cm_['body']: continue
                    api_abs='abstract' in mem['mods']
                    # comprises: do all listed types define it with a body?
                    def defined(tn,seen=()):
                        if tn in seen or tn not in cm: return None
                        t=cm[tn][0]
                        ms=[m for m in t['members'] if m['kind']==mem['kind'] and m['name']==mem['name'] and m['arity']==mem['arity']]
                        if any(m['body'] for m in ms): return True
                        cl=comprises_of(t['header'])
                        if cl:
                            r=[defined(x,seen+(tn,)) for x in cl]
                            if all(x is True for x in r): return True
                            if any(x is None for x in r): return None
                        return False
                    cdef=None
                    if comp_clause and not api_abs:
                        r=[defined(x) for x in comp_clause]
                        cdef = 'all' if all(x is True for x in r) else ('unknown' if any(x is None for x in r) else 'not-all')
                    res.append(dict(api=os.path.relpath(ap,root),comp=os.path.relpath(cp,root),container=cname,kind=cc['kind'],
                        member=mem['text'][:70],api_line=mem['line'],comp_line=cm_['line'],api_abstract=api_abs,comp_abstract_kw='abstract' in cm_['mods'],
                        comprises=bool(comp_clause),comprises_defined=cdef))
    return res,npairs,nconts

if __name__=='__main__':
    root=sys.argv[1]
    res,npairs,nconts=main(root)
    json.dump(res,open(sys.argv[2],'w'),indent=0)
    if len(sys.argv)>3:
        with open(sys.argv[3],'w') as f:
            f.write('class\tapi:line\tcomponent:line\tcontainer\tmember\tcomp_writes_abstract\tcomprises\tlisted_types_define\n')
            for r in sorted(res,key=lambda r:(r['api_abstract'],r['comp'],r['api_line'])):
                f.write('%s\t%s:%d\t%s:%d\t%s\t%s\t%s\t%s\t%s\n'%('B' if r['api_abstract'] else 'A',r['api'],r['api_line'],r['comp'],r['comp_line'],r['container'],r['member'],r['comp_abstract_kw'],r['comprises'],r['comprises_defined'] or ''))
    A=[r for r in res if not r['api_abstract']]; B=[r for r in res if r['api_abstract']]
    print('api/component pairs',npairs,'containers matched',nconts)
    print('A: api not abstract, comp bodiless:',len(A),' files',len({r['comp'] for r in A}),'comp writes abstract kw',sum(r['comp_abstract_kw'] for r in A),'with comprises',sum(r['comprises'] for r in A), 'comprises all-define',sum(r['comprises_defined']=='all' for r in A))
    print('B: api abstract, comp bodiless:',len(B),' files',len({r['comp'] for r in B}),'comp writes abstract kw',sum(r['comp_abstract_kw'] for r in B))
