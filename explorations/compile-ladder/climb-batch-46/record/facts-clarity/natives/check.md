<!-- The checker's report on the chunk "natives" (F-666, F-298, F-299, F-308, F-322, F-670, F-671, F-674, F-675) of the clarity workflow's re-sort mode: mechanical checks, then each entry's fidelity, comprehension, coverage and rule, with proposed wording, and what the new texts add. -->

# Check of the chunk "natives"

Read against the code of `main` at `f65be402a1`, the rungs' reports and the tests that the entries name. No program was run. The two ledger rows and `proposals.apply` were tried on a copy of the record under my scratchpad. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`.

## In short

| Entry | Verdict |
|---|---|
| F-666 | fidelity 1 (what walk needs for a new type); wording 3 |
| F-298 | rule 1 (the new gap has no word that it is one, nor whose decision it leaves open); fidelity 1 (what the `parse` test holds); wording 2 |
| F-299 | fidelity 1 (when a refusal comes, at a local function); wording 4 |
| F-308 | fidelity 1 (the kind of the evidence); wording 1 |
| F-322 | pass |
| F-670 | pass |
| F-671 | rule 1 (a second claim in the opening); wording 1; concept 1 |
| F-674 | fidelity 1 (what `CodeGen.keep` stores); otherwise pass |
| F-675 | fidelity 1 (the list of places that count by hand lacks two) |
| R-846 (`proposals.rewrite`) | rule 1: `ledger.py` refuses it, its notes have 705 characters of 700 |
| R-?1 (`proposals.add`) | rule 1: `ledger.py` refuses it, its claim has 301 characters of 300; fidelity 1: its claim is wider than the gap |

## The mechanical checks

- The two commands of `resort.md`: no opening holds a number, and no row line names an entry or a decision.
- `ledger.py rewrite 846`, on the copy: refused, "notes-length: 705 characters; at most 700".
- `ledger.py add` of the new row, on the copy: refused, "claim-length: 301 characters; at most 300".
- `record.py apply` of `proposals.apply`, with `R-?1` replaced by a number: nine entries rewritten. `record.py check`: 0 failures.
- `clean.txt`, `proposals.apply` and `proposals.md` hold the same nine lines.
- Every test that the new texts name exists, and so does every report section.

## F-666

**Fidelity.**

1. "and walk needs the Java type in `StaticNativeApp`'s `carried`, `unbox` and `box`". Source: `StaticNativeApp.box` picks walk's value by the *Fortress* type's name (`"NN32".equals(declared)`, and so on) and else answers `FInt` for any `int` and `FLong` for any `long`. So a worker who adds a row for one more Fortress type over an `int` finds the Java type in all three places, does nothing, and walk gives a `ZZ32` in silence. The cold reader drew exactly this ("for walk add the Java type to `carried`, `unbox` and `box`"). The old C11 has the same fault. On the compiled path such a type also needs its two transfer methods (`NativeTypes.transferred`; F-308), which the entry does not say.
   Proposed: "A type over an `int` or a `long` also needs its two transfers (F-308, the transfer helpers). Walk needs the Java type in `StaticNativeApp`'s `carried` and `unbox`, and the Fortress type's name in `box`, which else makes a `ZZ32` of an `int` and a `ZZ64` of a `long`."

The two corrections of the writer hold at their sources: `Object` under walk (`StaticNativeApp.carried` and `carries`) and F-519's places. The rule, the match, the refusals and the list of readers are as the code has them. A search of the tests for "overloads that fit" finds none, so "No test holds the refusal of several overloads" is right.

**Comprehension: wording.**

2. "the one that takes the least is bound". The reader could not say "the least what", and it is the core of the rule. Source: `NativeTypes.Choice.under`. Proposed: "Of the overloads that fit, the one that takes the least is bound: one takes less than another where each of its Java parameter types is the same, or stands where the other has `Object` or the interface of `Any`."
3. "As a result it fits `Any`, or a type parameter, to which the compiled code casts the value, and no check sets the helper against that type." The reader took "As a result" for "therefore". Proposed: "At a declaration's result, the two Java types fit a declared `Any` and a declared type parameter. The compiled code casts the value to the type parameter, and nothing checks that the helper gives a value of it."
4. "which walk refuses (R-1807)". The reader did not learn here which path is in the wrong. Proposed: "which walk refuses, a gap of walk's (R-1807)".

