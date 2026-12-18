<!-- The gather's record of climb batch 42, the first run of explorations/coordinator/CLIMB-BATCH-42.md: the order of the rungs, their commits on main, the rows and entries written, the merged tree's tests, demos and specification build, the points to report, the items for the curator and where each is, what is left for the coordinator, and each rung's revival change for the skill writer. -->

# Climb batch 42, run 1: the gather's record

The first run of `explorations/coordinator/CLIMB-BATCH-42.md`, the record `CLIMB-BATCH-42`: rungs H, A, C, Z, F, D, L, T, E, U and W1, each cut from `cc98657cc4` on `main`. The gather started from `8e19610239` (`main` after the base: the coordinator's commits, which touch `explorations/` and `.claude/` only), the HEAD that `tmp/gather/head-before-batch-42` holds. Nothing is merged and each branch stays as it is. One launch of the gather worked the batch. Every rung was approved by its skeptic; rung D's skeptic's fix was contested and upheld by the judge (`compile-ladder/rung-checker-type-parameter-beside-tuple/JUDGE.md`); nothing was reverted.

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| H | `rung-runtime-instance-caches-checked` | `f547925879` | `6676e8b210` |
| A | `rung-front-type-aliases` | `6bcf6305d3` | `cab4f642ec` |
| C | `rung-checker-dotted-member-path` | `614f117fbb` | `0b73ed09d9` |
| Z | `rung-size-conditions-step-one` | `6e6efc62fb` | `5ef54866ad` |
| F | `rung-compiled-frames-registry-69` | `99e4a5ab6e` | `ac1974640d` |
| D | `rung-checker-type-parameter-beside-tuple` | `05a45b2c95` | `e88e7ecd00` |
| L | `rung-lifted-coercion-name` | `46fd5a7cec` | `88376828fb` |
| T | `rung-compiled-task-class-names` | `7274f4382c` | `1b3d62b267` |
| E | `rung-compiled-entry-point` | `adcedef71d` | `ab29419b13` |
| U | `rung-tests-dispatch-edge-suite` | `1d117b93dc` | `de341d88bc` |
| W1 | `rung-walk-load-check-overloads` | `207e875b5a` | `5456aba7eb` |

Then `fa207e48dd`, "Close the rows climb batch 42 fixed", and this record's commit, which also holds the FACTS citations that the batch's hunks moved.

## The rungs applied, in order

H, A, C, Z, F, D, L, T, E, U, W1: the manifest's order, which every rule below keeps. No rung lands only with another (`landsOnlyWith` is empty). Read from `git diff cc98657cc4...<branch>` per branch before anything was applied, eleven files are shared, and the lowest line each rung edits there (its first hunk's old start) orders the pair:

| File | Rungs, lowest edited line | Order it asks |
|---|---|---|
| `Library/FortressLibrary.fsi` | A 783, C 1082 | A before C |
| `Library/FortressLibrary.fss` | A 1288, C 1832 | A before C |
| `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java` | Z 103, L 111, T 996 | Z, L, T |
| `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java` | H 4013, Z 6557, C 8788, F 9626 | H, Z, C, F |
| `ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala` | C 51, Z 155 | C before Z |
| `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java` | Z 185, W1 341 | Z before W1 |
| `ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java` | F 78, Z 474 | F before Z |
| `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala` | C 208, D 748, L 1143 | C, D, L |
| `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala` | Z 24, C 48 | Z before C |
| `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala` | Z 40, A 2175 | Z before A |
| `explorations/compile-ladder/gate/suite-compiled.tsv` | A 75, Z 232 | A before Z |

Three pairs are ordered both ways and so keep the manifest's order: C before Z (`CodeGen.java` and `Functionals.scala` ask Z first, `ApplicationError.scala` C first), A before Z (`STypesUtil.scala` asks Z first, `suite-compiled.tsv` A first) and Z before F (`InstantiatingClassloader.java` asks F first, `CodeGen.java` Z first). Every other pair that the files order (A before C; Z before L, Z before T, L before T; H before Z, H before C, H before F, C before F; Z before W1; C before D, D before L, C before L) already stands in the manifest's order, so the orders make no cycle and the manifest's order is the one chosen. The later rung's cited lines of each pair ordered both ways are re-anchored by symbol below.

## Conflicts

None. Every hunk of the eleven patches applied with `git apply --3way --index` (by direct application) on the tree that the rungs before it left; no file needed a hand resolution. Z's hunk at `Specification/fortress/preamble.tex:107-109` applied beside the gather's correction of A's line `:106` without a conflict. The merged tree built at once (`ant compileAll`, 'BUILD SUCCESSFUL', 'Total time: 45 seconds', on `5456aba7eb`). Each rung's files on `main` after its commit equal its branch head's, but the shared files above, which hold the other rungs' hunks too, its `REPORT.md`, `SKEPTIC.md`, `JUDGE.md` and `decision-record.md`, whose row placeholders the gather replaced with the rows' numbers, `Specification/appendices/changes.tex` (rung Z's `row~NEW-Z-2`), and the probes of rungs F, U and W1, which name no placeholder; each `record.md` was folded and not landed.

## The lines that another rung's hunks moved

The rungs' `REPORT.md`, `SKEPTIC.md` and `JUDGE.md` keep the lines of their branches, as written; the FACTS entries and the `PLAN.md` clauses that the gather wrote cite the merged tree; the rows that the gather filed keep the rungs' lines, each naming the commit it reads. On `main`:

