# Rung L of climb batch 37b: walk's load checks, a coercion and a spawned thread (rows 372, 761, 1135, 1019, 938, 1045)

- problem: six open rows of walk, each measured on the base by its test through the harness: tmp-free evidence in "The failing runs" below; rows 372, 761, 1135, 1019, 938 and 1045 of explorations/fortress-gap-ledger.md
- spec: Specification/basic/evaluation/parallelism.tex:125-135 (row 938); Specification/basic/trait-parameters.tex:149 (row 761); P-174 (row 1135); Specification/basic/inference.tex:263-270 (row 1019); rows 372 and 1045 have no passage of their own: the compiled checker's message, ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeHierarchyChecker.scala:199-201, and the team's test's own intent, ProjectFortress/tests/NonValueOfValue.fss:16-22
- precedent: NodeComparator.compare(IntArg, IntArg) ProjectFortress/src/com/sun/fortress/nodes_util/NodeComparator.java:325-335; refuseNumeralTypesIn in ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java:1212-1273; Fcn.received ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Fcn.java:74-78 as BaseEnv uses it, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BaseEnv.java:333; TypeHierarchyChecker.checkDeclAcyclicity ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeHierarchyChecker.scala:199-201
- deviation: visitTrait raises the checker's message through walk's error(), at the trait's own location where it has one, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java:248-251; compare(BoolArg, BoolArg) orders two BoolBase values by Boolean.compare and answers 0 for a bool name or constraint, as compare(IntArg, IntArg) answers 0 past IntBase, NodeComparator.java:337-347; SpawnTask keeps a RuntimeException or an Error, not a checked Throwable, which functionInvocation cannot throw, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/tasks/SpawnTask.java:37-43
- historical: ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java, ProjectFortress/src/com/sun/fortress/nodes_util/NodeComparator.java, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Coercions.java, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/tasks/SpawnTask.java, ProjectFortress/tests/XXXNonValueOfValue.fss (renamed NonValueOfValue.fss), Specification/appendices/changes.tex, Specification/basic/inference.tex, Specification/basic/evaluation/parallelism.tex, Specification/fortress/preamble.tex

Two launches worked this rung. The first made the seven commits e5827c9951..3ed5510fd5 (the six rows, one commit each, and the specification), ran walk's suite, both stages and walk's testQuick, and wrote record.md; it stopped while testQuick ran. This launch verified its commits and logs, ran nothing again whose log was whole, waited for testQuick to end, ran the interpreter's suite on the compiled path on the rung's new programs, committed the compiled list (03887103e8), and wrote this report.

## What changed and why

1. **Row 372** (e5827c9951). `FTraitOrObject.visitTrait` (FTraitOrObject.java:244-265) recursed on `getExtends()` with no mark, so a cycle overflowed the stack. It now takes a set `onPath` of the traits whose extends it is visiting; a trait met again on the path raises 'Cyclic type hierarchy: Type X transitively extends itself.', the compiled checker's message; the trait leaves the set when its extends are done, so a diamond is not a cycle. Tests: tests/CyclicTraitHierarchyWalk (X extends Y, Y extends X), CyclicGenericTraitHierarchyWalk (X[\T\] extends Y[\T\] and back, with object O extends X[\ZZ32\]), CyclicSelfInstanceTraitHierarchyWalk (trait T[\X extends N\] extends T[\N\], with object O extends T[\M\]), each with load_exception_contains=Cyclic type hierarchy.
2. **Row 761** (c40800bfa4). `NodeComparator.subtypeCompareTo(StaticArg, StaticArg)` (NodeComparator.java:422-441) had its BoolArg case commented out and fell to the InterpreterBug. It now calls a new `compare(BoolArg, BoolArg)` (:337-347): two `BoolBase` values ordered by their value, any other pair 0, as `compare(IntArg, IntArg)` does for `IntBase` (:325-335). Test: tests/XXXBoolStaticArgMethod.fss promoted to tests/BoolStaticArgMethod.fss (component line changed).
3. **Row 1135** (e9b07609a9). `BuildEnvironments.checkNumeralTypesWritten` (BuildEnvironments.java:1212-1273) gains `forStaticParam`, refusing each type of the extends clause, and `forTypecaseClause`, refusing in its match type, both by `refuseNumeralTypesIn`. Tests: tests/XXXNumeralTypeBoundWalk and XXXNumeralTypeTypecaseWalk promoted (.fss and .test renamed, component lines changed). NumeralTypeWrittenWalk and NumeralTypeExtendedWalk unchanged and green in testSystem.
4. **Row 1019** (69a03a7fa3). `Coercions.coerceToDeclared` (Coercions.java:346) returns `Fcn.received(ft, v)` where `ft.typeMatch(v)` holds, so the lazy cell of a typed top-level variable (env/LazilyEvaluatedCell.java:75, its only caller) holds the generic function's instance at the arrow type. `Fcn.received` changes only a generic function at an arrow type. Test: tests/XXXGenericFunctionTopLevelVariableWalk promoted (load_exception_contains=Closure/Constructor for half param 1).
5. **Row 938** (0178b2e91b). `SpawnTask.compute` (SpawnTask.java:32-47) catches the exception of the body, keeps it in a new volatile field `deferred`, and sets `resultIsReady`; `result()` (:64-72) throws the kept exception after the wait, and `waitForResult()` returns. So `val` throws the deferred exception and `wait` returns, as parallelism.tex:125-135 specifies. On the base `ready()` already answered true for such a thread (interpreter/glue/prim/Thread.java, `ready`: `isDone()`): the row's "ready() false" did not hold; what spun was `val` and `wait`. Test: tests/SpawnAbruptCompletionWalk.fss, which never calls `val` or `wait` on the main thread before it knows the caller is ready, so on the base it fails by its own assert and does not hang.
6. **Row 1045** (61743573cb). The team's tests/XXXNonValueOfValue.fss called the getter `f` as `f()` at :18, which walk refuses at the disambiguator, 'Variable f is not defined.', before the value check. git mv to tests/NonValueOfValue.fss, component line changed, :18 respelled; new NonValueOfValue.test with load_exception_contains=non-value subtype of value type T. tests/NonValueBelowValueTypeWalk.fss stays.
7. **Specification** (3ed5510fd5): see "Sentences the change makes false".
8. **The compiled list** (03887103e8): explorations/compile-ladder/gate/suite-compiled.tsv names NumeralTypeBoundWalk and NumeralTypeTypecaseWalk in place of their XXX names, and takes the three Cyclic*TraitHierarchyWalk tests, all under the one library.

