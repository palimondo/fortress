<!-- Climb batch 42, rung Z (rung-size-conditions-step-one): the skeptic's checks, findings, fixes and verdict. -->

# Skeptic: rung Z, the size conditions' Step 1

One launch of the skeptic worked this rung: no commit of an earlier skeptic, no file under its scratch folder at the start (`git log cc98657cc4..HEAD`, `ls`). The worker's head is `157e2a5550`; REPORT.md and record.md were on it.

## 1. The tree against the probe's state, and the build

The patch commit is the patch applied to the base, byte for byte: an index read from `cc98657cc4`, `git apply --cached size-conditions.patch`, `git write-tree` gives `0b4d1b05b6`, the tree of `95828a0eba`. `e6e2d7ab2c` adds only the two generated parsers and the guard's test, `6d49b3be00` only the guard's line (`git diff e6e2d7ab2c 6d49b3be00`: one line of `MethodClosure.java`). After `6d49b3be00` the worker changed no code (`git diff 6d49b3be00 157e2a5550 --name-only`: the three `.tex` files, the step 7 list and the rung's three `.md` files). No difference from the probe's state: the first reserved point is not reached.

## 2. The count stage (the diff changes the checker's Scala)

The worker ran no stage, as its section says; the patch changes `scala_src/`, so the skeptic ran the count stage on the base build and on the worker's head, one after the other in one background call (`explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, the base from `/home/user/fortress-base42`, the change from this tree):

    == base at cc98657cc4 ... #total 0 / #locations 0 / #crash none ... real 1m46.452s
    == change at 157e2a5550 ... #total 0 / #locations 0 / #crash none ... real 1m48.389s
    diff base.txt change.txt: nothing; the two run.txt files, each tree's path replaced by TREE: equal (34 lines each)

The probe's count stage, on the patch's first form, gave the same table (total 0, locations 0, crash none; base 2m12s, change 2m04s). The times are within noise. The tables of this report are those of the worker's head; the skeptic ran no count stage after its fix and trims (the gate's tables on the merged tree are the record).

## 3. Test first, read in the worker's transcript

- `16:38:58` (`X9qNB3`): the guard's test alone, `git apply --include`, committed `ed287d8ef6`.
- `16:39:04` to `16:39:59` (`1nGxHG`, `E2dRn1`): `ant compileAll` on the patch's tree, 'BUILD SUCCESSFUL', 'Total time: 50 seconds'.
- `16:40:23` (`1hoB78`): the call echoes "Expected failure: harness-one.sh under walk, on the patch's tree before the guard: SizeConditionFunctionalMethodUnformedWalk stops at load with 'IllegalArgumentException: fromIndex(1) > toIndex(0)' when Six is made; the harness reports it red, FAILURES!!! Tests run: 1, Failures: 1" before `harness-one.sh`; the run, on tree `e6e2d7ab2c`, prints 'java.lang.IllegalArgumentException: java.lang.IllegalArgumentException: fromIndex(1) > toIndex(0)', 'FAILURES!!!', 'Tests run: 1,  Failures: 1,  Errors: 0'. The guard was not yet in the tree: `16:40:37` (`yeSgUJ`) applies it (`git apply --include=...MethodClosure.java`), after the failing run ended at `16:40:32`.
- `16:41:16` (`6gQN25`): the guard committed, `6d49b3be00`, then `ant compileAll` and the library order ('BUILD SUCCESSFUL', 'Total time: 45 seconds').
- `16:42:50` (`yLLVjK`): the same harness command on `6d49b3be00`: 'PASS', 'OK (1 test)'. No code changed after it.

So the test failed first, the way its line said, and passed after the last change of the worker's code. The third reserved point (the guard's test passing before the guard) is not reached. On the base's code the guard's program does not load at all (section 7).

## 4. The diff, against the section, the design and the decisions