- `STypesUtil.scala`: A's case of `uberInheritedMethods` through `TypeAliasExpander.instance`, `:2180` on A's branch (its record's `:2179-2183`), is `:2201`, below Z's hunks; Z's `clearStaticParams` stays at `:490`, its where clause dropped at `:494-497`.
- `Functionals.scala`: C's `checkDottedCall`, `:2198` on C's branch, is `:2239`, below Z's hunks; Z's `unmetCondition` use, `:208` on Z's branch, is `:221`, below C's.
- `CodeGen.java`: F's numeral place, `emitNumeralCoercionSites`, `:9814-9855` on F's branch, is `:9752-9793`, C's hunks above it taking out 67 lines; C's comment on the call without an arrow, `:8788-8789`, is `:8793-8794`, below H's two lines and Z's three; Z's `:6559` is `:6561`, below H's two lines; H's and E's lines are unmoved.
- `NamingCzar.java`: L's prefix, `:111`, is `:114`, and T's `gensymTaskName`, `:1004-1006`, is `:1007-1009` (`gensymArrowClassName(String)` `:1011-1014`, `$fn@` `:1025`, `makeInnerClassName` `:1046-1048`), each below Z's three lines at `:103`; Z's `addSizeConditions`, `:2188`, is `:2191`, below T's hunk.
- `runtimeSystem/Naming.java`: the mark `GENERATED` that L's record cites at `:190` is at `:215`, below Z's hunks.
- `OverloadingChecker.scala`: D's call of `atOneParameter`, `:748`, is `:741`, the member `:887` is `:880`, and the Return Type Rule's reading `:781-782` is `:774-775`, after C's hunks; L's `isDeclaredName`, `:1142-1147`, is `:1173-1178`, after C's and D's.
- `OverloadedFunction.java`: W1's lines below `:185` are two lower than on W1's branch (`methodPairValid` `:922`, `FunctionalMethodMeets` `:2582`, `atExpansion` `:657`), below Z's skeptic's fix at `:186-187`.
- `PreTypeCheckDesugarer.java`: the assignment desugaring that C's records cite at `:111-115` is `:120-124`, below A's alias expansion.
- `Library/FortressLibrary.fsi` and `.fss`: C's `holds` and `isEmpty` declarations are ten lines lower than on C's branch in each file (`holds` at `Maybe`, `.fsi:1083` there, `:1093` on `main`; `.fss:1833` there, `:1843`), below A's ten lines of double-struck aliases; A's lines are unmoved.
- `Specification/appendices/changes.tex`: Z's entry `revival-size-conditions`, `:7354-7452` on Z's branch, is `:7358-7456`, its departure row at `:7426`, below the gather's two corrections of the Effect of the list of what the implementation lacks (`:6801-6808`).

## The tests on the merged tree

On `5456aba7eb` (the last rung's commit; the code did not change after it), built by `ant compileAll` ('BUILD SUCCESSFUL', 'Caches .../default_repository/caches started again, empty', the same for `caches-one`), then the library order (each of the five compiles exit 0, the five jars in `default_repository/caches/bytecode_cache/`).

- The walk tests of the batch, in one call: `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/gather/b42/h1` with the 42 programs of `ProjectFortress/tests/` that the rungs added, renamed or changed, each of the 25 `.test` files named beside its `.fss`: 'cache empty' ... 'OK (42 tests)'.
- The compiled tests, one `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh` call per corpus, each `.test` file holding its own compile or link step before its run step: `compiler_tests`, the 24 `.test` files of rungs C, Z, D, L, T and U, 'OK (37 tests)', among its lines '. run ProjectFortress/compiler_tests/SetterTwoBoundsOneApplies (637ms) PASS', '. run ProjectFortress/compiler_tests/NatArithBeyondRun (489ms) REACHED', 'File TypeParameterBesideTupleDomain.fss has 3 errors.', 'Invalid overloading of coerce✎K in component CoercionTieUncovered:'; `one_library_tests` with `FORTRESS_LIBRARY=one`, `OneLibraryComponents.test` first, then `ExportTypeAliasSame.test`, `GenericInstanceCacheCollisions.test`, `ObjectNamedLikeTaskClass.test` and `OwnMainBesideRun.test`, 'OK (21 tests)', among its lines '. run ProjectFortress/one_library_tests/GenericInstanceCacheCollisions (1313ms) pick[Tbwdqdhrik?] gives Made[Tbwdqdhrik?]', '. run ProjectFortress/one_library_tests/ObjectNamedLikeTaskClass (1057ms) PASS', '. run ProjectFortress/one_library_tests/OwnMainBesideRun (910ms) PASS'.
- The unit classes, `ant testOnly -DtestPattern=StackMapJoinJUTest`, `GenericInstanceTableJUTest` and `NumeralCoercionFoldJUTest`: '[junit] Tests run: 2, Failures: 0, Errors: 0', 'Tests run: 1, Failures: 0, Errors: 0' and 'Tests run: 10, Failures: 0, Errors: 0', each 'BUILD SUCCESSFUL'.
- No whole track was run: the gate's `testFast` and `testSystem` run them on this code.

## The demos and the specification

- The team demos, on the merged tree after its build, `bash tmp/gather/b42/run-demos.sh tmp/gather/b42/demos` from the tree's root (the driver of `compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", unchanged), under walk one at a time: 'demos: 52 run, 52 reached their end' (`Generator2Demo` reached its end on this run too, R-986).
- The specification, built once on `main`'s text after `5ef54866ad`, the last commit that edits `Specification/`: `cd Specification/fortress && ./ant genSource && ./ant tex`, each 'BUILD SUCCESSFUL'; the log's count of undefined references, multiply defined labels and undefined control sequences 0. Its PDF is copied to `tmp/gather/fortress-batch-42.pdf` for the commit stage, and the build's files removed (`git clean -fXq -- Specification`).

## Rows opened

Each added by `ledger.py add`, its placeholder replaced by its number in the rung's files before the rung's commit.

| Row | Rung | Placeholder | Section | Claim, in short | Home |
|---|---|---|---|---|---|
| R-1536 | A | NEW-A-1 | 2 | both paths compare an exported type alias with the component's after expansion, not as written | `PLAN.md`, phase 4, the checker's line, for rung A2 of batch 42's run 3 |
| R-1537 | A | the finish-up's row W | 2 | a type alias declared in a `where` clause is undefined on both paths | the same clause |
| R-1538 | Z | NEW-Z-1 | 2 | a `where` constraint on a `bool` static parameter is decided on neither path | the checker's line |
| R-1539 | Z | NEW-Z-2 | 2 | the compiled checker does not decide a function's size condition at a call whose static arguments are written | the checker's line |
| R-1540 | F | NEW-F-1 | 12 | the one library's `FortressBuiltin` compiled alone with the others' jars present writes 8 of its 49 classes otherwise than its cold compile | the code generator's line |
| R-1541 | F (skeptic) | NEW-F-2 | 7 | compiled on the one library, an `if` of a `ZZ32` value and a float numeral converts the value to `RR64` | the checker's line |
| R-1542 | F (skeptic) | NEW-F-3 | 12 | compiled, `throw f()` of an exception trait's value fails verification | the code generator's line |
| R-1543 | D | NEW-D-1 | 5 | the checker accepts `m(x: T)` beside `m()` in `object Q[\T\]`, then refuses `Q[\()\].m()` as ambiguous | the checker's line |
| R-1544 | D (skeptic), with W1's skeptic's NEW-W1-3 and NEW-W1-4 | NEW-D-2 | 5 | on both paths a dotted generic of one type parameter beside a dotted method of two parameters that the Return Type Rule refuses at a tuple instance loads | the checker's line |
| R-1545 | D (skeptic) | NEW-D-3 | 4 | walk loads a generic object's two dotted methods that the rules read over its type parameter refuse | walk's line |
| R-1546 | D (skeptic) | NEW-D-4 | 5 | compiled, `o.m(1, 2)` for a dotted `m[\U\](x: U)` dies with `ClassCastException` | the code generator's line |
| R-1547 | D (skeptic) | NEW-D-5 | 5 | compiled, `m(1, 2)` runs `m[\U\](x: U)` over the more specific `m(a: ZZ32, b: ZZ32)` | the code generator's line |
| R-1548 | U | NEW-U-1 | 5 | the checker accepts an operator parameter given the name of another operator method of its type | the checker's line |
| R-1549 | U (skeptic) | NEW-U-2 | 4 | walk refuses two declarations over unrelated traits whose overlap a generic bounded by both covers | walk's line |
| R-1550 | W1 | NEW-W1-1 | 4 | under walk a dotted call that a subtrait's varargs method and an inherited plain one both take runs either by the overloads' order | walk's line, for rung W2 of batch 42's run 2 |
| R-1551 | W1 (skeptic) | NEW-W1-2 | 4 | walk loads `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32`, which the Subtype Rule refuses | walk's line |
| R-1552 | W1 (skeptic) | NEW-W1-6 | 4 | walk loads a trait's own wider dotted method beside an inherited one where no object extends the trait | walk's line |
| R-1553 | W1 (skeptic) | NEW-W1-5 | 5 | the checker refuses as ambiguous a dotted call that a subtrait's varargs method, more specific by its receiver, takes | the checker's line |
| R-1554 | W1 (skeptic) | NEW-W1-7 | 5 | the checker accepts two varargs methods of one name whose expansions meet at no varargs argument | the checker's line |

W1's skeptic drafted NEW-W1-3 (walk loads an object's generic dotted `m[\T\](x: T): Box[\T\]` beside `m(a: ZZ32, b: ZZ32): Box[\ZZ32\]`) and NEW-W1-4 (the compiled checker accepts it) as two rows; they are R-1544's case, which rung D's skeptic filed, on its two paths with another result type, so the gather rewrote R-1544 with W1's probe (`compile-ladder/rung-walk-load-check-overloads/probes/GenericDottedTupleInstanceReturnRule.fss`) and replaced both placeholders with R-1544 in W1's files (gather.2).

## Rows rewritten or noted

- R-764 (A): rewritten from A's record, its claim naming the receiver's case, `f.isOn()` for `f: Flag[\true\]`, beside the written static argument.
- R-735 (C): rewritten, its notes cut to what holds, with walk's half of R-1073, two inherited getters run by the extends order ('binder shape side', `compile-ladder/plan-42/probes/getter-method-checking/GmBinderGetterRun.fss`), which C's record left for want of room (C.worker.1, C.skeptic.2).
- R-1071 (C): a note, a method of the listed type on `self` refused alike.
- R-1313 (Z): a note, the factory now decides size conditions, not trait constraints.
- R-1511, R-1336, R-1512 (U): rewritten from U's record, R-1512's 'Restriction 2 is not reachable' cut, its restriction 2 now R-1548 (U.worker.3, U.skeptic.3); R-1366 (U): a note.
- R-1501, R-1516 (W1): rewritten from W1's record, walk's halves fixed; R-1048 (W1): a note, `swap[\T\]`'s two-parameter case.
- R-1544 (D, at W1's landing): rewritten, its notes cut and W1's probe added (above).

## Rows closed

In `fa207e48dd`, each by its rung's commit on `main` and its test, run on the merged tree above:

- H (`6676e8b210`): R-1490 and R-1496, `one_library_tests/GenericInstanceCacheCollisions.test` (cases 1 and 2).
- A (`cab4f642ec`): R-18, `tests/TypeAliasExpansion.fss`, with the other alias tests named in the close.
- C (`0b73ed09d9`): R-1113, `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test`, the setter half by `SetterTwoBoundsOneApplies.test`; R-1073 and R-1534, `XXXGetterSetterMeetRuleInherited.test`; R-1524, `SetterTwoBoundsOneApplies.test`; each with the note of C's record.
- Z (`5ef54866ad`): R-675, `compiler_tests/NatArithBeyondRun.test`; R-1521, `tests/SizeConditionComparisonsWalk.fss`; R-1522, `tests/SizeConditionTypeLoadsWalk.fss`; R-1523, `tests/SizeConditionMemberUnformedWalk.fss`.
- F (`ac1974640d`): R-1477, `--test none` with the note that its test is the unit class `compiler/codegen/StackMapJoinJUTest`, which the tool takes as no test; R-1531, `--test none` with the note of F's record (at version 69 without the change every compiled program dies at load).
- D (`e88e7ecd00`): R-1497 and R-1440, `compiler_tests/XXXTypeParameterBesideTupleDomain.test`.
- L (`88376828fb`): R-1500, `tests/OwnFunctionNamedLikeCoercionWalk.fss`, with the skeptic's note of walk's silent form.
- T (`1b3d62b267`): R-1499, `one_library_tests/ObjectNamedLikeTaskClass.test`.
- E (`ab29419b13`): R-1493, `one_library_tests/OwnMainBesideRun.test`.
- W1 (`5456aba7eb`): R-444, `tests/DottedMethodMeetOwnWiderWalk.fss`; R-1515, `tests/ReturnRuleTupleInstanceRefused.fss`; R-1518, `tests/VarargsExpansionsMeetEmptyRefused.fss`; R-1517, `tests/DottedAndFunctionalOneNameRefused.fss`; R-1525, `tests/DottedVarargsMethodDispatch.fss`.
- U closes none.

`ledger.py landing-check cc98657cc4f6d5e9e28e2c4398d49f97e1268786` then printed 'cc98657cc..HEAD: no finding'.

## FACTS entries

- H (`6676e8b210`): F-548 added ("The compiled run time's caches of generic instances check each hit ..."), its detail pointing to the skeptic's fix for the shared table's hit.
- A (`cab4f642ec`): F-549 (aliases expand once before the checker), F-550 (an api's aliases in the export check), F-551 (the double-struck aliases), F-552 (the trait table skips an alias) added; F-182 rewritten, the type alias out of the index builder's refusals.
- C (`0b73ed09d9`): F-553 added ("The compiled checker judges a getter read and a setter assignment as the dotted calls that they are ..."); F-406 and F-386 rewritten in C's record's words.
- Z (`5ef54866ad`): F-547 replaced by Z's entry ("Each size condition and equation of a `where` clause is computed exactly ..."), its detail pointing to the skeptic's section for the unformed member and the one comparison function; F-140, F-146, F-222, F-181 and F-446 rewritten in Z's record's words.
- F (`ac1974640d`): F-554 added ("The compiled path writes every class at class-file version 69 ..."), its numeral place cited at the merged tree; F-521, F-536, F-537, F-539, F-540, F-354, F-525, F-532 and F-347 rewritten in F's record's words.
- D (`e88e7ecd00`): F-555 added ("The compiled overloading check reads a dotted method whose one parameter has a type variable's type ..."), its detail pointing to the skeptic's section for the Return Type Rule read as written; F-483 rewritten, R-1440's limit replaced and its citations moved by C's hunks.
- L (`88376828fb`): F-556 added ("A coercion that the desugarer lifts is a top-level function named `coerce✎T` ..."); F-347 rewritten again, the fold's method `coerce✎T№natural`.
- T (`1b3d62b267`): F-557 added ("Compiled, a component's task class is named `<component>$task@<N>` ..."); F-354 and F-507 rewritten, the task class names.
- E (`ab29419b13`): F-558 added ("A compiled program starts at its component class's static `main` of descriptor `()V` ..."); F-348 stays true.
- U (`de341d88bc`): F-559 added ("Walk's load check stops at its first refusal ..."); F-473 holds no sentence made false (U's record).
- W1 (`5456aba7eb`): F-435 rewritten from W1's record.

`CLIMB-BATCH-42.md`'s list "For the record-landing workflow" is folded so: F-521, F-536, F-537, F-539, F-540, F-354 (F); F-547 (Z); F-354 and F-507 (T); F-347 (F and L); F-435 (W1) rewritten here; F-473 (U) needs none. The POSITIONS sentences that rungs A and F make false (P-197, P-199, P-200) are the curator's and are left (below).

The citations that the batch's hunks moved (step 7, each entry read against `git diff -U0 cc98657cc4 HEAD -- FILE` for the files it cites): F-356, F-512, F-333, F-482, F-373, F-451, F-264 (`Library/FortressLibrary.fss`, A's and C's hunks), F-479, F-119, F-523 (`Library/FortressLibrary.fsi`), F-490, F-133 (`Library/RangeInternals.fss`, C's), F-492 (`TypeWellFormedChecker.scala`, Z's; `STypesUtil.scala`), F-493 (`ExprFactory.java`, C's), F-503 (`STypesUtil.scala`, Z's), F-516 (`PreTypeCheckDesugarer.java`, A's, found again by its words), F-502 and F-456 (`CodeGen.java`; F-456's `openedSizeTable` found again by its name, its line already stale at the base), each by `record.py set` in this record's commit. Left as they are, since each cites a named commit's lines: F-18 (`at 21e272587a`), F-489 (`8f138278c7:`), F-403 and F-92 (`a874948ac:`), F-519 (read in the code at `6c7b36080f`). The entries that the folds wrote cite the merged tree, checked by their symbols.

## The corrections owed, made by the gather

- Rung A's sentences of the specification made false (its `REPORT.md`, "Sentences of the specification made false"), none edited by the rung: `Specification/basic/types-vals-vars.tex:18-19` and `Specification/basic/declarations.tex:17-20`, each note now "type aliases in \KWD{where} clauses"; `Specification/fortress/preamble.tex:106`, "\item type aliases in \KWD{where} clauses"; and the Effect of that list's Appendix I entry, which A's report says would gain a sentence once row W is filed, now "A type alias declared in a \KWD{where} clause is undefined in both implementations (row~1537)." (`Specification/appendices/changes.tex:6807-6808`), each checked against `ProjectFortress/tests/TypeAliasExpansion.fss` and `explorations/compile-ladder/plan-42/probes/type-aliases/AliasWhere.fss` ('U is undefined.'); in `cab4f642ec`.
- Rung Z's skeptic's `leftForGather`: NEW-Z-1 and NEW-Z-2 numbered R-1538 and R-1539, and the row's number put at `Specification/appendices/changes.tex:7426` (`row~1539`); R-675, R-1521, R-1522 and R-1523 closed and the note on R-1313 added. Z's two sentences outside its step 5 were corrected by its skeptic (`38d23d4616`). One more sentence of the same Effect, "compiled code checks no \KWD{where} clause", is made false by Z's class loader (`Naming.refusedInstance`; `compiler_tests/SizeLoaderConditionCompiled.test`), and Z's report did not list it: now "... and compiled code checks no \KWD{where} clause but a type's size conditions, which the class loader decides where it makes an instance's class", with a clause naming `revival-size-conditions` (`changes.tex:6801-6806`; gather.1); in `5ef54866ad`.
- Rung E's skeptic's `leftForGather`: `explorations/coordinator/map/modules-and-phases.md:423` and `explorations/coordinator/map/compile-path-walkthrough.md:537-541` now say that `MainWrapper` invokes the static `main` of descriptor `()V`, which a program's own `main()` does not match (`MainWrapper.java:55-63`, `:113`); in `ab29419b13`.
- No other rung's report lists a sentence of the specification made false that it did not edit: H, C, D, L, T, E, U and W1 list none; F names none of the specification.

## Each skeptic's fixes and contested rulings

- H (approved): `29136281e1`, a defect: a generic dotted method's finder and its dispatch method's generic arm share one table, and the arm's hit cast every entry to `long[]`, so an entry made for a text stopped the call with `ClassCastException`; the hit now passes over the other kind, with the unit test `GenericInstanceTableJUTest`. `c60b3c5af1`, a correction of the record and the report on the shared table.
- A (approved): `ed2be8f09d`, a defect: an alias of a trait in an extends clause crashed the disambiguator (`STypesUtil.uberInheritedMethods`), fixed by one instantiation, `TypeAliasExpander.instance`; `20ea9e6335`, a defect: an alias of a tuple or arrow type where only a trait type may stand crashed the expander, now refused; `144fcd3433`, `3ebe7c4a3b` and `e1ac2b3b08`, a defect and its api sibling: an alias sharing its name with another type declaration was accepted, now refused, narrowed so that the team's compound api `Compiled5.ax.A` passes; `7ba157e58f` and `2ba5c2ca52`, corrections of the record.
- C (approved): `4448c744c3`, a correction: the setter's refused abstract assumption added to its family's test; `c76a815cc4`, the record's FACTS entry.
- Z (approved): `eb88b7c4fb`, a defect: walk refused at the instance a valid object whose unformed member overloads another, now left out of its overload set (`OverloadedFunction.java:186-187`); `e5b4228e84`, the drift check: the loader's second evaluator of comparisons made one `Naming.sizeCompare`; `4f19942be7`, a trim; `38d23d4616`, the two sentences of the specification outside step 5; `628632eb45` and `a1c9f0b3d3`, the report's citations.
- F (approved): `b080803ada`, a correction of citations and the record's sentences made false, with the two rows R-1541 and R-1542 drafted from the skeptic's probes; `41b850df93`, the unit test's comment lines cut; `be901b5592`, R-1542's notes.
- D (approved after a ruling): `6659c41856`, a defect: the Return Type Rule read at the grouped pair refused the valid `object Ident` and changed five programs of step 7's list; both calls read the written arrows again, the test holding `Ident` as a guard. Contested by the worker and upheld by the judge (`JUDGE.md`): the rule's reading at the grouped pair waits for R-1048's repair (R-1544). `6b34db669f` and `5950c5fe28`, corrections of the record with the rows R-1544, R-1545, R-1546 and R-1547.
- L (approved): `371086f0d4`, a defect: the new prefix hid a type's coercions from the compiled overloading check, `isDeclaredName` now admits it (`compiler_tests/XXXCoercionTieUncovered`); `f99f4460f5`, a correction: walk's silent form, `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk`; `c4388636df` and `2547906347`, the record and a test's comment.
- T (approved): `375e866092`, a correction: the perf probes' JFR scripts read a task class's name by `\$task\d+`.
- E (approved): `fbd752d1ce`, a correction: the sixth launch script and the run of a component that does not export `Executable` named.
- U (approved): `4295058593`, a comment's citation completed; `c6ae467bb0`, corrections of the record, with R-1549 and the lines of R-1336 and R-1511.
- W1 (approved): `28c0b1834d`, a defect: the varargs refusal's words counted a functional method's arguments without `self`, with the test `tests/VarargsExpansionsMeetFunctionalMethodRefused.fss`; `8fbf89c4c9`, corrections, with the rows R-1551, R-1552, R-1553 and R-1554 and the two that the gather folded into R-1544.

## Files missing

None: each branch holds its rung's `REPORT.md`, `record.md` and `SKEPTIC.md` (`git cat-file -e`). Rung D has a `JUDGE.md` and rung Z a `decision-record.md`, both landed.

## The rungs that did not land

None: all eleven were approved and landed.

## Points to report

All reversible; none holds the push (each `holdsPush` false, `cannotBeUndone` false), and no step against a decision on record was taken.

The reserved points that a landed rung reached and that change what a program does or accepts, each landed with its default, as landed (the landing's one line):

- **A.reserved.1.** A program of step 7's list changes its verdict on purpose: `ProjectFortress/tests/DoubleStruckNumberAliases.fss`, refused on the base ('ℤ32 is undefined.', rc 255 under the old walk), runs on the merged tree ('ℤ32 42', rc 0) under walk and compiled on the one library, by the aliases `Library/FortressLibrary.fsi:785-792` (A's `SKEPTIC.md`, "The section's reserved points"). Default: as landed.
- **Z.reserved.1.** A sentence of the specification that the patch makes false outside its step 5, with the program that shows it: compiled, the class loader refuses an instance whose size is outside its kind, where the base made it, `compiler_tests/NatArithBeyondRun` 'the static argument -1 is out of range for a nat parameter' against the base's '-1' (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java`, `refusedInstance`); the sentences `Specification/appendices/changes.tex:4467-4469` and `Specification/fortress/preamble.tex:107-109`, corrected by Z's skeptic (`38d23d4616`), and a third, the Effect's "compiled code checks no \KWD{where} clause", by the gather (gather.1). Default: as landed.
- **T.reserved.1.** A reader of task class names that the new character breaks, a trace that a test reads: a compiled task trace now prints `Task: ...$task@0` where the base printed `...$task0`, and `ProjectFortress/compiler_tests/RuntimeOwnOperationsCompiled.test:4` is respelled `task@[0-9]+`, its value kept (T's `SKEPTIC.md` section 2). Default: as landed.
- **E.reserved.1.** A program whose run changes, outside the tracks: `fortress run` of a component that does not export `Executable` but declares its own `main()` ran that `main` on the base (rc 0) and now stops, 'java.lang.NoSuchMethodException: SkNoExec.main()V' (rc 1), since the springboard is taken by its descriptor (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java:55-63`; E's `REPORT.md` section 12, the skeptic's `fbd752d1ce`). Default: as landed.
- **W1.reserved.1.** A declaration of the library that the new check refuses: `Library/PureList.fss:462`, object `D1`'s `append(f: FingerTree[E])` beside the inherited `append`s at `D01` and `Deep`, refused 'fails the Meet Rule', repaired by `D1` declaring the two meets at `Library/PureList.fss:463-464`, each with the body that ran before (`SkPureListAppend`'s output byte-identical on the base and the rung). Default: as landed.
- **W1.reserved.2.** A walk program of the suite whose output changes: `ProjectFortress/tests/MethodStaticArgDeclaredDomain.fss` as the base holds it is refused at load by the receivers' reading ('fails the Meet Rule'), and its `Kinder` now declares `kindOf(x: Circle)` at `:22`, one assertion message and its comment line respelled, every value kept (W1's `REPORT.md` section 1). Default: as landed.

The other points that each rung reached, by its lists (the rung's `REPORT.md`, "Points to report", and its `SKEPTIC.md`):

- **H.** The two cases red on the base and green after (`one_library_tests/GenericInstanceCacheCollisions.fss:5-7`, two names whose texts hash to -3929608742078234921); the check as made (`runtimeSystem/RTHelpers.java:130-135`, `:187-191` with `sameSerialNumbers` `:208-213`, a mismatch chained under the key at `:154-161`); a hit's cost, one reference comparison more for a generic method and n+1 comparisons with an `instanceof` for a generic arm of n static arguments (the reserved point "a hit whose check needs more than a comparison", which changes no program's answer; the team's `RttiTupleMap` makes the same n comparisons); the drift check, no second cache; the files edited, the skeptic's unit test `runtimeSystem/GenericInstanceTableJUTest.java` beyond the section's list. The reserved point "a caller of the caches outside your files": not reached (four programs, RIGHT on both codes).
- **A.** The apply and the tree equal to the finished patch's state (`d6e0c7ad15`); the build; the finish-up's runs on this code state; the `where`-clause alias left to A2 (R-1537), the `int` and `opr` cases in `tests/TypeAliasExpansion.fss`; the export comparison's departure (R-1536, `explorations/compile-ladder/plan-42/probes/type-aliases/AliasExportText.fss:5-6`); the count stage's tables equal and its time ('real 1m40.765s' base, 'real 1m34.278s' change); a path outside the section, the skeptic's fix in `STypesUtil.uberInheritedMethods` (`:2201` on `main`), a file of rung Z at declarations of its own; the three sentences of the specification made false (corrected by the gather).
- **C.** The apply, 54 files, the tree equal to the probe's state; the probe's runs cited; a changed line of a team test, `ProjectFortress/compiler_tests/XXX6at.test:27-30`, line 29's pinned error respelled, its refusal and count of 6 errors kept; a library edit inside a checker change, 13 `holds` and `isEmpty` declarations (`Library/FortressLibrary.fsi:1093`, `:1163`, `:2453`; `Library/RangeInternals.fsi:156-483`), each with the body walk ran; the drift check, `checkDottedCall` the one choice; the skeptic's added case in `compiler_tests/AsIfAbstractDeclarationRefused.fss`.
- **Z.** The apply, 63 paths; the builds; the guard's test red on the patch's tree ('fromIndex(1) > toIndex(0)') and green with the guard; the specification's text as written (`Specification/basic/trait-parameters.tex:386-429`, `Specification/appendices/grammars/concrete-syntax.tex:547`, the entry `changes.tex:7358-7456` on `main`); the drift check, one evaluator after the skeptic's trim; a path outside the section, the skeptic's fix in walk's overload set (`OverloadedFunction.java:186-187`, rung W1's file at a declaration W1 does not edit); the front matter's list (`preamble.tex:107-109`).
- **F.** The apply and the tree equal to `rung-f.patch`'s state; the build, 476 classes at version 69; the finish-up's runs cited, `StackMapJoinJUTest` red on the base and green, and its two cold compiles of the one library equal (3,321 entries, 0 differing); the drift check, one join answer and one version constant; a difference from the finished patch's state, five comment lines of the unit test cut (no code changed).
- **D.** The test red on the base and green; the refusal as made (`OverloadingChecker.scala:741` → `:880` `atOneParameter` → `validOverloading`, 'Invalid overloading of m in object Q:'); the count and distance tables equal to climb batch 41's gate ('#total 0', 'DISTANCE SAME 0'); the checker's timing (base 'real 1m33.815s', change 'real 1m34.982s'); a program of step 7's list whose verdict changes, reached by the worker's head (`tests/GenericMethodBesideAbstract1.fss` and four more refused) and removed by the skeptic's fix, so not on the landed tree.
- **L.** The test red on the base under walk and compiled, green after; the prefix as made (`NamingCzar.java:114` on `main`) and each reader reading the constant; the count and distance equal to climb batch 41's gate; a path outside the section, the skeptic's fix of `OverloadingChecker.isDeclaredName` (`:1173-1178` on `main`), at a declaration that neither C nor D edits, with `compiler_tests/CoercionTieUncovered.fss`.
- **T.** The test red on the base ('duplicate entry: ObjectNamedLikeTaskClass$task0.class') and green; the name as made (`NamingCzar.java:1007-1009` on `main`); the readers checked; a file beyond the section, `compiler_tests/RuntimeOwnOperationsCompiled.test:4` (T.reserved.1).
- **E.** The test red on the base (the `ClassCastException` before `run`) and green; the lookup as made, the name `main` kept (`MainWrapper.java:55-63`, `CodeGen.java:724-725` unchanged); the drift check, one chooser.
- **U.** The renames and the team's changed lines (`ProjectFortress/tests/DottedMethodScopeInheritance.fss:15`, the comment line added to the team's file); each family's cases with its key; the harness, 'OK (7 tests)'; step 7's run, 'LISTED 2 PASS 2'; the reserved points "a case whose answer on a path differs from the design's tables" (O3 on `OTIMES` compiled, 'Likely bug in static analysis', where the table gives the `NamedOp` crash; V6's walk words) and "a refusal key that one library's compile output does not meet" (`tests/OprParamOverloadRefused.test:2`, R-1366; `tests/DottedMethodShadowsRefused.test:2`, R-1511), each reached, neither changing what a program does since the rung changes no code.
- **W1.** Each test red on the base and green ('Tests run: 6, Failures: 6' on the base, 'OK (11 tests)' after); each refusal as made, with its words; the neighbours before and after (R-735's two expected failures green on both); the run with an empty cache, the library loaded; `ant testSystem` on the skeptic's code, 1,055 tests, 0 failures; the reserved points above.

## Items for the curator, and where each is in `PLAN.md`

Each item was tested as the brief's "Points to report" asks, against POSITIONS, FACTS, its row, the batch workflow's manual, the batch record's forks, the team's text and the library. None survives as a fork or an ask, so none is filed under "Pavol's answers, in the order they are needed" or "Off the path, parked": each is a settled fix routed to the list for the batch after (phase 4's lines "Beside the steps", each a clause "Climb batch 42's gather adds ...", or phase 6's line "The measures"), work done in a commit of this batch, or a question of form for the coordinator.

| Id(s) | Kind | Where |
|---|---|---|
| H.skeptic.1 | settled fix | phase 4, the code generator's line, from rung H: `CodeGen.openedSizeTable`'s comment restated (`CodeGen.java:10157-10158`), settled by the code (`RTHelpers.java:181-191`) |
| A.worker.1, A.skeptic.1 | settled fix | phase 4, the checker's line, from rung A: `TypeAnalyzer.scala:714-719`'s unreached alias arm deleted, settled by P-197's one expansion and the rule that a consolidation deletes each copy it replaces |
| A.worker.2, A.skeptic.2 | settled fix | the same clause, for rung A2 of batch 42's run 3 (`coordinator/CLIMB-BATCH-42.md:1550`): R-1537, the `where`-clause alias, settled by fork X24's fall-back |
| A.worker.3, A.skeptic.3 | settled fix | the same clause, for rung A2: R-1536, the export comparison as text, settled by `Specification/basic/components/source-code.tex`, "Export Statements", its footnote (fork X21) |
| C.worker.1, C.skeptic.2 | form | done in `0b73ed09d9`: R-735 rewritten, its notes cut, with the getter's run of walk's half of R-1073 |
| C.worker.2, C.skeptic.3 | settled fix | phase 4, the code generator's line, from rung C: the comment on the call without an arrow (`CodeGen.java:8793-8794`), settled by the code (`PreTypeCheckDesugarer.java:120-124`) |
| C.skeptic.1 | form | "Left for the coordinator" below |
| Z.worker.1, Z.skeptic.1 | settled fix | phase 4, the checker's line, from rung Z: R-1539, settled by `Specification/basic/trait-parameters.tex:395-397` and P-151's check at the call |
| Z.worker.2 | settled fix | done in `5ef54866ad` (the skeptic's trim `e5b4228e84`, one `Naming.sizeCompare`) |
| Z.worker.3 | settled fix | done in `5ef54866ad` (the skeptic's `38d23d4616`, `changes.tex:4467-4469` and `preamble.tex:107-109`) |
| Z.worker.4, Z.skeptic.2 | form | done in `5ef54866ad`: the rows numbered R-1538 and R-1539 and `changes.tex:7426` given the number |
| F.skeptic.1 | settled fix | phase 4, the checker's line, from rung F: R-1541, settled by `Specification/basic/expressions/if.tex:66-70` |
| F.skeptic.2 | settled fix | phase 4, the code generator's line, from rung F: R-1542, settled by `Specification/basic/expressions/throw.tex`, "Throw Expressions" |
| D.worker.1, D.skeptic.5 | settled fix | phase 4, the checker's line, from rung D: R-1543 with R-1439, settled by `Specification/basic/overloading.tex:137-138` and R-1439's reading |
| D.skeptic.1, D.judge.1 | settled fix | the same clause: R-1544, R-1048's repair first, then the rule at the grouped pair with walk's half, settled by `Specification/advanced/overloading.tex:555-560` and P-45 |
| D.skeptic.2 | settled fix | phase 4, walk's line, from rung D: R-1545 beside R-1269, settled by `Specification/advanced/overloading.tex`, "Declarations with Static Parameters" |
| D.skeptic.3, D.skeptic.4 | settled fix | phase 4, the code generator's line, from rung D: R-1546 beside R-1482, R-1547 beside R-1017, settled by `Specification/basic/overloading.tex`, "Overloading Resolution" |
| D.worker.2, D.skeptic.6 | form | "Left for the coordinator" below |
| L.skeptic.1 | form | "Left for the coordinator" below |
| T.worker.1, T.skeptic.1 | settled fix | phase 4, the code generator's line, from rung T: the uncalled `gensymArrowClassName(String)` deleted (`NamingCzar.java:1011-1014`), settled by the rule that a method with no caller is deleted |
| T.worker.2, T.skeptic.2 | settled fix | the same clause: `BaseTask.java:32`'s comment respelled `Fib$task@0`, settled by `NamingCzar.java:1007-1009` |
| T.skeptic.3 | settled fix | phase 6, the line "The measures": a copied JFR script matches `\$task@?\d+`, settled by `NamingCzar.java:1007-1009` |
| T.worker.3, T.skeptic.4 | form | "Left for the coordinator" below |
| E.worker.1, E.skeptic.1 | settled fix | done in `ab29419b13`: the two map sentences narrowed |
| U.worker.1, U.skeptic.1 | form | "Left for the coordinator" below |
| U.worker.2, U.skeptic.2 | settled fix | for the landing's skill writer: "The skill's sentences that the rungs' records name" below, settled by U's runs (`tests/NoDuplicatesShapesRefused.test:2`) |
| U.worker.3, U.skeptic.3 | settled fix | done in `de341d88bc`: R-1512 rewritten |
| U.worker.4, U.skeptic.4 | form | "Left for the coordinator" below |
| W1.worker.1, W1.skeptic.1 | settled fix | phase 4, walk's line, from rung W1: R-1550, for rung W2 of batch 42's run 2 (`coordinator/CLIMB-BATCH-42.md:1392`), settled by `Specification/basic/overloading.tex`, "Applicability to Dotted Method Calls" and "Overloading Resolution" |
| W1.skeptic.2 | settled fix | phase 4, the checker's line, from rung W1: walk's `FunctionalMethodMeets` deleted with R-1516's fix in the disambiguator, settled by the drift check's rule (`coordinator/CLIMB-BATCH-42.md:811-817`) |
| W1.worker.2, W1.skeptic.3 | form | "Left for the coordinator" below |
| gather.1 | settled fix | done in `5ef54866ad`: the Effect's "compiled code checks no \KWD{where} clause" corrected |
| gather.2 | settled fix | done in `5456aba7eb`: W1's skeptic's drafts NEW-W1-3 and NEW-W1-4 folded into R-1544 |
| gather.3 | form | "Left for the coordinator" below |

## Left for the coordinator

From `CLIMB-BATCH-42.md`, "After the landing", none of which this run does:

- `PLAN.md`: run 1's lines in their landed form, and the lines it moves to `PLAN-history.md`; "Next" names run 2 of batch 42. The lines that name a closed row are listed below.
- The review queue: item 701 stays until the curator answers it (the loader's `java.lang.Error`, fork X23, which rung Z landed at its default); the rows that run 1 closed are cut from the items that name them, by the list below.
- The post-batch review and the record-landing, then run 2's amendment.
- No measurement: the commit stage's microGPT checks are correctness checks.

From its "For the record-landing workflow": `process-engineering/record-growth/rungs.csv` gains one row per landed rung, A, Z and F at phase 6 and H, C, D, L, T, E, U and W1 at phase 4, counted from this record's landed commits. The FACTS entries that list names were rewritten here (above). The POSITIONS sentences that the rungs make false are the curator's to rewrite, each with its true words in the rung's record (on its branch): P-197, "today both paths refuse `x: ℤ32 = 3`" and "Today both paths refuse an alias at the index builder (R-18)" (`wip/rung-front-type-aliases:explorations/compile-ladder/rung-front-type-aliases/record.md`, "For the landing: sentences made false"); P-199, "Today the code generator and the class loader write version 50 ..."; P-200, "Today the class writer answers such a question by loading both classes ..." (`wip/rung-compiled-frames-registry-69:explorations/compile-ladder/rung-compiled-frames-registry-69/record.md`, "Sentences that the change makes false").

The questions of form:

- C.skeptic.1: section C's file list keeps three walk copies of compiled tests, `ProjectFortress/tests/SetterTwoBoundsOneAppliesWalk.fss`, `GetterReadMostSpecificWalk.fss` and `CompoundAssignFieldIntersectionWalk.fss`, each differing from its compiled twin in the component line alone, where fork X18 gives a case that shows only on the compiled path one compiled test and no walk copy (`coordinator/CLIMB-BATCH-42.md:790`) and the section names the nine as guards (`:910`, `:934`).
- D.worker.2, D.skeptic.6: the dispatch design names `compiler_tests/MeetRuleDottedTupleParamRefused` as this case's family file (`explorations/reviews/dispatch-edge-suite-2026-12-17.md:78`), the batch record a new file, `TypeParameterBesideTupleDomain` (`coordinator/CLIMB-BATCH-42.md:1018`), which the rung followed; whether to fold the two refusal files.
- L.skeptic.1: L's "Overlaps by file" does not name `scala_src/typechecker/OverloadingChecker.scala`, which the skeptic's fix edits at `isDeclaredName` (`:1173-1178` on `main`), a declaration that neither C nor D edits; the gather applied C and D first, with no conflict.
- T.worker.3, T.skeptic.4: a search for the readers of a generated name, as the brief's grep for `$task` and `task<N>`, missed the regex `task[0-9]+` of `ProjectFortress/compiler_tests/RuntimeOwnOperationsCompiled.test:4` and the scripts under `explorations/perf-probes/`; such a search should take in `.test` patterns and the record's tools.
- U.worker.1, U.skeptic.1: the design's RF rule, "put first the pair whose refusal walk reaches by the least common route", holds only across names; within one name's set walk's own order decides (`ProjectFortress/tests/OprParamOverloadRefused.test:2`; F-559), so O1 and O3 are written in their home and held by no key until the checker's rung adds the family's count; for the design and the skill's tests-writing text.
- U.worker.4, U.skeptic.4: the design's section 6 rows for V6 (`explorations/reviews/dispatch-edge-suite-2026-12-17.md:324`) and O3 (`:216`) give the words on `+` and `BOXTIMES`; O3's object form on `OTIMES` differs (R-1548), and the trait form gives the table's crash (`explorations/compile-ladder/rung-tests-dispatch-edge-suite/probes/OprParamOwnMethodTrait.fss`).
- W1.worker.2, W1.skeptic.3: the brief's list of stage-blind paths does not name walk's library files that no stage reads; `Library/PureList.fss` is imported by neither stage's targets (`explorations/coordinator/tools/checker-count/run.sh:77`; `explorations/coordinator/tools/distance/run.sh:87-90`), yet the list's rule would have the stages run for it.
- gather.3: the brief's step 2 folds each rung's `record.md`, its sentences of FACTS made false among them, while `CLIMB-BATCH-42.md`, "For the record-landing workflow", says that after run 1's landing the FACTS entries it lists state what run 1 changes, for the record-landing; the gather rewrote them here, as climb batch 41's gather did, so the record-landing finds them done. The record's form for later runs could say which stage rewrites them.

New rows with no line on the list for the batch after: none; each of R-1536, R-1537, R-1538, R-1539, R-1540, R-1541, R-1542, R-1543, R-1544, R-1545, R-1546, R-1547, R-1548, R-1549, R-1550, R-1551, R-1552, R-1553 and R-1554 is named in a clause above.

Defects that a landed rung's `REPORT.md` or `SKEPTIC.md` gives as read in the code, with no run that shows them; no stage does them, and each owes the probe named:

- A's `REPORT.md`, "Defects": `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:714-719`, `walkTraitTypeInner`'s `TypeAliasIndex` arm, a second alias expansion that the one pass leaves unreached. Probe owed: a program whose type reaches the checker's normalisation with an alias index (an api's alias read through an import), to show the arm reached or never reached before its deletion (on the checker's line).
- T's `REPORT.md`, "9. Defects and their homes": `NamingCzar.gensymArrowClassName(String)` (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1011-1014`) has no caller and keeps a counter of the JVM, which F-354 forbids for a generated class's counter; dead code, no defect of behaviour. Probe owed: none beyond the grep for its callers; its deletion is on the code generator's line.
- H's `REPORT.md`, "Decisions", item 2, names a reason read in the code (the instance's public fields, needed across two runtime packages), not a defect.

## Handover lines

- **H.** Rung H landed: the run time's caches of generic instances (a generic method's finder, a dispatch method's generic arm, an opened-size call) keep under each key a chain of `BAlongTree.Instance` and check each hit against the static arguments' text or serial numbers that its instance was made for; R-1490 and R-1496 close with `one_library_tests/GenericInstanceCacheCollisions`.
- **A.** Climb batch 42 run 1, rung A (type aliases): the alias probe's finished patch landed whole, every top-level alias expanded before the checker on both paths, an exported api's aliases checked, the one library's double-struck number aliases; the `int` and `opr` alias cases added to `TypeAliasExpansion`; the export comparison's departure from the text filed as R-1536 for A2, and the `where`-clause alias left to A2 with R-1537; R-18 closed.
- **C.** Climb batch 42's rung C landed (`0b73ed09d9`): the compiled checker judges a getter read and a setter assignment as dotted calls through its one entry, `checkDottedCall`, the getter and setter pickers and the code generator's second pick of a getter's owner deleted and the chosen arrow recorded on `FieldRef`; the one library declares `holds` and `isEmpty` at its 13 meets. R-1113, R-1073, R-1524 and R-1534 are closed, R-1071 noted, R-1535 open; the count and the distance stay 0 on the probe's runs of this code state.
- **Z.** Rung Z landed the size conditions' Step 1 (the probe's patch, the link probe's guard of walk, the specification's text `revival-size-conditions`); open after it: R-1539 (the checker at written static arguments), R-1538 (`bool` conditions), and the binary chapter's `maxBinaryWordBitLog` for the word rung.
- **F.** Climb batch 42's rung F landed (`ac1974640d`): `rung-f.patch` applied whole on `cc98657cc4`, whose implementation is the finish-up's `059a990bb5`'s, so its runs stand for this tree (testFast's five tracks with 0 failures, 72 of 72 atomic runs, step 7's 408 of 408, microGPT's 3 compiled checks, 0 fall-backs in 1,787 JVMs, two cold compiles equal); every class of the compiled path is at class-file version 69, its frames from a registry that loads no class, and the numeral places' final fields written in `<clinit>` alone; R-1477 closed by `StackMapJoinJUTest`, R-1531 by none; R-1540 opened (a warm `FortressBuiltin` differs from its cold compile in 8 classes, on the base too); no stage, by the section.
- **D.** Climb batch 42, rung D: the compiled checker refuses a dotted method over a type parameter that admits a tuple beside one over that tuple's elements (R-1497, R-1440 closed by `XXXTypeParameterBesideTupleDomain`); count and distance unchanged at 0; the Return Type Rule reads such a pair as written (skeptic's fix), its tuple-instance refusal waiting as R-1544 beside R-1048; the `()` form waits as R-1543 beside R-1439.
- **L.** Climb batch 42's rung L (`rung-lifted-coercion-name`, `88376828fb`): a coercion that the desugarer lifts is named `coerce✎T`, the prefix `NamingCzar.LIFTED_COERCION_PREFIX` taking the desugarer's mark U+270E, which no identifier holds, so a program's own function `coerce_Celsius` runs on walk and on both compiled libraries, and walk no longer takes a program's `coerce_Box` returning a generic instance for a coercion (R-1500; `tests/OwnFunctionNamedLikeCoercionWalk` red on the base under walk and at the one library's compile, green after on walk, the prelude and the one library; `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk`, a refusal that walk missed on the base); the compiled overloading check reads the prefix too (`OverloadingChecker.isDeclaredName`), which the new name would otherwise have hidden from it, `compiler_tests/XXXCoercionTieUncovered` (the skeptic's `371086f0d4`); every reader reads the constant, `NumeralCoercionFoldJUTest` too; testQuick and testSystem green, the count and the distance unchanged at 0.
- **T.** Climb batch 42 run 1, rung T (task class names) on `wip/rung-compiled-task-class-names`: a component's task class is now `<component>$task@<N>`, so an object or trait named `task<N>` no longer collides with it (R-1499; `ObjectNamedLikeTaskClass` red on the base, green after); `RuntimeOwnOperationsCompiled.test`'s trace pattern respelled `task@[0-9]+`; no stage and no whole suite (a change of the code generator's names); no point holds the push.
- **E.** Rung E (`rung-compiled-entry-point`): compiled, a program's own top-level `main()` no longer runs in place of `run`: `MainWrapper.main` takes the springboard `main` by its descriptor `()V`, its name kept and no class file changed (R-1493; `one_library_tests/OwnMainBesideRun` red on the base with the `ClassCastException` before `run`, green after); no stage, the edit being the run time's.
- **U.** Climb batch 42, rung U landed the dispatch edge-case suite's families with no fix: three homes renamed for their families (`NoDuplicatesShapesRefused`, the team's `XXXtupleTypeParam3`; `MeetRuleOverlapRefused`; `DottedMethodScopeInheritance`, the team's `InheritedMethod`), fifteen cases written into their homes (V6, A6, B2, M3, B1, K2, K10, K11, F5, F7, O1, O2, O3, K3's first pair, L1), three new refusal programs, each refusal family keyed on walk's first refusal and the checker's count; all seven walk tests pass the harness, both listed homes pass step 7's driver; R-1548 filed (restriction 2 on operator parameters, unchecked by the checker); walk's first refusal within one name's set is not the order of declaration; its skeptic filed R-1549 (walk refuses a plain pair whose overlap a generic of two bounds covers) and tied R-1511 to R-1336, K3's defect inside an object.
- **W1.** W1 landed walk's load-check readings of K4, A9, V7 and K9 and R-1525's acceptance: an object's dotted methods compared with their receivers, two varargs declarations at their fewest common count, a generic of one parameter at a tuple instance, a dotted and functional method of one name refused; PureList's `D1` and `MethodStaticArgDeclaredDomain`'s `Kinder` given the declarations at their meets; R-1550, the call's choice that reads no receiver, waits for walk's choice at a call.
## PLAN.md and review-queue.md lines that name a closed row

Printed, after the closes' commit `fa207e48dd`, by the brief's command over the rows that the batch's diff of the ledger shows closed (R-18, R-444, R-675, R-1073, R-1113, R-1440, R-1477, R-1490, R-1493, R-1496, R-1497, R-1499, R-1500, R-1515, R-1517, R-1518, R-1521, R-1522, R-1523, R-1524, R-1525, R-1531, R-1534). Each line, with the closed rows that it names and what it says now, for the coordinator's pass at the landing; none was changed here.

- `explorations/coordinator/PLAN.md:87`, naming R-1073, R-1440: phase 4's checker line, "Beside the steps": its earlier clauses list R-1073 (with R-1093, R-1071, R-1072) and R-1440 (a generic trait's `m(x: I)` beside `m(a: ZZ32, b: ZZ32)`) as open work.
- `explorations/coordinator/PLAN.md:162`, naming R-1477: "Climb batch 42's content", rung F's entry, the frames fix (R-1477) as content to come.
- `explorations/coordinator/PLAN.md:166`, naming R-1490, R-1496: rung H's entry (R-1490, R-1496), its section called out of date.
- `explorations/coordinator/PLAN.md:167`, naming R-1493, R-1499, R-1500: rungs E, T and L's entry (R-1493, R-1499, R-1500).
- `explorations/coordinator/PLAN.md:168`, naming R-1497: rungs G and D's entry (R-1497 for D).
- `explorations/coordinator/PLAN.md:170`, naming R-444, R-1515, R-1517, R-1518: rungs W1 and W2's entry (R-444, R-1515, R-1518, R-1517 for W1).
- `explorations/coordinator/PLAN.md:171`, naming R-1113: rung Q's entry, its getter half R-1113 going to rung C.
- `explorations/coordinator/PLAN.md:172`, naming R-18: rung A's entry (R-18; P-197).
- `explorations/coordinator/PLAN.md:178`, naming R-1073, R-1113: "Rungs to add", rung C's entry: it replaces Q's getter half (R-1113) and closes R-1073.
- `explorations/coordinator/PLAN.md:180`, naming R-675: "Rungs to add", the size conditions' Step 1: it closes R-675.
- `explorations/coordinator/PLAN.md:266`, naming R-1113: "Work that can start now", the sources checks: `SETTLED.md` for R-1491 and R-1113.
- `explorations/coordinator/PLAN.md:274`, naming R-18: "Work that can start now", the value-types overview: aliases are batch 42's rung A (R-18).
- `explorations/coordinator/PLAN.md:275`, naming R-444, R-1518: "Work that can start now", the dispatch edge-case suite: its cases filed as R-1501 to R-1518, R-444 rewritten.
- `explorations/coordinator/PLAN.md:324`, naming R-444: "Phase 3's candidates at its end": item 18's other candidates, open among them R-444.
- `explorations/coordinator/review-queue.md:319`, naming R-18: an item's ways on file for the element width: 5d, the width named by a type alias "after aliases are built (R-18)".
- `explorations/coordinator/review-queue.md:370`, naming R-675: item 701, the loader's error at a size outside its kind or a failed condition (fork X23): the design makes the loader check the size's kind, R-675's repair.
- `explorations/coordinator/review-queue.md:374`, naming R-675: item 701's home line: R-675, whose repair is the loader's check of a size's kind.
- `explorations/coordinator/review-queue.md:655`, naming R-1113: item 420, `Common.scala`'s two `min(Ordering.fromLessThan(smaller))`: 'R-1113 holds it' (rung C deleted `smaller`).
- `explorations/coordinator/review-queue.md:878`, naming R-675: item 101, the compiled class loader computes a size without checking its kind: 'R-675 holds the defect'.

