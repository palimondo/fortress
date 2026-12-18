<!-- Climb batch 42, rung Z (rung-size-conditions-step-one): the size conditions' Step 1, applied from the size-conditions probe's finished patch, with the binary-word link probe's guard of walk and the specification's text. -->

# Rung Z: the size conditions' Step 1

- problem: ledger rows R-675, R-1521, R-1522, R-1523, and F-547 (a `where` clause's size condition checked only at a numeral's coercion); `explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md:60-131`
- spec: `Specification/basic/trait-parameters.tex`, "Where Clauses", `:366-384` (the forms of a constraint, silent on when one is decided)
- precedent: the probe's finished patch, `explorations/compile-ladder/plan-43/probes/size-conditions/size-conditions.patch` (applied byte for byte), and the link probe's guard, `explorations/compile-ladder/plan-43/probes/binary-word-link/unformed-functional-method-guard.patch`; the checker's method trait constraint at a dotted call (`Functionals.unmetWhere`, `scala_src/typechecker/impls/Functionals.scala:2053`), whose size twin the patch calls at a call (`unmetCondition`, `:204-212`), and walk's `FGenericFunction.checkWhere` (`interpreter/evaluator/values/FGenericFunction.java:130`, called at `:112`)
- deviation: none from the patches; the specification's grammar takes `IntExpr ^ ( IntExpr )` beside `IntExpr ^ IntVal` where the parser writes `MulExpr ::= IntBase (^ IntBase)?` (`Specification/appendices/grammars/concrete-syntax.tex:547`, `parser/MayNewlineHeader.rats:284-285`)
- historical: `compiler/NamingCzar.java`, `compiler/codegen/CodeGen.java`, `exceptions/ApplicationError.scala`, `interpreter/evaluator/BuildEnvironments.java`, `interpreter/evaluator/EvalType.java`, `interpreter/evaluator/types/FTypeGeneric.java`, `interpreter/evaluator/values/FGenericFunction.java`, `interpreter/evaluator/values/FunctionClosure.java`, `interpreter/evaluator/values/GenericMethod.java`, `interpreter/evaluator/values/MethodClosure.java`, `parser/MayNewlineHeader.rats`, `parser/Symbol.rats`, `runtimeSystem/InstantiatingClassloader.java`, `runtimeSystem/Naming.java`, `scala_src/typechecker/CoercionOracle.scala`, `scala_src/typechecker/TypeWellFormedChecker.scala`, `scala_src/typechecker/impls/Functionals.scala`, `scala_src/typechecker/staticenv/KindEnv.scala`, `scala_src/useful/STypesUtil.scala` (all under `ProjectFortress/src/com/sun/fortress/`), `Specification/appendices/changes.tex`, `Specification/appendices/grammars/concrete-syntax.tex`, `Specification/basic/trait-parameters.tex` (each in `a874948ac`; `git cat-file -e`)

One launch worked this rung. The worktree was seeded by `seed-worktree.sh` (exit 0, 6 s) and is `/home/user/fortress-size-conditions-step-one`, branch `wip/rung-size-conditions-step-one`.

## 1. What changed and why

Each step is its own commit, in the section's order:

| commit | step |
|---|---|
| `95828a0eba` | 1. The patch, whole: 63 paths, +1104/-89 (`git diff --stat cc98657cc4 95828a0eba`) |
| `ed287d8ef6` | 2. The guard's test alone, `ProjectFortress/tests/SizeConditionFunctionalMethodUnformedWalk.fss` (`git apply --include`) |
| `e6e2d7ab2c` | 3. The two parsers generated again by `ant compileAll` from the patch's `.rats` files, +109/-3 each, which the toolchain's rule commits (generated sources are committed) |
| `6d49b3be00` | 4. The guard: `MethodClosure.adjustParameterList` leaves an empty parameter list alone (`interpreter/evaluator/values/MethodClosure.java:58`) |
| `6ca846a0ac`, `51868e6a2c` | 5. The specification's text in the revision form |
| `d50e349681` | The gate's step 7 list: five walk programs that pass compiled |

