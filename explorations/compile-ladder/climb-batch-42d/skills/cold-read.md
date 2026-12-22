<!-- The cold read of the fortress-repo parts that the skill writer changed for climb batch 42d's landing (base 72a8ea390, head 888bf85109): the lint's output, what a new worker takes from each changed section, 41 flags with a proposed fix each, the undefined terms, the gotchas and the count. Read by the skill writer. -->

# Cold read: fortress-repo, 72a8ea390 to 888bf85109

Read as a worker new to the repository. Parts: `SKILL.md`, `compiler.md`, `interpreter.md`, `library.md`, `revival-changes.md` and `tests-writing.md`. No claim was checked against the code or the record. Where a proposed sentence adds a fact, the flag says that the writer must check it.

## 1. The lint

Command, from `/home/user/fortress`: `python3 explorations/coordinator/tools/skills-lint.py --since 72a8ea390 <the six parts>`. It exits 1. Its whole output:

    .claude/skills/fortress-repo/references/revival-changes.md:32: register: semicolon: If one of the two is the library's, any run with a filled cache loads them (R-342; `interpreter.md`, "What walk checks").
    .claude/skills/fortress-repo/references/revival-changes.md:95: register: clause_stack: [where, where] Otherwise it is `QQ` where the expression contains `/`, also for a whole result such as `4/2`, and an integer numeral's default where it does not.
    .claude/skills/fortress-repo/references/revival-changes.md:99: register: long25: [31 words] If one of them takes the call's numerals at their default type, that one runs, unless one takes a numeral at the type of a value beside it (P-46, below).
    .claude/skills/fortress-repo/references/revival-changes.md:99: register: so_open: [So] So `1.0 s` for `s: ZZ32` is `RR64`'s product, since `1.0` cannot be a `ZZ32`.
    .claude/skills/fortress-repo/references/revival-changes.md:101: register: long25: [29 words] Beside a value of a known type, a numeral at a call takes the value's type, not its default, where a declaration takes it at that type (P-46).
    .claude/skills/fortress-repo/references/revival-changes.md:101: register: so_open: [So] So for `n: ZZ64`, `f(n, 7)` runs `f(a: ZZ64, b: ZZ64)`, not `f(a: ZZ64, b: ZZ32)`.
    .claude/skills/fortress-repo/references/revival-changes.md:103: register: so_open: [So] So for `n: ZZ64`, `g(n, 5)` runs `g(a: ZZ64, b: ZZ32)`, alone or beside `g(a: Any, b: Any)`.
    .claude/skills/fortress-repo/references/revival-changes.md:103: register: long25: [28 words] The numeral runs a more specific declaration where its coercion reaches one whose parameter types are strict subtypes of those of the declaration that fits its default type.

## 2. What I would do after each changed section

- `SKILL.md:81`, the two libraries: I know that the checker passes fourteen components of the one library, and that the count stage shows this for `FortressLibrary`. I do not know what the refusal of `Map`, `QuickSort` and `Set` means for my program (flag 1).
- `SKILL.md:132-133`: nothing new. The change gives "Traits and objects" its own bullet again.
- `compiler.md:108`, the class loader: if a class fails to load, I ask first whether the program computes a size that has no value, such as a power at a negative exponent.
- `compiler.md:109`, the runtime: in a JUnit test of tasks on N threads, I fork N - 1 tasks and run the last one myself. I do not know which thread must run it (flag 3).
- `compiler.md:193`, sizes: I expect the checker to refuse a function passed as a value at a size that breaks its condition. I treat every constructor call as a use of its type, whether its static arguments are written or inferred. I cannot say what "holds inside its methods" lets me write (flag 7).
- `interpreter.md:73`: I give no type a functional and a dotted method of one name, inherited ones included. Both paths refuse it.
- `interpreter.md:75`, `opr` static parameters: I know that walk checks such a type in two ways. I do not know what goes wrong, so I do nothing differently (flag 9).
- `interpreter.md:77`, two dotted methods of different lengths: I do not declare `m(x: Any)` beside an own or inherited `m` with more parameters.
- `interpreter.md:95` and `:122`, the check against the library: to test whether walk refuses two operators, I run with `COLD_CACHE=1`. A second run that passes shows nothing. I cannot say which single declarations walk checks (flags 14 and 15).
- `library.md:25-26`, conversions into `RR64`: I write `x.asRR64` for an `NN32` and a `ZZ64`, and nothing for the 8- and 16-bit types and `ZZ32`. I expect `array1` over an 8- or 16-bit type to give a `Vector`.
- `library.md:29`, `SUM` and `PROD` over a type that is not a number: I expect a `CastError` on both paths. I do not know what to write in its place (flag 22).
- `library.md:61`, type aliases: I copy the component's alias from the api's, character by character.
- `revival-changes.md:3`: I do not build on a behaviour that the passage calls a defect.
- `revival-changes.md:26`: I count an abstract functional method as an overload under the Meet Rule.
- `revival-changes.md:32`: as `interpreter.md:122`.
- `revival-changes.md:91` to `:103`, numerals: at a call, a numeral takes the type of the other argument if a declaration takes it there. Today neither path does this. Where no declaration does, the numeral takes its default, or a more specific declaration that it converts to. I cannot say which rule covers a call over `Any` alone (flag 34).
- `revival-changes.md:95`: I expect `4/2` to be a `QQ` where no type is given.
- `tests-writing.md:33`: I give no local variable or parameter the name of a library function or constant.