Read line by line (`git diff cc98657cc4...157e2a5550`), against the section, the design's section 3.1 and the decisions it builds (the curator's word to build Step 1; items 682 and 683 at their defaults; P-55, P-173, P-180; X3, X22, X23):

- The evaluator, `nodes_util/SizeConditions.java`: exact arithmetic through `Naming.sizeOp`, a comparison through its own `compare`, `firstFalse` refusing a closed condition that is not computed, `alike` as P-55's identity on the folded, shown forms. As the design's (a) says, the numeral coercion's two older evaluators (`CoercionOracle.whereHolds`'s and `Numerals.evalSize`, each with an unbounded `pow`) are replaced by calls of it.
- The checker: `Functionals.unmetCondition` at a call (inferred static arguments; written ones are NEW-Z-2), `TypeWellFormedChecker` at a type's use, `CoercionOracle.whereHolds` at every coercion with the target's sizes bound, `KindEnv.conditions` the hypotheses (item 682's default). A constructor's arrow carries its object's where clause without its size conditions, so the word's own bodies pass, as the design's (c) says.
- Walk: `EvalType.checkConditions` at a generic type's, function's and method's instance; `FunctionClosure.finishInitializing` leaves a member unformed; `BuildEnvironments` passes a size condition over; `Numerals.whereHolds` binds the target's sizes.
- The code generator and the loader: `nat` tagged `nat`, a trait's or object's comparisons written into the translation data, `Naming.refusedInstance` called where every generic instance is made, with a `java.lang.Error` (X23's default).
- The parser: `<=` and `>=` as `compOp` (the parser's other two copies, `preparser/PreSymbol.rats:185` and `import_collector/Symbol.rats:187`, are not used by any rule that reads a where clause), the exponent any `IntBase`.
- The guard: `params2.isEmpty()` beside `selfParameterIndex == -1` in `MethodClosure.adjustParameterList`, one line, as the link probe wrote it.

Each part does what the probe's report and the section say, no part goes past Step 1, and the forms are those of the code around. Where it could be smaller or is out of place, the skeptic trimmed it (section 5). One defect of the change was found by the skeptic's own programs, not by reading (section 5, finding 1).

## 5. Findings and what the skeptic did

**Finding 1, a defect of the change, fixed: walk refused an object whose unformed member overloads another.** The patch gives a member whose condition fails at its instance an empty parameter list and keeps it in its overload set, so walk's load check compares it with the other overloads of its name. `SkOverUnformed`, `object W[\nat b\](x: ZZ32)` with `m(y: ZZ32): ZZ32 where { b > 0 } = 1` beside `m(): ZZ32 = 2`, making `W[\0\](5)`:

    $ bin/fortress SkOverUnformed.fss                     # worker's head, walk
    Overloading of m():FortressLibrary.ZZ32 ()->ZZ32 .../SkOverUnformed.fss:6:3-15 and m(y:FortressLibrary.ZZ32):FortressLibrary.ZZ32 ()->BOTTOM ...
    rc=1
    $ old-fortress.sh ... SkOverUnformed.fss              # base, walk
    at 0, m() 2
    rc=0
    $ bin/fortress compile SkOverUnformed.fss && bin/fortress run SkOverUnformed   # worker's head, compiled (and the same on the base)
    at 0, m()  2
    rc=0

Two unformed overloads of one name (`SkTwoUnformed`, `m(y: ZZ32)` and `m(y: String)` each under `where { b > 0 }`, at `b = 0`) and the same pair inherited from a trait (`SkInheritedOver`) fail the same way on the worker's head, and run on the base and compiled. The program is valid: the overloads differ in their count of parameters or exclude each other, the checker accepts it, and the rung's own paragraph says that such a member "does not exist at that instance" (`Specification/basic/trait-parameters.tex`, "Where Clauses"); with P-180, walk must run it as the compiled path does. The ways: (a) drop an unformed member from its overload set where walk finishes the set's closures (`OverloadedFunction.finishInitializingFirstPart`); (b) give it its declared count of parameters at `Bottom`, in `FunctionClosure.finishInitializing`, which leaves two unformed overloads of one count still refused as equal; (c) not bind it at all in `BuildTraitEnvironment`, which decides before the instance's sizes are read there and loses the condition's words at a call of a single member (`SizeConditionMethodRefusedWalk`); (d) the pair check in `finishInitializingSecondPart`, rung W1's declaration. Taken: (a), two lines (`OverloadedFunction.java:186-187`), a declaration that W1 does not edit; W1's 29 hunks of the file apply on the fixed file at an offset of 2 (`patch --dry-run`). The guard stays needed: the closure is finished, and `adjustParameterList` reached, before the set drops it.

Test first, in the family's home, `ProjectFortress/tests/SizeConditionMemberUnformedWalk.fss`: `piece(i: ZZ32)` and `piece(s: String)` under `where { b > 0 }` beside `piece()`, asserting `Halves[\0\](7).piece()` is 7 and `Halves[\1\](7).piece(5)` is 5.

    Expected failure: harness-one.sh under walk, on the worker's head (6d49b3be00's code, the build in place): SizeConditionMemberUnformedWalk is red where Halves[\0\](7) is made, walk refusing the overloads of piece, 'Overloading of piece' ... 'fails because their parameter lists have the same types'; FAILURES!!! Tests run: 1, Failures: 1
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh .../skeptic/h1 ProjectFortress/tests/SizeConditionMemberUnformedWalk.fss    # 19:59:15Z, tree 157e2a5550
    Overloading of piece(s:FortressLibrary.String):FortressLibrary.ZZ32 ()->BOTTOM ...:9:3-44 and piece(i:FortressLibrary.ZZ32):FortressLibrary.ZZ32 ()->BOTTOM ...:8:3-42 fails because their parameter lists have the same types
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

After the fix and the trims, built (`ant compileAll`, 'BUILD SUCCESSFUL', 'Total time: 46 seconds', then the library order), the same harness over the eleven walk tests of the size conditions at 20:06Z on `4f19942be7`: 'OK (11 tests)'. Compiled under both libraries by the gate's step 7 runner (`suite-compiled/run.sh` over the test at `prelude` and `one`): 'LISTED 2 PASS 2 FAIL 0'. The skeptic's three programs then run under walk at one and four threads (`at 0, m() 2`; `at 0, k() 2`; `zero m() 2`). Commit `eb88b7c4fb`, "Skeptic's fix:". Settled: the rung's paragraph ("A member of a trait or object whose own size condition is false at an instance does not exist at that instance"), the overloading rules under which the checker accepts the program, and P-180. It touches `interpreter/evaluator/values/OverloadedFunction.java`, a path outside the section's list (pointsReached).

**Finding 2, the drift check, trimmed: the class loader's comparisons written a second time.** `Naming.refusedInstance` wrote the five comparisons beside `SizeConditions.compare`. The trim puts one `Naming.sizeCompare` beside `Naming.sizeOp` (`runtimeSystem/Naming.java:1289-1297`), which `refusedInstance` and `SizeConditions.decide` call, and deletes `SizeConditions.compare`. Behaviour unchanged. Commit `e5b4228e84`, "Skeptic's trim:", settled by the drift-check rule (`CLIMB-BATCH-42.md`, "The drift check, for every skeptic": "A site that decides again what code elsewhere already decides is a finding that the rung fixes") and by Z's section ("a second place that decides a size condition, beside SizeConditions, is a finding"). The worker reported it for the curator; it is the skeptic's to fix.

**Finding 3, form, trimmed.** `KindEnv.sizeConditions` sat between `constraintBounds` and its comment; `NamingCzar.addSizeConditions` between `genericDecoration` and its comment; `FunctionClosure` imported `Parameter` from its own package; the new `SizeConditions.java` carried "Copyright 2012, Oracle and/or its affiliates", a file the revival wrote in 2026, where the revival's other new files carry no header (`nodes_util/NumeralNumbers.java`, `runtimeSystem/LoopChunk.java`). Commits `e5b4228e84` and `4f19942be7`, "Skeptic's trim:", behaviour unchanged.

**Finding 4, corrections of the specification.** The two sentences that the patch makes false and that step 5 did not reach, which the worker reported with words: the effect of `revival-sizes` (`Specification/appendices/changes.tex:4467-4469` now), "it does not check a size computed at that time against its parameter's kind, and makes a size beyond N32 that the interpreter refuses (row~675 ...)", now "its class loader checks a size computed at that time against its parameter's kind, and refuses to make a class at a size outside it (\secref{revival-size-conditions})"; the front matter's list of what is not yet supported (`Specification/fortress/preamble.tex:107-109`), "the check of a condition when a program runs", now "the check of a condition other than a size condition when a program runs". Both are the revival's own text (`git blame`: `7fd8fddc86d`, `e2f87bd5eba`), so no box is owed. Commit `38d23d4616`. Settled by `compiler_tests/NatArithBeyondRun.test` and the patch's walk tests; `preamble.tex` is outside the section's list (pointsReached), and the sentence is the fourth reserved point, reached.

**Finding 5, corrections of the report and the record.** REPORT.md's precedent line cited the patch's own lines (`Functionals.scala:204-212`) as the precedent "beside `unmetWhere`", which is at `:2053`, and `FGenericFunction.java:110-115` for `checkWhere`, which is at `:130`; it cited two files under `tmp/`; its drift section's lines moved with the trims. record.md's finding 5 said that the loader keeps an evaluator of comparisons of its own, false after the trim; it lacked the fix's finding; its handover named the drift finding as open. Commits `628632eb45` and `a1c9f0b3d3` (Appendix I's lines, moved one line by finding 4). The worker's own account of its decisions is left as it wrote it.

Not taken: the two messages of a false condition differ in form between walk and the loader (`SkDotCond`: walk '5 = 2 2', the loader '5 = (2 2)'); each names the condition, as the paragraph asks, so no fix.

## 6. The drift check

Each decision site that the diff adds or widens, of the five kinds (`CLIMB-BATCH-42.md`, "The drift check, for every skeptic"):

- A naming-table entry: a `nat` parameter's kind tagged `Naming.XL_NAT` (`compiler/NamingCzar.java:2051`; `runtimeSystem/Naming.java:242`), where it shared `XL_INTNAT` with `int`; an argument keeps the one spelling (`NamingCzar.java:2110-2130`). A trait's or object's comparisons written into the template's translation data as `XL_COND` entries (`NamingCzar.addSizeConditions`, `:2188-2197`; `Naming.java:244`, `:81-103`), from `CodeGen.java:6559` (a generic object) and `:7246` (a trait), and read back by `XlationData.sizeConditions`. One writer, one reader; the parameter lists skip the entries (`params()`), so no other reader of the data sees them.
- A rewrite that the class loader makes: `InstantiatingClassloader.java:475-476` refuses an instance through `Naming.refusedInstance` (`Naming.java:1308-1362`), the one place where every generic instance is made; nothing is refused while a name is spelled inside another class.
- A second place that decides a size condition: on the worker's head, `refusedInstance` wrote the five comparisons a second time beside `SizeConditions.compare` (finding 2). After the skeptic's trim the loader decides each operation by `Naming.sizeOp` and each comparison by `Naming.sizeCompare`, the functions that `SizeConditions` calls; what stays its own is the walk over its postfix data, which it needs because it holds no syntax tree, as `Naming.foldSize` walks a size's spelling. The two messages differ in form (finding 5's last paragraph).
- Walk's sites all decide through `SizeConditions` (`EvalType.checkConditions`, `FunctionClosure.finishInitializing`, `Numerals.whereHolds`), and the checker's too (`Functionals.unmetCondition`, `CoercionOracle.whereHolds`, `TypeWellFormedChecker`, `KindEnv.conditions`). The numeral coercion's two older evaluators are gone.
- No value's representation or boxing, no dispatch arm and no `builtinPrimitive` binding is touched. The skeptic's fix decides which overloads a call of walk sees, a dispatch site's membership: it adds no decision, it makes walk's set hold what the rung's own rule says exists.

