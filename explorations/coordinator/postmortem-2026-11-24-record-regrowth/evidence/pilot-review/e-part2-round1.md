<!-- Brief E, part 2, for the twelve entries of the pilot's round 1 that the curator has not read (F-374, F-171, F-240, F-111, F-43, F-179, F-102, F-103, F-104, F-383, F-108, F-98): each entry's five points in the page's register, judged from the code, the specification, the skills and the ledger rows, for the page "Pilot entries reviewed". -->

# Part 2, round 1: the twelve entries that the curator has not read

Each section below is one item of the page. It holds the five points of brief E, then its references, which stay outside the item's Select range. "Old" sizes are the characters of the entry's line in FACTS today. "The hand rewrite" is the writers' round 1. "The workflow's rewrite" is the clarity workflow's first round.

Reading of the evidence: each claim below was checked in the code, the specification, the skills or the ledger, at `main` as of 2026-11-29. Nothing was built or run, apart from searches of the tree. Where a fix "looks small", the coordinator read the code around the defect and did not try the fix.

## F-374, a compiled object's `var` field

**1. What it says.** On the compiled path, a `var` field of an object does not hold its value directly. It holds a cell: a small object of the runtime that holds the value. Every read and write of the field runs the same code as a top-level `var`. That code first asks whether a transaction is open. A transaction is the record that an `atomic` block keeps of what it reads and writes. Inside `atomic`, the access goes through the transaction. Outside, it goes to the cell, but it still pays the question.

```
object Counter(var n: ZZ32)
  bump(): () = atomic do n := n + 1 end
  peek(): ZZ32 = n
end
```

Here `bump` is safe from parallel tasks, because the transaction tracks `n`. `peek` reads `n` outside `atomic` and still pays the check. A field without `var` holds its value and pays nothing. The entry adds three more things. A batch's planner chose the cell, and the curator has not decided it. A `value object` with a `var` field is accepted, though the specification forbids it, and two such objects built alike are not strictly equivalent: `V(1) === V(1)` is `false`. Strict equivalence, `===`, is "the same object", or for value objects "equal field by field". Last, `atomic e`, an atomic expression, compiles as an atomic block around `e`.

**2. Is it news?** Partly. The cell is a choice among ways, made by a worker. The cost of the check is a measurement. The accepted `var` field is a departure from the specification. The rest describes how the code generator does what the specification asks.

**3. Is it a defect carried as text?** Yes, for three defects, each with its ledger row. The row on the check's cost (row 641) measured 64 % of a loop over an array with mutable locals, and 9 to 15 % of a scalar loop. This is the part of the entry that bears on microGPT's speed. Its fix is not small: the code generator would have to know, at each access, that no transaction can be open. The row on `var` fields in value objects (row 112) needs a refusal in the checker and in walk. The fix is not a one-liner either, because the library's own `Lazy` is a value object with a `var` field, and `Heap` uses it. The atomic expression's two defects, a verification failure as a later argument of a call (row 322) and a numeral as its value (row 1043), belong to the entry on compiled transactions, as both rewrites say. Two rows that the entry names, on field tracking (row 319) and on the atomic expression (row 875), are fixed.

**4. What a worker does differently.** Nothing found beyond the skill. The skill's part on the compiled runtime already says that an object's `var` field is a cell that the object holds, that each access asks whether a transaction is open, and that the transaction tracks the field. The skill's part on parallelism says "give a value object no `var` field".

**5. Verdict.** Leaves FACTS, because its homes hold it: the skill's compiled-runtime part for the cell and the check, the two ledger rows for the cost and the value-object case, and the entry on compiled transactions for the atomic expression. A gated test guards the capture of the cell by a loop body. The planner's choice of the cell is a decision not taken. If the curator wants to decide it, its home is the review queue, which holds no item for it today. The skill's source list cites this entry for the compiled-runtime part, and would cite the rung's report in its place. It leaves 0 of the old 1,770 characters. The hand rewrite kept 1,236 and the workflow's 1,019.