The second question, on repair history and idle detail: `interpreter.md:77` repeats a sentence of `:88` (flag 12). `library.md:26` repeats a fact of `:25` (flag 20). No changed passage names a batch, a rung or a review.

## 3. The flags

### `SKILL.md`

**1.** Line 81. "The checker still refuses `Map`, `QuickSort` and `Set`."
- Kind: reads two ways; a gotcha left out.
- Problem: a worker does not learn that these are components of the one library, or that a program that imports one does not compile with `FORTRESS_LIBRARY=one`. It would look for the defect in its own program. Seventeen components also reads as the whole library, and the next sentence reads as if the switch-over waits for the natives alone.
- Confidence: medium.
- Fix: restate. "The checker refuses three other components of this library, `Map`, `QuickSort` and `Set`, so a program that imports one of them does not compile with `FORTRESS_LIBRARY=one`." The writer must check the second half. If it does not hold, delete the sentence: it then changes no action.

### `references/compiler.md`

**2.** Line 108. "It also refuses one that reads as a value a size that cannot be computed, such as a power at a negative exponent."
- Kind: reads two ways.
- Problem: "reads as a value" reads first as "looks like a value", and "one" stands far from "an instance".
- Confidence: medium.
- Fix: restate. "It also refuses an instance whose code uses a size as a value where the loader cannot compute the size, such as a power at a negative exponent."

**3.** Line 109. "If N tasks of a JUnit test must run at once on a pool of N threads, fork N - 1 and run one in place. If the test forks all N, a join can block a thread that the last task needs."
- Kind: a gotcha left out.
- Problem: the passage does not say that the code that forks must itself run on a thread of the pool. A worker that forks from JUnit's own thread and runs one task "in place" runs that task outside the pool.
- Confidence: medium.
- Fix: restate. "In a JUnit test, the task that forks others takes one thread of the pool. So if N tasks must run at once on a pool of N threads, start one task in the pool, and let it fork the other N - 1 and then do its own share."

**4.** Line 109, the same passage.
- Kind: detail in a place where its reader does not look.
- Problem: the bullet is about cells and transactions. A worker that writes a JUnit test of tasks looks in `tests-writing.md` or at "To run one unit-test class" in `tests-running.md`, which already speaks of the number of threads.
- Confidence: low.
- Fix: move it to `tests-running.md`, after "at one thread, a test that needs a second thread fails", or give it a bullet of its own.

**5.** Line 193. "It checks the condition also where a function is used as a value, as in `app(g[\0\])`."
- Kind: a term not defined where it is used.
- Problem: `g` gets its declaration six sentences later, and nothing declares `app`. A worker cannot see that `g[\0\]` breaks a condition.
- Confidence: medium.
- Fix: delete the sentence here, and extend the later example: "The checker refuses `g[\1\]()` for `g[\nat n\](): ZZ32 where { n > 1 }`: 'is not applicable: its where clause requires 1 > 1.' It also refuses `g[\1\]` passed as a value, as in `app(g[\1\])`."

