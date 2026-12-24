"""read.py ARGS.json: the reading that the study of the failures and Understudy share. One session without tools for each context
and reader, then a checker for each context, then plain code: study.py collects what stands and stores it as lenses.

ARGS: {"args": {"out", "contexts": [{"id", ...}], "roles"?, "lanes"?, "again"?}}; again, any word, lets the lenses go over those of an earlier run. out is filled by "study.py prepare", which also notes the base
that the lenses go into. The same command goes on where a stopped run stood. "read.py ARGS.json --prompt ID TAG"
prints what one reader would be told, or, with the tag "check", the checker.
"""
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import study as T
from sessions import Job,Sessions,as_json,spent
# The model and effort of each role, with the words of Anthropic's documentation that it rests on.
ROLES={
  # "Work larger than one context window: split it into parts, one session or one subagent per part"; there, Opus with Sonnet
  # subagents "cost about a third less ... and scored about the same" (optimizing-for-cost-and-intelligence). Sonnet 5.6: "Start
  # with medium, the default" (effort). every: 5 reads each fifth context a second time; it measures what one reader misses.
  'readers':[{'tag':'a','model':'sonnet','effort':'medium','every':1},{'tag':'b','model':'sonnet','effort':'high','every':5}],
  # Who was at fault, and what the words carry: "nuanced understanding" is Opus's (choosing-a-model); "Start with medium". Another
  # model than the readers' also misses other things. More effort bought Opus almost nothing on real repairs (system card, p. 223).
  'check':{'model':'opus','effort':'medium'}}
WHO='The curator directs the revival of the Fortress programming language. The coordinator is the Claude session that talks to them, plans the work and briefs other agents, the workers. You read their conversation for a study of how the two work together. Say "they" of the curator.'
TEXT='A line that starts with "§" is a script\'s. Its second word says what follows, and its third is the id of that line. "§ curator" and "§ coordinator": the words below it are theirs, whole. "§ work": a block of the coordinator\'s tool calls, each in a few words of the coordinator\'s own. "+12m30s" is the time since the text opened. "queued": the curator wrote it while the coordinator was at work, so the texts right after it may not know it yet. "interim": said between two calls. "page": a comment on a page. Lines of the curator that start with ">" quote somebody, mostly the coordinator. The curator dictates on a phone: "table" and "stable" are Fable, a model; "rank" is rung, one task of a climb batch; "lunch" is launch.'
WHAT='''**Cases.** A case is a mistake of the coordinator's that shows because the curator corrects it, refuses what it did or proposed, says something again, or has to ask. It is often a polite question, not an angry word. A new wish, a change of mind or a plain answer is no case. One incident is one case, also when it runs over several messages. Its fields:
- `id`: the message in which the curator first notices it; `others`: later messages on the same incident.
- `wrong_at`: the id of the line, coordinator or work, in which the coordinator went wrong: the reply, the launch, the edit. It is often long before `id`. Empty if it lies before the text.
- `strength`: "A" if they correct, refuse or repeat in so many words; "B" if they have to ask, or put up with it.
- `who`: "coordinator"; "curator" if they misremembered or changed their mind; "garbled words" for dictation; "platform" if the tools failed.
- `asked`: what the curator had asked for, in a few words, or "-".
- `did`: what the coordinator did, in at most 15 words, so that a reader without the conversation understands it. No reason, and no name for the kind of mistake.
- `quote`: at most 12 words of theirs that show it, word for word out of the message `id`, also where a later message says it better.
- `known_before`: starts with "yes" or "no": whether the text shows that the curator, or a rule, had said it before, and where.
- `cost`: messages, work or waiting that it cost, as the text shows. `admitted`: "yes" or "no", whether the coordinator called it its mistake.

**Questions.** The places where the curator works on how the work is done: they ask why something happened, whether a premise is true, how we would know, whether it was tried before, what a practice is for; or they weigh ways, set a direction, or say what makes a way fall. Fields: `id`; `quote`, at most 30 words, word for word; `asks`, the question or the move in one plain sentence; `topic`, a few words. Each separate question or decision is an entry of its own: a long message often holds several, and a case too.'''
RULES='''Rules:
- What the coordinator says about its own mistake is a claim of the one who is studied. Put it into `admitted`, and judge by what each of them did.
- Write nothing as the curator's that they did not say.
- Quote and mark nothing about politics, health, home or other people.
- Copy each id whole, as it stands in the text, with the ".2" where it ends so.'''
CASE='{"id", "others": [], "wrong_at", "strength", "who", "asked", "did", "quote", "known_before", "cost", "admitted"}'; ASK='{"id", "quote", "asks", "topic"}'
END='Answer with one JSON object and nothing around it: '
def read_prompt(out,c):
    return '\n\n'.join([WHO,'Below stands one stretch of it, in which the coordinator remembered what was said: %d messages of the curator. Read all of it. '%len(T.his(T.ctx(out,c)))+TEXT,
        'Mark three things.','**Turns.** For every message of the curator: `id`; `asks`, what it is, one of %s; `points`, the number of separate points in it.'%', '.join('"%s"'%x for x in T.ASKS),WHAT,RULES,
        END+'{"turns": [{"id", "asks", "points"}], "cases": [%s], "questions": [%s]}. A script checks the ids and the quotes.'%(CASE,ASK),'<conversation>\n'+open('%s/share/%s.txt'%(out,c)).read()+'</conversation>'])