References:
1. `FACTS.md:284`; `.claude/skills/fortress-repo/references/compiler.md`, "The runtime" (line 103) and line 152.
2. Ledger rows 641, 112; the entry's own words, "The batch's planner chose the cell as a default, and the curator has not decided it."
3. `explorations/fortress-gap-ledger.md` rows 641 (line 1276), 112 (line 279), 322 (line 940), 1043 (line 1102), 319 and 875 (FIXED, `5a076e9bc`); `Library/Lazy.fss:18`, `value object Lazy[\T\](var s : State[\T\])`; `Library/Heap.fss` uses `Lazy`.
4. `.claude/skills/fortress-repo/SKILL.md`, "Parallelism and mutable state"; `compiler.md`, "The runtime".
5. `ProjectFortress/compiler_tests/VarFieldCapturedCompiled.test`, `AtomicFieldCompiled.test`; `explorations/coordinator/review-queue.md` (no item on the cell); `.claude/skills/fortress-repo/references/sources.md:1364`; `evidence/pilot-2/round-1.md`, "F-374"; `evidence/pilot-workflow/chunks/pilot-1/final.apply`, F-374.

## F-171, what the specification says of a `comprises` clause

**1. What it says.** A `comprises` clause closes a trait: every value of the trait is a value of one of the listed types, near Scala's `sealed`. A type that extends the closed trait must be below a listed type, with two exceptions. A trait with its own `comprises` clause may stay unlisted if its own listed types are below the closed trait's. A generic trait may stand unlisted between them if at least one type extends it and every type that extends it is below a listed type.

```
trait Shape comprises { Circle, Square } end
trait Round extends Shape comprises { Circle } end
object Circle extends Round end
object Square extends Shape end
object Triangle extends Shape end
```

`Round` is allowed though `Shape` does not list it, since its one listed type, `Circle`, is listed by `Shape`. `Triangle` is refused: it is below no listed type. The entry then names four defects: walk overflows its stack on a trait that lists its own type parameter, and the compiled checker departs from the rule in three ways.

**2. Is it news?** No. It says what the specification says. The revival revised the specification's "Trait Declarations" so that the text itself now states this reading, with a revision note that gives the earlier draft's words and the sources of the change. The entry adds only the pointers to the defects and to an open question on the `Integral` trait, which another entry owns.

**3. Is it a defect carried as text?** Yes, four defects, each with its row. The stack overflow under walk (row 407) has a patch that was never applied. The checker that checks only the closed trait's immediate subtypes (row 487) needs its check moved to object declarations, which is not small. The checker that reads the clause in the wrong type-variable names (row 489) has a drafted repair, but it changes code that rests on two decisions of the curator, so it is the curator's. The checker that finds extenders by the text of a name (row 490) does this in one line, a comparison of two names' simple text; a comparison of the declarations looks small.

**4. What a worker does differently.** Nothing found. A worker who writes a `comprises` clause reads the specification. A worker who meets one of the defects finds its row with the ledger search, as the skill tells every worker to do first.

**5. Verdict.** Leaves FACTS, because its homes hold it: the specification's "Trait Declarations" for the rule, and the four ledger rows for the defects. The hand rewrite grew the entry to 1,604 characters by moving in the reading of `...` in an api from the entry on the checker's refusal of such extenders. That reading is the specification's draft note in the same section, so it needs no entry either. The workflow did not run on this entry. It leaves 0 of the old 1,186 characters.

