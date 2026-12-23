#!/usr/bin/env python3
"""Writes the inventory's two readable forms from its data: REPORT.md beside this file, and the page for the curator.

  render.py report        REPORT.md, times in UTC
  render.py page FILE     the page's source, times in the curator's time, UTC and one hour

Run `inventory.py check` first. The page is published from FILE by its URL, which REPORT.md names."""
import html,re,subprocess,sys
from inventory import D,ROOT,THEMES,WAITS,N,P,T,W,third,topic
PAGE='https://claude.ai/artifact/6sPixpRjnnXVUCEW9fgx3k'
GH='https://github.com/palimondo/fortress/'; C='explorations/coordinator/'
HEAD=subprocess.run(['git','-C',ROOT,'rev-parse','--short=10','origin/main'],capture_output=True,text=True).stdout.strip()
QUEUE=open(f'{ROOT}/{C}review-queue.md',encoding='utf-8').read().split('\n')
PAGES={'checker':'https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm','drafts':'https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr','frepo':'https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P'}
def item(n):
    i=next((i for i,l in enumerate(QUEUE,1) if l.startswith(f'{n}. **')),None)
    j=next((j for j in range(i,len(QUEUE)) if not QUEUE[j].strip() and re.match(r'(\d+\.|#)',(QUEUE[j+1:]+[''])[0])),i) if i else None
    return f'{GH}blob/{HEAD}/{C}review-queue.md?plain=1#L{i}-L{j}' if i else f'{GH}blob/main/{C}review-queue.md'
def url(x):
    k,_,r=x.partition(':')
    if k=='br': b,_,p=r.partition(':'); return f'{GH}blob/{b}/{p}'
    if k=='page': return PAGES[r]
    if k=='q': return item(r)
    if k=='c': return f'{GH}commit/{r}'
    return f"{GH}{'tree' if x.endswith('/') else 'blob'}/main/{x.rstrip('/')}"
STUDY='explorations/reviews/workflow-redesign-2026-12-23/REPORT.md'
WHERE=[(r'[Bb]oot note','The boot note',C+'BOOT.md'),(r'[Hh]eld list','The held list',C+'HELD.md'),(r'PLAN','The plan',C+'PLAN.md'),(r'[Tt]he study(?=, (?:section|constraint))','The study of the workflow',STUDY),
 (r'[Nn]otes for batch 44','The notes for batch 44',C+'CLIMB-BATCH-44-notes.md'),(r'[Ll]edger','The gap ledger','explorations/fortress-gap-ledger.md'),(r'P-\d+|principle','The decisions',C+'POSITIONS.md'),(r'[Cc]oordinator skill',"The coordinator's skill",'.claude/skills/coordinator/SKILL.md'),
 (r'page of skill drafts|two pages','The page of skill drafts','page:drafts'),(r'^The page;','The page','page:checker')]
def linked(w,link):                                  # the place where a point is written, each file and item a link
    if re.search(r'items? \d',w): w=re.sub(r'(?<=item |tems )\d+|(?<=and )\d+(?!,)',lambda m:link(m[0],item(m[0])),w)
    for r,a,b in WHERE: w=re.sub(r,lambda m:link(m[0],url(b)),w,count=1)
    return w
OPEN=[p for p in P if p['kind']=='open']
pick=lambda **k: sorted((p for p in OPEN if all(p[a] in (b if isinstance(b,tuple) else (b,)) for a,b in k.items())),key=lambda p:not p.get('first'))
GROUPS=[('nowhere','Found in no plan and no list',"The coordinator's record doesn't hold these. Each says what is missing.",pick(state='nowhere')),
 ('unheard','{C} have not heard it, or heard something else','What the coordinator owes {c}. Most of it came in on 23 December.',pick(state='unheard')),
 ('yours','What waits for {c}','All of it is written down. The first four hold up the most later work.',pick(waits='curator',state='written')),
 ('talk','For the talk on the workflow','',pick(waits='workflow-talk')),
 ('talks','For the talks on the tools and on the process','{C} asked to talk first. Nothing is built.',pick(waits=('tooling-talk','process-talk'),state='written')),
 ('now','At work now','',pick(waits='worker')),
 ('coordinator','What waits for the coordinator','Work that needs no answer from {c}. It is on the lists.',pick(waits='coordinator',state='written')),
 ('event','What waits for an event','Nobody has to do anything now.',pick(waits='event'))]