**6.** Line 193. "The checker checks a size condition or equation at a type's use, at a coercion and at a call."
- Kind: the change makes this sentence incomplete.
- Problem: the list has three places, and a fourth follows two sentences later. `revival-changes.md:73` gives the same three. A worker that reads only the list misses the fourth.
- Confidence: low.
- Fix: put the fourth in both lists: "at a type's use, at a coercion, at a call and at a function passed as a value".

**7.** Line 193. "An object's condition holds inside its methods and its coercions."
- Kind: reads two ways.
- Problem: it can mean that the checker assumes the condition there, or that an object always meets its condition. It does not say what this allows, and "an object's" leaves the reader to ask about a trait's. The rule that it completes stands four sentences earlier: "an open condition passes only where the `where` clause of an enclosing declaration states the same condition".
- Confidence: high.
- Fix: move it after that rule and restate: "Inside an object's methods and coercions, the object's own `where` clause counts as such a clause." The writer must say whether a trait's does too.

### `references/interpreter.md`

**8.** Line 75. "A trait or object with an `opr` static parameter can have a method named by that parameter." and "the component's operators of the same fixity"
- Kind: terms not defined where they are used.
- Problem: a worker that is new to Fortress cannot picture a method named by a static parameter, and the part does not define "fixity".
- Confidence: medium.
- Fix: give an example, and name the forms. "A trait or object with an `opr` static parameter can name a method by it, as `opr ODOT(self, other: T): T` in `trait Op[\T, opr ODOT\]`." Then write "of the same form (infix, prefix or postfix)". The writer must check the example's form.

**9.** Line 75. "If the component makes no instance of the type, walk checks the method beside the component's operators of the same fixity. If it makes one, walk checks the method only when a call runs it (ledger R-1642)."
- Kind: detail that changes no action as written; a gotcha left out.
- Problem: the passage gives the mechanism and not its result. The reader cannot tell whether walk refuses valid programs, runs invalid ones, or both, or which operators it compares. It has no action to take.
- Confidence: high.
- Fix: restate as the result, in the list of departures that starts at line 87. "A method that an `opr` static parameter names: if the component makes no instance of its type, walk compares the method with every operator of the component of the same form, whatever its name, and can refuse a valid program at load. If the component makes an instance, walk finds an invalid pair only when a call runs the method (ledger R-1642)." The writer must check both results.

**10.** Line 75. "makes no instance of the type"
- Kind: reads two ways.
- Problem: in this part, an instance is an object at some lines and an instantiation, as `Tg[\3\]`, at others. A worker cannot tell whether `object O extends Op[\ZZ32, +\]` makes an instance.
- Confidence: medium.
- Fix: say which. "If the component writes no instantiation of the type" or "If the component makes no object of the type".

**11.** Line 77. "Beside an inherited `m(a: ZZ32, b: ZZ32)`, the own `m(x: Any)` "fails the Meet Rule"."
- Kind: a gotcha left out; register.
- Problem: the own method takes every argument that the inherited one takes, so the reader expects no meet to be missing. The reason, that walk reads the receiver as an extra first parameter, comes five sentences later. "The own `m(x: Any)`" is not plain English.
- Confidence: medium.
- Fix: move this sentence to the one that gives the reason and the like example. "It reads each method's receiver, the type that declares it, as an extra first parameter. So it refuses an object's own `m(x: Any)` beside an inherited `m(x: ZZ32)` or `m(a: ZZ32, b: ZZ32)`: "fails the Meet Rule"."

**12.** Line 77. "Walk checks a generic object's own pair through the stand-in, over every instance."
- Kind: detail that prevents no misunderstanding.
- Problem: line 88 says the same: "Through the stand-in, it checks a generic object's own dotted methods without static parameters over every instance." A reader compares the two to find a difference.
- Confidence: high.
- Fix: delete it here.

**13.** Line 95. "For operators, see the paragraph on the cache, below."
- Kind: makes the worker search.
- Problem: the paragraph stands 27 lines below, has no heading, and opens on another subject: "Walk checks a program's declarations of a name against the library's".
- Confidence: low.
- Fix: state the fact. "If the name is an operator, walk checks the pair only on the run that analyses the component (the paragraph after the list of library edits, below)."

