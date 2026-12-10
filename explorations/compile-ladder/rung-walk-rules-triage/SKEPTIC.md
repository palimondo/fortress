# Climb batch 39d, rung H: the skeptic's check

<!-- The skeptic's check of rung H (walk's rules that the triage settled, and an array literal's written element type): what was checked, the fixes, and the verdict. -->

Verdict: **approved**. The change is right; seven commits of the skeptic's role add tests and records, none contested, none touching code.

Two launches of the skeptic's role worked this rung. The first (04:56 to 05:15 UTC) committed 71b6734477, d880ae5a6f and ffc82c79b7 and was stopped before it wrote this file; the second took over, verified those three from the first launch's transcript and the files they changed, and committed 25b5ce0e33, 04aa71fae0, 02bebc6ee6 and f223a45250. The head judged is the worker's 9778e5aeb4.

## 1. Stages

REPORT.md says neither stage ran. `git diff --name-only 4fda056c14200b292d2baf5ea57f763a5a074f02...HEAD`, filtered by the brief's list of folders (explorations/, Specification/, Documentation/, the test folders, `interpreter/evaluator/`, `interpreter/glue/`), prints no path outside it (STAGE_BLIND). The report's tables are therefore none, those of the worker's head; no stage ran after a fix, since no fix changes code.

## 2. Test first

From the worker's transcript: one call at 04:08:09 UTC echoed eight lines `Expected failure: ...` (REPORT.md section 2 quotes them) before `harness-one.sh .../h-base` with the eight programs; the first build, `ant compileAll`, started at 04:08:45. Its log ends:

    F. interpret tmp/rung-walk-rules-triage/h-base/tests/LabelEvaluationIdentityWalk
    FAIL: a ZZ32: 104 =/= a ZZ32: 102; the exit made at depth 2 and run at depth 0 leaves the evaluation at depth 2
    ...
    FAILURES!!!
    Tests run: 8,  Failures: 8,  Errors: 0

Each of the eight failed as its line said ('does not define an abstract method declared in type Shape', 'FAIL: J4/0:ZZ32 =/= J4/0:RR64', the InterpreterBug in place of the key, 'FAIL: a ZZ32: 101 =/= a ZZ32: 1', three 'Missing expected refusal at load'). Each passed through the harness after its row's build, and all with the whole track: `ant testSystem` on df427423da, after the last change of code (f0d01153e3; later commits add tests and records only): 'Tests run: 244', '250', '256', '245', each 'Failures: 0, Errors: 0', 'BUILD SUCCESSFUL', 'Total time: 3 minutes 54 seconds'. The promotion of `tests/XXXExitThroughCatchWalk.fss` changes its component line only (`git diff 4fda056c14 ed8d068f7c -M`).

## 3. The diff, against the section and the decisions

- R-746 (`Evaluator.ifValue`, `maybeType` removed): any clause without a binding that is not an `FBool` is refused; `if.tex:54` and item 631. The team lines `maybeTest.fss:21-22` and `naturalsTest.fss:21-22` become `if r <- a` and `if r <- b`, their values kept.
- R-1040, R-1042 (`LabelEvaluation`, `ExitTo`, `labelKey`, `forExit`, `labelValue`, `tryValue`): each evaluation is bound in its body's environment under a name no program writes; an exit finds the one in which its function or object was made, and `tryValue` no longer offers it to the catch clauses, while its Java `finally` still runs the finally clause; an exit whose evaluation has completed throws `LabelException` as a `FortressError`. `label.tex:39-78`, `try.tex:51-53`, item 562. `FortressTaskRunner.doItOnce` still commits on an exit to a running label (`ExitTo` extends `LabelException`), as F-401 states.
- R-941 (`MethodClosure.applyMethod`): a `FnDecl` without a body raises a ProgramError; any other closure without a body keeps the InterpreterBug.
- R-405 (`Constructor.typedFromImplemented`): an object's own method without static parameters takes the left-out types of the one abstract declaration of its name, self position and arity whose types match the typed parameters; return type its own. This is rung C's rule (4408f489b4: "the return type that a method leaves out is still taken from its body").
- R-1082 (`TypeOfManyValues`, `isBuiltinNumberType`, both `forObjectDecl1`, `forVarRef`): the seven names are bound to a marker that `forVarRef` refuses with rung C's message (`Misc.scala:678` on C's branch, 'is a type of many values, not a value.'); the constructors are still applied before any top-level variable, as F-395 requires.
- R-12 (`forArrayElements`): one `TypeArg` builds the literal by `LHSEvaluator.libraryArrayAt`, the typed binding's code (F-368); other static arguments are refused. Where the worker's report argues for that refusal (decision 6), I agree: it replaces a silent wrong value with an error, and the whole-list form is the worker's ask.