## The skill's sentences that the rungs' records name, for the skill writer

The batch writes no skill text. Each rung's record names, with the words that make it true, the sentences of the `fortress-repo` skill that its change makes false or that it adds to; `CLIMB-BATCH-42.md`, "For the skill writer: the passages of `fortress-repo` this batch makes false or needless", names the passages that run 1 reaches. They are copied here from the records, which are folded and not landed (each still on its branch); line numbers are those of the skill when the rung ran.

### Rung A

- The skill, `references/interpreter.md:118`: "Walk compares no component with the apis that it exports." True after: "Walk compares no component with the apis that it exports, but for their type aliases, which both paths compare before the checker."
- The skill, `references/library.md`, "Designing a change", the export check's list (`:48-52`): it names fields, value parameters, getters and abstract members; true after, a line added: "A type alias: by a component alias of its name, static parameters and type, compared after expansion, on both paths, before the checker."
- The skill, `references/compiler.md:263`, "`#stopped` ... the errors came from a phase before the checker, such as the parse": stays true; an export error of an alias is such an error, which the sentence could name beside the parse.
- The skill, `SKILL.md`, "The phases" (`:66-74`): the list names no pre-type-checking desugaring, where every alias expands; true after, between the fold and the checker: "Expand each type alias into the type that it stands for (`compiler/TypeAliasExpander.java`)."