## 7. Programs, old code against new

The skeptic's programs, scratch and not committed, each given by its declarations in the table, each under `timeout -k 5 120`, at `FORTRESS_THREADS=1`; walk and compiled (prelude) on the worker's head, and through `old-fortress.sh /home/user/fortress-base42 .../tmp/old-caches` on the base:

| program | what it holds | base, walk | base, compiled | worker's head, walk | worker's head, compiled |
|---|---|---|---|---|---|
| `SkOverUnformed` | `m(y: ZZ32) where { b > 0 }` beside `m()`, at `b = 0` | `at 0, m() 2` | `at 0, m()  2` | refused, 'Overloading of m() ... and m(y:...) ()->BOTTOM' | `at 0, m()  2` |
| `SkTwoUnformed` | `m(y: ZZ32)`, `m(y: String)`, both `where { b > 0 }`, at `b = 0` | `at 0, k() 2` | the same | refused, '... fails because their parameter lists have the same types' | `at 0, k()  2` |
| `SkInheritedOver` | `SkOverUnformed`'s pair inherited from a trait | `zero m() 2` | the same | refused, 'Overloading of m() ... m(y:...)' | `zero m()  2` |
| `SkFnlCall` | `opr ||(self, other: W[\b\]) where { b < 6 }`, `Six || Six` | `six 1` | `six  1` | 'Failed to find any matching overload, args = (Six,Six)' | refused, '(W[\b\], W[\b\])->ZZ32 is not applicable: its where clause requires 6 < 6.' |
| `SkInheritedDotted` | `low(): ZZ32 where { b > 0 }` inherited by `Zero extends T[\0\]`, `z.low()` | `zero low 0` | `zero low  0` | 'Method low is not applicable: its where clause requires 0 > 0.' | refused, '()->ZZ32 is not applicable: its where clause requires 0 > 0.' |
| `SkIntParam` | `object V[\int k\] where { k < 0 }`, made at `0 - 3` and at `2` | 'Where clause IntConstraint' (R-1522) | `via mk  -3`, `pos  2` | `via mk -3`, then 'V[\2\] does not meet the where clause of V: 2 < 0.' | `via mk  -3`, then 'java.lang.Error: ... SkIntParam$V?2? does not meet the where clause of its type: 2 < 0.' |
| `SkExpType` | `Box[\2^(k+1)\]` in a body, at `k = 3` | 'Syntax Error' | 'Syntax Error' | `box 16` | `box  16` |
| `SkExtendsRefused` | `object O extends T[\5\]` under `where { b < 4 }` | 'Where clause IntConstraint' | `o  5` | 'T[\5\] does not meet the where clause of T: 5 < 4.' | refused, 'Ill-formed type: T[\5\] ... 5 < 4.' |
| `SkDotCond` | `Q[\a, b\] where { a = 2 DOT b }`, at `4, 2` and `5, 2` | 'Where clause IntConstraint' | `ok  6`, `bad  7` | `ok 6`, then 'Q[\5,2\] does not meet the where clause of Q: 5 = 2 2.' | `ok  6`, then 'java.lang.Error: ... does not meet the where clause of its type: 5 = (2 2).' |

