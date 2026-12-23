#!/usr/bin/env python3
"""Answers from the inventory of the conversation between the curator and the coordinator, 2026-12-19 to 12-23.

  inventory.py open [WHO|STATE]    what is open, by whom it waits on; WHO is curator, workflow-talk, tooling-talk,
                                   process-talk, coordinator, worker or event; STATE is nowhere, unheard, study-lacks,
                                   written or running
  inventory.py topics [THEME]      the topics with their state; THEME is run, batches, speed, language, work or record
  inventory.py topic ID            one topic: what is open, its timeline, its reports and its workers
  inventory.py find WORDS...       the points that hold all the words, the readers' finer points too
  inventory.py day 12-22           the points of one day, in order
  inventory.py worker ID|WORDS     what a worker did, its files and commits, and its topic
  inventory.py report PATH-PART    the topics and the workers that hang on a report
  inventory.py needs               what a new batch workflow must meet, in the curator's words
  inventory.py check               each reader's point stands in one point, each file is in the tree

The data, one JSON object a line. A point of points.jsonl is about one thing; `from` names the readers' points that it
joins, and "late" a message after 13:15 UTC on 12-23, which no reader had. {c}, {C}, {cs}, {Cs} and {cy} stand for the
curator, so that the page can say "you", "your" and "yours". Times are UTC, as MM-DD HH:MM.
  topics.jsonl          a topic: theme, title, its state in one line, links, workers
  points.jsonl          the joined points; an open one has waits, state, title, text and where it is written
  workflow-needs.jsonl  the curator's words that a new workflow must meet, and whether the study of it holds them
  workers.jsonl         the workers of that time: task, start and end, files, commits, topic
  reader-points.jsonl   the points as nine Sonnet readers took them from the chat, each with the point that joins it
To add a point, add its line; render.py then writes REPORT.md and the page again."""
import json,os,re,sys
D=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(D+'/../../../..')
load=lambda n:[json.loads(l) for l in open(f'{D}/{n}.jsonl',encoding='utf-8') if l.strip()]
T,P,N,W,R=(load(n) for n in ('topics','points','workflow-needs','workers','reader-points'))
THEMES={'run':'How the batches run','batches':'The batches and what they landed','speed':"The compiler's speed and its design",'language':'The language','work':'How the coordinator works','record':'The record, the app and the backup'}
WAITS={'curator':'the curator','workflow-talk':'the talk on the workflow','tooling-talk':'the talk on the tools','process-talk':'the talk on the process','coordinator':'the coordinator','worker':'a worker at work','event':'an event'}
STATES={'nowhere':'found in no plan and no list','unheard':'the curator has not heard it, or heard something else','study-lacks':'the study of the workflow lacks it','written':'written where the work starts from','running':'under way'}
VERB={'want':'wants','say':'says','find':'finds','are':'is','were':'was','have':'has','send':'sends','read':'reads','do':'does','ask':'asks','design':'designs','judge':'judges','lack':'lacks','put':'put','stop':'stops'}
def third(s):                                        # the text about the curator in the third person
    s=re.sub(r'(\{[Cc]\}) (never |also )?(\w+)',lambda m:f'{m[1]} {m[2] or ""}{VERB.get(m[3],m[3])}',s)
    return s.replace('{cy}',"the curator's").replace('{cs}',"the curator's").replace('{Cs}',"The curator's").replace('{c}','the curator').replace('{C}','The curator')
topic={t['id']:t for t in T}
def show(p,head=True):
    if p['kind']=='open': return f"  [{p['id']}] {third(p['title'])}\n      {third(p['text'])}\n      Waits for {WAITS[p['waits']]}; {STATES[p['state']]}. Where: {third(p['written'])}"
    return f"  {p['t']}  {p['kind']}: {third(p['text'])}"+(f"\n               \"{p['words']}\"" if p['words'] else '')+f"  [{p['id']}; readers' {' '.join(p['from'])}]"
def main(a):
    if not a or a[0] in('-h','--help','help'): print(__doc__); return 0
    c,x=a[0],a[1:]
    if c=='open':
        for w in WAITS:
            q=[p for p in P if p['kind']=='open' and p['waits']==w and (not x or x[0] in(w,p['state']))]
            if q: print(f'\nWaits for {WAITS[w]}:'); [print(show(p)) for p in sorted(q,key=lambda p:not p.get('first'))]
    elif c=='topics':
        for k,n in THEMES.items():
            if x and x[0]!=k: continue
            print('\n'+n)
            for t in T:
                if t['theme']==k: print(f"  {t['id']:17} {third(t['title'])}\n      {third(t['state'])}")
    elif c=='topic':
        t=topic.get(x[0]) if x else None
        if not t: print('No such topic. `topics` lists them.'); return 1
        print(third(t['title'])+'\n'+third(t['state'])); q=[p for p in P if p['topic']==t['id']]
        for h,f in(('Open',lambda p:p['kind']=='open'),('Timeline',lambda p:p['kind']!='open')):
            if any(map(f,q)): print('\n'+h); [print(show(p)) for p in q if f(p)]
        print('\nReports'); [print(f'  {third(a)}: {b}') for a,b in t['links']]
        print('\nWorkers'); [print(f"  {w['id']}  {w['start']}  {w['task']}") for w in W if w['topic']==t['id']]
    elif c=='find':
        hit=lambda *s: all(k.lower() in ' '.join(s).lower() for k in x)
        for p in P:
            if hit(third(p['text']),p.get('title',''),p.get('words',''),p['id']): print(f"{third(topic[p['topic']]['title'])}\n{show(p)}")
        print("\nThe readers' points:")
        for r in R:
            if hit(r['what'],r['then'],r['subject'],*r['links']): print(f"  {r['t']} {r['who']}, {r['kind']}: {r['what']}"+(f" -> {r['then']}" if r['then'] else '')+f"  [{r['id']}, in {r['joined']}]")
    elif c=='day':
        for p in sorted((p for p in P if p.get('t','').startswith(x[0])),key=lambda p:p['t']): print(show(p))
    elif c in('worker','report'):
        k=' '.join(x).lower()
        if c=='report':
            for t in T:
                for a,b in t['links']:
                    if k in b.lower(): print(f"{t['id']}: {third(a)}: {b}")
        for w in W:
            if k in ((w['id']+' '+w['task']) if c=='worker' else ' '.join(w['files']+w['commits'])).lower(): print(f"{w['id']}  {w['start']} to {w['end'] or '?'}  {w['task']}\n   topic {w['topic']}; files {', '.join(w['files']) or 'none named'}; commits {', '.join(w['commits']) or 'none named'}")
    elif c=='needs':
        for n in N: print(f"  {third(n['need'])}\n      \"{n['words']}\" ({n['t']})\n      In the study: {n['study']}")
    elif c=='check':
        bad=0; ids={p['id'] for p in P}; seen={}
        for p in P:
            if p['topic'] not in topic: bad+=1; print('no topic:',p['id'])
            if p['kind']!='open':
                for i in p['from']: seen.setdefault(i,[]).append(p['id'])
        for r in R:
            if seen.get(r['id'])!=[r['joined']]: bad+=1; print('reader point',r['id'],'stands in',seen.get(r['id']))
        for t in T:
            for a,b in t['links']:
                if ':' not in b and not os.path.exists(f'{ROOT}/{b}'): bad+=1; print('not in the tree:',t['id'],b)
        print(f'{len(T)} topics, {len(P)} points, {len(R)} readers\' points, {len(W)} workers; {bad} faults'); return bad>0
    else: print(__doc__); return 1
    return 0
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