## The failing runs and the passing runs

Each failing run went through the harness (harness-one.sh, four threads) on the base's code, 04:33-04:36, before the first build of an edit (04:37); each call echoed its "Expected failure:" line before the harness command, among them:

    Expected failure: each of the three Cyclic*TraitHierarchyWalk tests red, its load_exception_contains=Cyclic type hierarchy unmet, walk stopping with a StackOverflowError in FTraitOrObject.visitTrait
    Expected failure: BoolStaticArgMethod red at load, an InterpreterBug 'subtypeCompareTo(class ...BoolArg class ...BoolArg) is not implemented!'
    Expected failure: NumeralTypeBoundWalk and NumeralTypeTypecaseWalk red, 'Missing expected refusal at load': each loads and runs, printing REACHED
    Expected failure: GenericFunctionTopLevelVariableWalk red, 'Missing expected refusal at load': g(w) runs at size 2 and the program prints done
    Expected failure: SpawnAbruptCompletionWalk red by its own assert, 'wait on a thread that completed abruptly returns' (h ready, w and v not), ending by itself, no hang
    Expected failure: at one thread, a direct run stops by its own assert 'wait on a thread that completed abruptly returns', non-zero exit
    Expected failure: NonValueOfValue red, 'Refused at load, but did not satisfy' its key: the disambiguator stops at 'Variable f is not defined.'

The runs (harness-one, tree 39d7718690):

    row 372 (04:33:59): . interpret .../CyclicTraitHierarchyWalk / Failed after load / java.lang.StackOverflowError / Tests run: 3,  Failures: 3
    row 761 (04:35:18): subtypeCompareTo(class com.sun.fortress.nodes.BoolArg class com.sun.fortress.nodes.BoolArg) is not implemented! / Tests run: 1,  Failures: 1
    row 1135 (04:35:29): REACHED: a numeral type is a static parameter's bound / Missing expected refusal at load / Tests run: 2,  Failures: 2
    row 1019 (04:35:43): Missing expected refusal at load / Tests run: 1,  Failures: 1
    row 1045 (04:35:47): Refused at load, but did not satisfy load_exception_contains; expected / non-value subtype of value type T / NonValueOfValue.fss:18:41: / Variable f is not defined.
    row 938 (04:35:56, FORTRESS_THREADS=4): FAIL: wait on a thread that completed abruptly returns / FortressException: FailCalled / Tests run: 1,  Failures: 1
    row 938 direct, FORTRESS_THREADS=1 timeout -k 5 120 ../bin/fortress tests/SpawnAbruptCompletionWalk.fss: FAIL: wait on a thread that completed abruptly returns ... FailCalled, ended by itself