**14.** Line 122. "It also checks a trait's functional operator that is the program's only one."
- Kind: reads two ways.
- Problem: "only one" can be the program's only operator, or its only declaration of that operator's name. By the first reading, a program with a `+` and a `*` escapes the check.
- Confidence: high.
- Fix: restate. "It also checks a functional operator of a trait whose name the program declares only once."

**15.** Line 122. "Walk checks functions named by identifiers on every run."
- Kind: reads two ways; a case left out.
- Problem: the sentence before it says that walk loads a single top-level function unchecked. So "functions" means only those that walk checks. The paragraph also does not say whether walk checks a trait's single functional method that an identifier names.
- Confidence: medium.
- Fix: restate. "Where walk makes this check, it makes it on every run if the name is an identifier." Then add the missing case.

**16.** Line 122. "It refuses two operators that break the Meet Rule or the Return Type Rule only on the run that analyses their component."
- Kind: reads two ways.
- Problem: line 97 says that walk loads a type that provides two functional symbolic operators that break the Meet Rule, such as two `||`. A worker with such a type expects a refusal on the first run and gets none.
- Confidence: low.
- Fix: add the limit: "except two that one type provides (R-611, above)". The writer must check it.

**17.** Line 122. "For example, the second run of a program loads two of its own operators that the first run refused."
- Kind: a gotcha left out.
- Problem: `harness-one.sh` keeps its cache between calls. So a worker that runs the same refusal test twice sees another result the second time, with nothing changed, and can take it for the effect of its fix.
- Confidence: low.
- Fix: make the last sentence an instruction. "Run each test of such a refusal with `COLD_CACHE=1`: `harness-one.sh` keeps its cache between calls."

### `references/library.md`

**18.** Line 25. "`NN32` and `ZZ64` convert into `RR64` only explicitly, by the getter `x.asRR64`."
- Kind: a gotcha left out.
- Problem: the two sentences read as the whole list of number types, but `NN64`, `ZZ`, `QQ` and `RR32` are missing. A worker cannot tell whether a `ZZ` converts at all.
- Confidence: medium.
- Fix: name the rest. "`NN32`, `ZZ64`, `NN64`, `ZZ` and `QQ` convert into `RR64` only explicitly, by the getter `x.asRR64`. `RR32` converts implicitly." The writer must check each type.

**19.** Line 25, the same sentence, for `NN32`.
- Kind: a gotcha left out.
- Problem: every `NN32` is exact in `RR64`, and `revival-changes.md:99` ties an implicit conversion to an exact one. So a worker reads the missing coercion as a defect and adds it. It also does not learn that `u = r`, for an `NN32` `u` and an equal `RR64` `r`, answers `false` with no error (`revival-changes.md:111`).
- Confidence: medium.
- Fix: add one sentence. "`NN32` has no coercion into `RR64`, although each of its values is exact there. Convert it before you compare: `u.asRR64 = r`."

**20.** Line 26. "and into `QQ` and `RR64`, but not into `RR32`"
- Kind: detail that changes no action.
- Problem: line 25 already says that the four types convert into `RR64`. A reader compares the two lines to find a difference.
- Confidence: low.
- Fix: state it once. Write line 26 as "and into `QQ`, but not into `RR32`".

**21.** Line 29. "Where the static argument, written or taken from that declared type, is not a number type of the library, such as a user group, a `SUM` or `PROD` ends in `CastError` on both paths, with terms or with none (ledger R-436)."
- Kind: reads two ways; a term not defined.
- Problem: "a number type of the library, such as a user group" reads as if a user group were one of the library's number types. The part does not define "user group". "That declared type" points back past two rules about other cases.
- Confidence: high.
- Fix: restate. "A `SUM` or `PROD` ends in `CastError` on both paths, with terms or with none, where its static argument is a type that the program declares, such as a number type of its own or another type below `AdditiveGroup`. The static argument is the one written, or the declared type of the value (ledger R-436)."