What the patch does is the probe's report, "What was built" (`explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md:13-58`): one evaluator, `nodes_util/SizeConditions.java`, that the checker and walk call; the checker decides a condition at a call, at a type's use and at every coercion, an open condition at a call or coercion met only where a clause around states it alike; walk decides at each instance and leaves a member unformed where its condition fails; the code generator tags a `nat` parameter `nat` and writes a trait's or object's comparisons into the template's translation data, from which the class loader refuses an instance whose size is outside its kind or whose condition fails; the parser takes `<=`, `>=` and a bracketed exponent.

The guard: the patch's `FunctionClosure.finishInitializing` gives an unformed member an empty parameter list (`setParamsAndReturnType(emptyList, Bottom)`), `NonPrimitive.setParams` calls `adjustParameterList`, and for a functional method `MethodClosure.adjustParameterList` removed `self`'s index from the empty list: walk stopped at load where an object inherits a functional method whose condition fails at its instance.

## 2. The apply, and the tree against the probe's state

    $ git apply --check size-conditions.patch; echo "git apply --check exit=$?"
    git apply --check exit=0
    $ git diff --name-only cc98657cc4 HEAD | sort | diff - <(sort patch-paths) && echo "same 63 paths"
    same 63 paths

The 63 paths of the patch, after the apply, are byte-equal to the probe's worktree `/home/user/fortress-sizeprobe` (`cmp` on each: `compared=63 differ=0`), whose changed paths are those 63 and the two generated parsers; the parsers that `ant compileAll` made here are byte-equal to the probe's (`cmp`: equal, both). The source of `059a990bb5` (the probe's base) and of `cc98657cc4` (this base) is the same: `git diff --stat 059a990bb5 cc98657cc4 -- ProjectFortress Library Specification build.xml bin` prints nothing. The patch at `cc98657cc4` is the one of `e899016721`, the probe's last commit (`git diff --stat e899016721 cc98657cc4 -- explorations/compile-ladder/plan-43/probes/size-conditions/` prints nothing). So the tree's source at step 1, with the parsers, is the probe's last code state, and at the end it differs from it by the guard's one line and test only.

## 3. The builds

    ant compileAll (after step 2; tmp log build-1)
    [echo] Rebuilding Fortress...  [echo] Rebuilding template parser...
    BUILD SUCCESSFUL
    Total time: 50 seconds

    ant compileAll, then the library order (after step 4; tmp log build-2)
    BUILD SUCCESSFUL
    Total time: 45 seconds
    == compile LibraryBuiltin/AnyType.fss  rc=0  ... == compile ../Library/CompilerSystem.fss  rc=0
    CompilerSystem.jar fortress.AnyType.jar fortress.CompilerAlgebra.jar fortress.CompilerBuiltin.jar fortress.CompilerLibrary.jar

Both builds started both caches folders again, empty; the library order refilled `default_repository/caches`. `caches-one` is empty: a run with `FORTRESS_LIBRARY=one` fills it first (`OneLibraryComponents.test`).

## 4. The guard's test, failing then passing

    Expected failure: harness-one.sh under walk, on the patch's tree before the guard: SizeConditionFunctionalMethodUnformedWalk stops at load with 'IllegalArgumentException: fromIndex(1) > toIndex(0)' when Six is made; the harness reports it red, FAILURES!!! Tests run: 1, Failures: 1

    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh tmp/h1 ProjectFortress/tests/SizeConditionFunctionalMethodUnformedWalk.fss
    # harness-one 2026-12-18T16:40:23Z; tree e6e2d7ab2c; ... FORTRESS_THREADS=4; cache empty
    java.lang.IllegalArgumentException: java.lang.IllegalArgumentException: fromIndex(1) > toIndex(0)
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

After the guard, its build and the library order, the same command at 16:42:50Z on `6d49b3be00`:

    . interpret tmp/h1/tests/SizeConditionFunctionalMethodUnformedWalk
    PASS
    OK (1 test)

No other test, suite or stage was run, as the section asks: the source at step 1 is the probe's last code state.

## 5. The probe's runs on this code state, cited

From `explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md`:

- "The gated tests" (`:89-131`): the ten walk tests and twelve compiled tests with `NatArithBeyondRun`, each seen red on the base code through `old-fortress.sh` and the harness ("Tests run: 21, Failures: 17" compiled; "Tests run: 9, Failures: 9" for the nine XXX refusals), and green on the change ("`harness-one.sh tmp/h1` over the ten walk tests and their six `.test` files, 'OK (10 tests)'; `ONE_JVM=1 junit.sh new ProjectFortress/compiler_tests` over the twelve compiled tests and `NatArithBeyondRun`, 'OK (21 tests)'").
- "The suites, the count stage and the checker's time" (`:133-144`), on the patch's last code state: "`ant testFast`: BUILD SUCCESSFUL, 24 minutes 55 seconds ... 0 failures, 0 errors"; "`ant testSystem`: BUILD SUCCESSFUL, 9 minutes 33 seconds; shards 266, 261, 266 and 265 tests, 1058 in all"; the four-thread atomic runs, "72 runs, each PASS"; the loader's tests at one thread.
- The count stage: "the two tables are equal (total 0, locations 0, crash none) ... Time: base 2m12s, change 2m04s, real; within noise." It ran on the first form of the patch, before the probe's follow-up, which added checker code (open coercion conditions, uncomputed conditions refused at numerals); the probe judged that "the follow-up adds no checker work on the library, which holds no size condition". No count stage ran on the last code state; the skeptic runs it.

## 6. Where the fix belongs, and the precedent search

The patch's places are the design's (section 3.1, (a) to (f)) and the probe's; `map/spec-to-implementation.md` puts a where clause's checks in the checker's `Functionals`, `TypeWellFormedChecker` and `CoercionOracle`, and walk's in `FGenericFunction`, `GenericMethod`, `FTypeGeneric` and `BuildEnvironments`, where the patch puts them.

The guard: the unformed member's empty list meets `self`'s removal at one site. The other sites that remove `self`'s index: `MethodClosure.java:143` (a call's arguments, which hold `self`) and `GenericMethod.java:229` (the declaration's syntax parameters, never empty for a functional method; and `GenericMethod.Factory.make` refuses an instance whose condition fails, so no unformed generic method exists): 2 other sites, neither reached by an empty list. Ways: (a) the guard, as written; (b) an unformed member given its declared arity with parameters at `Bottom`, so that a call fails with the condition's words; (c) `finishInitializing` setting an unformed member's parameters without `adjustParameterList`. (a) taken: the brief applies the probe's guard and does not ask for the condition's words at such a call; (b) forms parameter types where the member is unformed, (c) bypasses `NonPrimitive.setParams`'s single-assignment check.

## 7. What the specification settles

The Working Draft lists arithmetic constraints as a form of a where clause and says nothing of when one is decided (`trait-parameters.tex:366-384`); a condition is a static expression (`constant.tex`, "Static Expressions and Values"), so it is computed exactly; P-55 gives the identity by written form that the open conditions use. The rung writes the text (section 8).

## 8. The specification's text as written (the design's part (g), less the binary chapter's point)

- "Where Clauses": `Specification/basic/trait-parameters.tex:386-429`, a new paragraph with the box `revival-size-conditions`; before: no such paragraph (the list of forms ends at `:384`).
- The grammar's exponent: `Specification/appendices/grammars/concrete-syntax.tex:547`, `IntExpr ^ ( IntExpr )` beside `:546` `IntExpr ^ IntVal`, without a box.
- Appendix I: `Specification/appendices/changes.tex:7354-7452`, the entry `revival-size-conditions` (`\subsection{Size conditions}`), its effect naming walk's refusal when the program runs, the unformed inherited functional method's call under walk, and the compiled checker at written static arguments (row NEW-Z-2, `changes.tex:7422`, a placeholder for the gather to number).
- The decision record: `decision-record.md` beside this report.

The specification was not built by the rung (the section: the gather builds it once). The front matter's paragraph on the revision (`Specification/fortress/preamble.tex:60-70`) stays true.

Each sentence of the new text that says what a path does was shown by a run: the probe's gated tests for the paragraph's cases; `UnformedFunctionalCall.fss` (below) for the call of an unformed inherited functional method; `SizeCondWrittenArg.fss` (below) for the written static arguments.

## 9. Programs run, old code against new

Programs of the rung's own, not committed, each quoted below by its declarations, each run under `timeout -k 5 120`; the old code through `old-fortress.sh /home/user/fortress-base42 tmp/old-caches`.

- `SizeCondWrittenArg.fss`, `g[\nat n\](): ZZ32 where { n > 1 } = n` and `println("REACHED " g[\1\]())`:
  - old, compile: `rc=0`; old, walk: `REACHED 1`, `rc=0`;
  - new, compile: `rc=0`; new, run: `REACHED  1`, `rc=0`; new, walk: `Function g is not applicable: its where clause requires 1 > 1.`, `rc=1`.
  So the patch makes walk refuse and leaves the checker accepting: row NEW-Z-2.
- `BoolParamCondCall.fss` and `BoolParamCondFalse.fss`, `f[\bool p\](): ZZ32 where { NOT p } = 1` called as `f[\false\]()` and `f[\true\]()`: old and new compile `rc=0` for the first; new walk of the second prints `REACHED 1`, `rc=0`, and its compile `rc=0`: a false condition on a `bool` parameter is decided on neither path (row NEW-Z-1).
- `BoolCondInferred.fss` (the `bool` argument inferred from `Fl[\true\](3)`): new compile, 'Static argument inference for the bool static parameter p is not supported by the type checker.' (F-67's known refusal; no row).
- `UnformedFunctionalCall.fss`, the guard test's trait with `object Six extends W[\6\]` and a call `s || s`: new walk prints `REACHED`, then 'Failed to find any matching overload, args = (Six,Six)', `rc=1`: as the brief says, the call fails as no overload matching, not by the condition's words.
- A first program, `NOT (b = 3)` on an object's clause, did not parse on the new code ('Syntax Error' at the parenthesis): a boolean constraint's primaries are `bool` names and literals (`parser/MayNewlineHeader.rats:347-363`), so no boolean constraint over sizes can be written, and the class loader's reading of comparisons only (the probe's "Not built") leaves nothing out.

## 10. The interpreter's suite on the compiled path (step 10)

The runner's list, scratch: the five plain walk programs of the size conditions and `tests/NumeralStaticDesignWalk.fss`, each under both libraries.

    $ explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-size-conditions-step-one/suite-list.tsv - tmp/rung-size-conditions-step-one/suite tmp/rung-size-conditions-step-one/suite-out
    LISTED	12	PASS 10	FAIL 2	LEAVES 0	GONE 0
    FAIL	prelude	tests/NumeralStaticDesignWalk.fss	compile exit 255: File NumeralStaticDesignWalk.fss has 1 error.
    FAIL	one	tests/NumeralStaticDesignWalk.fss	run exit 1: java.lang.NoClassDefFoundError

The five size-condition programs pass under both libraries; each joins `explorations/compile-ladder/gate/suite-compiled.tsv` under `one` (`d50e349681`). `NumeralStaticDesignWalk` fails as before the patch (prelude at the disambiguator, one at the link, `suite-compiled-2026-11-24/programs.tsv`) and stays off the list. Ran on `51868e6a2c`'s code (the code of `6d49b3be00`).

## 11. The stages

None, as the section says: the probe ran the count stage (section 5). Files of the change: the 63 of the patch, the two parsers, `MethodClosure.java` (the guard) and its test, the three `.tex` files, `explorations/compile-ladder/gate/suite-compiled.tsv`.

## 12. Sentences of the specification made false

- `Specification/appendices/changes.tex:4466-4470`, the effect of `revival-sizes`: "it does not check a size computed at that time against its parameter's kind, and makes a size beyond N32 that the interpreter refuses (row~675 of the revival's gap ledger)." False: the class loader refuses such a size (`compiler_tests/NatArithBeyondRun.test`). Words that make it true: "it checks a size computed at that time against its parameter's kind, and refuses to make a class at a size outside it (\nolinkurl{ProjectFortress/compiler_tests/NatArithBeyondRun.test})." This is the one line that `grep -rn '~675' Specification --include=*.tex` prints; `~1521`, `~1522` and `~1523` print none. Not edited: a sentence that step 5 does not reach (a reserved point), for the gather.
- `Specification/fortress/preamble.tex:107-109`, the features not yet supported: "\KWD{where} clauses other than conditional extension, a condition on static parameters and a type variable in a \KWD{comprises} clause; the check of a condition when a program runs". False in part: walk and the class loader now check a size condition when the program runs. Words: "...; the check, when a program runs, of a condition other than a size condition". Not edited, for the gather.
- The binary chapter (`Specification/advanced-lib/binary.tex`): no sentence made false. Its revision boxes (`:925`, `:1779` and their siblings) say that a library "could declare" the coercions "as written"; the patch makes their `<=` and bracketed exponent parse, which makes that more nearly true, not false. Its `maxBinaryWordBitLog` is the word rung's.
- `basic/trait-parameters.tex`, "Where Clauses": no sentence outside the new paragraph made false; its draft note (`:334`, "syntax ... out of date") stands.

## 13. Points to report reached

1. The apply: `git apply --check` exit 0; the 63 paths and no other (section 2).
2. The build: section 3's verdict lines.
3. The probe's runs cited for this code state (section 5), the count stage on the patch's first form.
4. The guard's test failing on the patch's tree and passing with the guard (section 4).
5. The specification's text as written (section 8): before, no paragraph and `IntExpr ^ IntVal` alone; after, `trait-parameters.tex:386-429`, `concrete-syntax.tex:547`, `changes.tex:7354-7452`.
6. The drift check's places (section 14).
7. The open rows that cite a file of the patch (section 15).
8. The sentences of FACTS and of the skill that the patch makes false (`record.md`, "Sentences of FACTS and of the skill made false").

## 14. The drift check's places

- A naming-table entry: `compiler/NamingCzar.java:2051`, a `nat` parameter's kind tagged `Naming.XL_NAT` (`runtimeSystem/Naming.java:242`) where it was `XL_INTNAT`; `NamingCzar.addSizeConditions` (`:2188-2197` after the skeptic's trim `4f19942be7`, `:2198-2207` on the worker's head) writes each comparison of a trait's or object's clause in postfix into the template's translation data, as `XL_COND` entries (`Naming.java:244`, `:81-103`), from `CodeGen.java:6559` (a generic object) and `:7246` (a trait).
- A rewrite that the class loader makes: `InstantiatingClassloader.java:475-476` refuses the instance, with `Naming.refusedInstance` (`Naming.java:1308-1362` after the skeptic's trim `e5b4228e84`, `:1293-1348` on the worker's head).
- A second place that decides a size condition: `Naming.refusedInstance` evaluates the postfix comparisons itself (`Naming.java:1316-1325`), beside `SizeConditions.compare` (`nodes_util/SizeConditions.java:61-69`); the arithmetic is shared (`Naming.sizeOp`, `:1272`), the five comparisons are written twice. The patch's reason: the loader holds no syntax tree. Kept, as the brief applies the patch whole; one comparison function beside `sizeOp`, called by both, would make one place (forCurator, a settled fix). The skeptic's trim `e5b4228e84` made that one place: `Naming.sizeCompare` (`Naming.java:1289-1297`), called by `refusedInstance` and by `SizeConditions.decide` (`nodes_util/SizeConditions.java:90`), `SizeConditions.compare` deleted (`SKEPTIC.md`).
- Walk's sites all call `SizeConditions` (`EvalType.checkConditions`, `FunctionClosure.finishInitializing`, `Numerals.whereHolds`), and the checker's too (`Functionals.unmetCondition`, `CoercionOracle.whereHolds`, `TypeWellFormedChecker`, `KindEnv.conditions`).

## 15. Open rows that cite a file of the patch (P-180; fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` over the 21 source files:

- `CodeGen.java`: 1255 406 1490 320 375 594 1212 1257 1310 1389 1420 1422 352 353 526 304 377 701 964 995 1001 1055 1067 1070 1088 1106 1203 1204 1217 1218 1219 1230 1245 1251 1344 1345 1493 1531 1475
- `Functionals.scala`: 506 507 756 764 805 1007 1012 1015 400 1009 1286 1292 1390 1535 579 1017 1444 1456 1008 480 482 1085 1298
- `BuildEnvironments.java`: 754 755 1522 551 597 598 665 1023 1214 1406; `EvalType.java`: 24 26 675 1337 1523 1367; `NamingCzar.java`: 675 1500 320 365 339 845 995 1495 1499; `STypesUtil.scala`: 307 1465 853 1306 1307 1308 1492 1479; `Symbol.rats`: 193 278 376 1521 42; `InstantiatingClassloader.java`: 559 339 1483; `KindEnv.scala`: 854 1282; `TypeWellFormedChecker.scala`: 776 1010; `CoercionOracle.scala`: 1500 1131; `MayNewlineHeader.rats`: 376 1418; `Numerals.java`: 1451 1414; `FunctionClosure.java`: 164 430; `Naming.java`: 675; `GenericMethod.java`: 1313; `MethodClosure.java`: 864; `FTypeGeneric.java`: 1157; `SizeConditions.java`: none.

R-675, R-1521, R-1522 and R-1523 close (the gather). Every other row stays: each names a gap that the patch does not reach, and the rung fixes no row beyond its section's (X3). Those nearest the change: R-1313 and R-777 (walk at a dotted call that breaks a method's trait constraint; the patch decides size conditions only, `EvalType.checkConditions`; R-1313 takes a note, `record.md`); R-1337 (walk forms a generic method's own size arithmetic before binding it; not a condition); R-400 and R-1390 (a size that the call cannot fix; inference, not a condition); R-1282, R-764, R-307, R-406 (`bool` static parameters); R-756, R-754, R-755 (`where`-clause variables); R-387 (walk's coercion at a declared return type, met by the probe); R-513 and R-1237 (met by the probe, the brief's "stay").

## 16. Decisions, each with the ways not taken

1. The patch applied whole and unchanged (X22). Not taken: re-deriving any part from the design; editing it at the drift-check site (section 14), which would leave the probe's runs uncited for the code.
2. The regenerated parsers committed in a commit of their own, byte-equal to the probe's: `toolchain.md` commits generated sources. Not taken: leaving them uncommitted, which leaves the landed tree's parsers older than its grammar.
3. The guard as the link probe wrote it (section 6, ways (b) and (c) not taken).
4. The paragraph covers the arithmetic constraints alone. Not taken: boolean constraints in it, whose names are `bool` parameters that neither path decides (NEW-Z-1, a departure the text would add), and which the brief leaves to the repair of `bool` arguments.
5. The run-time failure written "the program fails there, with an error that names the condition", the error's kind left open (X23's default, review-queue item 701). Not taken: "an error that no handler catches", which fixes item 701 in the text.
6. The grammar's exponent as a production beside `IntExpr ^ IntVal`, in the grammar's own nonterminals. Not taken: the parser's `IntBase`, a nonterminal the grammar does not have. No box in the grammar's tables, as `revival-typecase-names` (`changes.tex:7044-7046`).
7. The two sentences made false outside step 5 reported, not edited (the brief; section 12).
8. NEW-Z-2 recorded, not fixed: its fix is in `STypesUtil.clearStaticParams` or the explicit instantiation, shared by every call with written static arguments, not small (X3). Not taken: a fix in this rung.
9. The five passing programs added to step 7's list under `one`, where each passes.
10. No suite, count or distance stage (the section). The guard edits walk, whose suite the gate runs on the merged tree.
11. The decision record written, the revision form's fourth part.