The passing runs, each through harness-one after its fix: row 372 'OK (3 tests)' (04:37:34), row 761 'OK (1 test)' (04:40:04), row 1135 'OK (4 tests)' (04:43:15, with NumeralTypeWrittenWalk and NumeralTypeExtendedWalk), row 1019 'OK (4 tests)' (04:44:42), row 938 'OK (6 tests)' (04:46:06, four threads) and its direct run at one thread with no output and exit 0 (04:46), row 1045 'OK (2 tests)' (04:47:02, with NonValueBelowValueTypeWalk). The last run after the last change of code (0178b2e91b; later commits change a test, the specification and the record): `ant testSystem`, all these tests among its 919, 'BUILD SUCCESSFUL', 'Tests run: 212', '237', '231', '239', 'Failures: 0, Errors: 0'.

## Where the fix belongs, and the precedent search

Each site is the one the triage and the fork L1 give (plan-37/triage/slice-1.md to slice-5.md), confirmed in the code: walk's supertype walk is FTraitOrObject.traitsSortedBySpecificity -> visitTrait; the BoolArg comparison is reached by walk's generic method and function machinery (FGenericFunction, GenericMethod, FTraitOrObjectOrGeneric) through NodeComparator; the numeral-type check is the one visitor of BuildEnvironments that refuses them; the typed top-level variable's coercion is coerceToDeclared's one caller; the spawn's result is SpawnTask's. Precedents: compare(IntArg, IntArg) is the sibling case of subtypeCompareTo(StaticArg, StaticArg) that compares values; the OpArg and TypeArg cases are built too, and DimArg and UnitArg stay commented out (NodeComparator.java:426, :434), since dim and unit parameters are not built; refuseNumeralTypesIn is used by the six visitor methods already there (forTraitTypeWhere, forTypeArg, forTraitDecl, forFnHeader, forLValue, forObjectDecl), and the two new ones follow them; Fcn.received is the mutable top-level form's (BaseEnv.java:333, :614).

## Ways, and the choice

