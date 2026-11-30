# Rung L of climb batch 37b: the skeptic's verdict

Head judged: 785b6a0b72 (the worker's last commit). One launch of the skeptic. The branch already carried REPORT.md and record.md, so the journal step wrote nothing and made no commit.

## What I checked

- **Test first.** In the first worker's transcript, every row's test ran through harness-one.sh (four threads) on the base's code, tree 39d7718690, between 04:33:59 and 04:35:56, each call echoing its "Expected failure:" line before the harness command; the first build of an edit started at 04:36:38 (`ant compileAll`, build-372.txt). Row 372 (call ...3A8ADH): 'java.lang.StackOverflowError' / 'Failed after load' / 'Tests run: 3,  Failures: 3'. Row 938 (...dWP2RZ): 'FAIL: wait on a thread that completed abruptly returns' / 'FortressException: FailCalled' / 'Tests run: 1,  Failures: 1', 8 s. Row 1045 (...9P7cqa) ran the plain-named copy before its line 18 was respelled at 04:47:02 (...M2yAQL). Each passing run followed its fix's build; `ant testSystem` started at 04:47:24, after the last change of code (SpawnTask, edited 04:45:12, commit 0178b2e91b): 'BUILD SUCCESSFUL', 'Total time: 10 minutes 14 seconds'. `ant testQuick` on the same code: 'BUILD SUCCESSFUL', 'Total time: 15 minutes 48 seconds'.
- **The stages.** Both started after the last change of code (04:57:56 and 05:00:01). Read from the worker's files: `diff explorations/compile-ladder/climb-batch-37/gate/checker-count.txt tmp/rung-walk-load-coercion-spawn/checker-count-postedit.txt` prints nothing; `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-37/gate/distance.txt tmp/rung-walk-load-coercion-spawn/distance-postedit.txt` prints 'DISTANCE SAME   0'; '#total 0', '#crash none' in both. The diff touches no Scala of the checker, so I ran no count stage. The report's tables are those of the worker's head; my commit changes prose only.
- **The diff, line by line,** against fork L1 and the section: each row's fix is the member the section names, as small as its test needs, in the form of the code around it (compare(BoolArg, BoolArg) beside compare(IntArg, IntArg); the two visitor methods beside the six that call refuseNumeralTypesIn; Fcn.received as BaseEnv.putVariable and assignValue use it; the deferred exception kept in a volatile field beside val and resultIsReady). Nothing to trim.
- **Specification.** The grep of the section prints nothing on the head. Each clause taken out is the one the fix makes false; row 307's and row 1157's clauses stand whole (changes.tex:6604-6607), row 1036's too (changes.tex:2720-2727, inference.tex:265-268). The parallelism.tex box, the preface's item and the entry "The features not yet supported" (seventeen items, four passages) agree with each other and with the measured behaviour below. P-174's sentence on row 1135 (POSITIONS.md, Numbers) is now false; record.md says so, and it goes to the curator.
- **The checker on the tests:** the worker's `FORTRESS_LIBRARY=one fortress typecheck` of the nine programs (tmp/rung-walk-load-coercion-spawn/tc.txt) refuses the three cyclic tests 'Cyclic type hierarchy: Type X transitively extends itself.', the two numeral-type tests 'NaturalNumeral cannot be written in a program except as a parameter's type.', and GenericFunctionTopLevelVariableWalk 'Vector[\RR64,3\]->Vector[\RR64,3\] is not applicable to an argument of type Vector[\RR64,2\].': each the refusal the walk test asserts (P-45). BoolStaticArgMethod stops in the checker (row 764).
- **Names.** No other file of either corpus carries the new test names; compare(BoolArg, BoolArg) and subtypeCompareTo(BoolExpr, BoolExpr) are declared once in ProjectFortress/src/com/sun/fortress/.
- **The ledger.** `ledger.py find --open` on 'cyclic', 'spawn', 'deferred', 'BoolArg', 'val()' prints only the rung's rows, 61, 82 and 406 (the checker's, untouched). Row 407, row 372's sibling, is FType.excludesOther, a file the rung does not edit. Row 938's whole new line in record.md corrects only its sentence on ready(), measured below.

## My programs (tmp/rung-walk-load-coercion-spawn/skeptic/, run.sh for walk, crun.sh for the compiled path; new code from the worktree, old code by old-fortress.sh from /home/user/fortress-base37b)