**Coverage.** C1 to C13 stand where `proposals.md` says. The claims that came in (F-298 C7, F-299 C6 and C7, the second half of F-308 C5) are here with their tests.

## F-298

**Rule.**

1. "accept the call at the declared result type, and the program stops when it makes the call (R-?1)". The pointer has no word that this is a gap, nor that the curator's decision asks for the opposite; two sentences later the entry says "It builds P-58". P-58: "The compiled path is to refuse a string that names no helper." A reader can take the acceptance for the design. The number itself is the applier's to fill, so the reader's trouble with `R-?1` is none of the entry's. Proposed: "…, and the program stops when it makes the call: a gap, since P-58 asks the compiled path to refuse such a string (R-?1)."

**Fidelity.**

2. "for `parse`, `NeighbourCompilesJUTest.testTheParseAfterACompile`". The test asserts that `parse` says the same of a misspelt helper before and after another compile. It does not assert that `parse` passes it. That is read, and said in `perf-probes/native-node/REPORT.md`, section 4, 9. The old text has the same words. Proposed: "that `parse` answers the same for a misspelt helper before and after a compile, `NeighbourCompilesJUTest.testTheParseAfterACompile`".

The correction of C8 holds: `withNativeOperation` leaves a string outside the package as it is, `FortressBuiltin.fss` declares `builtinPrimitive` with a body that fails, and the run is in the probe's evidence. It ran before the node (`d51a5be51` is no ancestor of `a67d6e4a2a`), as the entry says. The correction of C9 is in the rung's report, section 6.

**Comprehension: wording.**

3. "A body `builtinPrimitive("…")` whose string names a helper of `nativeHelpers/`" against "refuse a misspelt helper". The package alone decides (`startsWith(NativeTypes.HELPERS)`). Proposed opening: "A body `builtinPrimitive("…")` whose string lies in the package `com.sun.fortress.nativeHelpers` is a node of the syntax tree, `NativeOperation`, from the first desugaring on, on both paths."
4. "A helper beside a public method of a type that no row holds stops the compile after the checker (R-368)." The reader could take it for a method that belongs to a type. Proposed: "A helper whose class also has a public method with a parameter or a result of a Java type that no row holds stops the compile after the checker (R-368)."

**Coverage.** C1 to C12 stand where `proposals.md` says. C7's message is in the test `XXXNativeHelperMisspeltCompiled`, which F-666 names.

## F-299

**Fidelity.**

1. "A binding that the rule refuses stops the program at load, but in a dotted method of a generic trait or object only when an instance's method is made (R-864)." It reads as the one exception. A local function is a second: `BuildLetEnvironments.forLetFn` makes its closure, and so asks the rule, when the block runs. A worker who tests a misfit in a local function by a load alone takes it for a good binding. Read in the code; no test holds it, and R-864 does not name it.
   Proposed: "A binding that the rule refuses stops the program where the closure is made: at load, but in a dotted method of a generic trait or object when an instance's method is made (R-864), and in a local function when its block runs (read in the code, `BuildLetEnvironments.forLetFn`)." List it in `proposals.md` under "For a worker to run", as a second case of R-864's gap.

**Comprehension: wording.**

2. "The rule is asked for these too, at every row of the table": two tables stand near. Proposed: "The rule is asked for these too, at every row of F-666's table and not only at the Java types of `carried`".
3. "Each of them can be the body of a function, a dotted method, a getter or a functional method". The reader could not tell whether the list is complete. Proposed: "Each of them can be bound in any of the forms that the test `NativeHelperOwnOperationFormsWalk` has: a function, a dotted method, a getter and a functional method (`StaticNativeApp`, `own`)."
4. "a declared result wider than the helper's, or none, is refused". Proposed: "a declared result wider than the helper's, or a declaration without a result type, is refused".
5. "the task trace": proposed "`printTaskTrace`", the name that a search finds.