### Rung C

- `references/compiler.md:158`, R-1071's trap, stays true; an addition, not a correction: a method of the listed type called on `self` is refused alike, 'No such method (Q & {R}).mm.' (C's record, "FACTS.md").

### Rung Z

The skill (`.claude/skills/fortress-repo/references/`):

- `revival-changes.md:68-72`, "Three `where` forms are built (P-151)": a fourth is built. Words: add "- a size condition or equation over `nat` and `int` parameters, computed exactly wherever its sizes are numerals: at a call, a type's use and a coercion by the checker, at each instance by walk and, for a type's own condition, by the class loader; an open condition at a call or coercion holds only where a clause around states it alike."
- `revival-changes.md:78`, "walk runs a dotted call that breaks a method's condition (R-777, R-1313)". Words: "walk runs a dotted call that breaks a method's trait constraint (R-777, R-1313)".
- `compiler.md:92`, "It compiles a declaration whose own header or `extends` entry has a `where` clause, and emits nothing for the clause." Words: as F-181's.
- `compiler.md:177`, "A trait's or object's own constraint is checked where its type is used, also at a constructor call; only the checker reads it, and the compiled code does not check it." Words: "...; only the checker reads a trait constraint; a size condition the class loader also decides where it makes the instance's class."

### Rung F

