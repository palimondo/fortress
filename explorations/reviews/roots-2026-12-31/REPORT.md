<!-- Which places in the code are the root of several open gaps, for the planning of the next batches: the 617 open rows of 30 December 2026 laid over the technical-debt map. The answer, seven roots in their order by both drivers, each with a small program and what goes wrong; the curator's assumption that the gaps come from decisions spread over the code, tested in numbers (half of the rows, between 290 and 350; three of five of the silent wrong answers); where the two drivers part; and the switch-over, how many rows end when the old library goes (45) and when the interpreter runs the checker (up to 100, with 70 that get worse). The rows by group: evidence/groups.md; the places in the code: evidence/places.md. By an Opus worker, 31 December 2026, on main at 5e64b9da04. -->

# What to pull together first

31 December 2026. A **row** is one known gap in the ledger. The **map** is our list of technical debt of 22 December. Every program here was run today, compiled and in the interpreter.

## The answer

- **I would take these three first:** how many values a call hands over, what a written number becomes, and what the running program asks before it runs a generic function. Together 104 rows, 18 of them silently wrong when compiled, and all three lie under the unboxing.
- **Your assumption holds for half of the 617 rows.** About 311 come from a question that the code answers in several places. A third are one wrong place, an eighth were never built.
- **It holds best where it hurts most.** In 43 rows a compiled program gives a wrong answer and says nothing. 26 of these come from such a question.
- **The map and the ledger point to the same places, but the map ranked them low.** What a function takes, and what a written number becomes: both are on it. We put them off, since "no unboxing rung waits for them". The ledger has 113 rows there, and the unboxing goes through most of it.
- **The old library:** its end closes 45 rows. Its tests should move before the unboxing.
- **The interpreter on the checker:** up to 100 rows end, but not yet. Today 70 other rows would get worse by it.

## The roots, in the order I would take them

### 1. How many values does a call hand over?

39 rows, 23 of them ours. This is your tuple with the seven places. I count sixteen.

    g(x: Object, y: Object) = "two objects"
    g(p: (ZZ32, ZZ32))      = "a pair of numbers"

    k(a: ZZ32, b: Any, xs: Any...) = "anything goes"
    k(xs: ZZ32...)                 = "numbers"

- `g(a, b)`, with two numbers held as `Object`, should run the pair's. Compiled, it runs "two objects".
- `k(n, n)` is right. `k(n, n, n)` runs "anything goes". The compiler lists the numbers of arguments that somebody has declared, and three is not among them.
- The interpreter gets both right. Seven rows are silent like this.
- **The map** has the cure as its item 15: one value for a function's header, which can say how it reads at any number of arguments. It ranked low, since we counted old naming bugs for it and not these rows.
- **The unboxing** has to decide for each parameter if it travels bare or in a box. So it meets the compiler's half of these places.
- **Size:** 2 to 3 rungs, high risk, since another function can run. **A probe first:** the record of climb batch 45 says that the design is not known.

### 2. What does a written number become?

27 rows, 26 of them ours, and 5 more on what an `if` gives.

    gen[\T\](z: T, n: ZZ64) = "a ZZ64"
    gen[\T\](z: T, n: Any)  = "anything"

- `gen("s", 2)` is right. `gen("s", if b then 2 else 3 end)` runs "anything".
- With `k(x: RR64)` beside `k(x: Any)`, `k(1.5)` is right and `k(7/2)` runs "anything".
- A number can stand alone, in an `if`, in a pair, or be computed. Six pieces of the checker deal with numbers, and each knows some of these forms. We have repaired this form by form.
- **The map:** item 13. The cure is one function that puts an expression at a type.
- **The unboxing's** first rung waits for the same question to you, number 711: is `3 + 4` a number like a written `7`, for your own types too? The default on file is yes.
- **Size:** 3 rungs, medium risk, with good tests. A probe after your answer.

### 3. What does the running program ask before it runs a generic function?

33 rows, 26 of them the team's.

    both[\T\](a: T, b: T) = "the generic one"
    both(a: Any, b: Any)  = "anything"

- `both(n, s)` holds a number and a string, both as `Any`. The generic one fits, with `T` as `Object`. Compiled, "anything" runs.
- "Which `T` fits?" is worked out three times: by the checker, by the interpreter, and by a test that the compiler writes into the program. The third one asks no condition, and knows no operator or boolean as an argument.
- **The map** has it as item 16, after the unboxing's own work on dispatch. I would turn that round. The unboxing wants to take its choice of a function from this very code.
- **Size:** 2 to 3 rungs, high risk. One probe together with the unboxing's design for that rung.

### 4. Does a condition hold?

42 rows, the largest group, 31 of them ours. A `where` clause is a condition on a type or a size.

    pk[\nat n\](x: Vec[\n\]) where { n > 5 } = "a long one"
    pk(x: Any)                               = "anything"

- For a `Vec` of size 3, the compiled program says "a long one". Nobody asks if 3 is more than 5.
- The checker reads conditions in a dozen places, the interpreter in about six, and the compiled choice of a function in none. Most rows refuse a good program or let a wrong one pass. Only three are silent when compiled.
- **The map** names it only in passing, inside item 15: a condition is part of the same header as in root 1. So one probe should do both.
- **Size:** 1 to 2 rungs after root 1, medium risk. The unboxing needs little of it.