No trim: each change is in the members the section names, plus R-1082's site, which the section asks the worker to find, and the forms are those of the code around it.

## 4. Precedent

The evaluation identity follows `CodeGen.forLabel` (`compiler/codegen/CodeGen.java:2539`, F-373) through walk's environment capture; the typed literal follows `LHSEvaluator.libraryArrayAt` (`:195`); the abstract match follows `Constructor.definedBelow` (`:569`) with rung C's rule. Three sets of number names now exist (`Numerals.NUMBER_TYPES`, eight with `QQ`; `NATIVE_NUMBER_OBJECTS`, five; the new `NUMBER_TYPES`, seven), each read for its own purpose; no library device was missed.

## 5. The tests

Each test's one comment line cites a file and a section that exist (`if.tex` "If Expressions", `label.tex` "Label and Exit", `try.tex` "Try Expressions", `type-annotation.tex` "Type Assumption", `objects.tex` "Object Declarations", `aggregate.tex` subsection "Array Expressions"), and each says what the section says. `fortress typecheck` with `FORTRESS_LIBRARY=one`, this build: the first launch's `ExitThroughCatchWalk` and `AsIfAbstractDottedRefusedWalk` 'rc=0', `XXXTraitMethodTypesFromImplementedWalk` 'Missing parameter type for k' (rung C's item 551 types it); mine, `AsIfAbstractGetterRefusedWalk`, 'rc=0': this branch's checker refuses no case of R-941, rung C's.

## 6. The differential

Programs under `tmp/rung-walk-rules-triage/skeptic/`, each under walk with the rung's build and with the old code (`old-fortress.sh ... P.fss`), at one thread unless said:

- Exits (SkExitA at one and four threads, SkExitB at one and four, SkSpawn at four, Sk2Exit at one and four): through a finally clause (`viaFinally(1) = 7`, `fin = 1 caught = 0`; old `viaFinally(1) = ()`, `caught = 1`), a forbid clause (new `viaForbid() = 13`; old 'ForbiddenException'), a nested label without a target (15), a local function (42), an object expression's method (9), sequential, parallel and while loops (3, 37, 5), an atomic block (3, `w = 11`), a parallel `SUM` (999), a tuple element (5), nested parallel loops (711), a label per parallel iteration (20), a late exit caught as `LabelException` (77), a late exit in an atomic block (new `late in atomic: r = 77 w = 0`, old `w = 9`), a finally clause that throws (66). Compiled, on the old code, SkExitC: 'viaFinally(1) =  7', 'fin =  0' (R-890, rung E's), 'viaForbid() =  13'.
- Type assumption: SkAsIfA, Sk2Getter, Sk2AsIfC: new 'The call selects the abstract declaration dot(s:...)' and '... nm():...', old 'has neither body nor def instanceof Method'. Compiled on the old code, `(O asif S).tag("d")` and `(O asif S).nm`: 'O tag d', 'O nm', 'PASS' (NEW-H-3).
- Left-out types: SkTypesB (object expression, new 'object expression: e8', old refused at load), SkTypesC (functional, dotted and instance: 8, 'n:q', 9; old refused), SkTypesD and Sk2Fn2 (a wrong-typed argument now refused, 'got arg 5: ZZ32 of type ZZ32', 'got arg "s" of type String'), Sk2Fn (an operator method: 'op int: 4'), SkTypesA (a trait's method: refused on both, the first launch's `XXXTraitMethodTypesFromImplementedWalk`).
- Number names: SkNumA, SkNumZZ64, SkNumZZ, SkNumNN32, SkNumRR64, SkNumF (argument), Sk2Num (an object's field): each refused, 'NN64 is a type of many values, not a value.', where the old printed the zero; `typecase 3 of ZZ32` still 'int'; SkNameBoolean and SkNameChar unchanged (NEW-H-1).
- Array literals: SkArrA (typed local, top level, assignment, argument, 2-D, ZZ64, a variable element, strings, NN32: each at its written type), Sk2Arr ('one: 7.0 RR64', 'cube: 8.0 RR64'), SkArrB, Sk2ArrS and Sk2ArrZ (`1.5` into `ZZ32`, `"x"` and a `ZZ64` into `RR64`: refused, 'Unification error: Closure/Constructor for init param 2 (v:RR64) got arg 5: ZZ64', where the old built the elements' own type), SkArrC (a typed binding of another element type: 'RHS expression type __DefaultVector[\RR64,3\] is not assignable'), SkArrD (the whole list: refused), Sk2Gen (a static parameter as the element type: same on both), Sk2Q (`b: RR64[2] = [1/2 1]`: 'got arg QQ of type QQ' on both, R-1399), Sk2Paste and Sk2Paste2 (NEW-H-4).
- `ProjectFortress/compiler_tests/` under walk, old against new, the programs whose names name labels, exits, assumptions, abstract methods, number types, array literals, try, catch, finally, forbid and singletons (75 programs in three runs): 72 print the same, `AsIfCallsCompiled` differing in its paths only, and three change: `LabelEvaluationIdentityCompiled` now 'PASS' (old 'FAIL: a ZZ32: 104 =/= a ZZ32: 102'), `ExitAfterLabelCompletedCompiled` now 'LabelException' (old 'exit from nonexistent label block gone'), `XXXNumberTypeAsValueCompiled` now 'ZZ32 is a type of many values, not a value.' (old '0', 'PASS'), each the triage's answer.
- Reserved points: `demos/FeatherweightJava.fss` and `demos/BiCGSTAB.fss` (labels and exits) exit 0 with no 'fail' on both, BiCGSTAB's last lines the same ('32 residual = 8.447542795265908E-5'); `tests/explicitStaticArgsToAggregates.fss`, an array-literal walk test with a written static argument, prints the same on both ('i=10', 'ip=<|[0#4][ 1 2 3 4 ], [0#4][ 2 3 4 5 ]|>'). No model program writes a label, an exit, an assumption or a literal with a static argument (grep of `explorations/run-c4/src`, `explorations/apl/mg`, `explorations/run-c5/fable`).

## 7. Fixes, each a correction (tests and records; no code)

1. 71b6734477 (first launch): `ExitThroughCatchWalk` asserts that a forbid clause does not take an exit. Old code, its `Expected failure:` line echoed first: 'ForbiddenException', rc=1; harness on the head: ' OK (time = 460ms)'. Settled by `Specification/basic/expressions/try.tex:51-53`.
2. d880ae5a6f (first launch): `tests/AsIfAbstractDottedRefusedWalk`, `(O asif S).tag("d")`. Old: '** bug! MethodClosure tag(s:FortressLibrary.String)... has neither body nor def instanceof Method', rc=1; head: ' OK Saw expected refusal at load'. Settled by `type-annotation.tex:45-49` and item 422.
3. ffc82c79b7 (first launch): `tests/XXXTraitMethodTypesFromImplementedWalk`, a trait's method that leaves out the types of a supertrait's abstract method: as written ' OK Saw expected exception'; with the types written for one run ' Missing expected failure', 'Tests run: 1,  Failures: 1'. R-405's new line and REPORT.md, record.md corrected to the object's method that walk now types. Settled by item 551 ("a method takes the types it leaves out from the declaration it implements ... both paths build it"), whose ground is the trait `Enzyme` (`Specification-1.0-frozen/basic/traits.tex:536-544`). Not small under walk: a trait's method closures are made with the trait and shared below it.
4. 25b5ce0e33: `tests/AsIfAbstractGetterRefusedWalk`, `(O asif S).nm`. `echo "Expected failure: ... the InterpreterBug ... exit 1, a red refusal test"`, then `old-fortress.sh ... tests/AsIfAbstractGetterRefusedWalk.fss`: 'rc=1', '** bug! MethodClosure nm():FortressLibrary.String... has neither body nor def instanceof Method'; `harness-one.sh` on the head: ' OK Saw expected refusal at load', 'OK (1 test)'. Settled by `type-annotation.tex:45-49`, which names a field access, and item 422.
5. 04aa71fae0: NEW-H-3, the compiled path's object body at an assumed receiver with an argument that is no assumption, and at a getter; rung C's refusal reads only a receiver and arguments that are all assumptions (`scala_src/typechecker/impls/Functionals.scala`, `checkMethodInvocation`, fe08a1a1a0), so R-941's closing with C's half leaves these. A note for R-1399. Settled by item 422.
6. 02bebc6ee6 and f223a45250: NEW-H-4 and `tests/XXXArrayPasteUntypedWalk`: `[u v]` of two vectors stops, 'Can't infer element type for array construction', on the base and the head (`Numerals.java:317-326`, `LHSEvaluator.java:267`); R-12's fix routes `[ [[\RR64\] 1 2] [[\RR64\] 3 4] ]` there, which the base pasted at `ZZ32`. As written ' OK Saw expected exception'; with `w: ZZ32[4] = [u v]` for one run ' Missing expected failure'. Settled by `aggregate.tex:180-184`.

No fix changes Java, Scala or the library, so no build and no whole suite ran after them; each new test ran through the harness on the head's build.

## 8. Ledger and sibling sites

`ledger.py find --open --all --cites` for the five edited files: Evaluator.java 12, MethodClosure.java 1, Constructor.java 15, BuildEnvironments.java 8, BuildNativeEnvironment.java 0, as REPORT.md section 8 lists; R-1384, R-1400 and R-1395 read as it says (`FunctionClosure.java:212`; `Evaluator.java:814`, `Numerals.java:379`). The sibling sites of the defects repaired: walk's `while` already refuses a non-Boolean; the dotted call and the getter on an assumed receiver reach the same `applyMethod` (tests added); a functional and an operator method take their types as a dotted one (Sk2Fn); the number names have no other reference site in walk's Java. R-405's new line narrows the base's claim, which already held walk's failure at an implemented method; no open row holds NEW-H-3's or NEW-H-4's case (`find asif abstract --open --all`: 941, 922, 818, R-818 being the dispatched call; `find infer element --all`, `find untyped paste --all`).

## 9. The report and the record

The five provenance lines and the cited lines open as they claim (`if.tex:54`, `label.tex:39-78`, `type-annotation.tex:45-53`, `objects.tex:212-217`, `aggregate.tex:27`, the Working Draft's `traits.tex:536-544` and `objects.tex:224-231`, `CodeGen.java:2539`, `LHSEvaluator.java:195`, `Constructor.java:569`, `Evaluator.java:522-551`, `:1049-1051`, `BuildEnvironments.java:535-600`, the triage's items at `:37`, `:38`, `:39`, `:49`, `:60`). The FACTS sentences listed (F-239, F-373, F-401, F-368, F-370) are those the change makes false; F-266, F-371, F-388 and F-395 stay true; F-459 is no entry. The one sentence of the specification made false, `changes.tex:4185-4187`, is rung A's to rewrite, which its branch does with the trait's case.

## 10. Names

`LabelEvaluation`, `ExitTo` and `labelKey` occur in `Evaluator.java` only; `TypeOfManyValues` and `isBuiltinNumberType` in the two builders and `forVarRef`; `NUMBER_TYPES`, `sameType` and `sameTypes` also name private members of other classes (`Numerals.java`, `SelfParamDisambiguator.scala`, `Functionals.scala`), no clash. No test name of this rung is in either corpus or in rungs C's and E's branches.

## 11. Loud to quiet

An exit through a forbid clause no longer raises `ForbiddenException` (`try.tex:51-53` says it is ignored); an object whose method leaves out the implemented types now loads (item 551). Every other change turns a quiet or internal failure into a program error.

## For the gather and the curator

- The worker's ask (NEW-H-2) and its two settled fixes stand; rung E's `tests/XXXLateExitDiscardsAtomicWalk.fss` is promoted on the merged tree.
- R-941 closes with rung C's half for the calls whose every argument is an assumption; NEW-H-3 holds the rest, a settled fix for the checker's line in the batch after.