**Coverage.** C1 to C13 stand where `proposals.md` says.
- R-846's removal: I looked for the worker whom it would guide. It is the one who binds a glue class; F-32 owns those and names the row's test. This loader takes no non-flat string any more. The removal is right.
- The tests that went are named by F-24 (`<type>DivisionByZeroWalk`), F-322 or F-666, or are more cases of a refusal whose test stays. P-169 cites the entry for what the loader does not carry, and the new list has it.

## F-308

**Fidelity.**

1. "The signed helper was observed in a run on each path." The run is `rung-natives-hard/SKEPTIC.md`'s, of the time when a rewrite at the parse made the transfers, before the node and the table. The entry says it beside "compiles and answers `true`" with no word on that, where F-298 gives the same kind of evidence with its limit. The claim holds today by reading: a row takes `NN32` at an `int`, and `testATypeOfTheSameJavaTypeIsAnother` picks the signed `intNeg` for `NN32`.
   Proposed: "The signed helper was observed in a run on each path before the node was built (F-298); that the rule still takes such a helper is tested, `NativeTypesJUTest.testATypeOfTheSameJavaTypeIsAnother`."

The correction of C7 holds: of the fourteen methods, thirteen return their argument, and `charMakeCharacterWithSpecialCompilerHackForCharacterResultType` checks the range.

**Comprehension: wording.**

2. "for the four small types `tests/SmallIntegerTypes`". The reader took it for a test of walk alone, which uses no transfer. The gate also runs it compiled against the one library (`explorations/compile-ladder/gate/suite-compiled.tsv`, `one`). Proposed: "and for the four small types `tests/SmallIntegerTypes`, which the gate also runs compiled against the one library".

**Coverage.** The first half of C5 is removed. No decision turns on it: the entry gives the transfers with no exception, and the test of the overloaded helper stays. The skill's opposite sentence (`compiler.md:278`) is in `concepts.md`.

## F-322

**Pass.** The narrower opening holds (`NativeTypes.taking`, `carriesAny`). `self` is refused by the same row on both paths (`Use.NO_PARAMETER`; the checker's `takes`, walk's `takes`). `match` in `Library/FortressLibrary.fss` has the two overloads. The reader's answers are the source's. Coverage: C1 to C6 are here.

## F-670

**Pass.** The rule is what `RunTimeAloneJUTest` holds (its lists `RUN_TIME` and `SHARED`). The size is the report's: 1,024 classes of the tree before and 0 after on the one library, none on the prelude, by the JVM's list, on a branch of `edd573470`. The reader's answers are the source's. The removals are right: a search by the class's name finds each class that moved, and the limit that stays is what a worker who puts a name together acts by. No live file cites the entry for a removed claim.

## F-671

**Rule.**

1. The opening "One function, `Stamping.stamp`, makes the class of an instance from the class file of its template, and it loads no class and needs no class loader" holds a second claim. The writer took the same kind of clause out of F-675's opening. Proposed: "**One function, `Stamping.stamp`, makes the class of an instance from the class file of its template.** It loads no class and needs no class loader. It takes …"

**Fidelity: pass.** The limit is right at `loadClassHoldingLock`: arrows, tuples, unions, the closures of plain functions, and the descriptors of tuples and arrows go to methods of their own; `GENERIC_FUNCTION`, `INSTANCE`, `INTERSECTION` and the descriptor classes go through `readAndExpandGenericThing`, which calls `stamp`.

**Comprehension.**

2. Wording: "A pass over the classes that come from templates goes into `Stamping.stamp`, between the reader and the writer". The reader was not sure that it says where a new pass belongs, nor which reader and writer are meant. Proposed: "A new pass over the classes that come from templates belongs in `Stamping.stamp`, between ASM's `ClassReader` and the `ManglingClassWriter`, and is tested there without a run."
3. Concept: "descriptor" has two senses, the JVM's text of a type or a method, as in F-298's `NativeHelper`, and the run-time object of a type, whose class ends in `$RTTIi` or `$RTTIc`, as here. It belongs in `fortress-repo`, `references/compiler.md`, the terms at its head. `concepts.md` lacks it.

**Coverage.** C1 to C6 stand where `proposals.md` says. The removal of `only()` is right.

## F-674

**Fidelity.**