LABEL={'asked':'{C} asked','ordered':'{C} ordered','decided':'{C} decided','corrected':'{C} corrected','idea':'{Cs} idea','worry':'{Cs} worry','put to the curator':'The coordinator put to {c}','promised':'The coordinator promised','found':'Found','taken back':'The coordinator took back','happened':'Happened'}
days=lambda t: f"{int(t[3:5])} December"
SHORT=[f"{len(T)} topics, {sum(p['kind']!='open' for p in P)} points in time and {len(OPEN)} open ones, joined from the 663 points that nine Sonnet readers took from the chat."]
def report():
    o=['<!-- The inventory of the conversation between the curator and the coordinator from climb batch 42\'s run 2 (2026-12-19, 16:37 UTC) to 2026-12-23, 13:37 UTC: what is open and by whom it waits on, what stood in no plan and no list, what a redesign of the batch workflow must meet in the curator\'s words, and 45 topics in six themes, each with its timeline, decisions, corrections, probes and reports. Each open point was checked against the repository. Written by render.py from the data beside it; inventory.py answers questions from the same data. -->','',
    '# What was worked on since batch 42, and what is open','',f'The page for the curator: {PAGE}','','Times are UTC. '+SHORT[0]+' `inventory.py` prints one topic, a day, a worker or a search.','','## The overview','']
    for k,h,d,q in GROUPS:
        o+=[f'**{third(h)}**','']+[f"- {third(p['title'])}"+(f" (waits for {WAITS[p['waits']]})" if k=='nowhere' else '')+f" → [{third(topic[p['topic']]['title'])}](#{p['topic']})" for p in q]+['']
    o+=['## What a new batch workflow must meet, in the curator\'s words','','The study: '+url(STUDY)+'. What it lacks comes first.','']
    for n in sorted(N,key=lambda n:n['study'].startswith('yes')): o.append(f"- **{third(n['need'])}** \"{n['words']}\" ({n['t']}). In the study: {n['study']}.")
    o+=['','## The topics','']
    for th,name in THEMES.items():
        o+=[f'### {name}','']
        for t in (t for t in T if t['theme']==th):
            q=[p for p in P if p['topic']==t['id']]; o+=[f'<a id="{t["id"]}"></a>','',f"#### {third(t['title'])}",'',third(t['state']),'']
            for p in q:
                if p['kind']=='open': o.append(f"- **Open, waits for {WAITS[p['waits']]}: {third(p['title'])}** {third(p['text'])} Where: {linked(third(p['written']),lambda a,u:f'[{a}]({u})')}.")
            o+=['']+[f"- {p['t']} {third(LABEL[p['kind']])}: {third(p['text'])}"+(f" \"{p['words']}\"" if p['words'] else '') for p in q if p['kind']!='open']+['']
            if t['links']: o+=['Reports: '+'; '.join(f'[{third(a)}]({url(b)})' for a,b in t['links'])+'.','']
            w=[x for x in W if x['topic']==t['id']]
            if w: o+=['Workers: '+'; '.join(f"{x['task']} (`{x['id'][:10]}`, {x['start']}"+''.join(f", [{c}]({url('c:'+c)})" for c in x['commits'][-2:])+')' for x in w)+'.','']
    o+=['## How it was made','','- Nine Sonnet readers each took one part of the visible chat. One Opus worker joined their points, read every message of the curator\'s itself, and checked each open point against git, PLAN, the review queue, the held list, the boot note, the decisions, the facts, the ledger, the skills and the reports.',
    '- The script that prepared the chat marked 86 of the coordinator\'s messages as folded, that is, out of the curator\'s sight. For 42 of them that is wrong: they were the last text of their turn. Only status lines were folded. The readers\' remarks on it are taken out of the data.',
    '- "Found in no plan and no list" means that a search of those files by the subject\'s words found nothing. A line in other words can have been missed.',
    '- What the curator read cannot be seen in the transcript. "Not heard" means that no message told it, or that the message came after 09:45 UTC on 2026-12-23, when the curator was soon away.']
    open(f'{D}/REPORT.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
# ---- the page
def you(s):
    s=re.sub(r'\b([01]\d|2[0-3]):([0-5]\d)\b',lambda m:f'{(int(m[1])+1)%24:02d}:{m[2]}',s)
    for a,b in (('{cy}','yours'),('{cs}','your'),('{Cs}','Your'),('{c}','you'),('{C}','You')): s=s.replace(a,b)
    return s
def h(s,quote=False):
    s=html.escape(s if quote else you(s),quote=False).replace("'",'’'); s=re.sub(r'\*(\w[^*]*)\*',r'\1',s)
    return re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
def local(t):
    d,hm=t.split(); d=int(d[3:]); H=int(hm[:2])+1
    return d+H//24,f'{H%24:02d}:{hm[3:]}'
A=lambda x,label: f'<a href="{html.escape(url(x) if not x.startswith("http") else x)}">{h(label)}</a>'
def it(p,opened=False,quotes=()):
    q=''.join(f'<blockquote><p>“{h(n["words"],1)}”</p></blockquote>' for n in quotes)
    return f'<details class="it"{" open" if opened else ""}><summary><span class="ti">{h(p["title"])}</span></summary><div class="say"><p>{h(p["text"])}</p>{q}</div><a class="jump" href="#{p["topic"]}">Topic: {h(topic[p["topic"]]["title"])}</a></details>'
TAG=[('curator','waits for you','y'),('workflow-talk','for the workflow talk',''),('tooling-talk','for a talk',''),('process-talk','for a talk',''),('worker','at work',''),('coordinator','waits for the coordinator',''),('event','waits for an event','')]
def card(t):
    q=[p for p in P if p['topic']==t['id']]; op=[p for p in q if p['kind']=='open']; tl=[p for p in q if p['kind']!='open']
    tag=next(((b,c) for a,b,c in TAG if any(p['waits']==a for p in op)),('settled','z'))
    b=''
    if op: b+='<h4>Still open</h4><ul>'+''.join(f'<li><strong>{h(p["title"])}{"" if p["title"].endswith("?") else "."}</strong> {h(p["text"])}</li>' for p in op)+'</ul>'
    b+='<h4>How it went</h4>'; day=None
    for p in sorted(tl,key=lambda p:p['t']):
        d,hm=local(p['t'])
        if d!=day: b+=('</ul>' if day else '')+f'<p class="day">{d} December</p><ul class="tl">'; day=d
        k=p['kind']; cls=' class="d"' if k=='decided' else ' class="c"' if k in('corrected','taken back') else ''
        b+=f'<li{cls}><span class="hm">{hm}</span><b>{h(LABEL[k])}.</b> {h(p["text"])}'+(f' <q>{h(p["words"],1)}</q>' if p['words'] else '')+'</li>'
    b+='</ul>'
    src=[f'<li>{A(x,a)}</li>' for a,x in t['links']]
    for p in op:
        src.append(f'<li>Open, “{h(p["title"])}”: '+linked(h(p['written']),lambda a,u:f'<a href="{html.escape(u)}">{a}</a>')+'.</li>')
    ws=[x for x in W if x['topic']==t['id']]
    if ws: src.append('<li>Workers: '+'; '.join(h(x['task'])+(f' (<a href="{url("c:"+x["commits"][-1])}">commit</a>)' if x['commits'] else '') for x in ws)+'.</li>')
    return f'<details class="topic" id="{t["id"]}"><summary><span class="ti">{h(t["title"])}</span><span class="tag {tag[1]}">{tag[0]}</span><span class="st">{h(t["state"])}</span></summary><div class="say">{b}</div><div class="sources"><span class="label">Reports and places</span><ol>{"".join(src)}</ol></div></details>'
def page(f):
    G={k:(a,d,q) for k,a,d,q in GROUPS}; sec=[]
    def group(k,opened): a,d,q=G[k]; return f'<section id="{k}" class="part"><h2>{h(a)}</h2>'+(f'<p class="why">{h(d)}</p>' if d else '')+''.join(it(p,opened) for p in q)+'</section>'
    talk=G['talk'][2]; lack=[p for p in talk if p['state']=='study-lacks']; rest=[p for p in talk if p['state']!='study-lacks']
    sec+=[group('nowhere',1),group('unheard',1),group('yours',0)]
    sec.append('<section id="talk" class="part"><h2>For the talk on the workflow</h2><p class="why">'+h('{C} want it improved before the next launch. The study of the workflow is done. Its list of decisions is almost empty.')+f' {A(STUDY,"The study")}.</p>'
     +'<h3>What the study lacks</h3><p class="why">Points of the conversation that it does not hold, with your words.</p>'+''.join(it(p,1,[n for n in N if n.get('lack')==p['id']]) for p in lack)
     +'<h3>What is to be decided or built</h3>'+''.join(it(p) for p in rest)
     +'<h3>What the study has, in your words</h3><ul>'+''.join(f'<li>{h(n["need"])} <q>{h(n["words"],1)}</q></li>' for n in N if n['study'].startswith('yes'))+'</ul></section>')
    sec+=[group('talks',0),group('now',1),group('coordinator',0),group('event',0)]
    th=[f'<section id="{k}" class="part th"><h2>{h(v)}</h2>'+''.join(card(t) for t in T if t['theme']==k)+'</section>' for k,v in THEMES.items()]
    s=open(f'{D}/page-frame.html',encoding='utf-8').read()
    nav=lambda ks: ''.join(f'<li><a href="#{k}">{h(v)}</a></li>' for k,v in ks)
    s=s.replace('<!--NAV-OPEN-->',nav([(k,a) for k,a,d,q in GROUPS])).replace('<!--NAV-TOPICS-->',nav(THEMES.items())).replace('<!--OPEN-->','\n'.join(sec)).replace('<!--TOPICS-->','\n'.join(th))
    open(f,'w',encoding='utf-8').write(s); print(f,len(s))
if __name__=='__main__':
    if sys.argv[1:2]==['report']: report()
    elif sys.argv[1:2]==['page'] and len(sys.argv)>2: page(sys.argv[2])
    else: print(__doc__)