## 17. Defects and their homes

- R-675, R-1521, R-1522, R-1523: home 1, the patch's tests (`NatArithBeyondRun`, `SizeConditionComparisonsWalk`, `SizeConditionTypeLoadsWalk`, `SizeConditionMemberUnformedWalk`); the gather closes them.
- The link probe's DR-1 (walk at load, 'fromIndex(1) > toIndex(0)'): home 1, `tests/SizeConditionFunctionalMethodUnformedWalk.fss`; no row, as the brief says.
- NEW-Z-1, a condition on a `bool` parameter decided on neither path: a row (home 3 in form: its case waits for the rung that repairs `bool` arguments, its row carrying the command, by X18's rule for a case that a defect still breaks); reproducer none.
- NEW-Z-2, the checker at a call whose static arguments are written: a row, the same way; the specification (the new paragraph) and the decision that a function's condition is checked at the call settle it; reproducer none; named in Appendix I's effect.
- The class loader's second evaluator of comparisons (section 14): no wrong outcome shown; a finding of the drift check, for forCurator.

## 18. Commands worked out

- The tree against the probe's state: `while read f; do cmp -s "$f" "/home/user/fortress-sizeprobe/$f" || echo DIFFERS $f; done < patch-paths` (read only).
- `git apply --include=<path> <patch>` to take a patch's test file before its fix.