1. "`CodeGen.keep` stores each waiting value as one reference, so an unboxed value cannot wait there". `onEmptyStack` calls `keep` for the block's own value too, and loads it back by `ALOAD`. A worker who lets a `try` give an unboxed `double`, with only references waiting, would read that nothing has to change. Proposed: "`CodeGen.onEmptyStack` stores each waiting value, and the block's own value where something waits, as one reference (`CodeGen.keep`), so neither can be unboxed (read in the code)." It also tells the place of `keep`, which the reader asked for.

The rest passes. C5's removal changes no decision: the opening's "wherever they stand" answers for each place. The skill's stale sentence (`compiler.md:162`) is in `concepts.md`.

## F-675

**Fidelity.**

1. "these places still count by hand, and are right only while each parameter is one reference", with `OverloadSet` and `InstantiatingClassloader` alone. Two more count so, by reading:
   - `runtimeSystem/Instantiater.callAtTuple`, which writes a stamped class's method at a tuple's elements: `for (i = 1; i <= paramList.size(); i++) mv.visitVarInsn(ALOAD, i)`.
   - `compiler/nativeInterface/FortressMethodAdapter.generateNewBody`, which writes a helper's wrapper: `mv.visitVarInsn(ALOAD, count++)` for each argument.

   The cold reader took the list as whole ("must first change the listed methods"). A worker who unboxes a parameter and mends the listed methods alone gets wrong locals in these two. It is the fault that the assessor found in the old C6, once more.
   Proposed, after "`instantiateUnion`": "The others are `Instantiater.callAtTuple`, which writes a method at a tuple's elements, and `FortressMethodAdapter.generateNewBody`, which writes the wrapper of a native helper." I searched `runtimeSystem/`, `compiler/`, `compiler/codegen/` and `compiler/nativeInterface/` for `visitVarInsn`; the other counted loads there are of type descriptors, or of locals that `createCompilerLocal` made.

The writer's correction of the assessor is right: `instantiateUnion` tests `Class.getName()`, "double" or "long", against 'D' and 'J', so it writes no load for a primitive parameter.

**Comprehension.** The reader lacked "finder", which `concepts.md` has, and "`Entry`", for which the entry points to F-667. Coverage: C1 to C8 stand where `proposals.md` says.

## R-846, `proposals.rewrite`

**Rule.** The notes are over the limit, and the line keeps three line numbers, which the writer did not check whole. They are right today (`Util.java:254` and `:286`, `FObject.java:33-35`, `FTraitOrObject.java:184-193`), but the names of the methods do the same. This line is taken by `ledger.py` on the copy:

    | 846 | under walk, a native that a program binds over `String` to a glue class receives a non-flat string's type text, not its characters: `env(name: String, d: String)` bound to `StringPrim$GetEnvironment` answers `String` at an unset name and a string made by `\|\|` | NEGATIVE-VERIFIED | implementation gap (walk) | silent | `ProjectFortress/tests/NativeGlueNonFlatStringWalk.fss` | climb batch 23 rung W | siblings: R-877, R-897. `StringPrim$PrintlnWithThread` receives the same text. The glue's `SS2B` and `S2V` (`interpreter/glue/prim/Util.java`) take `v.getString()`, which `FObject.getString` answers with `type().toString()`, a string object's text being `String` (`interpreter/evaluator/types/FTraitOrObject.java`, `toString`); `NativeApp` hands a glue class walk's values as they come (`interpreter/glue/NativeApp.java`). A helper over a Java `String` is not touched: bound in a method of the trait `String`, or at a `String` parameter, it is refused at load. Workaround: flatten first, or bind over `FlatString`. full text: history, R-846 |

The corrected sentence on a helper in a method of `String` agrees with F-322 and with the code. The row holds one defect.

## R-?1, `proposals.add`

**Rule.** The claim is one character over the limit.

**Fidelity.** "a compile accepts a `builtinPrimitive` string that names no helper of `nativeHelpers/`". A misspelt helper names none either, and it is refused, on both libraries (`withNativeOperation` goes by the package; `XXXNativeHelperMisspeltCompiled`). The gap is a string *outside the package*. Also, `trials.tsv` holds only "link pass, run FAIL"; the message that the claim quotes is in `hand.tsv` beside it, word for word.

