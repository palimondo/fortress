# What happened in this part of Fortress in this month

The project revives the programming language Fortress. Below stands every change that was made to one part of its implementation in one month, each with the rung or the commit that brought it. You press them into a few lines, for somebody who asks "what changed in the interpreter since October?" and has two minutes. Whoever wants more goes from your line to the rungs that you name.

Put together what belongs to one matter, over all batches of the month: a rule that was built in three rungs is one line, and so are eleven repairs of tuples. Order the lines by what weighs most for a program or for whoever works on this part next.

For each line:

- **"what"**: one or two sentences, at most 45 words. What is different at the end of the month, in this part, said as the thing itself: "Walk refuses at load what the overloading rules refuse: two declarations that tie, a getter beside a method of its name, an override that overrides nothing." Name the things. Not "many load checks were added", and not the names of batches. The changes stand in the order of their landing. Where one takes back, narrows or widens what an earlier one did, say how it stands at the end of the month. A second list, if there is one, has changes of the shared front end that show in this part too. Weigh them with the others, and use them above all to see how a matter ended.
- **"units"**: the rungs and commits that it rests on, as they stand in brackets below, all of them, the most important first.

Give at most eight lines, fewer if the month was small. A single change that fits nowhere and that nobody would ask for stays out; a script lists it by its name. Take nothing from outside the list. A line must be true of every unit that it names.

The words: **walk** is the interpreter. **The compiled path** is the checker, the code generator and the run time. **The front end** is shared by both: the parser, name binding, the steps before the checker. **The one library** is the interpreter's library, onto which the compiled path is to move; **the prelude** is the compiler's own small library. A **numeral** is a number written in a program. Plain, short, literal sentences, for somebody who knows Fortress and none of these changes. No praise, and no "improved".

Answer with JSON alone: {"lines": [{"what": ..., "units": ["39/V", ...]}, ...]}