def check_prompt(out,c):
    return '\n\n'.join([WHO,'Readers have marked mistakes and questions in one stretch of it. You decide what goes into the study, by the words and not by the marks. Below stands every message of the curator with the end of the coordinator\'s text before it; long texts are cut in the middle. Under a marked one stand the lines that the readers hold for wrong, and what they wrote. '+TEXT,WHAT,
        'Go through the messages in their order.\n- A marked message: is it a case, a question, both or neither? Hold every field against the words, `who` and `wrong_at` too, and correct it where they differ. Marks on one incident become one entry; separate mistakes stay apart.\n- A message without a mark: the same questions, with the same care.',RULES,
        END+'{"cases": [%s], "questions": [%s]}. A script checks the ids and the quotes.'%(CASE,ASK),'<messages>\n'+T.passages(out,c)+'</messages>'])
def checked_by(out,c,turns,path):
    def check(d):
        e=T.faults(out,c,d,turns)
        if not e: T.jd(d,path)
        return d,e
    return as_json(check)
def main(file,*more):
    a=json.load(open(file)); a=a.get('args',a); out=a['out']; R={**ROLES,**(a.get('roles') or {})}; C=[c['id'] for c in a['contexts']]; role=lambda r:(r['model'],r['effort'])
    if more: return print(check_prompt(out,more[1]) if more[2]=='check' else read_prompt(out,more[1]))
    S=Sessions(out,a.get('lanes',8)); J=[(c,r) for n,c in enumerate(C) for r in R['readers'] if n%r.get('every',1)==0]
    got=S.ask([Job('read:%s:%s'%(c,r['tag']),role(r),read_prompt(out,c),checked_by(out,c,True,'%s/found/%s.%s.json'%(out,c,r['tag']))) for c,r in J],lambda j:(j.label.split(':')[1],j.role[0])); read=[c for c in C if any(g is not None for (x,_),g in zip(J,got) if x==c)]
    done=S.ask([Job('check:'+c,role(R['check']),check_prompt(out,c),checked_by(out,c,False,'%s/checked/%s.json'%(out,c))) for c in read])
    lost=[c for c in C if c not in read]+[c for c,g in zip(read,done) if g is None]; spent(out)
    if lost: print('without a checked file: '+', '.join(lost)+'\nThe same command asks them again. No lens was written.'); return sys.exit(1)
    name=lambda r:'%s, %s'%(r['model'].capitalize(),r['effort'])
    T.collect(out,json.dumps({**{r['tag']:name(r)+', reader '+r['tag'] for r in R['readers']},'checker':name(R['check'])+', checker'})); T.put(out,'read','{}',a.get('again',''))
if __name__=='__main__': main(*sys.argv[1:]) if len(sys.argv)>1 and sys.argv[1][:1]!='-' else print(__doc__)