Walk, FORTRESS_THREADS=4 unless named:

    SkDiamond (diamond of traits, and of generic traits)   NEW: B G        OLD: B G
    SkCycle3 (X, Y, Z in a cycle, object O extends X)      NEW: 'Cyclic type hierarchy: Type X transitively extends itself.' at SkCycle3.fss:3:1-20   OLD: java.lang.StackOverflowError
    SkSelfCycle (trait X extends X, no object)             NEW: the same refusal   OLD: java.lang.StackOverflowError
    SkCycleNoObject (X, Y cycle, f(x: X), no object)       NEW: the same refusal   OLD: java.lang.StackOverflowError
    SkBoolOverload (f over Flag[\true\] and Flag[\false\]; a trait's method over its bool parameter)   NEW: 1 2 5   OLD: 'subtypeCompareTo(class ...BoolArg class ...BoolArg) is not implemented!'
    SkBoolGenericBeside (h[\bool b\] beside a plain h)    NEW: 'Missing type b'   OLD: the InterpreterBug; SkNatGenericBeside, its nat form, 'Missing type b' on both: row 760, open
    SkNumeralTupleArm ((NaturalNumeral[\1, 10, 3\], ZZ32) arm)   NEW: refused at SkNumeralTupleArm.fss:5:10-33   OLD: REACHED 2
    SkNumeralTraitBound (a trait's bound RadixPointNumeral)      NEW: 'RadixPointNumeral cannot be written in a program except as a parameter's type.'   OLD: REACHED
    SkNumeralOwnCoerce (Byte's generic numeral coercion, a Byte arm)   NEW: REACHED 7 1   OLD: REACHED 7 1
    SkTopArrow (g: ZZ32 -> ZZ32 = id; k = inc; h: Any = id)     NEW: 3 4 s 4   OLD: 3 4 s 4
    SkTopArrowWrong (g("s") for g: ZZ32 -> ZZ32 = id)           NEW: 'Unification error: Closure/Constructor for id param 1 (x:ZZ32) got arg "s" of type String'   OLD: s
    SkSpawnMain at 1 and at 4 threads (val of a normal thread; a dropped abrupt thread; wait, ready and two vals of an abrupt one)   NEW: ok 42 / dropped / waited true / val 7 8, rc=0   OLD: ok 42 / dropped, then rc=124 (timeout 100)
    SkSpawnUncaught at 1 and at 4 threads (h.val() uncaught on the main thread)   NEW: 'DivisionByZero' with the spawn's site, rc=1   OLD: rc=124

Compiled, new and old alike: SkCycle3 refused 'Cyclic type hierarchy' for X, Y and Z; SkNumeralTupleArm refused 'NaturalNumeral cannot be written ...'; SkBoolOverload stops 'ClassCastException: TraitType cannot be cast to BoolExpr' (row 764). The NodeComparator change moves nothing on the compiled path.

The reserved points, each on both codes: the team's test NonValueOfValue.fss as respelled (SkTeamNonValue): 'O: non-value subtype of value type T' on both, so the respelling reaches the check that the base already makes; the team's tests/Spawn2.fss (SkTeamSpawn2): rc=0 on both; the demo FeatherweightJava.fss (SkDemoFJ): rc=0 on both. No model line changed.

## Findings and fixes

1. Correction (c8dd72af50). Specification/appendices/changes.tex:5532-5536: the worker's sentence appended the two new places after the list's "or" ("..., or in a return type or the type of a variable or of a field, an object's value parameters among the fields, as a static parameter's bound or as a \KWD{typecase} arm's type."). It now reads "..., as a static argument, as a static parameter's bound, as a \KWD{typecase} arm's type, or in a return type or the type of a variable or of a field, an object's value parameters among the fields.", the same places, and REPORT.md quotes it so. The commit edits the original tree (Specification/), within the section's span :5535-5538.
2. Correction (c8dd72af50). REPORT.md cited ProjectFortress/src/com/sun/fortress/interpreter/env/BaseEnv.java:333, a file that does not exist: BaseEnv is interpreter/evaluator/BaseEnv.java (:333 and :614 are the two Fcn.received calls). It said the OpArg case of subtypeCompareTo stays commented out, where only DimArg and UnitArg do (NodeComparator.java:426, :434; OpArg's is built at :430). The worker's returned precedentSearch says the same of OpArg; I leave the worker's account as it is and differ here.

No defect of the change was found, so no fix was built and no suite was run.

## The failure-mode question

Row 938 turns a spin for ever into an answer: val throws the deferred exception and wait returns, as parallelism.tex, "Threads and Parallelism", gives. A dropped thread's exception stays silent, as before (SkSpawnMain's 'dropped' on both codes) and as the section says ("If the spawned thread object is discarded, the exception will be silently ignored"). Row 372 turns a StackOverflowError into a located ProgramError. No loud failure becomes a quiet value.

## For the curator

- P-174 (POSITIONS.md, Numbers) says "Row 1135 holds where the tree departs: walk loading a numeral type written as a static parameter's bound or a `typecase` arm's type." The rung closes row 1135, so that sentence is false on the merged tree; its other two departures (rows 1132, 1131) stand.

## Verdict

Approved: the six rows are fixed as fork L1 gives each, each test failed on the base through the harness before the edit was built and passes after, and the record is honest with the two corrections above. None contested.