`.claude/skills/fortress-repo/references/compiler.md:102`, the passage that begins "The class loader rewrites a template's bytes with ASM". False once the rung lands:

- "Every class file is version 50 (`JVM_BYTECODE_VERSION` in `runtimeSystem/InstantiatingClassloader.java`), with stack-map frames that ASM computes.": true as "Every class file is version 69 (`JVM_BYTECODE_VERSION`), with stack-map frames that ASM computes from one registry of class headers that loads no class (`FortressClassWriter.getCommonSuperClass` in `compiler/codegen/ManglingClassWriter.java`)."
- "Seven of the one library's number classes have wrong frames (F-521, ledger R-1477). They load only through the verifier fall-back.": false; no class falls back.
- "The JVM falls back only at version 50. To see which classes load through the fall-back, run the JVM with `-Xlog:verification=info` and read its "Fail over" lines. JDK 25 has no option that turns the fall-back off.": true of the JVM, moot for the compiled path: at 69 a frame that the verifier refuses is a `VerifyError` at load.
- "Raise the version only in the change that fixes those frames, and then to 69, the class-file version of JDK 25 (P-199). Before the raise, run that check and see that no class fails over.": done; the words that replace it: "A writer of the compiled path that computes frames is a `ManglingClassWriter` or a `CodeGenClassWriter`, never a plain ASM `ClassWriter` with `COMPUTE_FRAMES`, which loads classes to answer a join (P-200). A value that a method other than `<clinit>` fills goes in no `static final` field: from version 53 the JVM refuses the write."
- "A version-50 class can call a method handle held in a static field. Only `invokedynamic` and method-handle constants need version 51 (F-535).": true of the JVM; the compiled path's classes, at 69, may use both.

