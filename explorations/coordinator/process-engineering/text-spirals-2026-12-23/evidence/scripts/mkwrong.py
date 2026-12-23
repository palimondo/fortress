import re,json,collections
from analyse import spans,msgs,NOT
D='/tmp/claude-0/s/942566632896/scratchpad/spiral-study/'
items=[]
for d,E in spans.items():
    for e in E:
        if e['k']!='H' or (d,e['n']) in NOT: continue
        t='\n'.join(l for l in e['x'].split('\n') if not l.lstrip().startswith('>')).strip()
        if len(t.split())<4: continue
        seg=' / '.join(dict.fromkeys(r['seg'] for r in msgs.get((d,e['n']),[]) if r['seg']))[:400]
        items.append((f"{d[5:]} H{e['n']}",t,seg))
tot=sum(len(t) for _,t,_ in items); print(len(items),tot); n=0; cur=[]; size=0; parts=[]
for it in items:
    if size>tot/5 and len(parts)<4: parts.append(cur); cur=[]; size=0
    cur.append(it); size+=len(it[1])
parts.append(cur)
for i,p in enumerate(parts,1):
    open(D+f'prompts/wrong{i}.txt','w').write("""Below are messages that a person wrote on a phone, by dictation or with a swipe keyboard. Both write correct words that are sometimes not the word that was meant, so that the meaning changes without a sign. The person directs a project that revives the programming language Fortress. Names and terms of the project: Fortify, Fable, Opus, Sonnet, Haiku, coordinator, curator, FACTS, POSITIONS, PLAN, INDEX, held list, boot note, review queue, ledger row, rung, batch, climb, gate, probe, scout, worker, walk (the interpreter), run (the compiled path), checker, prelude, switch-over, nat, static parameter, type alias, where clause, tower, microGPT, C4, C5, APL, CC64, ZZ32, RR64, Valhalla, Steele, Ryu, Hsu, Swift, SplitMix, skill, artifact, compaction.

Find every word or short group of words that stands for another one that was meant. Fillers, repeated words, false starts, bad grammar, missing punctuation, capitals and spelling of a word that is still the right word are not errors. "answers" gives words of the text that the message answers; they help you to see what was meant.

For each error one line, tab-separated: the message's id; the words as they stand; the words that were meant; the kind of the meant word: term (a term or a name of the project or of computing) or common (an everyday word); how sure you are, 1 to 3; "yes" if a reader who takes the words as they stand would understand something else, "no" if the sentence only looks odd. List every occurrence. Nothing else in the answer.

"""+'\n\n'.join(f"[{a}] answers: {s or '-'}\n{t}" for a,t,s in p)+'\n')
