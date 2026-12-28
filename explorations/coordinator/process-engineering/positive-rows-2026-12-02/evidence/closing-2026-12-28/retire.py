#!/usr/bin/env python3
"""Writes the retired line of each ledger row that only says that something works, one file a row, in lines/. Then ledger.py rewrite N lines/N.txt."""
import re, os
R='/home/user/fortress'; H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(H+'/lines',exist_ok=True)
rows={}
for l in open(R+'/explorations/fortress-gap-ledger.md'):
    if re.match(r'\| \d+ \|',l):
        c=[y.strip() for y in re.split(r'(?<!\\)\|',l)[1:-1]]; rows[int(c[0])]=c
pos=[n for n in rows if rows[n][2]=='POSITIVE-VERIFIED']
T='ProjectFortress/tests/'
RAN=' Its program still runs, at 63af91fc98.'
FACT='The project\'s facts state it'
APL='A technique of the closed APL side quest, kept in `explorations/apl/lessons.md`.'
APL2='From the closed APL side quest; nothing uses it now.'
OLD='A past run\'s check that a specified feature works.'
W={ # reason, and a test that holds the claim
16:(OLD+RAN,), 34:('The team\'s gated test declares `opr (x:Number)^T` and runs it.',T+'transposition.fss'), 93:('The team\'s gated test binds a prime-marked name.',T+'setterTest.fss'),
149:('Both model programs declare `opr (m: Matrix[\\RR64,r,c\\])^T[\\nat r, nat c\\]`.'+RAN,), 175:(OLD+RAN,), 1196:(OLD+' Split off R-175.',), 176:(OLD+' The compiled refusal of a parameter without a type is R-405.',),
178:(FACT+': a component takes the types that its declaration leaves out from the api.',), 1197:(FACT+': a component takes the types that its declaration leaves out from the api. Split off R-178.',),
301:(FACT+': a superscript after a dotted access or a call in parentheses parses on both paths.',), 28:(FACT+': a size is a value at run time.'+RAN+' (`fill` with a function written `tabulate`)',),
300:('Untrue today in its half on `fill`, which takes a value now. A functional method passed to `map` still runs, at 63af91fc98.',),
115:('Gated under walk and in the compiled checker. The stale note at the head of the traits chapter is R-1190.',T+'NonValueBelowValueTypeWalk.fss'),
116:(OLD+RAN,), 117:('A carrier of a retired program; the library\'s `Vector` and `Matrix` took its place.'+RAN,), 129:('A technique of a retired program.',), 130:(OLD+RAN,), 131:(OLD+RAN+' R-164 holds what an untyped lambda does wrong.',),
132:('The notes of R-30 say it.',), 215:('The notes of R-30 say it.'+RAN,), 31:('Untrue as written since `SUM` asks for an `AdditiveGroup`: over a `W` that extends `Number` alone, its own `+` a functional method, walk ends in \'Failed to find any matching overload\', at 63af91fc98. The notes of R-30 say what works.',),
151:('One of the runs that did not reproduce R-83, whose notes name them.',), 1194:('One of the runs that did not reproduce R-83, whose notes name them. Split off R-151.',),
152:('Gated on both paths.',T+'TopLevelTupleBindingOnceWalk.fss'), 173:('C4, a model program, declares such an object and variable in its apis.',), 1195:('An ordinary mutable variable of the top level, as the suites use it. Split off R-173.',),
33:(OLD+RAN,), 36:(OLD+' Its two programs still run, at 63af91fc98.',), 38:('`Number` declares nothing today, so no `Number.SQRT` stands beside it.',),
99:(OLD+RAN,), 1186:(OLD+RAN+' Split off R-99.',), 1187:(OLD+' Split off R-99.',),
161:('The library declares these scalar operators itself now.'+RAN,), 172:('Untrue today for `+` and `-` between a vector or matrix and a number: the library declares these itself, and walk refuses the program\'s own beside them, at 63af91fc98.',),
295:('The library declares such a `+` itself now.'+RAN,), 185:('The one library declares `EQV` and `NEQV` over booleans itself now.',), 296:(FACT+': walk checks one program declaration of a library operator\'s name against nothing, and two against the library.',),
171:('The notes of R-164 say it: type the lambda.'+RAN,), 214:(FACT+': overloads on `Vector` and `Matrix` dispatch by rank, at sizes that an array made at run time has.'+RAN,'ProjectFortress/compiler_tests/NatRtDisp.test'),
218:(APL,), 225:(APL,), 233:(APL,), 234:(APL,), 248:(APL2,), 252:(APL,), 259:(APL2,), 246:(APL,), 281:(APL2,), 192:(APL2,), 189:(APL2,),
219:('It was a gap once: walk refused the family. The refusal is gone, by a commit that nobody named.',),
249:('Untrue today: `RR64` declares `opr TIMES`, which is `×`.',), 174:('The `fortress-repo` skill states it: `/` on two integers gives a `QQ`.'+RAN,),
41:('The notes of R-40 say it, as its workaround.'+RAN,), 43:('The notes of R-40 say it.'+RAN,), 137:('The notes of R-40 say it.'+RAN,),
103:('The workaround of R-40, for a reduction over `Any`. Its program stops today, since a range\'s sum starts from the identity, and its `join` gets the numeral `0` beside an object: a true identity is the program\'s to give.',),
1189:('Beside R-103\'s claim in one program, which stops today for R-103\'s reason. Split off R-103.',),
46:(OLD+RAN,), 47:('The context of R-100, whose notes say what the mix-in asks of a carrier.'+RAN,), 48:(OLD+RAN,), 160:(OLD+RAN,), 264:('Two retired programs differ in last digits by the order of a fold.',),
55:(FACT+': a view is an object that implements the array\'s trait.'+RAN,), 150:(FACT+': a view is an object that implements the array\'s trait.'+RAN,), 170:(FACT+': a view writes through its `put`.'+RAN,), 226:(FACT+': a view keeps the vector\'s algebra. R-54 names the way.',),
57:('Gated on both paths, at each number type.',T+'ArrayFactoryNumberTypes.fss'), 105:(OLD+' The paste of two matrices is R-106.',), 110:('The notes of R-56 say it, as its workaround.',),
224:('The `fortress-repo` skill states it: an array parameter is the caller\'s object.',), 134:('As the api of `Map` says.'+RAN,), 1192:('As the api of `Map` says.'+RAN+' Split off R-134.',), 136:('As the api of `Map` says.'+RAN,), 1193:('As the api of `Map` says: it declares `dom(self)`.'+RAN+' Split off R-136.',),
138:('As the api of `Indexed` says.'+RAN,), 60:(OLD+' A run proves no absence of a race.',), 61:('Gated under walk. The compiled half is R-82.',T+'Spawn5.fss'), 155:('The `fortress-repo` skill states it: tasks may write different elements of one array.',),
70:(FACT+'. What is open on compiled transactions is R-322 and R-324.',), 310:('Superseded: the compiled checker finds no error in the one library\'s fourteen components.',), 306:(FACT+': the code generator boxes every number, and what that costs.',),
180:(APL2,), 194:(APL,), 195:(APL2,), 197:(APL,), 198:(APL2,), 206:(APL,), 260:(APL2,), 282:(APL2,), 220:(APL,), 231:(APL,), 245:(APL,), 256:(APL,), 1199:(APL2,),
205:('The notes of R-186 say it.',), 289:('A measurement with stand-ins for two apis; R-288 holds the gap.',), 266:('Gated.','ProjectFortress/syntax_abstraction_tests/ForUse.fss'), 190:('The `fortress-repo` skill gives the order of the source path.',), 191:(APL,), 162:('The `fail` of the library as it is meant to be. An exit status of 1 after `FAIL: verdict FAIL`, at 63af91fc98.',),
64:('Fortify typesets as it should.',), 65:('Fortify typesets as it should.',), 1185:('Fortify typesets as it should. Split off R-65.',), 118:('The team\'s gated test shows it under walk. The compiled refusal is R-701, and the stale note at the head of the traits chapter R-1190.',T+'contracts1.fss'),
120:('The tree has `test` functions, and `fortress test` runs them. The other form of a `test` declaration is R-121.'+RAN,), 1191:('The workaround of R-121, whose notes say it.'+RAN+' Split off R-120.',), 139:('What a way of computing gradients costs, and nothing on the tree.',),
154:('A timing of walk at 4ebf80aec, and walk has changed since.',), 163:('A timing of walk at 4ebf80aec for a retired design.',), 1205:('A timing of walk, whose speed is no measure of the language. Split off R-306.',), 298:(FACT+', with the two timings.',), 299:(FACT+', with the timings; a diagonal gets its own product by an override of `mul`, as in `explorations/run-c4/src/FlatArrays.fss`.',),
}
for n in (179,201,204,208,209,212,222,227,232,270,272,276,277,285): W[n]=(APL if n!=232 else APL2,)
left=[n for n in pos if n not in W]; extra=[n for n in W if n not in pos]
print('positive',len(pos),'to retire',len(W),'left',left,'extra',extra)
for n,w in W.items():
    c=list(rows[n]); c[2]='RETIRED'; c[3]='—'
    if len(w)>1: c[5]='`'+w[1]+'`'
    c[7]=f'No gap: it works. {w[0]} full text: history, R-{n}' if not w[0].startswith('Untrue') else f'No gap. {w[0]} full text: history, R-{n}'
    open(f'{H}/lines/{n}.txt','w').write('| '+' | '.join(c)+' |\n')