### Rung L

- `.claude/skills/fortress-repo/references/build-and-caches.md:133` gives `coerce_ZZ32` as an example of a library member that a run after a skipped library step misses; every lifted coercion's method now carries the mark, named by its target type, as `coerce✎ZZ64(FZZ32)` and the numeral fold's `coerce✎ZZ32№natural(FZZ, FZZ, FZZ)` in the prelude's jar (javap of `fortress.CompilerBuiltin.jar` lists 16 such methods and none named `coerce_`), so the example names a member that no jar holds.

### Rung U

Quoted from `explorations/reviews/dispatch-edge-suite-2026-12-17.md`, section 9, "Rules for the skills":

- "A case added to a program on step 7's list must pass compiled on the list's library, or the gate is red; a case that only walk passes goes into a file off the list, or waits for its compiled fix. Evidence: `gate.md`, "The suite on the compiled path"; `suite-compiled/README.md`, "The step"."
- "The alternation key and the count key of section 2, as a way to test one refusal on both paths from one file." Section 2's forms: R, "a refusal program of `tests/` with a `.test` key that names both paths' messages: `load_exception_matches=(?s).*(walk's text|the checker's text).*`"; RF, "One program holds several refused pairs, each under its own name. The compiled checker reports them all, and the key pins their number: `...|X.fss has 4 errors\.`."

