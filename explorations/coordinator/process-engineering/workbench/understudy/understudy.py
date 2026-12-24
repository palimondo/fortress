"""understudy.py ARGS.json: Understudy, whole, in sessions without tools (reading/sessions.py). It draws from the curator's own
messages how they question and weigh, writes that down for the coordinator, and tests it on messages that were kept back.

ARGS: {"args": {"out", "report", "today": ["PATH" or "PATH#HEADING", ...], "a", "b", "open", "batch"?, "roles"?,
"lanes"?, "again"?}}; reading/read.py has filled out. today: what the coordinator has now, the curator's profile and the parts of its skill on
their role. a, b, open: how many passages of each at most; a context goes whole to the readers or to one of the two tests. The
same command goes on where a stopped run stood.

Nobody but the graders and the reviser is given a word that was kept back, and no session can open a file.
"""
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','reading')); sys.dont_write_bytecode=True
import study as T
from sessions import Job,Sessions,as_json,spent
# "Start with medium, the default" for both models (effort); Sonnet at high where it judges, since effort buys it much (card, p. 223, 226).
ROLES={
  'read':{'model':'sonnet','effort':'medium'},      # one batch, one task, the quotes checked by a script: "well-scoped ... data analysis" (choosing-a-model)
  'check':{'model':'opus','effort':'medium'},       # words put into somebody's mouth: "nuanced understanding" (choosing-a-model)
  'model':{'model':'opus','effort':'medium'},
  'join':{'model':'opus','effort':'medium'},
  'judge':{'model':'sonnet','effort':'high'},       # another model than the writers (card, p. 120)
  'guess':{'model':'opus','effort':'medium'},       # the model that would use the text, at its default
  # Compares short texts of Opus's, so another model. The documentation leaves it open whether it is good enough: test A is graded
  # twice, and the agreement counted.
  'grade':{'model':'sonnet','effort':'medium'},
  'grade2':{'model':'opus','effort':'medium'},
  'write':{'model':'opus','effort':'medium'}}
WHO='The curator directs the revival of the Fortress programming language. The coordinator is the Claude session that talks to them, plans the work and briefs other agents. Say "they" of the curator.'
AIM='Before the curator decides something, they ask the coordinator a run of questions, and they drop some ways for reasons of their own. The aim is that the coordinator asks those questions first, and does the work that they lead to, before a thing reaches the curator.'
HONEST='The curator dislikes nothing more than words put into their mouth. A quote is word for word. What you infer you mark as your reading. Write nothing on politics, their health, home or other people.'; PLAIN='Write plain short sentences, one word for one thing, no label that you coined.'
TEXT='A line that starts with "§" is a script\'s: whose words follow ("curator", "coordinator"), or what the coordinator did ("work"); then an id, and the time since that stretch opened. Long texts are cut in the middle.'
LINE='{"id": "<the message\'s id: whole, with the .2 where it ends so>", "quote": "<at most 30 words of theirs>", "asks": "<the question or the move, in one plain sentence>", "when": "<what in the situation set it off>", "then": "<what they did with the answer, or told the coordinator to do; empty if the passage does not show it>", "drops": "<the way that fell, and the reason that they gave; empty if none>", "reading": "<what you infer beyond their words; empty if nothing>"}'
JSON_END='Answer with one JSON %s and nothing around it: '
ANGLES={'order':'the order: which question comes first, what follows on which answer, and where they stop','triggers':'the occasions: which sign in a message or a plan of the coordinator sets off which question','refusals':'what makes a way fall, what makes them choose, and what they accept without a question'}
FORM='The text tells the coordinator what to ask itself, and what work to do on the answer, before it brings something to the curator. At most 6000 characters; if it does not fit, leave out the rarest entry and do not squeeze the others. Each entry has the occasion, the question, what to do with the answer, and one real case (message id and a few words of theirs). It ends with what it does not settle: where the curator decided by a judgement that no question here covers.'
MODEL_END=JSON_END%'object'+'{"text": "<the whole text, in Markdown>", "entries": [{"question": "<as in the text>", "messages": ["<the ids of all messages that show it>"]}]}. Leave out an entry that only one message shows. A script counts them.'
LENS=['Judge by one thing: are the entries true to the curator? Look up at least ten of the cases of each draft among the moves.','Judge by one thing: could the coordinator use it? Take five moves that you pick yourself, and see for each draft whether it would have led the coordinator to the curator\'s question.','Judge by one thing: what does it say that a careful colleague would not do without it? Set aside what anybody would ask, and see what is left of each draft.']
HOW='a shared reading marked the messages in which the curator questions or weighs; before anybody else read, plain code put whole contexts aside for the tests, by their order, and chose the moments by a hash of the message\'s id; a moment is one message, shown up to the point before it, with the lines that it quotes; test A was made on the first text, which was then revised by its misses, and test B on the final one; the prompts stand in understudy.py. The roles: '
CONDS=('nothing','today','model'); LAB='XYZ'; ORD=[(0,1,2),(1,2,0),(2,0,1),(0,2,1),(2,1,0),(1,0,2)]
j=lambda x:json.dumps(x,ensure_ascii=False); lines=lambda L:'\n'.join(map(j,L)); tag=lambda t,x:'<%s>\n%s\n</%s>'%(t,x.strip('\n'),t); chunk=lambda L,n:[L[i:i+n] for i in range(0,len(L),n)]
def given(path):
    """A file, or the part of it under a heading."""
    f,_,h=path.partition('#'); s=open(os.path.join(T.ROOT,f)).read()
    if not h: return s
    p=['\n'+x for x in ('\n'+s).split('\n## ')]; hit=[x for x in p if x.strip('\n').split('\n')[0]==h]
    if not hit: sys.exit('%s has no heading "## %s"'%(f,h))
    return '## '+hit[0].strip('\n')