The rest holds: a run shows the defect, no row has it (`ledger.py find "glue class" --open` gives R-846, `find "builtinPrimitive" --open` none that is this one), the row holds one defect, and P-58 asks for the refusal. This line is taken by `ledger.py` on the copy:

    | ? | against the one library, a compile accepts a `builtinPrimitive` string outside the native helpers' package, as a glue class of walk's: `absOf(n: ZZ32): ZZ32` bound to `java.lang.Math.abs` compiles, and its call stops the run, 'Implementation should not invoke builtinPrimitive java.lang.Math.abs' | NEGATIVE-VERIFIED | implementation gap (checker) | `Specification/library/default-libraries.tex`, "FortressBuiltin" | `ProjectFortress/compiler_tests/XXXNativeHelperOutsidePackageCompiled.fss` | climb batch 46 tests-move | siblings: R-1806. Run at `a67d6e4a2a` as a plain test with `FORTRESS_LIBRARY=one` (`explorations/compile-ladder/plan-46/probes/tests-move/evidence/hand.tsv`); not run since, and the code reads the same. The first desugaring leaves such a body a call (`PreDisambiguationDesugaringVisitor.withNativeOperation`), and `FortressBuiltin` declares `builtinPrimitive` with a body that fails. The compiler's prelude declares no such name, so the test's own compile stops. The curator's decision: the compiled path refuses a string that names no helper. The library's `Reflect` keeps its glue classes, for walk only. Workaround: bind a helper of `nativeHelpers/`. |

## `repoint.md` and `concepts.md`

- `PLAN.md:78`: the sentence is false today, as the writer says. The cut is right.
- No entry outside the chunk cites F-298, F-299 or F-308 for a claim that went to F-666, except F-180, whose words F-299 still bears ("refuses at load a binding whose declared type no Java type carries").
- `concepts.md`: I compared its lines of `compiler.md` and `interpreter.md` with the skill's text of today. The line numbers and the quoted words are there, and each contradiction with the skill that the cold reader met is listed. To add: "descriptor", above.

## What the text adds

Length in characters, the whole line; the openings together went from 1,360 to 1,333, the entries from 14,157 to 16,876.

| Entry | Old | New | Sentences added, and the test |
|---|---|---|---|
| F-666 | 2,169 | 3,604 | The refusals and a program's own type (came in): keep. "none takes the least": keep, read in `choose`. "so a changed row reaches them all": keep. "A type that the compiled path does not represent yet also needs its places of F-519": keep, true. "walk needs the Java type in …": says too little (finding 1). |
| F-298 | 2,519 | 2,888 | The prelude against the one library: keep, true. "So a clean compile … does not show …": keep, it stops a false proof. The commands that run the check: keep. The kind of the evidence: keep. "Walk picks the helper when it loads the declaration": keep. |
| F-299 | 2,783 | 2,815 | The list of `carried`: keep, P-169 rests on it. The few words beside each row: keep. The exception to "at load": keep, with its second case (finding 1). |
| F-308 | 1,471 | 1,694 | `Char`'s check: keep, true. "The signed helper was observed in a run on each path": says more than its source (finding 1). `tests/SmallIntegerTypes`: keep (finding 2). |
| F-322 | 764 | 1,070 | `self`: keep, true. `match` as the pattern: keep. The test of the result: keep. |
| F-670 | 1,365 | 1,174 | "a table that both need stands in one of these folders": keep, from the probe's report. |
| F-671 | 922 | 1,164 | The kinds that the loader writes itself: keep, true. |
| F-674 | 1,245 | 1,121 | `CodeGen.keep`: keep, but it says too little (finding 1). |
| F-675 | 919 | 1,346 | "No Fortress parameter is unboxed today …": keep, true (`Entry.FINDER_SIGNATURE`; F-667). The four methods of the loader: keep, with the two that are missing (finding 1). |

## For a worker to run, beside the writer's two

- Under walk, a program with a local function bound to a helper that does not fit, in a function that `run` does not call, and then in one that it calls. By reading, the first loads and runs, and the second stops when the block runs (`BuildLetEnvironments.forLetFn`, `FunctionClosure`).