- Row 372: a path set in visitTrait (chosen, fork L1); a check over the whole hierarchy at load in BuildEnvironments, as the checker's checkDeclAcyclicity does (not taken: it would reach generic pairs that no object instantiates, which load and run today, a wider change than the row); a depth limit (not taken: no message, no location).
- Row 761: compare(BoolArg, BoolArg) by value for BoolBase, 0 otherwise (chosen, fork L1, as for IntArg); comparing a BoolRef by name (not taken: IntRef answers 0 in the precedent, and an order on names is no subtype order).
- Row 1135: forStaticParam and forTypecaseClause in the existing visitor (chosen, fork L1); a check in the typecase's evaluation at run time (not taken: the check is at load for every other form).
- Row 1019: Fcn.received in coerceToDeclared (chosen, fork L1); a change in LazilyEvaluatedCell (not taken: coerceToDeclared is its one call and the single place a declared type meets the value).
- Row 938: keep the exception in compute and throw it from result() (chosen, fork L1); completing the ForkJoinTask exceptionally and reading it back (not taken: result() and waitForResult() spin on resultIsReady, not on the task's join, and ready() reads isDone(), which already held).
- Row 1045: respell :18 to `self.f` and rename the test (chosen, fork L1; the skill's tests-writing.md, "Names, comments, citations"); deleting the team's test (not taken: P-180 and the fork keep it); `f` alone (not taken: the triage's spelling is `self.f`).
- The compiled list: rename the two entries and add the three cyclic tests (chosen: step 10 of the brief; the gate drops an entry whose file is gone, so without the rename the two promoted tests would leave the compiled list); leaving the gate to drop them (not taken).

## What the specification settles

parallelism.tex:125-135: "Any invocation of the \VAR{val} method on the spawned thread throws the deferred exception", and \VAR{wait} "does not return a value and will not throw a deferred exception": the test asserts both. trait-parameters.tex:149, "Bool Parameters", gives methods bool static parameters (row 761). P-174 gives where a numeral type may be written (row 1135). inference.tex's revision box gives the instance at the receiving arrow type (row 1019). No passage governs a cyclic hierarchy under walk beyond the checker's own refusal (row 372).

## Old against new

Each test above ran on the base's code and on the rung's; the base's runs are the failing runs above. The compiled path, on the rung's code only (explorations/coordinator/tools/suite-compiled/run.sh on tmp/rung-walk-load-coercion-spawn/suite-list.tsv, both libraries), printed:

    LISTED	18	PASS 10	FAIL 8	LEAVES 0	GONE 0
    tests/NumeralTypeBoundWalk.fss	one	listed	PASS	refused at compile as its .test names
    tests/CyclicTraitHierarchyWalk.fss	one	listed	PASS	refused at compile as its .test names
    FAIL	one	tests/BoolStaticArgMethod.fss	compile exit 1: Exception in thread "main" java.lang.ClassCastException: class com.sun.fortress.nodes.TraitType cannot be cast to class com.sun.fortress.nodes.BoolExpr
    FAIL	one	tests/SpawnAbruptCompletionWalk.fss	compile exit 1: Exception in thread "main" com.sun.fortress.exceptions.CompilerError:

The five programs refused at compile as their .test names, under both libraries: NumeralTypeBoundWalk, NumeralTypeTypecaseWalk and the three cyclic tests; they stand under the one library in the list. NonValueOfValue and GenericFunctionTopLevelVariableWalk are refused at compile by the checker's own messages ('The inherited abstract method abstract getter f:ZZ32 from the trait T', O defines no f; 'Vector[\RR64,3\]->Vector[\RR64,3\] is not applicable to an argument of type Vector[\RR64,2\].'): valid refusals, not defects. BoolStaticArgMethod stops in the checker (row 764), SpawnAbruptCompletionWalk does not compile (row 82). None was listed before; none leaves.

## Suites and stages

- `ant testSystem` on the final code (0178b2e91b; tree 61743573cb): BUILD SUCCESSFUL, 919 tests, 0 failures, 10 min 14 s.
- `ant testQuick` on the same code (started 05:04 on 3ed5510fd5): BUILD SUCCESSFUL, 2227 tests (86, 263, 1878), 0 failures, 15 min 48 s. Run because NodeComparator is under nodes_util/, which the checker and the code generator also read.
- The checker count, on 3ed5510fd5 (code as of 0178b2e91b), against explorations/compile-ladder/climb-batch-37/gate/checker-count.txt: `diff` empty; '#total 0', '#crash none'.
- The distance, on the same tree, against explorations/compile-ladder/climb-batch-37/gate/distance.txt: explorations/coordinator/tools/distance/compare.sh prints 'DISTANCE SAME   0'; tmp/rung-walk-load-coercion-spawn/dist-post/errors.tsv holds no site, and explorations/compile-ladder/gate/distance-sites.tsv none: no site moved. '#seconds 186'.
- Neither stage's start was followed by a change of code; 03887103e8 changes only the compiled list.

## Sentences the change makes false

`grep -rn '~372\|~761\|~1135\|~1019\|~938\|~1045' Specification --include=*.tex` printed six places on the base and prints none on the rung's tree. Each, before and after:

- changes.tex:2418-2421, before: "...(row~760) and on an object or trait whose method has a parameter type with a \KWD{bool} static argument (row~761); it stops on an object..."; after: "...(row~760); it stops on an object...".
- changes.tex:6606, before: "\KWD{bool} is not usable (rows~307 and~761), and the interpreter stops ... (row~1157)."; after: "\KWD{bool} is not usable (row~307), and the interpreter stops ... (row~1157)." (row 1157's clause kept whole).
- inference.tex:512-515, before: "...does not unify a \KWD{bool} one (row~307 of the revival's gap ledger) and stops at load on an object or trait whose method has a parameter type with a \KWD{bool} static argument (row~761)."; after: "...does not unify a \KWD{bool} one (row~307 of the revival's gap ledger)."
- changes.tex:2721-2727, before: "...; an immutable top-level variable of arrow type keeps the generic function (row~1019), as does a declared return type of arrow type and the field of an object declared with one (row~1036), ..."; after: "..., and since 30~November 2026 of a top-level variable declared with an arrow type (\nolinkurl{GenericFunctionTopLevelVariableWalk.fss}); a declared return type of arrow type and the field of an object declared with one keep the generic function (row~1036), ..." (row 1036 stays).
- inference.tex:265-268, before: "...the assigned variable that receives it, though not of an immutable top-level variable (row~1019), of a declared return type or of the field of an object (row~1036)"; after: "...the assigned variable that receives it, a top-level variable among them, though not of a declared return type or of the field of an object (row~1036)".
- changes.tex:5532-5536, before: "...an object's value parameters among the fields; it loads one written as a static parameter's bound or as a \KWD{typecase} arm's type (row~1135)."; after: "...as a static argument, as a static parameter's bound, as a \KWD{typecase} arm's type, or in a return type or the type of a variable or of a field, an object's value parameters among the fields." (the skeptic's reordering of the worker's text, which had put the two new items after the list's "or")
- Row 938 is named in no effect. The fix makes false, for walk, the team's note parallelism.tex:15, "Reduction variables and deferred exceptions are not yet supported.", and the preface's list, preamble.tex:111, "checked exceptions, deferred exceptions, and chained exceptions". The note stands as the team's and gains a revision box, revival-supported (parallelism.tex:16-22): the interpreter supports deferred exceptions, the compiled path gives a spawned thread no methods (row 82), reduction variables are not supported. The preface's item reads "checked exceptions and chained exceptions; in compiled code, deferred exceptions" (preamble.tex:111-112). The entry "The features not yet supported, in the preface and the introduction" (changes.tex:6535-6570) names the section among its affected sections, counts four passages, says "seventeen" items work (was "sixteen"), and describes the box (:6553-6555); the original list in it (:6668) stays as the team's text. The effect list of changes.tex gains "The interpreter defers the exception of a spawned thread that completes abruptly, and its \VAR{val} throws it; on the compiled path a spawned thread has no methods (row~82)." (:6601-6603).

## Points to report

- Each row's fix as made, by file and member: FTraitOrObject.visitTrait and traitsSortedBySpecificity (372); NodeComparator.subtypeCompareTo(StaticArg, StaticArg) and the new compare(BoolArg, BoolArg) and subtypeCompareTo(BoolExpr, BoolExpr) (761); BuildEnvironments.checkNumeralTypesWritten's visitor, forStaticParam and forTypecaseClause (1135); Coercions.coerceToDeclared (1019); SpawnTask.compute and result, field deferred (938); tests/NonValueOfValue.fss:18 (1045).
- Each test failing on the base and passing after; SpawnAbruptCompletionWalk at one thread (direct) and at four (harness). Promoted: XXXBoolStaticArgMethod -> BoolStaticArgMethod; XXXNumeralTypeBoundWalk -> NumeralTypeBoundWalk; XXXNumeralTypeTypecaseWalk -> NumeralTypeTypecaseWalk; XXXGenericFunctionTopLevelVariableWalk -> GenericFunctionTopLevelVariableWalk; XXXNonValueOfValue -> NonValueOfValue (the team's).
- No row turned out not to be small.
- A team test's line changed: tests/NonValueOfValue.fss:18 (was tests/XXXNonValueOfValue.fss:18), before `g(self, other:ZZ32): ZZ32 = other + f()`, after `g(self, other:ZZ32): ZZ32 = other + self.f`; the value it checks: walk's refusal at load 'non-value subtype of value type T', where before it stopped 'Variable f is not defined.'.
- Walk's suite and the stages: above; testSystem 919/0, testQuick 2227/0, count and distance equal to the climb-batch-37 gate's.
- Sentences of the specification made false: above, each before and after.
- Open rows that cite an edited file and stay, each for its own defect, beyond the rung's (fork X3): FTraitOrObject.java 371, 846; BuildEnvironments.java 551, 597, 598, 665, 693, 754, 755, 1023; Coercions.java 395, 511, 1105; NodeComparator.java, SpawnTask.java: none.
- Files edited beyond those named: explorations/compile-ladder/gate/suite-compiled.tsv (step 10 of the brief; the rename of two entries and three added); changes.tex lines beyond the five spans named, :6535-6562, the entry "The features not yet supported" that the S1 form of the parallelism.tex box and the preface's item belong to, and :6601-6603, a new effect sentence beside :6604-6609.
- The reserved points: no model line changes; no line of the library is refused at load (testSystem green); a team test now refused at load for its own check, NonValueOfValue, which was refused before for another reason; no team test's checked value changed apart from that one; no demo was run (the gather's).

## Decisions not taken, and questions

- The compiled list's edit sits two lines above `tests/XXXPostfixAfterExponentiation.fss` (explorations/compile-ladder/gate/suite-compiled.tsv:202 after the edit), which rung W's row 1006 may rename: the gather may meet a textual conflict there and should keep both edits.
- The changes.tex entry "The features not yet supported" (changes.tex:6535-6570) is edited at :6539-6541, :6553-6555 and :6562; rungs U and N edit changes.tex at other entries, so a conflict there is not expected.

## Every defect and its home

- Rows 372, 761, 1135, 1019, 938, 1045: fixed, each by its test (home: the row, which closes).
- Row 938's sentence on ready(): corrected by the row's whole new line for ledger.py rewrite before its close (record.md).
- BoolStaticArgMethod stopping in the compiled checker: row 764, already open (home: that row, no change).
- SpawnAbruptCompletionWalk not compiling: row 82, already open (no change).
- New rows: none.