Two more from this rung's runs, each with its evidence:

- In a `.test` file, a regular expression's backslash is written twice, since the file is read as `java.util.Properties`: `has 4 errors\\.` reads as `has 4 errors\.` (`ProjectFortress/tests/NoDuplicatesShapesRefused.test:2`; `judge.props` prints the key with one backslash).
- A refusal family's pairs take names of their own where walk's key must hold a chosen pair: within one name walk's order decides (Findings, 3).

#### the skill's text

`.claude/skills/fortress-repo/references/interpreter.md:72-73`, "What walk checks", gives two messages of the team's check for "a pair with a varargs parameter", 'at least one pair of parameters must have excluding types' and 'are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present', and lacks a third: 'fails because of ambiguity in overlapping rest (...) parameters', for a varargs declaration beside a declaration of one pair parameter (Findings, 4).

- U.worker.2, U.skeptic.2: `references/interpreter.md:72-73`, "What walk checks", lacks walk's third message for a varargs pair, 'fails because of ambiguity in overlapping rest (...) parameters' (above).

### Rung W1

Edit none here; each with the words that make it true.

1. "Walk keeps the team's check and messages for the pairs below. ... a pair whose parameter lists differ in length, only where one of them has a varargs parameter. Walk checks no other pair of lists of different lengths;" (`.claude/skills/fortress-repo/references/interpreter.md:74`) is false: walk also reads an own generic of one parameter whose type is a type parameter beside a declaration without static parameters of two parameters or more, at the generic's instance at their tuple, as the rules of declared domains read a pair of one length ('fails the Return Type Rule'). True: "a pair whose parameter lists differ in length, only where one of them has a varargs parameter. Beside a declaration without static parameters of two parameters or more, it reads an own generic of one parameter whose type is a type parameter at the generic's instance at their tuple, by the three rules: so it refuses `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32): Box[\ZZ32\]`, 'fails the Return Type Rule'. Walk checks no other pair of lists of different lengths. It compares two varargs declarations at their expansions to the fewest arguments that both reach and to one more, and names the count where the first fails: `f(x: ZZ32...)` beside `f(y: String...)`, 'fails because their parameter lists have the same types at their expansions to 0 arguments';"
2. "a pair that is neither two generic declarations nor a generic one beside a declaration without static parameters;" (`interpreter.md:75`) is false for an object's dotted methods. True: "a pair that is neither two generic declarations, a generic one beside a declaration without static parameters, nor two dotted methods of an object. An object's dotted methods are compared with their receivers, the types that declare them, as the Meet Rule for Dotted Methods reads them: an object's own `m(x: Any)` beside an inherited `m(x: ZZ32)` is refused, 'fails the Meet Rule', and a subtrait's `m(xs: ZZ32...)` beside an inherited `m(x: ZZ32, y: ZZ32)` loads;"
3. The list of what walk refuses (`interpreter.md:97`, "two functional methods that break the Meet Rule for Functional Methods in a type that provides both, ...") lacks: "a trait or object that provides a functional method and a dotted method of one name, declared or inherited: 'must not have a functional method and a dotted method with the same name'. A field's getter counts among the dotted methods."
4. "So a library edit can stop every program at load, if it does one of these: adds an overload; ..." (`interpreter.md:108-110`) stays true; add: "gives an object an own dotted method wider than an inherited one of its name, without `override` or a declaration at their meet."

## Revival changes, for the skill writer

Each landed rung's "Revival change" section, both its parts word for word (the change, and its provenance), or its line "Revival change: none" with the reason, from the rung's `record.md`; a heading inside a section is set one level lower here. Row placeholders are given their numbers, and the lines of a file that another rung's hunks moved are those of `main`.

### Rung H (`rung-runtime-instance-caches-checked`)

Revival change: none. The change brings the compiled path to what the specification (`Specification/basic/trait-parameters.tex:22-28`, `:67`: each call's static arguments instantiate its own instance) and walk already give; the team's compiler's unchecked hit was a defect that no source states as a rule, and no rule of the language changes.

### Rung A (`rung-front-type-aliases`)

#### The change

- **Type aliases.** The team's implementation refuses every alias: the index builder that walk and the compiled checker share answers a `TypeAlias` declaration with `bug("Not yet implemented: " + d)` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/IndexBuilder.scala:187` at cc98657cc4, the team's line), and the Working Draft's list of what the implementation lacks names "type aliases" (`Specification-1.0-frozen/fortress/preamble.tex:81`). The Working Draft defines them: "Parameterized type aliases are allowed but recursively defined type aliases are not", "All uses of type aliases are expanded before type checking. Type aliases do not define new types nor nominal equivalence relations among types" (`Specification/basic/types-vals-vars.tex`, "Type Aliases"). The tree now expands every top-level alias, with type, `nat`, `int` and `opr` static parameters, at each use, before the checker, on both paths, refuses a recursive one, refuses two overloads that differ only by an alias as one declaration twice, refuses an alias that stands for no trait type where only a trait type may stand, and refuses an alias that shares its name with another type declaration of its component or api (`ProjectFortress/tests/TypeAliasExpansion.fss`, `TypeAliasImported.fss`, `TypeAliasRecursiveRefused.fss`, `TypeAliasOverloadRefused.fss`, `TypeAliasNotTraitRefused.fss`, `TypeAliasDeclaredTwiceRefused.fss`, `TypeAliasApiDeclaredTwiceRefused.fss`). An alias in a `where` clause, which the same draft also allows (`Specification/basic/declarations.tex:237`), is still undefined.
- **An api's aliases in the export check.** The team's compiled export check lists type aliases among the declarations it does not check (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:64-65` at cc98657cc4), and the team's walk compares no component with its apis. The specification: "Type aliases ... are satisfied only by declarations that are the same" (`Specification/basic/components/source-code.tex`, "Export Statements"). Both paths now refuse a component that leaves out or changes an alias of an api it exports (`ProjectFortress/tests/ExportTypeAliasMissing.fss`, `ExportTypeAliasDiffers.fss`). They compare the two declarations with their aliases expanded, where the footnote compares the text "after ASCII conversion and scanning", so `type A = B` with `type B = ZZ32` satisfies `type A = ZZ32` (`explorations/compile-ladder/plan-42/probes/type-aliases/AliasExportText.fss`, accepted on both paths).
- **The double-struck number types.** The team's library declares no `ℤ32`, and the team's walk and compiler refuse `x: ℤ32 = 3`, 'ℤ32 is undefined.'. The specification writes the number types double-struck, its rendering rule reading a doubled capital as double-struck (`Specification/basic/lexical-structure.tex:1533`), and spells a type by an alias (`Specification/advanced-lib/binary.tex:540-554`, `type Byte = BinaryWord[\3\]`). The one library now declares `ℤ32`, `ℤ64`, `ℤ`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32` and `ℝ64` as aliases of its number types (`Library/FortressLibrary.fsi:784-792`; `ProjectFortress/tests/DoubleStruckNumberAliases.fss`).

#### Provenance

- Aliases built as the Working Draft defines them, and the double-struck aliases: P-197, the curator's decision; built by the type-alias probe of plan 42 and its finish-up, landed by climb batch 42, run 1, rung A.
- The export check of an api's aliases: fork X21 of `explorations/coordinator/CLIMB-BATCH-42.md`, settled by the specification's "Export Statements"; the comparison as text is rung A2's, of run 3, and the departure is row R-1536.
- The check on both paths, in the phase before the checker: the finish-up's decision 1, under P-180's one answer on both paths.
- The `where`-clause alias left: fork X24's fall-back, this rung's decision 1 (`REPORT.md`), R-1537 for rung A2.
- The `int` and `opr` cases: fork X24 and X18, climb batch 42, run 1, rung A.

### Rung C (`rung-checker-dotted-member-path`)

**The change.** The team's compiled checker took a field's getter, and a field's setter, by the least of the candidates under the subtyping of their self types, a partial order, with no test that a candidate applies to the assigned value and no tie refused (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Common.scala:56-84` at `cc98657cc4`), and its overloading check left getters and setters out of the Meet Rule for dotted methods (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:209-211` at `cc98657cc4`). So a read through a type parameter bounded by `{ B, A }` took the order's first getter, an object's own setter was taken over an inherited one that applies, and a type that inherits two getters or setters of one name from sibling traits, with none at their meet, compiled. The team's library declared no `holds` at `Maybe` and `UniqueItem` and no `isEmpty` at the meets of its range types. The tree now judges a read and an assignment as the dotted calls that they are (`impls/Functionals.scala`, `checkDottedCall`): such a read is refused, 'Ambiguous getter read X.fld' (`ProjectFortress/compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test`); the setter that applies runs, in either order of the bounds and on an object receiver (`ProjectFortress/compiler_tests/SetterTwoBoundsOneApplies.test`, `ProjectFortress/tests/SetterTwoBoundsOneAppliesWalk.fss`); the inherited pair is refused, 'Invalid overloading of side in object BothShape' (`ProjectFortress/compiler_tests/XXXGetterSetterMeetRuleInherited.test`); and the library declares `holds` and `isEmpty` at those meets, with the bodies that walk runs (`Library/FortressLibrary.fsi:1093`, `:1163`, `:2453`; `Library/RangeInternals.fsi:156-483`). The reason: a field access "is evaluated to a call to a getter" (`Specification/basic/expressions/field-access.tex:25-27`), getters and setters are methods (`Specification/basic/traits.tex:547-575`), a call with no statically most applicable declaration is a static error (`Specification/advanced/overloading.tex:67-69`), and the Meet Rule for Dotted Methods asks for a declaration at the meet (`Specification/advanced/overloading.tex:417`); on the base, the same read typed by the order of the bounds ('Function body has type String' for `{ B, A }` only) and `o.v := Cat` refused, 'Could not assign an expression of type Cat to field Both.v of type Dog.' Walk already ran the setter and the getter that the tests assert; it still loads the inherited pair with no meet (R-735).

**Provenance.** Ledger rows R-1113, R-1073, R-1524 and R-1534; the getter probe (`explorations/compile-ladder/plan-42/probes/getter-method-checking/`, its `REPORT.md` and `PROTOTYPE.md`); the decision that the order of declarations never decides a call (P-181); climb batch 42, rung C, by the batch's fork X22, the finished patch applied whole.

### Rung Z (`rung-size-conditions-step-one`)

**The change.** The team's Working Draft lists arithmetic constraints among the forms of a `where` clause and says neither when one is decided nor what follows where one fails (`Specification-1.0-frozen/basic/trait-parameters.tex:319-337`); its grammar takes only a numeral or a name as the exponent of a size (`Specification-1.0-frozen/appendices/grammars/concrete-syntax.tex:546`). The team's walk stopped at load on any size condition of a trait or object ('InterpreterBug: Where clause IntConstraint', `BuildEnvironments.java:1074`, `:1105` at the base), its compiler read no such condition but a numeral coercion's, its parser refused the ASCII `<=` and `>=` in a where clause (`parser/Symbol.rats:217`, `:219` at the base), and its class loader made a `nat` size below 0. The tree now computes each size condition exactly wherever its sizes are numerals: the checker refuses a call (with inferred static arguments), a type's use and a coercion at which one is false; one that names a static parameter of the code around a call holds only where a clause around states it alike; walk decides at each instance and forms no member whose condition fails there; the class loader refuses an instance outside its kind or whose type's condition fails; `<=`, `>=` and a parenthesised exponent parse. Tests: `tests/SizeConditionsWalk.fss`, `SizeConditionMemberUnformedWalk.fss`, `SizeConditionFunctionalMethodUnformedWalk.fss`, `compiler_tests/SizeLoaderConditionCompiled.test`, `NatArithBeyondRun.test`, the `XXXSizeCondition*RefusedCompiled` files. The reason: a condition is a static expression, built from literals, operators and static parameters (`Specification/basic/expressions/constant.tex`, "Static Expressions and Values"), so it can be computed exactly; the binary chapter bounds its words with such conditions and writes `2^{b-1}` (`Specification/advanced-lib/binary.tex`); the base made a `Word[\0\]` impossible under walk ('Negative nats are unNATural: -1') and `prev[\0\]()` answer -1 compiled (R-675's reproducer).