### 5. When does a variable at the top level get its value?

8 rows, 5 of them silent. Here your assumption fails: these five come from one decision, in one place, and it is wrong.

    var log: String = "nothing"
    note(): ZZ32 = do log := "set"; 1 end
    noted: ZZ32 = note()
    run() = println(log)

- Compiled, this prints "nothing". The interpreter prints "set".
- The compiler leaves it to the JVM, which makes each variable when somebody first reads it. The specification makes all of them before the program starts.
- **Size:** 1 rung for a worker, no probe. The start of a program has to be measured with it.

### 6. Which methods does a value have?

21 rows. In 11 of them the checker refuses a good program. In half of these it still sees a method that the object has replaced, in the others it misses one.

- The checker has six ways to list a type's methods, by rules of their own.
- **The map:** the second half of item 6, and item 20.
- **Size:** 4 to 5 rungs, medium risk, a probe first. The unboxing can start without it.

### 7. What does an import bring in?

21 rows, 20 of them the team's. A program can't have a trait `Reduction` of its own, since the library has one.

- **The map:** item 18. **Size:** 1.5 rungs, medium risk. The unboxing doesn't need it.

**Together** these seven hold 196 rows. No root closes all of its rows by being gathered: often the missing case still has to be added. But then it is added once.

## Where the two drivers part

Two debts have hardly any rows, and still have to go before the unboxing (review of climb batch 46, section 4). In which JVM method does a function's code stand? And in which slot does a parameter lie? Both are decided in more than one place. No program sees it, since every value is a box today. So the ledger can't be the only guide. The array's store and `atomic`, 7 rows, are in the unboxing's own plan already.

## Your assumption, in numbers

- **154 rows: several places** of one path answer the question, and this one lacks a case.
- **157 rows: built twice.** 45 are the old library beside the new one. Most of the other 112 are the interpreter beside the compiler, for the same rule.
- **206 rows: one place** is wrong or misses a form.
- **73 rows: never built.** 27 more are wrong texts and tests, or sources that disagree.

**Where it doesn't hold:** the parser and the grammars, where none of the 22 rows is of this kind. The library, 15 of 61. The command `fortress api`.

**How sure?** I sorted all rows by their text, the earlier judges' answers and the code. Then I drew 60 by lot and looked again. Five came out otherwise (`evidence/second-look.txt`). So "half" means 290 to 350 rows. That the spread caused a gap, and didn't just lie beside it, is my reading.

## The switch-over

It is two steps, and they are very different.

**The old library goes.** 45 rows end with it. Nearly all of them the new library does right today.

- The rows are not the reason to hurry. The tests are: 1,235 test files run against the old library, and the unboxing is planned on the new one.
- Two rungs turn the tests to the new library, and every change for it has been tried (the probe before climb batch 46). **I would take these two before the first unboxing rung.** The deletion itself, 4 to 7 rungs by an estimate of 14 December, can go beside it. It still waits for some small answers of yours.

**The interpreter runs the compiler's checker,** and drops its own check. I compiled a program for 138 of the interpreter's 161 rows today.

- **50 rows end** as soon as the checker runs first: it refuses what the interpreter lets through.
- **25 more** when the interpreter's own check goes, which refuses good programs.
- **25 more** only if the interpreter also takes over the types that the checker found.
- **61 stay.**

**For taking it early:** we build each rule twice today, and 60 of the 157 rows built twice are bugs of our own. And it doesn't wait for the unboxing, nor for the old library's end: the checker reads the new library already.

**Against it:**

- In 70 rows the checker refuses a program that the interpreter runs. These would then fail on both.
- Of the 1,194 programs in the interpreter's test folder, 588 are known to run compiled. In most of the others the checker finds an error in the program's own text.
- 25 parts of the library have some 600 errors of their own (counted on 14 December).
- The interpreter is still the most complete Fortress that runs. This step would take that away for a while.

**So:** not before the unboxing for its own sake, but after roots 1, 2, 4 and 6, which hold 32 of the 70. By then it can go beside the unboxing. This would change your order, which has it after the switch-over, so it is yours to decide.

**One thing follows at once.** 75 rows end by themselves with that step. I would mend none of them in the interpreter's own check.

## What I would put to you

1. Number 711: is a computed constant a number like a written one? Root 2 and the unboxing's first rung wait for it.
2. May the interpreter's 75 rows wait for the step that ends them?
3. The place of that step: after the roots, or where the plan has it?

## What I doubt

- **The sizes.** Read, not tried; for roots 1 and 4 they are my own guess.
- **The order of 1 and 3.** Both choose which function runs. If one probe can hold both, it should.
- **The count of silent rows.** It is one reading of the rows' texts. I counted R-1452 and R-1737 in and R-694 out, against the study of 30 December.

The rows by number: [`evidence/groups.md`](evidence/groups.md). The places in the code: [`evidence/places.md`](evidence/places.md). The programs and what they print: [`evidence/programs/`](evidence/programs/OUTPUT.txt). The runs for the interpreter's rows: [`evidence/runs.tsv`](evidence/runs.tsv).