References:
1. `FACTS.md:334`.
2. `Specification/basic/traits.tex:246-287`, with `\revision{revival-comprises}` at lines 270-287; the draft note at lines 288-293.
3. Ledger rows 407, 487, 489, 490; `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeHierarchyChecker.scala:410`, `case st: TraitType => st.getName.getText.equals(tt.getName.getText)`; row 407's patch `explorations/perf-probes/self-type-idiom/self-type-idiom.patch`; row 489's repair `explorations/compile-ladder/rung-comprises-checker/SKEPTIC.md`.
4. `.claude/skills/fortress-repo/SKILL.md`, "Rules for every task", the ledger search before a defect.
5. `evidence/pilot-2/round-1.md`, "F-171, which takes F-64's reading of the specification"; `evidence/pilot-workflow/runs.json` (F-171 not in round 1's list).

## F-240, how long the checker's two gate stages take

**1. What it says.** The gate, the full check before a batch lands, runs the compiled checker over the interpreter's library twice. The count stage reports the checker's errors, the checker count. The distance stage reports the errors that must reach zero before the switch-over, the distance. The entry gives their times at the last gate, about 65 s and 117 s, and a log of earlier gates, back to 325 s and 1,075 s. It ends with a rule: the machine's load can more than double a stage's time, so a time compares only with one taken under a like load. The load average is the mean number of processes that run or wait to run.

**2. Is it news?** It is measurements of the project's own tools, not of Fortress. The rule is ordinary benchmarking practice, which the curator knows well. Most of the text is a log of past gates: which batch, which seconds, which cause was not measured.

**3. Is it a defect carried as text?** No.

**4. What a worker does differently.** Nothing found beyond the skill. The skill's part on the checker's time tells a worker that the count stage takes about 80 to 180 seconds, and to run it in the background, since it can pass the Bash tool's 120-second limit. The skill's part on timings says that only a pair of timings taken in one run measures a difference, which is the entry's rule.

**5. Verdict.** Leaves FACTS, because its homes hold it: each gate's review and its distance table, which records the seconds and the load at the start, hold the numbers, and the skill holds both rules. The skill's range of 80 to 180 seconds is older than the last gate's 66 s, and it still tells a worker what to do. The hand rewrite kept 915 characters and the workflow's 495. It leaves 0 of the old 2,201 characters.

References:
1. `FACTS.md:111`.
2. The entry's twelve cited reviews, `explorations/reviews/batch-*-review.md`.
4. `.claude/skills/fortress-repo/references/compiler.md:238`, "The checker's time"; `.claude/skills/fortress-repo/references/records.md:32`, "Timings and citations".
5. `explorations/compile-ladder/climb-batch-36/gate/distance.txt` (`#seconds`, `#machine`); `explorations/reviews/batch-36-review.md`, section 6; `explorations/reviews/batch-16-review.md`, section 2; `evidence/pilot-2/round-1.md`, "F-240"; `evidence/pilot-workflow/chunks/pilot-1/final.apply`, F-240.

## F-111, what the two checker stages read

**1. What it says.** The count stage and the distance stage run only the compiled checker's phases over the interpreter's library. They read no test, no text of the specification or the documentation, no file of the record, and no code of walk's evaluator or of the natives that only walk resolves. An edit there cannot change their counts. An edit of a native helper of the compiled path can, since the checker checks each call of a helper against its Java signature.

**2. Is it news?** It is a property of the project's own tools, read in their code. It says nothing about Fortress.

**3. Is it a defect carried as text?** No ledger row. The coordinator found one small fault while checking it. The batch script applies the entry as a list of paths: when every file that a rung changes lies under the list, the rung runs neither stage. A rung is one worker's task in a batch. The list holds all of the record's folder, while the entry excepts the two stages' own tool folders. A rung that edited a stage's own tool would be told to skip the stages. The fix is two exceptions in the list.

**4. What a worker does differently.** A worker does nothing with the entry itself: the batch script gives the rung its instruction. The coordinator needs the reason only when it edits the list, and the comment above the list gives the reason and the two tool files that show it.

**5. Verdict.** Leaves FACTS, because its home holds it: the batch script's list and its comment, with the coordinator skill's batch part for the rule. The comment cites this entry by its title, and would cite the tools' code alone. The hand rewrite kept 1,228 characters and the workflow's 922. It leaves 0 of the old 1,364 characters.

References:
1. `FACTS.md:201`; `explorations/coordinator/tools/checker-count/WorldFlip.java:28-34`; `explorations/coordinator/tools/checker-count/run.sh:97`.
3. `explorations/coordinator/climb-batch-workflow.js:540-547` (`STAGE_BLIND` holds `'explorations/'`), `:573`.
5. `.claude/skills/coordinator/references/batch.md`, "The checker count and the distance" (line 63); `evidence/pilot-2/round-1.md`, "F-111"; `evidence/pilot-workflow/chunks/pilot-1/final.apply`, F-111.

## F-43, the overloading checker's memo

**1. What it says.** The compiled checker checks that each pair of overloaded declarations is valid. For example, `f(x: ZZ32)` and `f(x: String)` are valid together, because `ZZ32` and `String` exclude each other. A memo keeps each "valid" answer, so that a pair that many traits inherit is checked once. The old entry says that this memo hides some errors, and that the gate's two checker stages therefore run with it off. That was true once and is false today. A rung rekeyed the memo in October, and its ledger row is fixed. Since then, no run has shown the memo hiding an error.

**2. Is it news?** The old text is stale in its central claim. The settled finding shows that the key now holds the pair's two signatures as instantiated in their context, every other signature of that context, whether they are dotted methods, and the static parameters in scope. One input that the check reads is not in the key: the signatures of a self-typed trait's own methods, added by a later commit. Nobody has built a program in which that gap gives a wrong answer.

**3. Is it a defect carried as text?** Yes, in a new form. The old defect is fixed (row 562). The gap in the key has no row, because no program shows it. The rung that rekeyed the memo measured its benefit as nil: the count stage took 126.9 s with the memo on and 124.2 s with it off. The rung listed deleting the memo as one of its ways, and chose to keep it so that the team's switch keeps its meaning. Deleting the memo and its switch is a small checker edit, and it removes the gap with no cost that anyone measured. The header comments of the two stage scripts still give the old reason for the switch.

**4. What a worker does differently.** Nothing found. The two stage scripts set the switch, and the harness compiles with the memo on.

**5. Verdict.** Leaves once the defect is fixed: delete the memo and its switch, by the skill's steps for a checker edit. Until then, it shrinks to two sentences, 292 characters:

> The compiled overloading checker keeps a memo of "valid" verdicts, on by default, and the gate's two checker stages turn it off with `-Dfortress.analyzer.overload.cache=false`. Its key leaves out one input of the check, a self-typed trait's own signatures, and no run has shown a wrong reuse.

The hand rewrite kept 841 characters and overstated the key. The workflow wrote no text, and marked the entry for investigation. It leaves 0 of the old 705 characters once the memo is gone, and 292 until then.

References:
1. `FACTS.md:48`; `evidence/pilot-2/f43-settled.md`, "Verdict".
2. `evidence/pilot-2/f43-settled.md`, section 2; `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:592-593` (the key), `:566-579` and `:621` (the exclusion arrows), `:79` (the switch).
3. Ledger row 562 (FIXED, `70d5486f9`); `explorations/compile-ladder/rung-overloading-checker/REPORT.md`, section 7, "The memo's measured benefit was nil", ways (a) to (c); `explorations/coordinator/tools/checker-count/run.sh:44-47`, `explorations/coordinator/tools/distance/run.sh:39-42` (stale headers).
4. `checker-count/run.sh:79`, `distance/run.sh:86`.
5. `.claude/skills/fortress-repo/references/compiler.md`, the checker-change steps; `evidence/pilot-workflow/chunks/pilot-1/assessment.md:122-129`.

## F-179, the two copies of tasks and transactions

**1. What it says.** Tasks, the units of parallel work, and transactions, the machinery behind `atomic`, are built twice, independently: once for walk under the interpreter's folder, once for the compiled path in its runtime. A fix in one copy does not reach the other. Its example is a fixed row, an eager debug message on the compiled side.

**2. Is it news?** It is a fact about the tree's layout, and the skill states it.

**3. Is it a defect carried as text?** No. Its one row (row 302) is fixed, and serves only as an example.

**4. What a worker does differently.** A worker who fixes a task or a transaction defect fixes it on both paths, or says which path the fix covers. The skill already tells every worker that a fix on one path does not reach the other, and names both copies.

**5. Verdict.** Leaves FACTS, because its home holds it: the skill's opening part, "Parallelism and mutable state", says it almost word for word. Both rewrites kept it. The hand rewrite grew it to 413 characters. It leaves 0 of the old 282 characters.

References:
1. `FACTS.md:351`.
2. `.claude/skills/fortress-repo/SKILL.md`, "Parallelism and mutable state", "Tasks, transactions and the pool are built twice, independently ..."; "How a program runs", "a fix on one path does not reach the other".
3. Ledger row 302 (FIXED, `53362cb88`, `42d51c474`).
5. `evidence/pilot-2/round-1.md`, "Case 6"; `evidence/pilot-workflow/chunks/pilot-1/assessment.md:22` (keep).

## F-102, an `XXX` test in walk's corpus

**1. What it says.** In walk's test folder, a program whose name starts with `XXX` is an expected failure: the suite is green while it fails, and turns red when it passes, which is when a fix lands. It needs a `.test` file only to name a refusal at load. An api that it imports goes in the test library folder, as for any test. For example, the team's test of two inherited overloads that neither wins, `XXXInheritedOverload`, has no `.test` file, and stays green while walk refuses its overloads.

**2. Is it news?** No. It is the team's harness convention, which the curator knows, and the skill states it.

**3. Is it a defect carried as text?** No.

**4. What a worker does differently.** Nothing found beyond the skill. The skill's part on writing tests gives each of the four claims.

**5. Verdict.** Leaves FACTS, because its home holds it: the skill's part on writing tests, "Where a test goes, and how it passes" and "How `XXX` works". The hand rewrite kept 789 characters, and the workflow's 586. It leaves 0 of the old 783 characters.

References:
1. `FACTS.md:193`; `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:786`, `s.startsWith("XXX")`.
5. `.claude/skills/fortress-repo/references/tests-writing.md`, lines 43, 45, 74 and 122.

## F-103, an `XXX` test that compiles and then fails at run time

**1. What it says.** In the compiled test folders, the `XXX` prefix of a `.test` file makes every command of that file a must-fail. A defect that compiles and then fails at run time therefore needs two `.test` files over one program: a plain one that links, and an `XXX` one that runs.

The plain file, `NameLink.test`:

```
tests=XXXName
link
```

The `XXX` file, `XXXName.test`, whose run uses the plain file's link:

```
tests=XXXName
run
run_out_contains=REACHED
```

The program prints `REACHED` before the part that fails. A refusal at compile time needs one `XXX` compile test. An `XXX` compile test that expects an error message, over a program that compiles, is red, with "Saw wrong failure".

**2. Is it news?** A small surprise of the team's harness: one file cannot say "this compiles, then fails". The skill states it and gives the two-file pattern with an example.

**3. Is it a defect carried as text?** No. It is a limit of the harness's design, and the two-file pattern works.

**4. What a worker does differently.** A worker writes two `.test` files for a run-time defect. The skill's part on writing an `XXX` test already tells it to.

**5. Verdict.** Leaves FACTS, because its home holds it: the skill's part on writing tests, "How `XXX` works" and "Writing an `XXX` test". The workflow kept it. The hand rewrite grew it to 880 characters by taking in a claim from the entry on refusals at load. It leaves 0 of the old 749 characters.

References:
1. `FACTS.md:194`.
5. `.claude/skills/fortress-repo/references/tests-writing.md`, lines 75, 78, 107 and 109-113 (example `compiler_tests/XXXBoxDotSpellingsRungW.test`); `evidence/pilot-workflow/chunks/pilot-1/assessment.md:24` (keep).

## F-104, how a compiled test catches a wall of the code generator

**1. What it says.** When the code generator meets a construct that it cannot compile yet, it throws a `CompilerError`: a wall. The compiler does not catch it. The harness reads it on the third of its three streams, the exception stream, beside the output and the error output. If the program's component name holds `XXX`, the harness counts the exception as expected, whatever the `.test` file is called. A key pins the wall's text:

```
tests=XXXName
compile
compile_exception_contains=Can't compile AtomicExpr
```

The test turns red when the wall goes away or changes.

**2. Is it news?** No. It describes how the harness works, and the skill states it.

**3. Is it a defect carried as text?** No. The walls themselves are defects, each with its own row, and this entry names none of them.

**4. What a worker does differently.** Nothing found beyond the skill, which gives the three lines above for a wall.

**5. Verdict.** Leaves FACTS, because its home holds it: the skill's part on writing tests, "How `XXX` works" and "Writing an `XXX` test", and its list of keys, which names the exception stream. The workflow kept it, and the hand rewrite kept 835 characters. It leaves 0 of the old 913 characters.

References:
1. `FACTS.md:195`; ledger row 875 for the example wall (FIXED).
5. `.claude/skills/fortress-repo/references/tests-writing.md`, lines 60-63, 77 and 108; `evidence/pilot-workflow/chunks/pilot-1/assessment.md:25` (keep).

## F-383, a static error before the run counts as a refusal at load

**1. What it says.** A refusal at load is walk's refusal of a program before `run` starts. Walk's harness counts a static error of a phase before the run, such as an undefined type name, as such a refusal. A walk test can then pin that error with a `load_` key:

```
load_exception_contains=NoSuchTypeHere is undefined
```

Its program has a `typecase` arm on a type that does not exist. The entry also says that a compiled refusal test still needs an `XXX` name.

**2. Is it news?** No. The revival made the harness do this, in the change that refuses such a `typecase` arm on both paths, and the skill states the rule.

**3. Is it a defect carried as text?** No.

**4. What a worker does differently.** A worker writes a plain walk test with a `load_` key for such an error. The skill's part on writing tests tells it so.

**5. Verdict.** Leaves FACTS, because its home holds it: the skill's part on writing tests, "Where a test goes, and how it passes", and its line on compiled refusals. The skill's source list cites this entry for that line, and would cite the harness's code in its place. The hand rewrite kept 451 characters and the workflow's 524. It leaves 0 of the old 587 characters.

References:
1. `FACTS.md:210`; `ProjectFortress/tests/TypecaseUndefinedArmWalk.test` and `.fss`; `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:870-878`, `thrownAtLoad`.
2. Commit `18240c9d85`, "A typecase arm at a name that no declaration defines is refused on both paths", which added the `StaticError` case of `thrownAtLoad`.
5. `.claude/skills/fortress-repo/references/tests-writing.md`, lines 45 and 107; `.claude/skills/fortress-repo/references/sources.md:1435`.

## F-108, walk's ambiguity message names its two declarations in a random order

**1. What it says.** When walk refuses two overloads because neither is more specific, its message names them in an order that changes from run to run.

```
trait T1
  a(x: Sub1, y: Base): ZZ32 = 2
end
trait T2
  a(x: Base, y: Sub2): ZZ32 = 1
end
object O() extends { T1, T2 } end
```

`Sub1` and `Sub2` extend `Base` and exclude each other. A call with a `Sub1` and a `Sub2` fits both `a`, and neither is more specific. Walk refuses `O`'s two inherited `a`, and names `a(x:Sub1,y:Base)` first in 11 runs of 16. Three JVM flags, set together, fix the order for a given library. Which of them does it is not known. No test reads the order.

**2. Is it news?** It departs from what a programmer expects: the same program should give the same message. The verdict never changes.

**3. Is it a defect carried as text?** Yes. Its row (row 430) holds the claim, the runs and the cause, read in the code: walk keeps an object's methods in a hash map keyed by signature, and the hash comes from a global counter and from object identity. The fix looks small: sort the pair, or the list of overloads, by declaration position before the check builds its message.

**4. What a worker does differently.** A reviewer does not count a swapped order in this message as a change. The coordinator skill's batch part already says that an output which varies from run to run on the base is a ledger row, and this one has its row.

**5. Verdict.** Leaves FACTS, because its home holds it: row 430, once the row takes the sentence on the three flags, which it now borrows from this entry. The row has 1,050 of its 1,200 characters, and the sentence fits in place of its pointer to this entry. The fix would then close the row. The workflow kept the entry, and the hand rewrite kept 650 characters. It leaves 0 of the old 712 characters.

References:
1. `FACTS.md:199`; `ProjectFortress/tests/XXXInheritedOverload.fss`.
3. Ledger row 430; `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:348-349`; `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:246-265`, `:625`.
4. `.claude/skills/coordinator/references/batch.md`, "Reserved points and repairs".
5. `explorations/compile-ladder/rung-wrap-operators/JUDGE.md`, sections 3 to 5; `evidence/pilot-workflow/chunks/pilot-1/assessment.md:27` (keep).

## F-98, the harness's keys, and a misspelt key

**1. What it says.** A `.test` file's keys check a command's streams. A `_WIcontains` key checks that the stream contains the text, with every run of whitespace in both texts collapsed to one space. A `run_out` with no check needs `pass` or `PASS` in the output. And a key that the harness does not know sets no check: a misspelt key checks nothing.

```
run_out_WIcontains=PASS
run_out_contians=PASS
```

The first line checks the output. The second, misspelt, is ignored, and the run falls back to the default check.

**2. Is it news?** The first two claims are the harness's design, and the skill states them. The third is a hazard that a programmer would not expect: a typo silently turns a check off.

**3. Is it a defect carried as text?** Yes, for the misspelt key, and it has no ledger row; the hand round proposed one. The harness's check function reads only the keys that it names, and nothing lists a `.test` file's other keys. The fix looks small: when the harness reads a `.test` file, refuse a key that matches no known command, stream and check. No `.test` file of the tree has a misspelt check key today: the 1,181 `.test` files use only the known checks.

**4. What a worker does differently.** Until the fix, a worker checks the spelling of each key by hand. After it, nothing.

**5. Verdict.** Leaves once the defect is fixed. The rest is in the skill's list of keys. That list omits two checks that 17 `.test` files use, `WImatches` and `WCIequals`, and the skill could add them in one line. The hand rewrite grew the entry to 595 characters by taking in the three streams. The workflow did not run on this entry. It leaves 0 of the old 498 characters.

References:
1. `FACTS.md:189`.
3. `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:142-215`, `generalTestFailed`; `evidence/pilot-2/round-1.md`, "Defects with no row"; the count of keys: `grep -rhoE '^[A-Za-z_.]+=' --include=*.test ProjectFortress | sort | uniq -c`.
5. `.claude/skills/fortress-repo/references/tests-writing.md`, lines 60-65.

## The twelve together

- Verdicts: ten leave FACTS because a home holds them, and two leave once a defect is fixed (the overloading memo, the misspelt key). None stays as a fact, and none shrinks.
- Characters: the twelve hold 11,750 characters today. Carried out, the verdicts leave 0. Until the memo is deleted, its two interim sentences leave 292, 2.5 % of the old text.
- Homes: the `fortress-repo` skill holds seven entries whole (the compiled `var` field, the two copies of tasks, and the five on the harness). The specification and four ledger rows hold the entry on `comprises`. A ledger row holds the ambiguity message's order. The gates' reviews and the skill hold the stage times. The batch script holds what the stages read.
- Defects found while checking, with no row today: the batch script's list skips the stages when a rung edits the stages' own tools; the overloading memo's key misses one input; the harness ignores a misspelt key. Each fix looks small.
