# Report: the cold read's flags, after climb batch 44b's landing

I fixed 42 of the 45 flags, all in one commit, `2a1ed6910f`, which is not pushed. The lint now finds nothing in the changed files. I ran no Fortress program: I checked the facts against entries, rows, code and gated tests.

## What changed, and why

**`compiler.md`**
- **Two bullets had run into one.** My first task had removed a line break, so the bullet on reductions without a static argument was hidden in the one before it. It is a bullet again.
- **DSL grammar:** the sentence on a grammar that expands to an applied function expression is cut. The rule before it covers the case.
- **Dispatch:** a reader could not tell what "It" was. The text now says "That method chooses among the declarations …".
- **Type assumptions:** "`r`'s type variable" was not defined. The text now says that the bound of a type parameter counts as the receiver's trait.
- **`RR32` comparison:** a worker could not tell which library overflows the stack. The text now says "Against the prelude".
- **The workaround beside it is cut.** Binding the value at `RR64` changes the answer for a numeral that rounds, such as 0.1.
- **`-debug checker`:** my new bullet is cut. It named no place to stop and no way to attach a debugger.
- **The count stage's time:** a worker could take a slow run under load for a slowdown of its own change. The text now says that load lengthens it, to 500 to 760 seconds while the gate's suites run on the same machine.

**`interpreter.md`**
- **A numeral beside `Any`:** the advice "give each operand its number type" could be read in two ways, and it was a workaround. It is cut. The text now gives the two cases where walk's `=` departs, each with walk's answer and the rules' answer. A worker needs both to write the `XXX` test.
- **Functions of different lengths:** "none or more" also covered one parameter. The text now says "with none, or with two or more".
- **Varargs pairs:** a worker could not tell which message walk gives. The text now names the rules that walk checks at each expansion. It also says why the pair of `v` still gets the team's message.
- **Smaller fixes in the same section:**
  - "It" is now "Walk".
  - The example names an object's own methods.
  - The sentence on lists of different lengths no longer contradicts its bullet.
- **`override`:** the rule on return types is now two short sentences.
- **The compiled model check:** "never compiles again" stood beside "makes again". A worker also expected a short run after an edit of the compiler. The text now says that such an edit compiles every component that a check uses again.

**`library.md`**
- **A first argument that is never converted:** the reason could be read as an instruction, and the result was not given. The text now names the kind of method, the reason and the refusal on both paths.
- **`where` clauses:** a worker could have edited the component in place of the api. The text now says "In the api, write …". A function's `where` clause now stands in the list of what a header holds.

**`revival-changes.md`**
- **A value typed `Any`:** the text gave two different rules for the numeral beside it. It now says that such a value, or one typed `Number` or by a type parameter, does not count. The rule for a call with no value then applies.
- **The exceptions to rule 1:** two passages seemed to contradict each other, and "the two" named nothing. Each exception now says which declarations it means, and the pointer leads past the list.
- **Varargs:** "stands by itself" was coined. The text now says that the numeral "has no value beside it".
- **`=` and `SEQV`:** the text called numbers an exception to a rule that does not cover them. It now says that they compare by value instead, and that the list describes `SEQV`.
- **Tuples:** the text now shows a nested pair and triple.
- **The rest:** the three lint hits are reworded, and the other changes are of wording only.

**`tests-running.md`**
- "Round trip" was not defined, and the checked apis were not named. The text now names `For.fsi` and the apis that it depends on.

**`tests-writing.md`**
- A worker who tests a number's type with `assert(x, y)` writes a test that cannot fail. The text now says so and points to `ilkName`. The pointer for numbers now leads to "Numbers".

## Flags left

- **Whether walk chooses among the same declarations** (`compiler.md`, "Dispatch"). F-444 speaks of the compiled path only, and I found no entry that settles it for walk.
- **What to do with a limit of the design** (`revival-changes.md`, the opening). The record gives no single action. R-923 has a plain test that asserts today's answer, and R-1016 has an `XXX` test.
- **Which other comparisons take a `ZZ64` beside an `RR64`** (`revival-changes.md`, "Numbers"). The refusal is loud, so a new sentence fails the admission test. Its home is `library.md`, "The curator's decisions on the library". F-622 grounds it for `<` and `+` only.

## Decisions not taken

- **A limit of the design.** The alternatives are to define it with one action for every such row, or to let each row say how it is tested.

## For the coordinator

- **Defects whose workaround the skill no longer teaches:** R-528 and R-1016. The switch-over repairs R-528. R-1016 ends once walk runs the checker.
- **The advice for R-1008 is still there.** The installed text tells the worker to write the static argument, which P-180 would cut. No flag named it, so I left it.
- **The orientation's text is no longer word for word what its judge passed.** Its size went from 23,965 to 24,292 bytes. The quiz's key quotes some of the old words, so check its **Skill** lines before you commit it.
- **No check has read the new words in "Numbers".** The judge asked for cases 4 and 14 once more with a fresh reader. That run would test them.
---
session 0f462e41-6e63-432b-a60f-0568a490cd23 turns 47 cache writes 55956 reads 2213322 output 20667 labels {'ephemeral_1h_input_tokens': 55940, 'ephemeral_5m_input_tokens': 0}