On the skeptic's code (`4f19942be7` and after), the first three run under walk, at one and at four threads ('at 0, m() 2'; 'at 1, m(5) 1 m(s) 3', 'at 0, k() 2'; 'zero m() 2'), and the others give what the table gives for the worker's head. Each row on the change is what the new paragraph says, a call refused statically on the compiled path and at the call under walk, a type at the instance, except the two departures that Appendix I names: a call of an overloaded or functional member that does not exist at its instance fails under walk as no declaration fitting, and NEW-Z-2 (the worker's `SizeCondWrittenArg`).

Walk, old code against new, over the compiled tests whose names name the rung's mechanism (`Nat*`, `Numeral*` with a size condition, `ExtendsClauseSizeArithCompiled`, `SizeAsValueOverflowCompiled`; 14 programs, run from copies): every one prints the same on both, the tree's path aside; `NatArithBeyondRun`, `NumeralStaticDesignCompiled`, `NumeralWhereRefusedCompiled` and `SizeAsValueOverflowCompiled` fail on both, as before.

## 8. The reserved points

For each reserved point of the section, one program on the base's code and on the rung's:

1. *A difference between the tree's source at step 1 and the probe's state:* not reached (section 1). Program: `SkExtendsRefused`, R-1522's shape, 'Where clause IntConstraint' on the base and the paragraph's refusal on the rung (section 7).
2. *A test that fails in the tree:* not reached. Program: the rung's `SizeConditionMemberUnformedWalk.fss` with the skeptic's case, under walk: the base stops, 'Negative nats are unNATural: -1' (R-1523); the rung passes, rc=0. Every gated test passes on the skeptic's code (section 9).
3. *The guard's test passing at step 3, before the guard:* not reached; on `e6e2d7ab2c` it failed as echoed (section 3). Program: the guard's test under walk on the base: 'PASS', rc=0, since the base's walk reads no method's size condition (F-547); the defect is the patch's, as the brief says.
4. *A sentence of the specification that the patch makes false and that step 5 does not reach:* reached, two sentences, corrected by the skeptic (finding 4). Program: `NatArithBeyondRun`, compiled: the base prints 'REACHED', '-1', 'PASS', rc=0; the rung prints 'REACHED' and 'java.lang.Error: ... the static argument -1 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.', rc=1.

## 9. Runs after the skeptic's last change of code

The skeptic's code state is `4f19942be7` (the fix `eb88b7c4fb`, the trims `e5b4228e84` and `4f19942be7`; the commits after it change no code). Built once: `ant compileAll`, 'BUILD SUCCESSFUL', 'Total time: 46 seconds', 'Caches ... started again, empty', then the library order, five jars, each compile rc=0. Then, one command at a time:

    $ harness-one.sh .../skeptic/h1 <the eleven SizeCondition*Walk tests and their six .test files>     # 20:06Z
    OK (11 tests)
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh sk2 ProjectFortress/compiler_tests NatArithBeyondRun.test <the twelve SizeCondition* and SizeLoader* .test files>
    OK (21 tests)
    $ explorations/coordinator/tools/suite-compiled/run.sh <SizeConditionMemberUnformedWalk at prelude and one> - ...
    LISTED	2	PASS 2	FAIL 0	LEAVES 0	GONE 0
    $ ant testSystem                                       # walk's code changed: the fix, the import
    BUILD SUCCESSFUL
    Total time: 7 minutes 22 seconds                       # shards 267, 256, 275, 261: 1059 tests, 0 failures, 0 errors
    $ ant testQuick                                        # SizeConditions, which the checker calls, and KindEnv
    BUILD SUCCESSFUL
    Total time: 13 minutes 14 seconds                      # compiler 2137, library 86, othercompiler 263: 0 failures, 0 errors
    $ bash tmp/run-demos.sh tmp/rung-size-conditions-step-one/skeptic/demos      # walk changed
    demos: 52 run, 52 reached their end
    $ the gate's atomic runs, from ProjectFortress/       # the loader's refusedInstance, on every instance's load
    72 runs, each '# atomic <p> run<i> threads=4 PASS'

The testSystem count is the probe's 1058 and the guard's test. No count or distance stage was run after the fix: the tables of section 2 are those of the worker's head.

## 10. The report and the record

- The five provenance lines, each cited line opened: the problem's (`plan-43/probes/size-conditions/REPORT.md:60-131`, "Results" and "The gated tests"), the spec's (`trait-parameters.tex:366-384`, the forms of a constraint) and the deviation's (`concrete-syntax.tex:547`, `MayNewlineHeader.rats:284-285`) say what they claim; the historical files are each in `a874948ac` (`git cat-file -e`). The precedent line cited the patch's own lines as the precedent; corrected (finding 5).
- The sentences of the specification made false: the two of section 12 of REPORT.md, now corrected; the skeptic found no third (`grep -rn '~675\|~1521\|~1522\|~1523' Specification`; the binary chapter's boxes say that a library "could declare" its coercions, which the patch makes more nearly true).
- The whole-suite run that the skill asks of a walk or checker edit: the worker ran none, as its section says; the probe's testFast and testSystem ran on the patch's code, the guard's line after it is walk's, and the skeptic's testSystem and testQuick (section 9) ran on the head's code with the guard and the skeptic's changes.
- record.md: the FACTS entry is true as written, with the fix's clause added; the rows NEW-Z-1 and NEW-Z-2 hold their cases (the worker's runs, REPORT.md section 9; `ledger.py find --open` on 'size condition', 'unformed', 'where clause nat', 'int parameter' prints no open row that holds either); the R-1313 note is true (`GenericMethod.Factory.make` decides size conditions, `GenericMethod.java:76-78`); the sentences of FACTS and of the skill made false are quoted as they stand (`FACTS.md:310`, `:316`, `:319`, `:389`, `:446`; `revival-changes.md:68-72`, `:78`; `compiler.md:92`, `:177`); the Revival change section is true. The worker's REPORT.md section 12 and decision 7 say the two sentences were left for the gather; the skeptic corrected them, and record.md now says so.
- Line citations that the skeptic's commits moved are given again (`changes.tex:7354-7452`, `:7422`; the drift section's).
- The three homes: R-675, R-1521, R-1522, R-1523 home 1, the patch's tests; DR-1 home 1, the guard's test; the skeptic's finding 1 home 1, its case in `SizeConditionMemberUnformedWalk.fss`, no row (a defect the patch brought in and the rung repairs); NEW-Z-1 and NEW-Z-2 rows with reproducer none (X18: a case that a defect still breaks waits for its rung).
- Open rows that cite the files the skeptic added: `OverloadedFunction.java` (416, 97, 384, 539, 589, 697, 779, 785, 787, 788, 806, 893, 999, 1044, 1187, 1221, 1270, 1271, 1289, 1503, 1518, 1525, 615, 1016, 458, 611) and `preamble.tex` (50): each names a gap of walk's overload rules or of the front matter that the fix does not reach; all stay (X3).
- Competing declarations of the names the rung adds (`SizeConditions`, `sizeCompare`, `refusedInstance`, `XL_NAT`, `XL_COND`, `addSizeConditions`, `UnmetConditionError`, `unmetCondition`, `conditionsOf`, `sizeConditions`, `checkConditions`, `sizesOf`, `refuseUnmet`) in `ProjectFortress/src/com/sun/fortress/` and of its tests' names in the test folders: none; `unmetCondition` names a Scala method of the checker and a Java field of walk, and `sizeConditions` a method of `XlationData` and one of `KindEnv`, each in its own class.
- The failure modes: the patch turns walk's 'InterpreterBug: Where clause IntConstraint' and 'Negative nats are unNATural' into a decision at the instance, and the guard turns an IllegalArgumentException into an object made, each as the paragraph says. Quiet where loud would be right: a condition on a `bool` parameter is passed over on both paths (NEW-Z-1); a condition that names a size the loader cannot read as a numeral is passed over there (`refusedInstance`, `if (open) continue`), which the checker's open-condition rule covers; `SizeConditions.addBindings` binds nothing where the parameters and arguments differ in number, which leaves the condition open rather than wrong.

