import re
R='/home/user/fortress/'; C=R+'tmp/batch-46-facts/'; O='/tmp/claude-0/s/118795807115/scratchpad/overnight/apply46/'
def rep(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:100]); return s.replace(a,b)
def blocks(p):
    t=open(p).read(); return {m[1]:m[0].rstrip() for m in re.finditer(r'^(?:- |remove |merge )?(F-\d+)\b.*(?:\n(?!- F-|\n).*)*',t,re.M)}
b=blocks(C+'check/proposals.apply')['F-42']
b=rep(b,"Limits: an error of the parse, the name binding or the grammars ends the work on a component. In an api, or in a component's import statements, it ends the whole command (observed in links of two components, which no test holds; the grammars, read in the code).",
 "Limits: an error of the parse, the name binding or the grammars ends the work on a component. In an api it ends the whole command. So does an import statement of a component that does not parse, or that names an api that is not there. An import of a name that its api does not declare ends the work on that component alone (observed in links of two components, which no test holds; the grammars, read in the code).")
b=b.replace("in a component's import statements","in an import statement that does not parse or names no api").replace("; note: ","; note: held by the judge for one sentence and settled as the judge recommends; ",1)
open(O+'f42.apply','w').write(b+'\n')
n=blocks(C+'natives/proposals.apply')
x=n['F-299']
i=x.index("That is at load, but"); j=x.index("`BuildLetEnvironments.forLetFn`).",i)+len("`BuildLetEnvironments.forLetFn`).")
print('F-299 cut:',x[i:j])
x=x[:i]+"That is at load, with three exceptions: in a dotted method of a generic trait or object, when an instance's method is made (R-864); in a generic function that is not overloaded, when an instance of it is made; and in a local function, when its block runs (the last two observed in runs at `f65be402a1`; no test holds them)."+x[j:]
x=rep(x,"a declared result wider than the helper's","a declared result above the helper's, as `Number` over an `int`")
y=rep(n['F-298'],"The stop of the program against the one library was observed in a run at `a67d6e4a2a`, before the node; that it is so now is read in the code.","The stop of the program against the one library was observed in runs at `a67d6e4a2a`, before the node, and at `f65be402a1`.")
row=[l for l in open(C+'natives/proposals.add').read().split('\n') if l.startswith('| ? |')][0]
row=rep(row,"; not run since, and the code reads the same.",", and again at `f65be402a1`.")
open(O+'row.md','w').write(row+'\n')
g=[n['F-666'],y,x,n['F-308']]
print([re.findall(r'R-\?\d+',z) for z in g])
open(O+'natives4.apply','w').write('\n\n'.join(g)+'\n')
t=open(R+'explorations/coordinator/FACTS.md').read()
e=lambda k: re.search(r'^- '+k+r' .*$',t,re.M)[0]
f=rep(e('F-449'),"**`fortress compile P.fss` compiles `P` alone, so a run of `P` dies at the first generic member of an imported api whose component has no jar, where `fortress link P.fss` compiles that component first, and the library too where the caches lack it.** The message is 'Unable to read serialized data for' the member's class, over 'java.io.IOException: Resource not found : ...xlation'.",
 "**`fortress compile P.fss` compiles `P` alone, so a run of `P` is refused where a component that its code names has no jar; `fortress link P.fss` compiles that component first, and the library too where the caches lack it.** The run stops before the program's first statement, 'P needs A, which is not compiled.' (F-673, the parts of a program).")
f=rep(f,"compiled alone, stops after its first line, and linked, prints all three as walk does.","linked, prints all three of its lines, as walk does; compiled alone it did not come to its end.")
g=rep(e('F-296'),"The distance stage's default setting, `compile`, reads that bound at each run (F-111).","The distance stage reads that bound at each run (F-111, what the stage runs).")
open(O+'more.apply','w').write(f+"\n  by: the clarity pass; note: false since climb batch 46, by which a run compares the program's parts first (F-673); found by the judge and the checker of the re-sort's chunk check, and seen in a run (its check.md, \"What small runs settled\", 3)\n\n"+g+"\n  by: the clarity pass; note: repoint with F-111, which names no setting `compile` of the stage any more\n")