**22.** Line 29, the same sentence.
- Kind: a gotcha left out.
- Problem: the passage gives no way to sum a program's own type. It also does not say what happens where no static argument is written and no type is declared, so a worker can take that form for the way out.
- Confidence: medium.
- Fix: add the working form if one is known, such as a loop inside `atomic` or a reduction of the program's own, and say whether the form with no static argument and no declared type also fails.

**23.** Line 61. "They compare the text of the two declarations, without expanding a type alias in it. A parenthesis counts, and a name counts as written."
- Kind: reads two ways; register (a coined phrase, "a parenthesis counts").
- Problem: "the text" can include spaces, line breaks and comments. "A name counts as written" does not say whether `A.T` matches `T`.
- Confidence: medium.
- Fix: restate with examples. "The two sides must be written alike: `(ZZ32)` does not match `ZZ32`, and a qualified name does not match the plain one. Spaces and comments make no difference." The writer must check the last sentence and the qualified name.

### `references/revival-changes.md`

**24.** Line 32. "If one of the two is the library's, any run with a filled cache loads them (R-342; `interpreter.md`, "What walk checks")."
- Kind: a lint hit, semicolon.
- Problem: the parentheses hold two kinds of pointer.
- Confidence: low.
- Fix: "(R-342). `interpreter.md`, "What walk checks", gives the detail."

**25.** Line 32. "The checker refuses such a pair in one component, but accepts it against an operator of `FortressLibrary` (R-918)."
- Kind: the change makes this sentence wrong.
- Problem: the subject was a program's operator, and is now a pair of operators. A pair cannot be "against an operator".
- Confidence: medium.
- Fix: "The checker refuses such a pair where one component declares both, but accepts it where one of the two is `FortressLibrary`'s (R-918)."

**26.** Line 32. "only on the run that analyses them" and "any run with a filled cache"
- Kind: terms not defined where they are used.
- Problem: the part does not say that a run analyses a component only where the cache holds no current entry for it, or that "filled" means that the cache holds the library's entries. A worker cannot tell which of its runs is which.
- Confidence: medium.
- Fix: "only on the run that analyses their component, which is a run that finds no current entry for it in the cache", and "any run whose cache already holds the library's entries". The second also mends `interpreter.md:122`, "every run with a filled cache".

**27.** Line 91. "unless a value beside it at a call gives it a type (P-46, below)"
- Kind: a term not defined where it is used.
- Problem: in this part, "beside" otherwise joins two overloads, as "`k(x: NN32)` beside `k(x: Any)`". Here it means another argument or operand of the same call. Lines 99 and 101 use it so too.
- Confidence: medium.
- Fix: define it at line 91. "unless another argument or operand of the same call gives it a type (P-46, below)".

**28.** Line 95. "Otherwise it is `QQ` where the expression contains `/`, also for a whole result such as `4/2`, and an integer numeral's default where it does not."
- Kind: a lint hit, clause stack.
- Problem: "where it does not" stands far from "contains `/`". "The default", at the start of the passage, follows a sentence about a numeral's default and means the constant's.
- Confidence: medium.
- Fix: "The constant's default is `RR64` if any numeral in the expression has a radix point. If none has and the expression contains `/`, it is `QQ`, even for a whole result such as `4/2`. Otherwise, it is an integer numeral's default."

**29.** Line 95. "at a built-in number type"
- Kind: two words for one thing.
- Problem: `library.md:26` and `:29` say "the library's other number types" and "a number type of the library". A worker asks whether `QQ`, which is a trait of the library, is built in.
- Confidence: low.
- Fix: write "at a number type of the library" in both parts.

**30.** Line 99. "If one of them takes the call's numerals at their default type, that one runs, unless one takes a numeral at the type of a value beside it (P-46, below)."
- Kind: a lint hit, 31 words; reads two ways.
- Problem: "one" names two declarations, and the sentence does not say which runs in the exception.
- Confidence: medium.
- Fix: "If one of them takes the call's numerals at their default types, that declaration runs. But if another takes a numeral at the type of another argument, that other declaration runs (P-46, below)."

**31.** Line 99. "So `1.0 s` for `s: ZZ32` is `RR64`'s product, since `1.0` cannot be a `ZZ32`."
- Kind: a lint hit, a sentence that opens with "So".
- Problem: the example shows the rule, and does not follow from the exception just before it.
- Confidence: low.
- Fix: "For example, `1.0 s` for `s: ZZ32` is `RR64`'s product, because `1.0` cannot be a `ZZ32`."