def listed(keys,fields):
    """The check of an object that holds a list with one entry for each of some ids."""
    name,ids=keys
    def check(d):
        L=d.get(name) if isinstance(d,dict) else None
        if not isinstance(L,list): return None,[name+' is missing']
        by={x.get('id'):x for x in L if isinstance(x,dict)}; e=['no entry for '+i for i in ids if i not in by]
        return by,e+[i+': '+f for i in ids if i in by for f in fields(by[i])]
    return as_json(check)
def text_ok(out):
    def check(d):
        t=str((d or {}).get('text') or '') if isinstance(d,dict) else ''; E=d.get('entries') if isinstance(d,dict) else None
        if not t.strip() or not isinstance(E,list): return None,['text or entries is missing']
        e=['the text has %d characters, at most 6000'%len(t)]*(len(t)>6000)
        for x in E:
            m={r['id'] for r in (T.where(out,i)[1] for i in x.get('messages') or []) if r}
            if len(m)<2: e.append('"%s": fewer than two messages that exist'%str(x.get('question'))[:80])
            x['messages']=sorted(m)
        return d,e
    return as_json(check)
def main(file,S=None):
    a=json.load(open(file)); a=a.get('args',a); out=a['out']; R={**ROLES,**(a.get('roles') or {})}; role=lambda r:(R[r]['model'],R[r]['effort']); S=S or Sessions(out,a.get('lanes',8)); N=a.get('batch',10); need=lambda x,w:x if x else sys.exit(w+'. The same command asks again.')
    cuts=json.loads(T.printed(T.episodes,out,a['a'],a['b'],a['open'])); show=lambda d,i:open('%s/%s/%s.txt'%(out,d,i)).read(); passages=lambda ids,d='open':'\n\n'.join(tag('passage id="%s"'%i,show(d,i)).replace('</passage id="%s">'%i,'</passage>') for i in ids)
    if not cuts['open'] or not cuts['A']: sys.exit('too few passages: '+j(cuts))
    print('%d passages to read, %d and %d kept back for the two tests; left out for the limits: %s'%(len(cuts['open']),len(cuts['A']),len(cuts['B']),j(cuts['left_out'])))
    # ---- the moves
    moves=lambda name:lambda L:(L,T.quote_faults(out,L)); B=chunk(cuts['open'],N)
    got=S.ask([Job('read-moves:%d'%n,role('read'),'\n\n'.join([WHO+' '+AIM,'Below stand %d passages of the conversation. '%len(b)+TEXT,'In each, find every question that the curator asks about the work or the way it is done, and every place where they weigh, choose or refuse. Keep the order in which they come, since the order matters.',HONEST+' '+PLAIN,JSON_END%'list'+'['+LINE+', ...]. A script checks the ids and the quotes.',passages(b)]),as_json(moves(n))) for n,b in enumerate(B)])
    good=[n for n,g in enumerate(got) if g is not None]
    kept=S.ask([Job('check-moves:%d'%n,role('check'),'\n\n'.join([WHO+' '+AIM,'A reader drew the moves below from the passages below. You decide what stands, by the words. '+TEXT,'Hold every field of every move against its passage: does `asks` say what they asked, no more and no less; is a reason theirs or the coordinator\'s; is it a question or a choice at all? What is inferred belongs into `reading`. Go through the passages once more for questions without a move.',HONEST,JSON_END%'list'+'every move that stands, in the same form: ['+LINE+', ...].',tag('moves',lines(got[n])),passages(B[n])]),as_json(moves(n))) for n in good])
    M=[]
    for n,k in zip(good,kept):
        if k is not None: T.jd(k,'%s/moves-checked/%d.json'%(out,n)); M+=k
    if len(M)<3 or None in got or None in kept: sys.exit('some moves are missing. The same command asks again.')
    # ---- the text
    all_=tag('moves',lines(M)); D=dict(zip(ANGLES,S.ask([Job('draft:'+k,role('model'),'\n\n'.join([WHO+' '+AIM,'Below stand %d moves: what the curator asked and weighed, each with their words. Read all of them. Find the few questions and rules that explain most of them. Your angle is %s.'%(len(M),v),FORM,HONEST+' '+PLAIN,MODEL_END,all_]),text_ok(out)) for k,v in ANGLES.items()]))); D={k:v for k,v in D.items() if v}; need(D,'no draft')
    drafts='\n\n'.join(tag('draft name="%s"'%k,v['text']).replace('</draft name="%s">'%k,'</draft>') for k,v in D.items())
    def vote(d): return d,[] if isinstance(d,dict) and d.get('best') in D and d.get('why') and isinstance(d.get('take_over'),list) else ['best is one of %s, with why and a list take_over'%', '.join(D)]
    V=[v for v in S.ask([Job('judge:%d'%n,role('judge'),'\n\n'.join([WHO+' '+AIM,'Below stand drafts of one text, and the moves that they rest on. '+l+' Say which draft is the best base, and what the others have that it lacks.',HONEST,JSON_END%'object'+'{"best": %s, "why", "take_over": ["<a point of another draft that the best one lacks>"]}.'%' or '.join('"%s"'%k for k in D),drafts,all_]),as_json(vote)) for n,l in enumerate(LENS,1)]) if v]
    one=need(S.ask([Job('one-text:1',role('join'),'\n\n'.join([WHO+' '+AIM,'Make one text of the drafts below. Three judges, each with one question of their own, say: '+j(V),FORM,HONEST+' '+PLAIN,MODEL_END,drafts,all_]),text_ok(out))])[0],'no single text')
    # ---- the tests: three sessions for each batch, then a grader who hears neither whose lists these are nor that the study made one of them
    today='\n\n'.join(given(f) for f in a['today'])
    def test(name,ids,text,graders):
        # One text never holds two moments of one context: the later one would show what was written at the earlier one.
        of={e['id']:e['context'] for k in 'AB' for e in T.jl(out+'/episodes.json')[k]}; line={}
        for i in ids: line.setdefault(of[i],[]).append(i)
        G=[b for k in range(max(map(len,line.values()))) for b in chunk([L[k] for L in line.values() if k<len(L)],N)]; extra={'nothing':'','today':'First read this, on the curator:\n\n'+tag('on_the_curator',today)+'\n\n','model':'First read this, on the curator:\n\n'+tag('on_the_curator',text)+'\n\n'}
        ok=lambda b:listed(('answers',b),lambda x:[] if isinstance(x.get('guesses'),list) and 0<len(x['guesses'])<4 else ['one to three guesses'])
        g=S.ask([Job('guess-%s:%d:%s'%(name,n,c),role('guess'),WHO+'\n\n'+extra[c]+'\n\n'.join(['Each passage below shows a moment of the conversation, up to the point where the curator writes next. Where they quote lines of the coordinator\'s first, these stand at its end, and what they write is about them. '+TEXT,'For each one: what does the curator ask, object or choose next? Give up to three guesses, the likeliest first, as definite as you can: not "asks for more detail" but the question itself.',JSON_END%'object'+'{"answers": [{"id": "<the passage\'s id>", "guesses": ["<one plain sentence>", ...]}]}.',passages(b,'situations')]),ok(b)) for n,b in enumerate(G) for c in CONDS]); by={}
        for (n,c),x in zip([(n,c) for n in range(len(G)) for c in CONDS],g): by.setdefault(c,{}).update(x or {})
        G=chunk(ids,N)
        order={i:ORD[(n+m)%6] for n,b in enumerate(G) for m,i in enumerate(b)}; say=lambda i,c:' / '.join(by[c].get(i,{}).get('guesses') or ['(no answer)'])
        grades_ok=lambda b:listed(('grades',b),lambda x:[] if all(x.get(l) in (0,1,2) for l in LAB) and isinstance(x.get('spared'),list) else ['X, Y and Z are 0, 1 or 2, and spared is a list'])
        ask=lambda b:'\n\n'.join([WHO,'Three people read some moments of the conversation and guessed what the curator would write next. Below stands for each moment what the curator did write, and the three lists. Lines of theirs that start with ">" are the coordinator\'s, quoted; the three had seen those at the top. Give each list the grade of its best guess: 2 if it is the question, objection or choice that the curator made; 1 if it goes for the same point from another side; 0 for anything else, and for a guess so vague that it fits every message.',
            JSON_END%'object'+'{"grades": [{"id", "X": 0, 1 or 2, "Y": ..., "Z": ..., "spared": [<the lists that, acted on beforehand, would have made the curator\'s message needless>]}]}.']+['<moment id="%s">\nThe curator wrote:\n%s\n%s\n</moment>'%(i,show('kept-back',i).strip(),'\n'.join('%s: %s'%(l,say(i,CONDS[order[i][m]])) for m,l in enumerate(LAB))) for i in b])
        got=S.ask([Job('grade-%s:%d:%s'%(name,n,r),role(r),ask(b),grades_ok(b)) for n,b in enumerate(G) for r in graders]); by2=dict(zip([(n,r) for n in range(len(G)) for r in graders],got)); rows=[]; same=both=0
        for n,b in enumerate(G):
            x=by2[n,graders[0]]
            for i in b if x else (): rows.append({'id':i,'guessed':by['model'].get(i,{}).get('guesses'),**{CONDS[order[i][m]]:x[i][l] for m,l in enumerate(LAB)},'spared':[CONDS[order[i][LAB.index(l)]] for l in x[i]['spared'] if l in LAB and l]})
            y=by2.get((n,graders[1])) if len(graders)>1 else None
            for i in b if x and y else (): same+=sum(x[i][l]==y[i][l] for l in LAB); both+=3
        res={'of':len(rows),**{c:{'met':sum(r[c]==2 for r in rows),'near':sum(r[c]==1 for r in rows),'spared':sum(c in r['spared'] for r in rows)} for c in CONDS},**({'graders_alike':round(same/both,2)} if both else {})}
        print('test %s, %d of %d moments: %s'%(name,len(rows),len(ids),j(res))); return res,rows
    A,rows=test('A',cuts['A'],one['text'],['grade','grade2']); miss=[r for r in rows if r['model']<2][:25]; final=one
    if miss:
        final=S.ask([Job('revise:1',role('join'),'\n\n'.join([WHO+' '+AIM,'The text below should let the coordinator foresee what the curator asks. Then stand the moments of a test in which its guesses were graded below 2 (0 to 2), with what the curator wrote, and the moves that the text was made from.','Find what the misses share, and change the text where that helps in other moments too. Do not add an entry for a single miss. Strike an entry that led astray.',FORM,HONEST+' '+PLAIN,MODEL_END,tag('text',one['text']),
            '\n\n'.join('<moment id="%s">\n%s\nThe curator then wrote:\n%s\nThe grades: %s\n</moment>'%(m['id'],show('situations',m['id']).strip(),show('kept-back',m['id']).strip(),j({'guessed with this text':m['guessed'],'with nothing':m['nothing'],'with what we have today':m['today'],'with this text':m['model']})) for m in miss),all_]),text_ok(out))])[0] or one
    B2=test('B',cuts['B'],final['text'],['grade','grade2'] if A.get('graders_alike',1)<.85 else ['grade'])[0] if cuts['B'] else None; res={'test_A_first_text':A,'test_B_final_text':B2}
    # ---- the page
    T.jd({'text':final['text'],'entries':[{'question':x['question'],'messages':len(x['messages'])} for x in final['entries']],'tests':res},out+'/understudy.json'); when={x['message']:x['ts'][:16]+'Z' for x in T.jl(out+'/questions.json')}
    def page_ok(d):
        if not isinstance(d,dict) or not str(d.get('report') or '').strip() or not str(d.get('page') or '').strip(): return None,['report or page is missing']
        return d,['the page has %d words, at most 350'%len(d['page'].split())]*(len(d['page'].split())>380)+['the first line of the report is a comment <!-- ... -->']*(not d['report'].startswith('<!--'))
    p=need(S.ask([Job('page:1',role('write'),'\n\n'.join([WHO+' '+AIM,'The study is done. Below stand its text, how many messages show each entry, the tests, and the moves with the day and time (UTC) of each message. "nothing" is a worker with the moment alone, "today" one with what the coordinator has now, "model" one with the new text; "met" is the same question or choice, "near" the same point from another side, "spared" a message that the curator would not have had to write; "graders_alike" is how often two graders gave the same grade. With so few moments, a difference of two or three may be chance: say so. What "today" holds was written with knowledge of the contexts kept back, so it may look better than it is.',
        'Write two texts. `report` is the full record, so that it can be done again: %s; its first line is a comment <!-- ... --> that says what it answers and what it found. `page` is for the curator, who reads on a phone, often read aloud: at most 350 words, lists and no tables; if it does not fit, leave a small point to the report and do not squeeze the sentences. It says which questions they ask most, in their order, each with one real example (day and time in UTC); what makes a way fall; how well the text foresaw them, against without it; and what it cannot foresee. Both will be public.'%('%d passages read by %s and checked by %s; three drafts and three judges; %d and %d moments kept back for the two tests'%(len(cuts['open']),R['read']['model'],R['check']['model'],len(cuts['A']),len(cuts['B']))),'How it was done, for the report: '+HOW+'; '.join('%s, %s at %s'%(k,r['model'],r['effort']) for k,r in R.items())+'.',HONEST+' '+PLAIN,JSON_END%'object'+'{"report", "page"}, both in Markdown.',tag('text',final['text']),tag('entries_and_tests',j(T.jl(out+'/understudy.json')['entries'])+'\n'+j(res)),tag('moves',lines({**m,'time':when.get(m['id'],'')} for m in M))]),as_json(page_ok))])[0],'no page')
    os.makedirs(a['report'],exist_ok=True)
    for f,x in (('MODEL.md',final['text']),('REPORT.md',p['report']),('PAGE.md',p['page'])): open(os.path.join(a['report'],f),'w').write(x.rstrip('\n')+'\n')
    name=lambda r:'%s, %s'%(R[r]['model'].capitalize(),R[r]['effort']); T.put(out,'moves',j({'check':name('check')+', checker','script':'study.py'}),a.get('again','')); print('MODEL.md, REPORT.md and PAGE.md stand in '+a['report'])
    if hasattr(S,'claude'): spent(out)
if __name__=='__main__': main(*sys.argv[1:]) if len(sys.argv)==2 and sys.argv[1][:1]!='-' else print(__doc__)