**Provenance.** The question: whether to build Step 1 of the size-conditions design, and how open conditions and exponents are read. The answer: the curator's word to build it ("I guess we should build this"), with the design's defaults for an open condition at a call (met only where a clause around states it alike) and for the exponent (any bracketed size), the class loader's error left as a `java.lang.Error` by default. Climb batch 42, run 1, rung Z.

### Rung F (`rung-compiled-frames-registry-69`)

Revival change: none. The change alters how the compiled path writes class files (their version, their stack-map frames, the write of a numeral place's field), which no Fortress program can observe: every program behaves as on the base, and the specification names no class-file version or frame. The team's compiler wrote version 50 (`Opcodes.V1_6`, `runtimeSystem/InstantiatingClassloader.java:78` at `a874948ac`) and answered a join by loading with a fall-back to `java/lang/Object` that its own comment called a "cop-out" (`compiler/codegen/ManglingClassWriter.java:71-88` at `a874948ac`); that is the implementation, not a rule of the language, and the skill's passage on it is under "For the skill writer" above.

### Rung D (`rung-checker-type-parameter-beside-tuple`)

**The change.** The team's compiled checker, `OverloadingChecker.validOverloadingInner` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:929-945` at `cc98657cc4`, its exclusion test at `:944`), read a dotted method's receiver and parameters as one tuple and found `m(x: T)` and `m(a: ZZ32, b: ZZ32)` in `object Q[\T\]` excluded by their lengths, so it accepted the pair, and the compiled program died making `Q[\(ZZ32, ZZ32)\]` ('ClassFormatError: Duplicate method name "m"'); the team's walk refuses that instance when it is made. The tree now reads such a pair with the other's parameters as one tuple and refuses it where the type parameter's bound admits the tuple, 'Invalid overloading of m in object Q', as it refuses `m(x: T)` beside `m(x: String)`: `ProjectFortress/compiler_tests/XXXTypeParameterBesideTupleDomain.test`. The reason: a dotted call's argument is one tuple (`Specification/basic/overloading.tex:137-138`), an unbounded type parameter is bounded by `Any`, which holds tuples (`Specification/basic/types-vals-vars.tex:153`), and a declaration with static parameters is read over every instance that its bounds admit, under the No Duplicates Rule and the Meet Rule (`Specification/advanced/overloading.tex:536-553`); at `T = (ZZ32, ZZ32)` neither declaration is more specific, they do not exclude, and none lies at their meet.

**Provenance.** R-1497, from the review of colliding JVM names (finding 3); the rule is fork X16 of CLIMB-BATCH-42.md, settled by the sources, not a default; climb batch 42, run 1, rung D. R-1440, the trait form, closes with it.

### Rung L (`rung-lifted-coercion-name`)

**The change.** The team's compiler names each coercion that the desugarer lifts to the top level `coerce_` and its type's name (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:106` at the team's last commit `a874948ac`, `LIFTED_COERCION_PREFIX = "coerce_"`), and takes every top-level function whose name starts so for such a coercion (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java:1540-1543` there); so a program's own function `coerce_Celsius(x: ZZ32): Celsius` stops walk and the compiled path before the checker, 'ClassCastException: ... VarType cannot be cast to ... TraitType', from the index builder. The tree now names a lifted coercion `coerce✎T`, the word `coerce` and U+270E, the mark that the desugarer's generated names carry (`compiler/NamingCzar.java:114`, `runtimeSystem/Naming.java:215`), and a program's `coerce_Celsius` is a plain function: `tests/OwnFunctionNamedLikeCoercionWalk.fss` asserts its value 1005, and passes under walk and compiled on both libraries. The reason: `coerce_Celsius` is an identifier, a word that begins with a letter and is no reserved word (`Specification/basic/lexical-structure.tex`, "Identifiers" and "Reserved Words"), and U+270E is no word character (the same chapter's word characters; `parser/Unicode.rats`), so no program can spell a name that begins `coerce✎`.

**Provenance.** R-1500, from the review of colliding JVM names (`explorations/reviews/jvm-name-collisions-2026-12-17/`); fork X14 of the batch record, "T's and L's names, with a character that no identifier holds", whose default this follows; climb batch 42, rung L.

### Rung T (`rung-compiled-task-class-names`)

**The change.** The team's compiler named a component's task classes `<component>$task<N>` (`NamingCzar.gensymTaskName`, `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:829-831` at `a874948ac`), in the form of a type's class `<component>$<name>`, so a program that declares an object or trait named `task0` beside a call that forks did not compile: 'ZipException: duplicate entry: …$task0.class'. The tree names them `<component>$task@<N>` (`NamingCzar.java:1007-1009`), and such a program compiles and runs (`ProjectFortress/one_library_tests/ObjectNamedLikeTaskClass.fss`); a compiled task trace and a jar's entries name a task class `…$task@0`. The reason: `task0` is an identifier and no reserved word (`Specification/basic/lexical-structure.tex`, "Identifiers" and "Reserved Words"), and `@` is no word character, so no identifier holds it, as the team's own class name of a function expression, `<component>$fn@<span>` (`NamingCzar.java:1025`), already used.

**Provenance.** Ledger row R-1499, from the review of colliding JVM names (2026-12-17); the name follows fork X14's default of climb batch 42's record ("the task class takes one in its generated part, `@` as the function expressions' classes have"); climb batch 42, run 1, rung T.

### Rung E (`rung-compiled-entry-point`)

**The change.** The team's compiled run time started a program by the static method `main` of the component class, found by name and parameters alone (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java:65` at `a874948ac`, `cl.getDeclaredMethod("main")`), while its code generator wrote that method, descriptor `()V`, as a springboard that starts the task pool and calls `run` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:629` there). A program that declared its own top-level `main(): ()` compiled it to a second static `main` of no parameters, returning `FVoid`, and the lookup could take it: under the compiler's prelude the program's `main` ran and `run` never did; under the one library the program died before `run` with 'ClassCastException: class java.lang.Thread cannot be cast to class ...FortressTaskRunner'. The tree now takes the static `main` whose descriptor is `()V`, which no Fortress function has, so `run` runs and `main` is a plain function on both paths (`MainWrapper.java:55-63`; test `one_library_tests/OwnMainBesideRun`). The reason: executing a component calls its `run` (`Specification/basic/components/basic.tex`, "Execute"), both `Executable` apis declare `run(): ()` (`Library/Executable.fsi:16`, `CompilerLibrary/Executable.fsi:16`), `main` is no reserved word (`ProjectFortress/src/com/sun/fortress/parser/Keyword.rats` holds none), and the team's walk prints `run` for the same program.

**Provenance.** R-1493, found by the review of colliding JVM names; fork X13's default (the springboard taken by its descriptor, its name kept), in climb batch 42, run 1, rung E.

### Rung U (`rung-tests-dispatch-edge-suite`)

Revival change: none. The rung adds tests of answers that every path already gives as the specification says, and refusals that walk already makes; no source, library or specification line changes, and no path behaves otherwise than before.

### Rung W1 (`rung-walk-load-check-overloads`)

**The change.** The team's walk compared an object's dotted methods without their receivers (`interpreter/evaluator/values/Constructor.java:367` and `Overload.java:29-44` at `a874948ac`: the `MethodOverload` that prepends the receiver was built only by a consistency check that never ran), compared two varargs declarations at one count only, never compared a generic of one parameter with a declaration of more parameters, and loaded a type with a functional and a dotted method of one name; and its library's `PureList` declared in object `D1` an `append(f: FingerTree[\E\])` beside inherited `append`s at `D01` and `Deep` (`Library/PureList.fss:462`). The tree now refuses at load, under walk, an object's own dotted method beside an inherited one that neither is below with receivers read (`tests/DottedMethodMeetOwnWiderWalk.fss`), two varargs declarations that meet at no arguments (`tests/VarargsExpansionsMeetEmptyRefused.fss`), `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32): Box[\ZZ32\]` (`tests/ReturnRuleTupleInstanceRefused.fss`), and a type with a functional and a dotted method of one name (`tests/DottedAndFunctionalOneNameRefused.fss`); it loads a subtrait's varargs method beside an inherited plain one (`tests/DottedVarargsMethodDispatch.fss`); and `PureList`'s `D1` declares `append` at `D01` and at `Deep` (`Library/PureList.fss:463-464`). The reason: `Specification/advanced/overloading.tex:417-430` reads a dotted method with its receiver, `(P0, P)`; `Specification/basic/overloading.tex:246-287` reads a varargs declaration as its expansions, `f()` among them; `advanced/overloading.tex:553-559` reads the Return Type Rule at every instance, a tuple among them; `basic/overloading.tex:72-75` forbids a functional and a dotted method of one name. Both compiled libraries refuse the first and the third already ('Invalid overloading of m in object O'; '... should be a subtype of the return type of ...').

**Provenance.** The dispatch edge-case suite's walk rung, narrowed to four rows and R-1525 (fork X17, X19 of the batch record), climb batch 42, rung W1; the library's meets the default taken where the automatic permission check refused the deletion of `D1`'s method.