**32.** Line 101. "Beside a value of a known type, a numeral at a call takes the value's type, not its default, where a declaration takes it at that type (P-46)."
- Kind: a lint hit, 29 words.
- Problem: the condition comes in two pieces, at the two ends.
- Confidence: low.
- Fix: "At a call, a numeral takes the type of another argument if that type is known and a declaration takes the numeral at it (P-46)."

**33.** Line 101. "So for `n: ZZ64`, `f(n, 7)` runs `f(a: ZZ64, b: ZZ64)`, not `f(a: ZZ64, b: ZZ32)`. **Silent defect (R-1628):** on both paths, `f(n, 7)` runs `f(a: ZZ64, b: ZZ32)`"
- Kind: reads two ways; a lint hit, "So".
- Problem: two sentences in a row say that the same call runs two different declarations. By line 3, a sentence without a P-number states a fact of the tree, so the first one is a fact, and it is false today. "So" also follows the sentence on `Any`, and not the rule.
- Confidence: high.
- Fix: "By this rule, `f(n, 7)` for `n: ZZ64` must run `f(a: ZZ64, b: ZZ64)`, not `f(a: ZZ64, b: ZZ32)`. **Silent defect (R-1628):** today both paths run `f(a: ZZ64, b: ZZ32)`."

**34.** Line 101, "The rule does not settle one case: the only declaration that applies is over `Any`, as at `n SEQV 7`", against line 103, "Elsewhere includes a call where no declaration takes the numeral at the value's type, or only one over a wider type, such as `Any`."
- Kind: reads two ways.
- Problem: a call whose only declaration is over `Any` fits both sentences. Line 101 says that no rule settles it, and line 103 gives it a rule. A worker cannot say whether `false` for `n SEQV 7` is right.
- Confidence: high.
- Fix: say in line 103 how its case differs: "a call where a declaration over `Any` takes the numeral at the value's type, and another declaration takes the numeral's default". If the two cases do not differ, delete one sentence.

**35.** Line 101. "The rule does not settle one case ... Both paths take the default, so it is `false` for `n: ZZ64 = 7`."
- Kind: a decision's status, without an action.
- Problem: an open case goes stale when it is settled, and the passage does not say what a worker may do with today's answer. "It" stands for `n SEQV 7`, two clauses back.
- Confidence: medium.
- Fix: replace it with the action. "Assert no value for `n SEQV 7` in a test: bind the numeral first, as `seven: ZZ64 = 7`, and compare the two."

**36.** Line 101. "and `(x = 0.1)` is `false` for `x: RR32 = 0.1`, where the rule gives `true`"
- Kind: a gotcha left out.
- Problem: the passage gives no way around the defect. A worker that writes `assert(x, 0.1, "...")` for an `RR32` gets a failure, or another overload runs with no error.
- Confidence: medium.
- Fix: add "Until it is fixed, bind the numeral at the type first, as `c: RR32 = 0.1`, and pass `c`."

**37.** Line 103. "Elsewhere at a call" and "Elsewhere includes a call where no declaration takes the numeral at the value's type"
- Kind: one word for two things.
- Problem: at line 91, "elsewhere" is a place that fixes no type. Here it is a call that the rule of line 101 does not cover. "Includes" leaves out the plain case, a call with no other argument, as `k(5)`.
- Confidence: medium.
- Fix: "**At any other call, a numeral can run a more specific declaration ... (P-46).** These are the calls with no other argument of a known type, and the calls where no declaration takes the numeral at that argument's type."

**38.** Line 103. "So for `n: ZZ64`, `g(n, 5)` runs `g(a: ZZ64, b: ZZ32)`, alone or beside `g(a: Any, b: Any)`."
- Kind: a lint hit, "So".
- Problem: the example shows the default type, and stands under a title about a more specific declaration, before the rule that it would illustrate.
- Confidence: low.
- Fix: "For example, `h(n, 5)` for `n: ZZ64` runs `h(a: ZZ64, b: ZZ32)`, also beside `h(a: Any, b: Any)`: the numeral takes its default."