## 11. The curator's three criteria

- **Speed.** The checker decides a condition only where a candidate's arrow carries one (`getWhere` and an `exists`), and an open one against the hypotheses in hand, a short list; the count stage's times are 1m46s on the base and 1m48s on the change, within noise, its tables equal. Walk's new checks start with `hasConditions`, a scan of the clause; the class loader's `refusedInstance` reads the kinds and the conditions of the instance it makes, once per class. The skeptic's fix adds one field read per overload where walk finishes a set. No search grows with the program beyond one pass.
- **Smallest.** 618 lines of source for the four places (the probe's table), the evaluator shared; the loader's postfix walk is needed because it holds no syntax tree. The skeptic's trims took out the second comparison, a misplaced comment twice, an import and a header: 24 lines in, 30 out for the first, 10 in, 11 out for the second.
- **Correct.** With the skeptic's fix: the patch's 22 gated tests, the guard's test and the new case pass (section 9), the suites pass, and every program of the skeptic's gives on each path what the specification's new paragraph says, or the departures that Appendix I names (NEW-Z-2; under walk, a call of a member that does not exist at its instance fails as no declaration fitting when the member is overloaded or a functional method).

## 12. Verdict

**Points to report reached**, none of them holding the push (each reversible, none against a decision on record):

- The apply: `git apply --check` exit 0 and 63 paths (the worker's REPORT.md section 2); the patch commit's tree is the patch applied to the base (section 1).
- The builds: the worker's 'BUILD SUCCESSFUL', 'Total time: 50 seconds' and '45 seconds'; the skeptic's '46 seconds' (section 9).
- The probe's runs cited for this code state (`plan-43/probes/size-conditions/REPORT.md:89-144`), its count stage on the patch's first form; the skeptic's count stage on the worker's head (section 2).
- The guard's test failing on the patch's tree and passing with the guard (section 3).
- The specification's text as written: `Specification/basic/trait-parameters.tex:386-429`, `Specification/appendices/grammars/concrete-syntax.tex:547`, `Specification/appendices/changes.tex:7354-7452`.
- The drift check's places (section 6), the second comparison trimmed.
- The open rows that cite a file of the patch (REPORT.md section 15) and of the skeptic's fix (section 10): all stay.
- The sentences of FACTS and of the skill that the patch makes false, with their words (record.md).
- Reserved: two sentences of the specification that the patch makes false outside step 5, corrected by the skeptic (`Specification/appendices/changes.tex:4467-4469`, `Specification/fortress/preamble.tex:107-109`).
- Paths outside the section, each settled: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:186-187` (the fix; rung W1's file, at a declaration W1 does not edit, its patch composing at an offset of 2) and `Specification/fortress/preamble.tex:107-109`.

**For the curator**, after the test of "Points to report": none is a fork or an ask. Settled fix, for the batch after: NEW-Z-2, the checker at a call whose static arguments are written (`scala_src/useful/STypesUtil.scala:494-497`), settled by the new paragraph and P-151's check at the call. Form, the gather's: `Specification/appendices/changes.tex:7422` cites `row~NEW-Z-2`, which the gather numbers with the row.

**Verdict: approved.** The patch, the guard and the text are right with the skeptic's fix (`eb88b7c4fb`), its two trims (`e5b4228e84`, `4f19942be7`) and its corrections (`38d23d4616`, `628632eb45`, `a1c9f0b3d3`). Each fix is settled: the fix by the rung's own paragraph and P-180, the trims by the brief and the drift-check rule, the corrections of the specification by the patch's own tests. None is contested: the worker argued for no behaviour that the fix changes, and for the two sentences only that the gather should edit them.