**39.** Line 103. "The numeral runs a more specific declaration where its coercion reaches one whose parameter types are strict subtypes of those of the declaration that fits its default type."
- Kind: a lint hit, 28 words; register (a numeral runs nothing, the call does).
- Problem: a worker must read four nested clauses to find the test.
- Confidence: low.
- Fix: "Take the declaration that fits the numeral's default type. If the numeral converts to the parameter type of another declaration, and that declaration's parameter types are strict subtypes of the first one's, the call runs the other."

**40.** Line 103. `g(a: ZZ64, b: ZZ32)` and `g[\T\](x: T)` beside `g(x: NN32)`
- Kind: one name for two things.
- Problem: two functions named `g` stand in one paragraph, and the defect at its end reads as if it were about the first.
- Confidence: low.
- Fix: name the first one `h`, as in flag 38.

### `references/tests-writing.md`

**41.** Line 33. "Do not name a variable or a parameter after a functional method of the library, such as ... Do not name a local variable or a parameter after a constant of the library, such as `ZZ8_MIN` or `characterControl`."
- Kind: register (a sentence frame repeated); a case left out.
- Problem: the two sentences differ in one word, "local", which a reader misses. It then asks whether a top-level variable may take a constant's name.
- Confidence: low.
- Fix: one frame. "Do not name a local variable or a parameter after a functional method or a constant of the library, such as `even`, `shift`, `ZZ8_MIN` or `characterControl`. Do not name a top-level variable after a functional method either: a constant's name is free there." The writer must check the last clause.

## 4. The undefined terms

- `app` and `g`, in `app(g[\0\])`: `compiler.md:193` (flag 5).
- An object's condition that "holds": `compiler.md:193` (flag 7).
- "In place", of a task: `compiler.md:109` (flag 3).
- A method "named by" an `opr` static parameter: `interpreter.md:75` (flag 8).
- "Fixity": `interpreter.md:75` (flag 8).
- "Makes an instance", of an object or of an instantiation: `interpreter.md:75` (flag 10).
- "User group": `library.md:29` (flag 21).
- "The text" of a declaration: `library.md:61` (flag 23).
- "The run that analyses them" and "a filled cache": `revival-changes.md:32`, and `interpreter.md:122` (flag 26).
- "A value beside it", of a numeral at a call: `revival-changes.md:91` (flag 27).
- "Built-in number type", beside "number type of the library": `revival-changes.md:95` (flag 29).

## 5. The gotchas

- `SKILL.md:81`: a worker compiles a program that imports `Map` with `FORTRESS_LIBRARY=one`, and looks for the defect in its own program (flag 1).
- `compiler.md:109`: a worker forks N - 1 tasks from JUnit's own thread, and runs the last task outside the pool (flag 3).
- `interpreter.md:75`: a worker meets a refusal of a type with an `opr` static parameter, and cannot tell whether walk or its program is wrong (flag 9).
- `interpreter.md:122`: a worker with one functional operator in a trait thinks that walk leaves it unchecked, because its program has other operators (flag 14).
- `interpreter.md:122`: a worker runs a refusal test twice with nothing changed, sees the second run load the program, and takes that for the effect of its fix (flag 17).
- `library.md:25`: a worker compares an `NN32` with an equal `RR64`, and gets `false` with no error (flag 19).
- `library.md:25`: a worker adds a coercion from `NN32` to `RR64`, as if its absence were a defect (flag 19).
- `library.md:29`: a worker sums its own type with `SUM`, gets a `CastError`, and has no other form to write (flag 22).
- `revival-changes.md:101`: a worker builds on `f(n, 7)` running the `ZZ64` declaration, which neither path does today (flags 33 and 36).
- `revival-changes.md:101`: a worker asserts `x = 0.1` for an `RR32` `x`, and the assertion fails with no hint of the cause (flag 36).
- `revival-changes.md:101`: a worker writes a test that asserts today's answer of `n SEQV 7`, which no rule settles (flag 35).

## 6. The count

41 flags: 7 high, 20 medium, 14 low. 8 lint hits, all in `revival-changes.md` (lines 32, 95, 99 twice, 101 twice, 103 twice), each covered by a flag: 24, 28, 30, 31, 32, 33, 38 and 39.
