<!-- The gather's record of climb batch 42d, the fourth and last run of explorations/coordinator/CLIMB-BATCH-42.md: the order of the rungs, their commits on main, the rows and entries written, the merged tree's tests, demos and specification build, the points to report, the items for the curator and where each is, what is left for the coordinator, and each rung's revival change for the skill writer. -->

# Climb batch 42d, run 4: the gather's record

The fourth run of `explorations/coordinator/CLIMB-BATCH-42.md`, the record `CLIMB-BATCH-42`, and the batch's last (P-207): rungs V, I2, N, Z4, K3, C6, D4, W4, G3, A3 and J, each cut from `e95e207f4e` on `main`. The gather started from `740eb8a53a` (`main` after the base: the coordinator's commits, which touch `explorations/` and `.claude/` only), the HEAD it recorded before its first commit. Nothing is merged and each branch stays as it is. One launch of the gather worked the batch. Every rung was approved by its skeptic; rung I2's skeptic's fix `9724318cba` was contested and upheld by the judge (`compile-ladder/rung-library-small-integers-rr64-ranges/JUDGE.md`).

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| V | `rung-library-comparison-test-both-paths` | `5b833cd267` | `802b5fccb0` |
| N | `rung-numerals-ranges-one-table` | `dc2b359326` | `f3babe81a6` |
| Z4 | `rung-sizes-coercion-written-loader` | `e45a117e88` | `4376d876e5` |
| C6 | `rung-compiled-generic-call-reaches-plain` | `580e1d3329` | `5de6ed842d` |
| K3 | `rung-compiled-template-rule-cell-names` | `dffef5f0b8` | `c3ba57df3a` |
| G3 | `rung-names-one-body-accessors` | `9232251dad` | `b335c9cf22` |
| D4 | `rung-operator-parameters-second` | `6c977d001b` | `54a7b190cb` |
| W4 | `rung-walk-map-member-two-lengths` | `f41dc3d660` | `124078e484` |
| I2 | `rung-library-small-integers-rr64-ranges` | `55ce4f59d0` | `c870dfca0c` |
| A3 | `rung-front-alias-export-third` | `2361b4d6bb` | `d71d781371` |
| J | `rung-tests-array-store-barrier` | `4576d3d789` | `7263291eb8` |

Then `abd7cccaf9`, "Close the rows climb batch 42d fixed", and this record's commit, which also holds the FACTS citations that the batch's hunks moved and `PLAN.md`'s clause on R-1592's rest.

## The rungs applied, in order

V, N, Z4, C6, K3, G3, D4, W4, I2, A3, J. No rung lands only with another (`landsOnlyWith` is empty). Read from `git diff e95e207f4e...<branch>` per branch before anything was applied, twelve files are shared, and the lowest line each rung edits there (its first hunk's old start, `git diff -U0`) orders them:

| File | Rungs, lowest edited line | Order it asks |
|---|---|---|
| `Library/FortressLibrary.fsi` | V 104, I2 296 | V before I2 |
| `Library/FortressLibrary.fss` | V 136, I2 388 | V before I2 |
| `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi` | I2 120, V 527 | I2 before V |
| `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` | V 43, I2 229 | V before I2 |
| `compiler/codegen/CodeGen.java` | C6 201, K3 632 | C6 before K3 |
| `interpreter/evaluator/BuildEnvironments.java` | D4 26, A3 1091 | D4 before A3 |
| `scala_src/disambiguator/ExprDisambiguator.scala` | G3 19, D4 933 | G3 before D4 |
| `scala_src/typechecker/OverloadingChecker.scala` | D4 48, W4 944 | D4 before W4 |
| `scala_src/typechecker/impls/Functionals.scala` | Z4 221, C6 2433 | Z4 before C6 |
| `scala_src/useful/STypesUtil.scala` | Z4 485, C6 1415 | Z4 before C6 |
| `Specification/appendices/changes.tex` | I2 1158, D4 7541 | I2 before D4 (Z4's corrections are the gather's, below) |
| `explorations/compile-ladder/gate/suite-compiled.tsv` | C6 19, D4 236, W4 263, I2 277 | C6, D4, W4, I2 |

Two pairs are ordered both ways and keep the manifest's order: V and I2, V first, and I2 and D4. The second makes a cycle, W4 before I2 (the list), I2 before D4 (`changes.tex` and the manifest) and D4 before W4 (`OverloadingChecker.scala`); the pair ordered both ways gives way in it, so D4 goes before I2. C6 goes before K3 and G3 before D4, against the manifest, by one file each; every other rung keeps its manifest place unless a rung that it must follow has not landed. The later rungs' cited lines are re-anchored below.

## Conflicts

None: all eleven patches applied cleanly with `git apply --3way --index`, the later ones to the shared files by the three-way merge. The merged tree built at once (`ant compileAll` on `7263291eb8`, 'BUILD SUCCESSFUL', 'Total time: 57 seconds'). Each rung's files on `main` after its commit equal its branch head's, but the shared files above, which hold the other rungs' hunks too; its `REPORT.md`, `SKEPTIC.md` and `JUDGE.md`, whose row placeholders the gather replaced with the rows' numbers, a placeholder quoted in a command's output left as printed; and the files that the gather corrected (below). Each `record.md` was folded and not landed.

## The lines that another rung's hunks moved

The rungs' `REPORT.md`, `SKEPTIC.md` and `JUDGE.md` keep the lines of their branches, as written; the FACTS entries and the `PLAN.md` clauses that the gather wrote cite the merged tree. On `main`, for a line at the branch head (each mapping read from `git diff -U0 <branch> HEAD -- FILE`; a citation that a report gives at an earlier commit of its branch is first read at the branch head):

- `Library/FortressLibrary.fsi`: V's lines below `:298` move by I2's hunks, +4 to +55 (`:2748-2750` is `:2803-2805`); V's `:105` and `:110` are unmoved. I2's lines below `:108` move +2 (`:526` is `:528`; `:900-916` is `:902-918`; the averages `:580-581`, `:669-670`, `:762-763`, `:850-851` are `:582-583`, `:671-672`, `:764-765`, `:852-853`).
- `Library/FortressLibrary.fss`: V's lines move +51 below `:1436` and +63 below `:3444` (`:4930-4942`, the string methods, is `:4993-5005`; `:4918-4928` is `:4981-4991`); V's `:137` is unmoved. I2's move +1 between `:136` and `:4991` (`:3060-3063` is `:3061-3064`).
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`: V's names, `:528-589`, are `:556-617`; I2's lines below `:555` move +63 (`:566`, `:688`, `:810` are `:629`, `:751`, `:873`). `FortressBuiltin.fss`: V's names, `:1020-1082`, are `:1051-1113`, the isolates' `:1079-1082` at `:1110-1113`; V's `:43-44` is unmoved.
- `compiler/codegen/CodeGen.java`: C6's lines move by K3's hunks, -1 below `:5158` to -15 below `:8311` (`:5549-5571`, `genericTemplate`, is `:5548-5570`; `:10368-10448` is `:10353-10433`; `:10449-10468` is `:10434-10453`); K3's lines move by C6's, +14 from about `:2380` to `:3113`, +20 from there to `:5432`, +30 from `:5632` to `:10071` (`templateOverFreeTypes`, `:4947-4959`, is `:4967-4979`; its callers `:4986`, `:5134`, `:6912` are `:5006`, `:5154`, `:6942`; the cast's names `:8302`, `:8373` are `:8332`, `:8403`). D4's `:5588` is `:5646`; N's `:5885-5895` is `:5914-5924`; G3's `:5989` is `:6018`.
- `interpreter/evaluator/BuildEnvironments.java`: D4's lines move +4 below `:1128` (`checkOprParameterMethodsUninstantiated`, `:1193-1260`, is `:1197-1264`; `:1263`, `:1287` are `:1267`, `:1291`); A3's `:1091`, `:1125` are `:1095`, `:1129`.
- `scala_src/disambiguator/ExprDisambiguator.scala`: G3's lines below `:950` move +8 (`checkDottedBesideFunctional`, `:1094-1125`, is `:1102-1133`; `:1040-1050` is `:1048-1058`; `:980-1016` is `:988-1024`); D4's `opRefHelper`, `:940`, is `:939`; A3's `:861-863` is `:860-862`.
- `scala_src/typechecker/OverloadingChecker.scala`: D4's lines move by W4's hunks, 0 to +12 between `:922` and `:1101` and +17 to +20 below (`:715`, `:743-747` are unmoved); W4's lines below `:781` move -23 (`atOneParameter`, `:1127`, is `:1104`).
- `scala_src/typechecker/impls/Functionals.scala`: Z4's lines below `:2456` move +6 (`:2520-2538` is `:2526-2544`); C6's `:2434-2438` is `:2457-2461`; N's `:666-667` is `:687-688`.
- `scala_src/useful/STypesUtil.scala`: C6's lines move +11 (`:1486` is `:1497`; `reachedOverloadings` is at `:1437`); Z4's `isConstructor` is unmoved; G3's `:2330-2331` is `:2351-2352`; D4's `:1898` is `:1919`.
- `runtimeSystem/Naming.java`: Z4's lines move +48 by N's table (`refusedInstance`'s `:1357` is `:1405`; `:1397-1453` is `:1445-1501`). `scala_src/typechecker/CoercionOracle.scala`: Z4's `:275-283` is `:276-284`. `scala_src/typechecker/TypeWellFormedChecker.scala`: N's `:233-234` is `:234-235`. `runtimeSystem/MethodInstantiater.java`: N's `:227` is `:239`. `scala_src/typechecker/IndexBuilder.scala`: D4's lines move -2 (`:511-522` is `:509-520`); G3's are unmoved. `scala_src/typechecker/ExportChecker.scala`: G3's `:1016-1058` is `:1241-1283`.
- `Specification/appendices/changes.tex`: D4's entry, `:7542-7631`, is `:7696-7785`; V's `:5129-5370` is `:5283-5524`; C6's `:3179-3183` is `:3333-3337`; A3's `:6807-6809` is `:6961-6963`; the size conditions' Effect that Z4 cites, `:7426-7435`, is `:7580-7589`, its text corrected (below).
- `Specification/basic/trait-parameters.tex`: Z4's citations move +22 by D4's text (`:395`, `:398`, `:409`, `:414` are `:417`, `:420`, `:431`, `:436`). `Specification/basic/overloading.tex`: C6's `:298-315` is `:306-323` and W4's `:222-242` is `:230-250`.
- `compiler/OverloadSet.java`: K3's citations below `:1504` move +38 or +39 by C6's hunks (`:1531` is `:1570`).
- No rung's own lines move in any other file: J's test, K3's `VarCodeGen.java` and `BaseTask.java`, C6's `OverloadSet.java` and `OverloadRewriteVisitor.java`, W4's `Constructor.java` and `OverloadedFunction.java`, G3's `NodeUtil.java`, A3's `TypeDisambiguator.java` stand at their branches' lines.

## The tests on the merged tree

On `7263291eb8` (the last rung's commit; the code did not change after it), built by `ant compileAll` ('BUILD SUCCESSFUL', 'Caches /home/user/fortress/default_repository/caches started again, empty', the same for `caches-one`), then the library order (each of the five compiles rc=0, the five jars in the bytecode cache).

- The walk tests of the batch, in one `harness-one.sh` call: the 37 programs of `ProjectFortress/tests/` that the rungs added or changed, or whose `.test` they changed, each of the 15 `.test` files named beside its `.fss`: 'OK (37 tests)'.
- The compiled tests of `compiler_tests`, one `ONE_JVM=1 junit.sh` call, each link step before its run test: `AbstractFieldUndefinedLink`, `XXXAbstractFieldUndefined`, `CrossComponentDispatchDottedApi`, `CrossComponentDispatchGenericReachLink`, `CrossComponentDispatchGenericReach`, `ExplicitGetterOfField`, `GenericOperatorSlashLink`, `XXXGenericOperatorSlash`, `IntPowerNegativeExponentRun`, `OverloadedMethodTupleParameterCompiled`, `SizeConditionsCompiled`, `VarargsExpansionMeetThird`, `XXX9c`, `XXXExportTraitWhereClause`, `XXXOverrideAnyBesideTwoParamsCompiled`, `XXXSetterTypeNotGetterType` and the four `XXXSizeCondition…RefusedCompiled`: 'OK (28 tests)'.
- The compiled tests of `one_library_tests`, one call with `FORTRESS_LIBRARY=one`, `OneLibraryComponents.test` first, then `ComparisonTest1OneLibrary`, `OprParamImportedInstance`, `OprParamImportedOwnOperator`, `XXXOprParamImportedOneOperatorTwice` and `XXXOneLibraryFillNumeral`: 'OK (22 tests)'.
- The run that rung Z4's skeptic left for the gather, on R-1592: a method's size parameter named as a size variable of its trait's `where` clause, `m[\nat q\]` in `trait AnyW comprises { W[\q\] } where [\nat q\]`, is still accepted on both paths, where a type variable so named is refused, 'Type E is already declared.', and a method's parameter named as its trait's own static parameter is refused under walk. So R-1592 is narrowed to that case and stays open (below).
- J's case is a unit class of the misc track, not run here: the gate's `testFast` runs it on this code. No whole suite and no whole track was run, and neither the count nor the distance stage: the gate runs each on this tree.

## The demos and the specification

- The team demos, on the merged tree after its build, by the driver of `compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", unchanged, under walk one at a time, from the tree's root: 'demos: 52 run, 52 reached their end', each 'rc=0 clean' (`Generator2Demo` reached its end on this run too, R-986). The gather ran them since V, N, G3, D4, W4, I2 and A3 edit walk, the name binding that walk runs or the interpreter's library, W4 respells 19 of the demos, and no stage of the gate runs them.
- The specification, built once on `main`'s text after `c870dfca0c`, the last commit that edits `Specification/` (rung I2's): `cd Specification/fortress && ./ant genSource && ./ant tex`, each 'BUILD SUCCESSFUL'; the log's count of undefined references, multiply defined labels and undefined control sequences 0. Its PDF is copied to `tmp/gather/fortress-batch-42d.pdf` for the commit stage, and the build's files removed (`git clean -fXq -- Specification`).

## Rows opened

Each row's section of the ledger, its placeholder, its rung, its claim in short and its home, a clause of `PLAN.md`'s phase 4 on the line named:

| Row | Placeholder | Section | Claim, in short | Home |
|---|---|---|---|---|
| R-1629 | NEW-V-1 | 3 | A component's own function named as an imported variable is accepted on both paths; compiled its call dies | the checker's line |
| R-1630 | NEW-Z4-1 | 12 | The class loader renames a field read after a static parameter of the code around it | the code generator's line |
| R-1631 | NEW-Z4-2 | 12 | The class loader makes an instance at a size that it leaves uncomputed | the code generator's line |
| R-1632 | NEW-Z4-3 | 12 | A written reference to an overloaded name accepted where only a declaration whose size condition fails fits | the checker's line |
| R-1633 | NEW-Z4-4 | 12 | A coercion that writes its object's type refused where the object's clause constrains a type parameter | the checker's line |
| R-1634 | NEW-Z4-5 | 12 | A written reference to a generic trait's functional method refused as a value | the checker's line |
| R-1635 | NEW-C6-1 | 12 | A compiled call whose chosen declaration is plain never runs another component's more specific generic one | the code generator's line |
| R-1636 | NEW-C6-2 | 12 | A generic operator whose name holds a slash kills its caller's class load | the code generator's line |
| R-1637 | NEW-K3-1 | 12 | A mutable local of arrow type dies when read after an assignment of a function of a strict subtype | the code generator's line |
| R-1638 | NEW-G3-1 | 5 | The specification gives an implicit setter to a `settable` field alone, both paths to a `var` field and a `:=` field too | the specification's line |
| R-1639 | NEW-G3-2 | 5 | An explicit getter of another type than its field's accepted on both paths | the checker's line |
| R-1640 | NEW-G3-3 | 5 | A trait's field named without `self` accepted on both paths, dying where it is read | the checker's line |
| R-1641 | NEW-G3-4 | 5 | An object that leaves an inherited abstract field undefined accepted by the compiled checker | the checker's line |
| R-1642 | NEW-D4-1 | 4 | Walk holds an instantiated type's `opr`-parameter method to the rules at the instance's operator only where a call runs it | walk's line |
| R-1643 | NEW-D4-2 | 5 | Neither path judges an importer's instance of an imported `opr`-parameterised trait with the importer's own operators | the checker's line |
| R-1644 | NEW-D4-3 | 4 | Walk refuses a valid program whose operator is named like an `opr` parameter of its trait | walk's line |
| R-1645 | NEW-D4-4 | 12 | The code generator crashes on a call of the operator that an importer's instance passes | the code generator's line |
| R-1646 | NEW-W4-1 | 4 | The stand-in's check read a method that leaves out a parameter type at `Any` | closed by W4 (below) |
| R-1647 | NEW-W4-2 | 4 | Walk does not read a nullary dotted method beside one whose lone parameter is `Any` | walk's line |
| R-1648 | NEW-W4-3 | 4 | The same at top level | walk's line |
| R-1649 | NEW-W4-4 | 10 | `Map` compares its keys by `CMP` and `<` though `Key` is unbounded | "Off the path, parked", the fork below |
| R-1650 | NEW-W4-5 | 4 | Walk's `override` of one parameter `Any` overrides no inherited method of another number of parameters | walk's line |
| R-1651 | NEW-W4-6 | 4 | A dotted varargs method of two plain parameters beside a lone `Any` read by the Subtype Rule on neither path | walk's line, the checker's half with it |
| R-1652 | NEW-W4-7 | 12 | The code generator dies on such an `override`, which the checker accepts | the code generator's line |
| R-1653 | NEW-I2-1 | 9 | `tests/ArrayFactoryNumberTypes.fss:40` is ill-typed under the static rules | the test edits' line |
| R-1654 | NEW-I2-2 | 7 | `CMP` of an integer with a `QQ` second refused where the `QQ` first is taken | the library's line |
| R-1655 | NEW-I2-3 | 2 | A numeral at the `fill` of an array whose element type is not its default refused as an ambiguous coercion | the checker's line |
| R-1656 | NEW-A3-1 | 3 | The export check ignores the `where` clause of a method of an exported trait | the checker's line |
| R-1657 | NEW-A3-2 | 3 | The export check ignores the `where` clause of an entry of an extends clause | the checker's line |
| R-1658 | NEW-A3-3 | 2 | A component's untyped parameter beside an array-typed one refused though the api types it | the checker's line |
| R-1659 | NEW-A3-4 | 3 | A component's own trait refused where an on-demand import offers its name | the checker's line |

J opens none, and N none. R-1638, which G3's records filed `CONTESTED` as a fork, is `NEGATIVE-VERIFIED`, a gap of the specification's text (the items below); each other row keeps its writer's claim and status.

## Rows rewritten or noted

- R-363, R-914 (V): rewritten from V's record, R-914 to the three new methods and the compiled path.
- R-1492, R-1306, R-537 (C6): the first two's notes written first as C6's section gives them, then closed; R-537 rewritten to its next obstacle, its set's name.
- R-1478, R-1533 (K3): rewritten to K3's sites.
- R-1001 (G3): a note, `setterTest`'s compiled half.
- R-342 (D4): rewritten with its cause, walk's load check comparing two operators' fixities by identity, so that it refuses a pair only on the run that analyses the component; merged with `main`'s line of 2026-12-22 from the disk-caches review, whose reproducer it keeps. R-1520 and R-1571 rewritten from D4's record.
- R-1331, R-1514 (W4): notes.
- R-1444 (I2): rewritten, since it now holds for the 8- and 16-bit types too; R-453 and R-1307 noted.
- R-1069 (J): rewritten with its measured condition, then closed.
- R-1592 (the gather): rewritten to its remaining case, by the run above.

## Rows closed

In `abd7cccaf9`, each by its rung's commit on `main` and its test, run on the merged tree above:

- V (`802b5fccb0`): R-1600, `tests/AnyNativesIntrinsicWalk.fss`; R-1559, `one_library_tests/ComparisonTest1OneLibrary.test`; R-1561, `tests/ComparisonSqcapWalk.fss`.
- Z4 (`4376d876e5`): R-1584 and R-1585, `compiler_tests/SizeConditionsCompiled.test`; R-1586, `compiler_tests/XXXSizeConditionWrittenCallRefusedCompiled.test`; R-1595, `compiler_tests/IntPowerNegativeExponentRun.test`.
- C6 (`5de6ed842d`): R-1492, `tests/CrossComponentDispatchWalk.fss`; R-1306, `compiler_tests/CrossComponentDispatchGenericReach.test`.
- G3 (`b335c9cf22`): R-1516, `tests/DottedAndFunctionalOneNameRefused.test` (with `XXX9c` in its note); R-1589, `tests/HiddenFieldBesideFunctionalMethod.fss`.
- D4 (`54a7b190cb`, which holds the skeptic's commits too): R-1596, `tests/OprParamNoInstanceOverloadRefused.fss`; R-1597, `tests/OprParamTraitImportedWalk.fss`; R-1598, `one_library_tests/OprParamImportedInstance.test`; R-1599, `one_library_tests/OprParamImportedOwnOperator.test`.
- W4 (`124078e484`): R-1578, `tests/MapMemberPairKey.fss`; R-1577, `tests/ReturnRuleDottedAnyBesideTwoParamsRefused.test`; R-1567, the same test, with `tests/NullaryBesideLoneParameterRefused.test` in its note; R-1646, `tests/MethodTypesFromImplementedWalk.fss`.
- I2 (`c870dfca0c`): R-1565, `tests/SmallIntegerTypes.fss`.
- A3 (`d71d781371`): R-1590 and R-1591, `tests/ExportTypeAliasDiffers.test`; R-1593, `compiler_tests/XXXExportTraitWhereClause.test`.
- J (`7263291eb8`): R-1069, test `none` with the note that names the unit case, as J's skeptic's record gives it.
- N and K3 close none. **R-1592 is not closed**, though A3's record and `CLIMB-BATCH-42.md` list it as closed by A3: the run that Z4's skeptic asked for shows one case still accepted.

`ledger.py landing-check e95e207f4ea1e6923dbc7c0d65a7affca9d1c1dd` printed no finding after the closes, and again before this record's commit.

## FACTS entries

- V: F-600 added (the 57 names of a `Char`'s categories and directionalities) and F-601 (`String`'s last-occurrence methods and `indexOf`); F-567 rewritten, the team's `ComparisonTest1` running on both paths.
- N: F-602 added (the integer types' ranges one table, `Naming.integerRange`); F-140 rewritten where it names them.
- Z4: F-140 and F-547 rewritten in Z4's record's words. `CLIMB-BATCH-42.md` also names F-579, which FACTS no longer holds, so nothing was owed there.
- C6: F-603 added (a caller's set with a generic member) and F-604 (the second check of a loose juxtaposition); F-444 rewritten, its limit narrower.
- K3: F-605 added (the template parameters and the transaction's answer, each in one place); F-575, F-117 and F-561 rewritten.
- G3: F-606 added (the one predicate for a field's accessors); F-580, F-563 and F-442 rewritten.
- D4: F-607 added (the `opr`-parameter method under walk, and the imported trait); F-573 and F-269 rewritten.
- W4: F-608 added (the maps' one `member`); F-435, F-483 and F-564 rewritten.
- I2: F-609 added (the 8- and 16-bit types into `RR64`) and F-610 (the carried shift, averages, bounds and pairs); F-131, F-571, F-138, F-229, F-168, F-172, F-324, F-151, F-264, F-510 and F-599 rewritten.
- A3: F-611 added (a static parameter named as a type of its reach) and F-612 (the exported header's `where` clause); F-549 and F-550 rewritten. F-611 takes R-1592's rest among its limits, in this record's commit.
- J: F-613 added (a join on the compiled task pool).

Each states the landed form, a skeptic's or the judge's where one replaced the worker's, and points to the section that holds it.

The citations that the batch's hunks moved (step 7, each entry read against `git diff -U0 e95e207f4e HEAD -- FILE` for the files it cites, each re-mapped line checked to hold the same text, each by `record.py set` in this record's commit): F-119, F-264, F-314, F-333, F-349, F-354, F-356, F-373, F-408, F-433, F-437, F-451, F-456, F-479, F-482, F-483, F-484, F-490, F-492, F-502, F-503, F-510, F-512, F-513, F-523, F-547, F-556, F-557, F-558, F-561, F-562, F-563, F-564, F-567, F-569, F-572, F-574, F-577, F-580, F-582, F-593, F-595, F-600. Left as it is: F-519, whose lines are those of the code of `8d7128af67`, as it says.

## The corrections owed, made by the gather

- Rung Z4's three sentences made false (its `REPORT.md`, section 9; its skeptic's `leftForGather`), in `4376d876e5`: the Effect of the size conditions' entry in `Specification/appendices/changes.tex`, which now says where the checker decides a condition at a constructor's call and at a reference, names the reference to an overloaded name (row~1632) and the loader's instance at an uncomputed size (row~1631) as departures, and no longer names rows 1584 to 1586 (checked against `scala_src/typechecker/impls/Functionals.scala`, `unmetCondition` and `instantiatedReference`, and `runtimeSystem/Naming.java`, `refusedInstance`).
- Rung D4's four placeholders in its Appendix I entry, "The reach of the rule for an operator parameter's method", take the rows' numbers (row~1642 to row~1645), in `54a7b190cb`.
- Rung C6's leftover: `explorations/compile-ladder/plan-42/probes/c6-mechanism/run-probes.sh:14` and `:17` name the renamed test `CrossComponentDispatchGenericReach`, in `5de6ed842d`.
- Rung I2's sentences: those that state the present were corrected by its skeptic (`df9dae16cd`), I2.worker.2's list among them; the counts that remain in the dated Change parts of Appendix I describe an earlier revision and stay.
- Rung G3's: F-442's renamed test, F-580 and F-563, in `b335c9cf22`; the skill's sentence is below.
- Rung K3's: F-561's line, read on the merged tree, F-575 and F-117, R-1478 and R-1533, in `c3ba57df3a`.
- The distance stage's anchors: `python3 explorations/coordinator/tools/distance/shadow-patch.py ProjectFortress/src/com/sun/fortress <scratch>` on the merged tree exits 0, so C6's and K3's edits of `CodeGen.java` leave each anchor matching once.
- V, N, W4, A3 and J list no sentence of the specification made false.

## Each skeptic's fixes and contested rulings

- V (approved): `248b2dd2c2`, a correction: the string methods' cases moved from `tests/StringTests.fss`, which no library compiles, into `tests/StringPieces.fss`, the team's file again as it stood; `488630f25b`, a trim: `backto` and `before` read `lastIndexOf`; `b69c1ea44f`, a correction: an own function named as an imported variable, recorded by an expected failure and R-1629; `be03293baf`, a defect: `String.indexOf` raised `EmptyReduction` on a rope at a character past U+FFFF, now the flat form's answer; `b13e6513a5`, a correction of the record.
- I2 (approved after a ruling): `80eeaba81f`, a defect: `MINNUMMAX` and `MINMAXNUM` misplaced a signed zero; `9724318cba`, a defect: `floorAverage` and `ceilingAverage` had bodies in `Integral` alone, whose `self` takes no coercion, so a call over two integer types was refused or ran at another type; each of the nine types now declares the two; contested, upheld by the judge (P-47's device; P-74); `e38bd60860`, a trim of two comment lines; `df9dae16cd`, a correction: the specification's sentences made false by this rung or rung I; `b44fc89d5b`, a correction: R-1654; `80c83c31d0`, a correction of the record; `a392ef47d1`, a correction: R-1444's line, R-1307's note and R-1655.
- N (approved): `55379ae75b`, a correction: two places that still hold an integer type's range, `FIntLiteral.make` and `TypeWellFormedChecker`'s written bounds; the finding on the dead class `IntLiteral`; the test cover and the timing stated as they were.
- Z4 (approved): `2f316ee46a`, a defect: a constructor told by the name that the call writes, so that an imported object's call kept its refusal and a function that shares an object's name lost its own; `fd58be1107`, a defect: a reference whose static arguments the arrow type fixes decided nothing; `72bbad6b1c`, a defect: a constructor's reference passed as a value decided nothing; `f4b84fe661` and `60a364e973`, trims; `7438c3157d` and `e527b63c54`, corrections of the record, with R-1633 and R-1634.
- K3 (approved): `e2197b24aa`, a defect: `FortressTaskRunnerGroup`'s name written as text three times, now read from the naming table; `b2303c3df4` and `9cf22e99ce`, corrections of the record.
- C6 (approved): `bde65945e8`, a defect: four shapes of a set with one generic member died where the base ran the generic (a size parameter, one tuple parameter, a number of parameters that no other member has, an api's plain declaration that its component meets by a generic one alone); `70ff1543d0`, a defect: a plain declaration compared with the generic's instance at the call and not its declared domain; `0f4f7d1ce9`, a defect: a set's name wrote each dot of a member's name as a low line, so two sets could share one name; `128e2c920b`, a trim; `504de275d8` and `b4c62b3186`, corrections of the record, with R-1635 and R-1636.
- D4 (approved): `ba8581b483`, a defect: an object instantiated by its constructor taken as instantiated nowhere; `39b278df0c`, a defect: an api's own operator left out of the importer's sets by its name; `fad2bc09bc`, a defect: abstract operators not read by the new check; `b05a9d4ab8`, a defect: a functional method's class chosen a second time, 'Missing type T' at load on a valid program; `d7c8c2fce7` and `27b723d910`, corrections: the Appendix I entry's departures, R-342's cause, R-1644 and R-1645.
- W4 (approved): `2a2caa7d9d`, a defect: the checker refused valid sets whose meet a third method declares at another length; `85e625dc40`, a trim; `5cf8d7520e` and `7761417e8e`, corrections: tests for three measured gaps and for the Meet Rule's refusal across lengths; `02ca28f03d` and `2e0d0b16c6`, corrections of the record, with R-1650, R-1651 and R-1652.
- G3 (approved): `ea3f608116`, a defect: the index wrote a field's implicit getter and setter over an explicit one of its name, so that step 2's predicate hid an explicit setter that the base refused; `083316c0d6`, a correction of the record, and three older defects recorded, R-1639, R-1640 and R-1641.
- A3 (approved): `02942e20e2`, a trim of the alias scan, 25 lines in and 62 out; `fb9cfff878`, a defect: the scan ended an alias at the first line break outside its brackets and read past a semicolon and the unit's `end`; `95bfc4937d`, a defect: the reach's refusal counted on-demand imports, the library's included, and so refused valid programs; `3f2bfa6207`, a correction of the record, with R-1659.
- J (approved): `ba42d306f8`, corrections of the record: the condition under which the case timed out, the close command, the hand-over's claim on what blocks a worker.

## Files missing

None: each branch holds its rung's `REPORT.md`, `record.md` and `SKEPTIC.md` (`git cat-file -e`). Rung I2 has a `JUDGE.md` and a `decision-record.md`, and rung D4 a `decision-record.md`, all landed.

## The rungs that did not land

None: all eleven were approved and landed.

## Points to report

All reversible; none holds the push (each `holdsPush` false, `cannotBeUndone` false), and no step against a decision on record was taken.

The reserved points that a landed rung reached and that change what a program does or accepts, each landed with its default, as landed (the landing's one line); none is consequential, and no line of microGPT's three programs is reached:

- **V.reserved.1.** An object's debug form takes `an` before a type name that starts with a capital `A`, `E`, `I` or `O`: `an Apple: Apple`, where the base printed `a Apple: Apple` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:43-44`; `compile-ladder/rung-library-comparison-test-both-paths/SKEPTIC.md:61`). The team's `ComparisonTest1` asserts the new form since its respelling. Default: as landed.
- **V.reserved.2.** A program's own top-level `opr SQCAP(a: Comparison, b: ()->Comparison)`, which compiled on the base, is refused compiled, 'There are multiple declarations of SQCAP with the same parameter type', as the rules ask, now that the api declares the lazy meet; walk runs it (`Library/FortressLibrary.fsi:110`; `SKEPTIC.md:64`). No program in the tree declares one. Default: as landed.
- **V.reserved.3.** A local or a parameter named as one of the 57 character names is refused on both paths, 'Variable characterControl is already declared.'; a component's own function of such a name runs under walk and dies compiled (R-1629, `ProjectFortress/tests/XXXFunctionNamedAsImportedVariableWalk.fss`); and `indexOf` on a string that is not flat answers the first index, where walk answered the one that a task found first (`Library/FortressLibrary.fss:5005`; `SKEPTIC.md:65-67`). Default: as landed.
- **Z4.reserved.1.** A reference with an open size condition, its static arguments written or fixed by the receiving arrow type, as `h2[\nat m\]() = app(g[\m\])` with no clause stating the condition, is refused by the compiled checker where walk runs it, by review-queue item 682's default for an open condition at a call (`compile-ladder/rung-sizes-coercion-written-loader/REPORT.md`, section 5; its `SKEPTIC.md`, F4). No library declaration has a size condition. Default: as landed.
- **C6.reserved.1.** R-537's sets of two or more generic members fail with another error, `NoClassDefFoundError` on the set's name, in place of 'Unable to read serialized data ... Intersection' (`ProjectFortress/compiler_tests/XXXOverloadTwoGenericBare.test:1-3`). Default: as landed.
- **G3.reserved.1.** An object's field initialized by `:=`, hidden or not, has a setter in the compiled checker, as under walk: the checker now accepts the team's `player.thisWon += 18` of `tests/setterTest.fss` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/IndexBuilder.scala:416-417`). Default: as landed.
- **G3.reserved.2.** The compiled checker reads a field that has an explicit getter or setter by that one, where the index had put the field's implicit one over it (`IndexBuilder.scala:360-362`, `:398-400`, `:415-417`; `ProjectFortress/compiler_tests/ExplicitGetterOfField`, `XXXSetterTypeNotGetterType`). Default: as landed.
- **W4.reserved.1.** Walk refuses at load, 'fails the Meet Rule', a valid set that it loaded on the base, where only a varargs method's expansion declares the meet across two lengths: `m(x: Any)` in `A`, `m(a: ZZ32, b: ZZ32)` in `B` and `m(xs: ZZ32...)` in `C` extending both; the checker accepts it (R-1514, its note; `compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md`, section 2). No library, test or demo declares one. Default: as landed.
- **I2.reserved.1.** A call that the four new coercions make ambiguous: a program's `f(x: ZZ64)` beside `f(x: RR64)` at a `ZZ16` is 'Ambiguous coercion' on both paths; compiled, a generic call of a `ZZ16` with `3000000000` or `1.5` leaves the value unconverted (R-1444). None in the library or in its track (`compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, section 4, point 1). Default: as landed.
- **I2.reserved.2.** A result that changes since an 8- or 16-bit value reaches `RR64`'s operator: `a + 1.5` for a `ZZ16` is the `RR64` 4.5, where it was the `QQ` 9/2; `a = r` for equal values is `true`, where it was `false`, and compiled `a =/= r` stays `true` (R-1307) (the same section, point 2). Default: as landed.
- **I2.reserved.3.** `array1` and `array2` at `ZZ8`, `ZZ16`, `NN8` and `NN16` give a vector and a matrix, where they gave a plain array: `array1[\ZZ8,2\]()` (`Library/FortressLibrary.fss:3061-3064`; the same section, point 3). Default: as landed.
- **I2.reserved.4.** The carried names are reserved: a program's own local `floorAverage` or `ZZ32_MAX` is refused, 'Variable floorAverage is already declared.'; a component's own top-level `ZZ32_MAX` still stands under walk (the same section, point 4). No test, demo or model program declares one. Default: as landed.
- **A3.reserved.1.** The team's `ProjectFortress/tests/XXXtypeParamShadowing.fss:15-16` is refused at load, 'Type T is already declared.', where the base ran it to its end; an expected failure, it stays green. No library declaration is reached. Default: as landed.

The reserved points that none reached or that change nothing: N's (no numeral at a bound read otherwise); K3's (the byte oracle 'jars differing 0'; its program shows that the two casts differ, a finding of the base, R-1637, no change); C6's first, second and fourth (no call of either library, a team test or a demo takes a caller's template; no class of the oracle's corpus differs; no library declaration refused); D4's two (no library declaration or team test refused; no program of the tracks imported such an api); W4's demos (52 of 52 on its branch); G3's library refusal beyond `XXX9c`'s two errors, which its section asked; Z4's library refusal (none); J's (none).

The other points that each rung reached, by its lists (the rung's `REPORT.md`, "Points to report", and its `SKEPTIC.md`):

- **V.** Each test red on the base and green on each path (`REPORT.md`, section 2); each declaration as made, the four isolate directionalities the revival's addition (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:1110-1113`) and `indexOf`'s first index a step beyond item 669's carry; four lines of a team test changed beyond P-38's list, `ProjectFortress/one_library_tests/ComparisonTest1.fss:33-36`, `a LessThan: LessThan` and its kin in place of the bare names; the count and the distance equal to the last gate's; the drift check's places; 115 open rows cite the five files, R-363 and R-914 rewritten; no sentence of the specification made false; test paths beyond the section's list, `tests/StringPieces.fss` and `tests/XXXFunctionNamedAsImportedVariableWalk`.
- **I2.** Each test red on the base and green on each path, the team's `AverageTest` on the one library; each declaration as made, and the averages on each type (`Library/FortressLibrary.fsi:582-583`, `:671-672`, `:764-765`, `:852-853`; `FortressBuiltin.fsi:160-161`, `:236-237`, `:309-310`, `:382-383`, `:455-456`); the specification's sentences, before and after (`REPORT.md`, section 11; `decision-record.md`, section 2); the count and the distance '#total 0', no ambiguity made; the checker's timing, base 452 s and change 591 s real, 267 s and 296 s user, not run again after the skeptic's fixes; the drift check's places; paths beyond the section's list (`Specification/basic/expressions/literals.tex`, `tests/XXXRationalCmpIntegerFirst.fss`, `one_library_tests/XXXOneLibraryFillNumeral`).
- **N.** The table as made (`runtimeSystem/Naming.java:1323-1368`), three copies deleted, 77 lines added and 69 removed; `testQuick`, `testOneLibrary`, `testSystem` green and the demos 52 of 52 on its branch; the count and the distance equal; the timing (worker 4m44.486s base, 4m56.723s change; skeptic 4m48.445s, 5m45.568s); the drift check's places (the items below); five open rows that cite the edited files.
- **Z4.** Each test red and green; each change as made, the display's copy deleted (`nodes_util/ErrorMsgMaker.java:231-236`); the count and the distance equal; the timing (worker 9m32s base, 8m12s change; skeptic 5m36s, 6m07s); no declaration of a library or team test refused; R-1585 built as the specification and item 682's landed default read a constructor call, not as the section's steps 1 and 3 word it (the form item below); a path outside the section's files, `scala_src/typechecker/TypeWellFormedChecker.scala`.
- **K3.** The function as made (`CodeGen.templateOverFreeTypes`, 35 lines added and 37 removed), the names read from the table and the one answer on a transaction; the cast's step stopped at the program that shows the two casts differ (R-1637); the byte oracle, twice, 'TOTAL jars 339, entries 34740, classes 27257, jars differing 0', 'FLIPS 52, caught 52'; the count and the distance equal; the drift check's places; no sentence of the skill made false.
- **C6.** Each test red compiled on the base and green on each library, beside walk's output; each site of the probe's tables; the byte oracle on the final tree 'jars differing 0', 'FLIPS 52, caught 52'; no library, team test or demo call takes a template; the timing (worker 3m40.0s base, 4m09.6s change), not timed after the skeptic's change of `STypesUtil.scala`; site D2 widened and the set's name parted by a character no name holds, both departures from the section's table; 84 open rows cite the edited files, two close; tests beyond the section's list.
- **D4.** Each test red and green on each path; walk's new check (`BuildEnvironments.checkOprParameterMethodsUninstantiated`, `:1197` on `main`) and the load check's pair rules that it calls; the specification's text, before and after (`Specification/basic/trait-parameters.tex:297-318`, `basic/overloading.tex:99-106`, Appendix I's entry at `changes.tex:7696`); `testSpecData` 130 and `testSystem` 1,110 tests with no failure on the final code; the count and the distance equal, no stage after the skeptic's fixes; no library declaration or team test refused; paths beyond the section's files (`TopLevelEnv.java`, `interpreter/Driver.java`, `nodes_util/TypeInstances.java`, `ExprDisambiguator.scala`, `FTraitOrObjectOrGeneric.java`).
- **W4.** Each test red and green; the removed `member` and each caller respelled, for the curator's sight: the team's api (`Library/Map.fsi`, `IntMap.fsi`, `PrefixMap.fsi`), one live line of a team test (`tests/MapTest.fss:63`), one commented line (`tests/WordCountSmall.fss:25`) and 19 demos; each widening of the reading (`OverloadedFunction.java:1366`, `Constructor.java:830`, `OverloadingChecker.scala:1104` on `main`); `Library/Map.fss` is not accepted by `FORTRESS_LIBRARY=one fortress typecheck` after the repair, the api's refused pair having hidden 14 errors of the component (R-1649, the fork below); the suites green; the count and the distance 0; the timing (574 s base, 512 s change); no declaration beyond the maps' refused.
- **G3.** Each test red and green; the predicate as made (`NodeUtil.declaresGetter`, `declaresSetter`, `nodes_util/NodeUtil.java:702-720`) and each reader; a team test's pinned list changed, `ProjectFortress/compiler_tests/XXX9c.test` from 36 errors to 38, two lines at `Compiled9.c.fss:77:8-19`; the suites that a change of name binding asks, green; the count and the distance equal; the timing (worker 190.1 s and 565.2 s real at unlike loads, 261.4 s and 279.0 s user; skeptic 3m49.4s, 4m4.2s); the drift check's places; the rename of a test that F-442 cites.
- **A3.** Each test red and green; each change as made and its words; the count and the distance equal, no stage after the skeptic's fixes; the timing (516.7 s base, 568.4 s change; skeptic 175 s, 194 s); no library declaration reached; the drift check's places; files that the section's list did not name (`BuildEnvironments.java`, shared with D4, and `TypeAliasExpander.java`).
- **J.** The probe that shows the schedule: the case timed out 7 of 7 on the base and passes 7 of 7 repaired; the repair (`compiler/runtimeValues/ArrayStoreJUTest.java:219-221`), its assertions unchanged; no place of the drift check; one file edited, a unit test.

## Items for the curator, and where each is in `PLAN.md`

Each item was tested as the brief's "Points to report" asks, against POSITIONS, FACTS, its row, the batch workflow's manual, the batch record's forks, the review queue, the team's text and the library. One survives as a question for him, the fork on `Map`'s keys, filed under "Off the path, parked", in the new list "Climb batch 42d, listed for his review"; it holds no launch. Rung G3's fork is settled by P-26: the team gave a mutable field without modifiers its setter on 2008-08-18 (`3a97529083`, 'Fixed a bug recognizing settable fields without modifiers', and `56afbe7a16`, which add the `var` and `:=` fields to `tests/setterTest.fss`), later than the specification's text on the implicit setter, which came into the tree whole on 2009-11-06 (`0f49d86983`), before the decisions made since the 1.0 beta were added to it (`93f5018fd2`, 2009-11-11), so the text follows the code. Every other item is a settled fix put on the list for the next planning (phase 4's lines "Beside the steps", each a clause "Climb batch 42d's gather adds ..., from its rung X"), work done in a commit of this batch, or a question of form for the coordinator.

| Id(s) | Kind | Where |
|---|---|---|
| W4.worker.1, W4.skeptic.1 | fork | "Off the path, parked", "Climb batch 42d, listed for his review": "Fork, W4.worker.1 and W4.skeptic.1 of climb batch 42d's rung W4 (R-1649)", how the library's `Map` orders its keys; no default on record; `Key` stays unbounded as landed |
| G3.worker.1, G3.skeptic.1 | settled fix | settled by P-26 (above); phase 4, the specification's line, from rung G3: R-1638, the text on the implicit setter |
| V.worker.1, V.skeptic.1 | settled fix | "Climb batch 42's content, and the list for the next planning", "Strings by code points", from rung V: R-914's three new methods, with R-912, in item 689's rung |
| V.skeptic.2 | settled fix | phase 4, the checker's line, from rung V: R-1629 |
| V.worker.2, V.skeptic.3 | form | left for the coordinator (below) |
| I2.worker.1, I2.skeptic.2 | settled fix | phase 4, the library's line, from rung I2: one count function for a shift's count, settled by the consolidation rule |
| I2.worker.2 | settled fix | done in `c870dfca0c` (the skeptic's `df9dae16cd`) |
| I2.skeptic.1 | settled fix | phase 4, the checker's line, from rung I2: R-1444, settled by `Specification/basic/inference.tex`, the numeral's default at a tie |
| I2.skeptic.3 | settled fix | phase 4, the library's line, from rung I2: R-1654, `QQ`'s own `CMP`, settled by `Specification/basic-lib/numbers.tex` |
| I2.judge.1 | settled fix | the same clause: `DIVIDES`, `DIVREM` and `DIVMOD` declared on each integer type, settled by P-74 and P-47 |
| N.worker.1, N.skeptic.1 | settled fix | phase 4, the checker's line, from rung N: an integer numeral's default type decided once, P-204 |
| N.skeptic.3 | settled fix | the same clause: `TypeWellFormedChecker`'s written bounds read from the table |
| N.worker.2, N.skeptic.2 | settled fix | phase 4, the code generator's line, from rung N: `FZZ`'s four conversions read from the table |
| N.skeptic.4 | settled fix | phase 4, walk's line, from rung N: `FIntLiteral.make`'s constants, with R-387 |
| N.worker.3 | settled fix | held already: phase 4, "Fork N11 of climb batch 29, for the names batch's clean-up", and walk's clause of climb batch 42c's gather from its rung I |
| Z4.worker.1, Z4.skeptic.1 | form | left for the coordinator (below) |
| Z4.worker.2, Z4.skeptic.2 | settled fix | phase 4, the code generator's line, from rung Z4: the stamp's display by `Naming.showSizeOp` |
| Z4.worker.3, Z4.skeptic.3 | settled fix | the same clause: R-1631 |
| Z4.worker.5, Z4.skeptic.5 | settled fix | the same clause: R-1630 |
| Z4.worker.4, Z4.skeptic.4 | settled fix | phase 4, the checker's line, from rung Z4: the open condition's test written once |
| Z4.worker.6, Z4.skeptic.6 | settled fix | the same clause: R-1632 |
| Z4.skeptic.7 | settled fix | the same clause: R-1633 |
| Z4.skeptic.8 | settled fix | the same clause: R-1634 |
| K3.worker.1, K3.skeptic.1 | settled fix | phase 4, the code generator's line, from rung K3: R-1637, one cast after a cell's read |
| K3.worker.2, K3.skeptic.2 | settled fix | the same clause: the cast's name at one role, settled by F-561 |
| K3.skeptic.3 | settled fix | the same clause: the run-time class names still written as text |
| K3.worker.3 | settled fix | done in `c3ba57df3a` (the skeptic's `e2197b24aa`) |
| C6.worker.1, C6.skeptic.3 | settled fix | phase 4, the code generator's line, from rung C6: R-537's set's name, settled by fork X37 |
| C6.skeptic.1 | settled fix | the same clause: R-1635, settled by P-181 |
| C6.skeptic.2 | settled fix | the same clause: R-1636 |
| C6.worker.2 | settled fix | done in `5de6ed842d` |
| D4.worker.1, D4.skeptic.1 | settled fix | phase 4, walk's line, from rung D4: R-1642 |
| D4.skeptic.3 | settled fix | the same clause: R-1644 |
| D4.skeptic.5 | settled fix | the same clause: R-342, after R-1520 |
| D4.worker.2, D4.skeptic.2 | settled fix | phase 4, the checker's line, from rung D4: R-1643 |
| D4.skeptic.6 | settled fix | the same clause: `isOprParameterMethod` reading the index's class, a consolidation |
| D4.skeptic.4 | settled fix | phase 4, the code generator's line, from rung D4: R-1645 |
| W4.worker.2, W4.skeptic.2 | settled fix | phase 4, walk's line, from rung W4: R-1647 |
| W4.worker.3, W4.skeptic.3 | settled fix | the same clause: R-1648 |
| W4.skeptic.4 | settled fix | the same clause: R-1650 |
| W4.skeptic.5 | settled fix | the same clause: R-1651, the checker's half with it |
| W4.worker.4, W4.skeptic.7 | settled fix | phase 4, the checker's line, from rung W4: R-1331's case at one pair argument |
| W4.skeptic.6 | settled fix | phase 4, the code generator's line, from rung W4: R-1652 |
| G3.worker.2, G3.skeptic.2 | settled fix | phase 4, the checker's line, from rung G3: the unreachable copy of the accessors' modifier rule deleted |
| G3.worker.3, G3.skeptic.3 | settled fix | the same clause: the export check and the variance checker reading the one predicate |
| G3.worker.4, G3.skeptic.4 | settled fix | the same clause: `ProvidedMember.in` deleted |
| G3.skeptic.5, G3.skeptic.6, G3.skeptic.7 | settled fix | the same clause: R-1639, R-1640, R-1641 |
| A3.worker.1, A3.skeptic.1 | settled fix | phase 4, the checker's line, from rung A3: one place for a type's name in its reach |
| A3.worker.2, A3.skeptic.3 | settled fix | the same clause: R-1656, R-1657 |
| A3.worker.3, A3.skeptic.4 | settled fix | the same clause: R-1658 |
| A3.skeptic.2 | settled fix | the same clause: R-1659 |
| A3.worker.4, A3.skeptic.5 | form | left for the coordinator (below) |
| A3.worker.5, A3.skeptic.6 | form | left for the coordinator (below) |
| gather.1 | settled fix | phase 4, the checker's line, at the end of rung A3's clause: "With them R-1592's rest", settled by `Specification/basic/declarations.tex:427-431` and `:533` |
| gather.2, gather.3 | form | left for the coordinator (below) |
| V.reserved.1 to .3, Z4.reserved.1, C6.reserved.1, G3.reserved.1 and .2, W4.reserved.1, I2.reserved.1 to .4, A3.reserved.1 | reserved point | "Points to report", above, for the landing's one line each; none is consequential |

None was left without a home.

## Left for the coordinator

From `CLIMB-BATCH-42.md`, "After the landing", none of which this run does:

- `PLAN.md`: run 4's lines in their landed form, and the lines it moves to `PLAN-history.md`. Run 4 is the last, and the batch closes with it (P-207): "Next" opens in the form that the revival page's script reads, "No batch is planned yet; the next is ..., once the curator launches it.", and names what "Next." gives after run 4. The lines that name a closed row are listed below.
- The review queue: item 701 stays until the curator answers it; the rows that run 4 closed are cut from the items that name them, by the list below. Items whose carry or work this run built: 663, its `<<<` half, 664, 665 and 666 (I2); 668 and 669 (V); 21 and 281, R-1565's four edges (I2); 698, walk's half and the text (D4); 708 (V). Item 663's other half, the decline of the prelude's `<<` and `>>`, waits for the curator, and with it `Integer.test`.
- The post-batch review and the record-landing. K1's guard: K1 landed in run 2, so nothing is owed. No measurement: the commit stage's microGPT checks are correctness checks.
- `CLIMB-BATCH-42.md`, "Closed by run 4", lists R-1592 as closed by A3; it stays open, narrowed (above).

From its "For the record-landing workflow": `process-engineering/record-growth/rungs.csv` gains one row per landed rung, `batch 42d`, I2, N, A3 and K3 at phase 6 and V, Z4, C6, D4, W4, G3 and J at phase 4, counted from this record's landed commits. The FACTS entries that the list names were rewritten here (above).

POSITIONS, which no rung and no stage of the batch edits:

- P-188 (`explorations/coordinator/POSITIONS.md:90`) and P-189 (`:91`) say that the run of the team's `ComparisonTest1` stops at its `asExprString` asserts (R-1559) and at its `asDebugString` asserts (R-363). False since V: it compiles, links and runs on the one library on both paths, as written but for its four `asDebugString` asserts, respelled once to the article form (`ProjectFortress/one_library_tests/ComparisonTest1.fss:33-36`; gated compiled by `ComparisonTest1OneLibrary.test`). V's `record.md` gives the words for each (`git show wip/rung-library-comparison-test-both-paths:explorations/compile-ladder/rung-library-comparison-test-both-paths/record.md`, its last section).
- P-74 (`:106`) says of the 8- and 16-bit types' coercions into `RR64` "their four edges missing, R-1565". False since I2: the four are declared and R-1565 is closed (`tests/SmallIntegerTypes.fss`).

Step 7's list, `explorations/compile-ladder/gate/suite-compiled.tsv`:

- C6, D4, W4 and I2 add nine lines: `tests/Array3SliceAtNonzeroBase.fss` and `DispatchConvertedAgain.fss` (C6), the five `OprParam*` programs (D4), `ReturnRuleDottedAnyBesideTwoParamsRefused.fss` (W4) and `SmallIntegerNotIntoRR32Refused.fss` (I2).
- `tests/DottedMethodMeetOwnAnyBesideTwoParamsWalk.fss` (W4's skeptic's `leftForGather`) and `tests/MapMemberPairKey.fss` are not on it: the gate's candidate tool tries a new `.fss` of `tests/`, and the first's key is met by the checker's message, 'Invalid overloading of m in object O'; the second links `Map`, whose component the checker refuses (R-1649), after its import `QuickSort`, at which the link stops first (R-1660, the merged-diff review's correction). The gather added no line.
- `tests/setterTest.fss` joins it once R-1001's compiled half is fixed (R-1001's note, from G3).

The questions of form:

- V.worker.2, V.skeptic.3: the team's `ComparisonTest1` is gated only compiled, since the interpreter's suite reads `tests/` alone (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:902-975`); its walk run is a harness command in V's report. Whether walk's harness takes a `tests=` key that names a program of another folder.
- Z4.worker.1, Z4.skeptic.1: Z4's section, steps 1 and 3, asked a written constructor call's open condition refused, against item 682's landed default for a type's use and the specification's paragraph (`Specification/basic/trait-parameters.tex:420`, `:436`); the rung built the default (its `REPORT.md`, section 4).
- A3.worker.4, A3.skeptic.5: the team's `tests/XXXtypeParamShadowing.fss`, whose defect A3 repairs and which stays green (`:15-16`): promoted, it would hold R-1592's first case in a second file beside `tests/TypeAliasDeclaredTwiceRefused.fss`; merged, a team's file goes.
- A3.worker.5, A3.skeptic.6: A3's section says 'Overlaps by file: None' and its "Files." missed `BuildEnvironments.java`, shared with D4 at other declarations, and `compiler/TypeAliasExpander.java`.
- gather.2: I2's eight new `=` between the 8- and 16-bit types and `RR64` raise the mixed `=` that review-queue item 712 and `reviews/numerals-beside-typed-values-2026-12-22.md` count, from 74 of 109 to 82 of 117 (`Library/FortressLibrary.fsi`, `FortressBuiltin.fsi`).
- gather.3: `reviews/disk-caches-2026-12-22/REPORT.md:193` and `:298` say that walk's load check runs only when walk analyses the library. D4's skeptic showed that it runs at every load and compares two operators' fixities by identity, so it misses a pair on a tree read back from the cache (R-342, F-269).

New rows with no line on the list for the next planning: R-1649, which waits for the curator under "Off the path, parked". Every other row that this run opened and left open is named in a clause of phase 4's lines ("Rows opened", above).

Defects that a landed rung's `REPORT.md`, `SKEPTIC.md` or `JUDGE.md` gives as read in the code, with no run that shows them; no stage does them, and each owes the probe named:

- I2's `JUDGE.md`, "For the batch after": `DIVIDES`, `DIVREM` and `DIVMOD` have bodies in `Integral` alone (`Library/FortressLibrary.fsi:519-521`, `.fss:819-825`), so a call at two integer types is refused or runs at another type, as the averages' did. Probe owed: `z DIVREM w` for a `ZZ32` and a `ZZ64` and `2 DIVIDES w`, on both paths, in `tests/DivRemDivModWalk.fss`; on the library's line (I2.judge.1).
- I2's `REPORT.md:216`: `shiftCount32` and `countNN32` are one count rule written twice. No probe owed, a consolidation; on the library's line (I2.worker.1).
- C6's `SKEPTIC.md:76`: a forwarder (`CodeGen.forwardToMember`, `:10480` on `main`) reads the plain cover alone, so one at a declaration that a generic cover meets would name a method that the component lacks. Probe owed: a caller's set in which one member alone has its number of parameters, that member an api's plain declaration which its component meets by a generic one, called from another component.
- K3's `REPORT.md:230`: off the compiled pool, the base's `BaseTask.inATransaction()` threw `ClassCastException`; step 3 answers that no transaction runs there. Nothing owed: the cast is gone, and its skeptic found no compiled code that runs off the pool.
- A3's `REPORT.md:212`: two places decide a type's name in its reach, which answer alike. No probe owed, a consolidation; on the checker's line (A3.worker.1).

## Handover lines

Each rung's line from its `record.md`, its placeholders replaced by the rows' numbers:

- **V.** Rung V landed on `wip/rung-library-comparison-test-both-paths` at the head that carries this file: R-1600, R-1559 and R-1561 fixed test first, the team's `ComparisonTest1` running on the one library on both paths with its four `asDebugString` asserts respelled once (a team test changed, for the curator's sight), the 57 character names beside `Char` (four of them the revival's addition) and `String`'s `backto`, `before`, `lastIndexOf` and first-index `indexOf`; count and distance unchanged at 0; nothing joins step 7's list, whose `tests/StringPieces.fss` holds the string methods' cases; R-914 widened to the three new methods, its repair item 689's; R-1629 filed with its expected failure.
- **N.** Rung N (climb batch 42d): the nine integer types' values are one table, `Naming.integerRange` (`runtimeSystem/Naming`), which walk's `Numerals`, the checker's `NumeralConversion`, the desugarer's `CoercionDesugarer` and `sizeOutOfKind` read; the three copies deleted; no program's result changed (count and distance unchanged); for later batches, the default type of an integer numeral at five sites, `FZZ.numberAsZZ32` to `numberAsNN64`, the checker's written `ZZ32` bounds in `TypeWellFormedChecker`, and, with R-387, walk's `FIntLiteral.make`; walk's dead class `IntLiteral` waits for the names batch's clean-up (PLAN).
- **Z4.** Z4 (climb batch 42d) landed R-1584, R-1585, R-1586 and R-1595 on the checker and the class loader, and ErrorMsgMaker's size display as `Naming.showSizeOp`; R-1585 built as the specification's paragraph reads a constructor call (a use of its type, its open condition left to the instance), not as the section's steps worded it; five new rows, R-1630 (a field read renamed after a static parameter), R-1631 (an instance made at an uncomputed size), whose repair is in `Naming.refusedInstance` for the run after N, R-1632 (a written reference to an overloaded name accepted where only a declaration whose condition fails fits), and its skeptic's R-1633 (an object's coercion refused where the object's clause constrains a type parameter) and R-1634 (a written reference to a generic trait's functional method refused as a value). The skeptic's fixes: a constructor told by its overloading's unambiguous name, and the condition decided at a constructor's reference and at an inferred reference.
- **C6.** Climb batch 42d's C6 (`3c5b652e6c` with the skeptic's fixes to `128e2c920b` on `wip/rung-compiled-generic-call-reaches-plain`): a compiled call whose chosen declaration takes inferred static arguments dispatches over every visible plain declaration of its name that its arguments reach, through a caller's template named for its members; the template's identity is read once, from `OverloadSet`'s principal, by `CodeGen.genericTemplate`; R-1492 and R-1306 close; R-537 now fails at its set's name, a comma for two generic members; the byte oracle found no class differing (339 jars, 27,257 classes, its negative control 52 of 52).
- **K3.** Climb batch 42d's rung K3 landed on `wip/rung-compiled-template-rule-cell-names` (code `e2197b24aa`): one template-parameter rule for a closure's, a local function's and a task's class (`CodeGen.templateOverFreeTypes`); `BaseTask`, `FortressTaskRunnerGroup`, `Transaction` and `MutableFValue` named only through `NamingCzar`; whether a transaction runs answered once (`BaseTask.getCurrentTransaction`); a top-level variable's field at FIELD; two dead `printString`s deleted; the byte oracle 'jars differing 0' over 339 jars with the atomic programs, 52 of 52 flips caught; count and distance 0, as at the last gate; step 4 stopped: a mutable local of arrow type dies at its cast after an assignment where a top-level `var` runs (R-1637), for the batch after.
- **G3.** G3 landed on `wip/rung-names-one-body-accessors`: one predicate for a field's accessors (`NodeUtil.declaresGetter`, `declaresSetter`) read by the desugarer, the index and name binding; R-1589 (a hidden field declares no getter) and R-1516 (a one-body pair refused by the letter) fixed on both paths; `XXX9c.test` pins 38 errors; R-1638 filed CONTESTED for the curator's sight (the gather files it `NEGATIVE-VERIFIED`, settled by P-26); `ant testQuick`, `testOneLibrary` and `testSystem` green on `2cee421129`, the demos 52 of 52, the count stage total 0 and equal to the base's, the distance 0 (`DISTANCE SAME`), the checker's time a smoke pass with no second-pass gain; a note on R-1001 carries `setterTest`'s compiled half; the export check's and the variance checker's readings of a field's accessors, name binding's unreachable varargs refusal and `ProvidedMember.in` left for the batch after. Two launches worked the rung. The skeptic's fix `ea3f608116`: the index keeps an explicit getter or setter in place of a field's implicit one, without which a `:=` field's new setter hid an explicit setter of another type that the base refused; three rows of older defects beside it, R-1639 to R-1641, each with its `XXX` test.
- **D4.** D4 landed: walk refuses an `opr`-parameter method of a type its component instantiates nowhere beside the component's operators (R-1596); an importer of an api declaring an `opr`-parameterised trait loads under walk (R-1597) and is checked by the compiled checker, neither crashed on (R-1598) nor refused (R-1599); the rule's reach is in the revision form (Appendix I, "The reach of the rule for an operator parameter's method"); open after it: R-1642, R-1643, R-1644, R-1645, R-342 with its cause found, R-1520, and the compiled path's R-1569, R-1570, R-1571, R-1568, R-1572.
- **W4.** W4 landed the library's `Map` repair and the Subtype Rule across one and more dotted parameters on both paths (R-1578, R-1577, R-1567 and judge-gate.3, R-1646, close); walk's nullary pair (R-1647, waits for walk to know a getter and setter after the desugarer), walk's top-level nullary pair (R-1648), `Map`'s component under the checker (R-1649), an `override` across lengths under walk and in the code generator (R-1650, R-1652) and a varargs method of two plain parameters beside a lone `Any` (R-1651) are left, each a settled fix or a design for a later batch.
- **I2.** Rung I2 landed the four small integer types' coercions into RR64 with `=` both ways (R-1565), the prelude harvest's integer and float carries (`<<<` at nine types, the averages, the sixteen bounds, the floats' pairs), the four types' vector rows and the specification's sentences, with tests first; AverageTest runs on the one library under walk and compiled; the checker count and the distance stay 0; `Integer.test` waits for item 663's decline.
- **A3.** Climb batch 42d, rung A3 (type aliases and exports, third rung): an exported alias compared with the component's by its scanned text (R-1591), an alias of an array or matrix type with it (R-1590); a static parameter, a where clause's type variable or a where alias named as a type of its reach refused by the type disambiguator, which now also holds the refusal of an alias beside another type of its unit or an import of its name, and of two imports of one name (R-1592, but for the case that the gather leaves open), an on-demand import's names free to take; an exported trait's or object's own where clause compared by the compiled export check (R-1593); a method's and an extends entry's where clause, an untyped parameter beside an array-typed one, and a component's own trait beside an on-demand import of its name, filed as rows.
- **J.** Run 4's rung J (R-1069's barrier test) is on `wip/rung-tests-array-store-barrier` at `a26fc9edb2` and its report's commit: `ArrayStoreJUTest`'s four-task case forks three tasks and runs the fourth itself, as generated code runs a group's first arm; the probe that holds the forking task until three tasks wait at the barrier timed out on the base 7 of 7 and passes on the repair 7 of 7; the class runs 8 of 8; no stage and no suite, the edit being a JUnit test alone; R-1069 to close.

## PLAN.md and review-queue.md lines that name a closed row

From the brief's search after `abd7cccaf9` (`N=$(git diff -U0 e95e207f4e HEAD -- explorations/fortress-gap-ledger.md | sed -n ... | paste -sd'|'); grep -n -w -E "R-($N)" explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md`), each line it prints, with the closed rows it names and what it says of them now; none changed here, for the coordinator's pass at the landing:

- `explorations/coordinator/PLAN.md:85`, naming R-1567, R-1577, R-1584, R-1585, R-1586, R-1589, R-1590, R-1591, R-1593: phase 4, the checker's line: clauses of climb batch 42c's gather and its review that list these rows as fixes owed; each is now fixed by this run. The same line lists R-1592 as owed whole; what is left of it is this gather's clause at the end of rung A3's.
- `explorations/coordinator/PLAN.md:87`, naming R-1306, R-1595: phase 4, the code generator's line: R-1306 with R-1307, R-1308 and R-1310, which stay open, as compiled calls that do not reach another component's more specific declaration, and R-1595 as the run time's fix owed; both now fixed.
- `explorations/coordinator/PLAN.md:88`, naming R-1559, R-1561, R-1565, R-1578: phase 4, the library's line: R-1559 and R-1561 as fixes owed, R-1565 and R-1578 as on run 4's lines below it; all four now fixed.
- `explorations/coordinator/PLAN.md:104` and `:105`, naming R-1565: run 4's lines for rung I2, the coercions into `RR64` and the harvest's integer piece; landed.
- `explorations/coordinator/PLAN.md:106`, naming R-1559, R-1600: run 4's line for rung V, the team's `ComparisonTest1`; landed.
- `explorations/coordinator/PLAN.md:108`, naming R-1577, R-1578: run 4's line for rung W4; landed, but for the sentence that `FORTRESS_LIBRARY=one fortress typecheck` accepts `Map.fss`, which it does not (R-1649).
- `explorations/coordinator/PLAN.md:109`, naming R-1516: run 4's line for rung G3; landed.
- `explorations/coordinator/PLAN.md:110`, naming R-1596, R-1597, R-1598, R-1599: run 4's line for rung D4; landed.
- `explorations/coordinator/PLAN.md:185`, naming R-1492: "Suite C6", as work that waits for a reading of its mechanism; landed by rung C6.
- `explorations/coordinator/PLAN.md:199`, naming R-1069: the rows moved from "Off the path, parked", as work to do; landed by rung J.
- `explorations/coordinator/review-queue.md:1099`, naming R-1596, R-1597, R-1598, R-1599: item 698, answered: the work it leaves "on PLAN's phase 4 for run 4", and its "Home"; done by rung D4.
- `explorations/coordinator/review-queue.md:1103`, naming R-1559, R-1600: item 708, answered: the respelling "in the library rung that takes R-1559", the article test fixed in the same rung, and its "Home"; done by rung V.
- `explorations/coordinator/review-queue.md:1106`, naming R-1565: item 281, answered: the four coercions as work, and its "Home"; done by rung I2.

## The skill's sentences that the rungs' records name, for the skill writer

The batch writes no skill text. Each rung's record names, with the words that make it true, the sentences of the `fortress-repo` skill that its change makes false; `CLIMB-BATCH-42.md`, "For the skill writer: the passages of `fortress-repo` this batch makes false or needless", names the passages that run 4 reaches. The records are on their branches (`git show wip/<slug>:explorations/compile-ladder/<slug>/record.md`).

### Rung V

None named by its record. `CLIMB-BATCH-42.md` names any passage that lists the prelude's names which the one library lacks: the character categories' names, `backto`, `before` and `lastIndexOf` are now the one library's too.

### Rung N

None: its record's search of the skill for `integerRanges`, `CoercionDesugarer`, `Numerals.java` and `sizeOutOfKind` finds no sentence.

### Rung Z4

`references/compiler.md:193`, "The checker's gaps", Sizes: "At a call, it checks the condition whether the static arguments are inferred or written. A constructor call whose static arguments are written counts as its type's use." becomes "At a call, it checks the condition whether the static arguments are inferred or written, also at a reference passed as a value, its static arguments written, as in `app(g[\0\])`, or fixed by the arrow type that receives it. At a constructor call, its static arguments inferred or written, a condition that is still open counts as at its type's use. In an object's coercion, the object's `where` clause holds, as in its methods."; `:108`, "The runtime": "It refuses, with a `java.lang.Error`, an instance whose size is outside its kind or whose type's size condition fails." gains "It also refuses, where an instance reads a size as a value, a size that `Naming.sizeOp` leaves uncomputed, as a power at a negative exponent."

### Rung K3

None: `references/compiler.md`, "The runtime", "Before each read and write of the cell, the generated code calls `BaseTask.inATransaction()`", stays true.

### Rung C6

None: no passage of the skill names the reach of a compiled call at a generic declaration.

### Rung D4

`references/interpreter.md:75`, "What walk checks": "It makes no stand-in, and so checks nothing through one, for a declaration with an `opr` static parameter, or where its static parameters, `where` clause or `extends` clause raise an error at the symbolic types." stays true, and takes after it: "An operator method named by an `opr` parameter of a trait or object that its component instantiates nowhere it checks beside the component's declarations of each operator of the method's fixity, by the same pair rules; one of a type that the component instantiates, only where a call reaches the instance (ledger R-1642)." Any sentence of the skill that rests on R-342 follows the row's new line: walk's load check compares two operators' fixities by identity, so it refuses a pair of operators only on the run that analyses the component. Two do (the merged-diff review's reading): `:122`, "It does so only when it analyses the library, not when it loads the library's entries from the cache (ledger R-342, R-1425).", becomes "Of two operators, it does so only when it analyses the library, not when it loads the library's entries from the cache; of two functions named by identifiers, on every run (ledger R-342, R-1425)."; and `:95`, "walk checks the pair only with an empty cache", becomes "walk checks the pair, a pair of operators only with an empty cache".

### Rung W4

`references/interpreter.md:77`, "What walk checks": "The other is two dotted methods of a generic object, checked through the stand-in over every instance." becomes "The other is two dotted methods without static parameters of their own, one with one parameter and one with more, of any object or instance, and of a generic object through the stand-in over every instance. Walk refuses `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32): ZZ32` in an object: "fails the Return Type Rule". It does not read a nullary dotted method beside one of one parameter (ledger R-1647)."; "In this check, the type's own method that leaves out a parameter type takes it from the abstract declaration that it implements." holds for the stand-in too, and takes "and so does a generic object's own method through the stand-in".

### Rung G3

`references/interpreter.md:73`: "On both paths, it refuses a type with a functional and a dotted method of one name from two trait or object declarations. These are the type's own and a supertype's, or two supertypes'." becomes "On both paths, it refuses a type with a functional and a dotted method of one name, both its own, its own and a supertype's, or two supertypes'. A field that declares a getter or a setter counts as a dotted method. A type that inherits both from one refused supertype alone is not refused again."; its last sentence, "Where one trait or object declares both methods, both paths load it, against the specification (ledger R-1516).", goes, with the lines of `references/sources.md` that name R-1516; `SKILL.md:132`, "One type must not have a dotted and a functional method of the same name.", now holds without exception.

### Rung I2

`references/library.md:25`: "`ZZ32` and numerals convert into `RR64` implicitly." becomes "`ZZ32`, `ZZ8`, `ZZ16`, `NN8`, `NN16` and numerals convert into `RR64` implicitly; `NN32` and `ZZ64` only explicitly, by `x.asRR64`."; `:26`: "and into `QQ`, but into no float: write `x.asRR64`" becomes "and into `QQ` and `RR64`, but not into `RR32`", and "At these element types, the factories `array1` and `array2` give a plain array, not a `Vector` or a `Matrix`." becomes "At these element types, as at the other number types, `array1` and `array2` give a `Vector` and a `Matrix`."

### Rung A3

`references/library.md:61`: "They compare the two parsed declarations as written, without expanding a type alias in them." becomes "They compare the two declarations' scanned text, after ASCII conversion, whitespace and comments free but for line breaks, without expanding a type alias in them: a parenthesis counts, and a name counts as written."; `references/tests-writing.md:33`, 'Variable even is already declared.', stays true, and may take beside it that a static parameter named as a type of its reach is refused, 'Type T is already declared.', where a name that only an on-demand import offers, the library's too, may be taken.

### Rung J

None named by its record; `CLIMB-BATCH-42.md` names any passage that calls R-1069's barrier a flake.

## Revival changes, for the skill writer

Each landed rung's "Revival change" section from its `record.md`, both parts, word for word, as it stands on its branch (`git show wip/<slug>:explorations/compile-ladder/<slug>/record.md`). A line that another rung's hunk moved is given at its line on `main` in a note before the text.

### Rung V (`rung-library-comparison-test-both-paths`)

**The change.** The team's interpreter library chose `asDebugString`'s article by comparing the type name's first character with lowercase `a`, `e`, `i` and `o` (`git show a874948ac:ProjectFortress/LibraryBuiltin/FortressBuiltin.fss`, lines 44-45), so a capitalised name took `a`, as `a EqualTo: EqualTo`; the team's compiled prelude answered the bare name (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:357`), which the team's `ComparisonTest1` asserted (`git show a874948ac:ProjectFortress/library_tests/ComparisonTest1.fss`, lines 33-36). The tree lowercases the first character before the test, so `an EqualTo: EqualTo` and `an Owl: Owl`, while `Unordered` keeps `a` (`ProjectFortress/tests/AnyNativesIntrinsicWalk.fss:28`), and the team's four lines assert that form and run on both paths under the one library (`ProjectFortress/one_library_tests/ComparisonTest1.fss:33-36`, `ComparisonTest1OneLibrary.test`). The reason: the api calls the form "for debugging; may contain more information" (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:35`), its article is English, and the body read a capitalised name against lowercase letters, so it could never choose `an` for a type name of the usual spelling. The team's interpreter library answered `indexOf` on any string with the index that a parallel loop's task found first (`git show a874948ac:Library/FortressLibrary.fss`, lines 1707-1712), a later one on a rope (160 or 128 where the first is 80, under walk at four threads); the tree's `String.indexOf` answers the first index on every string (`ProjectFortress/tests/StringPieces.fss`, `firstIndex`), as the team's compiled prelude did through Java's `indexOf` (`CompilerBuiltin.fss:442`), the team's later word beside its `lastIndexOf`. And the tree names `getDirectionality`'s answers 19 to 22, the isolate directionalities that the JDK the tree runs answers and no team source names (`ProjectFortress/tests/NativeHelperFamilyCharWalk.fss:71-74`).

**Provenance.** Review-queue item 708, answered (a) by the research of 2026-12-20, with its Fable read's addition that the article is fixed first so that one assert is respelled once; items 668 and 669, carried by the harvest's research of 2026-12-20, with its Fable read's F6 (the four isolates the revival's addition) and F7 (`indexOf`'s first index a step of its own). Climb batch 42d, rung V.

### Rung N (`rung-numerals-ranges-one-table`)

Revival change: none. The rung moves where the implementation keeps the integer types' ranges; it changes no rule of the language and no result of any program on either path, so the revival's Fortress does not differ from any team source by it.

### Rung Z4 (`rung-sizes-coercion-written-loader`)

On `main`, `Specification/basic/trait-parameters.tex:395`, `:398`, `:409`, `:414` are `:417`, `:420`, `:431`, `:436`.

**The change.** The team's compiled checker dropped a declaration's `where` clause where it instantiated a reference with written static arguments (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:414` at `a874948ac`, "TodDo: Handle where clauses"), and its disambiguator lifted a trait's or object's coercion to a top-level function with the coercion's own `where` clause alone (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionLifter.scala`, `makeLiftedCoercion`, at `a874948ac`), so a size condition at a reference passed as a value was decided by no one, and the coercion's body knew nothing of its type's clause. The tree now decides a reference's size conditions where the reference is made, its static arguments written or fixed by the arrow type that receives it: `app(g[\0\])` for `g[\nat n\](): ZZ32 where { n > 1 }` is refused, '[\0\]()->ZZ32 is not applicable: its where clause requires 0 > 1.' (`ProjectFortress/compiler_tests/XXXSizeConditionWrittenCallRefusedCompiled.test`); it checks an object's coercion under the object's `where` clause, as its methods, so a call there whose condition the clause states compiles; and it decides an object's condition at a constructor call, inferred or written, as a use of the object's type, a closed condition at the call and an open one where the class loader makes the instance, of an imported object too (`ProjectFortress/compiler_tests/SizeConditionsCompiled.fss`). The class loader refuses, with a `java.lang.Error`, an instance that reads as a value a size that it cannot compute, a power at a negative exponent (`ProjectFortress/compiler_tests/IntPowerNegativeExponentRun.test`). Reason: the specification's paragraph on size conditions, a call a static error where its condition is false at its static arguments, a constructor call a use of its type whose open condition is decided where the instance is made, and a condition met where a clause around the call states it (`Specification/basic/trait-parameters.tex:395`, `:398`, `:409`, `:414`); walk refuses the reference, 'Function g is not applicable: its where clause requires 1 > 1.', and the size, 'The static argument 2^-1 is out of range for a nat parameter, ...' (`ProjectFortress/tests/NatPowerNegativeExponentWalk.test`).

**Provenance.** Ledger rows R-1584, R-1585, R-1586 and R-1595, filed by run 3's rung Z3 and the merged-diff review, settled fixes of run 3's record (Z3.worker.1, Z3.worker.2, Z3.skeptic.3), R-1585 by the specification's paragraph; review-queue item 682 at its default (an open condition at a call met where a clause around it states it), item 701 at its default (the loader's refusal a `java.lang.Error`); climb batch 42d, rung Z4.

### Rung C6 (`rung-compiled-generic-call-reaches-plain`)

On `main`, `Specification/basic/overloading.tex:298-315` is `:306-323`.

**The change.** The team's compiled checker kept, at a call, the overloadings of its statically applicable candidates alone (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1136-1151` at the team's `a874948ac`, `rewriteApplicand`: "Get the dynamically applicable overloadings" from the candidates), and its overload rewrite named a set by its members parted by commas (`ProjectFortress/src/com/sun/fortress/compiler/OverloadRewriteVisitor.java:120`, `:186` at `a874948ac`), so a compiled call of a generic declaration ran the generic, or the generic's owner's own dispatch, and never another component's or the caller's own more specific plain declaration; walk dispatched over every visible declaration. The tree now: a compiled call whose chosen declaration takes inferred static arguments dispatches over every visible plain declaration of its name that its arguments reach, as walk does, inside a generic function too: `ident(s)` at `s: Object` holding the caller's `Sq` runs the caller's `ident(x: Sq)` below an imported `ident[\X extends Object\](x: X)`, and a call where no plain declaration applies runs the generic at the call's instance (`ProjectFortress/tests/CrossComponentDispatchWalk.fss`, compiled under both libraries and under walk; `ProjectFortress/compiler_tests/CrossComponentDispatchGenericReach.test`). A set of one generic member is named with its members parted by a middle dot, each `.` of a member's name a character that no name holds, so that the members of `A.B` and `A_B` stay apart. A call that writes its static arguments keeps the declarations that they instantiate. The reason: the specification's resolution chooses among the declarations applicable at run time, a declaration with static parameters by some instance, "so the declaration to which a call dispatches may be one that the static call did not select" (`Specification/basic/overloading.tex:298-315`), and an imported functional overloads with the component's own (`Specification/basic/components/source-code.tex:505-509`); before the change, the compiled run of the same test printed 'ident sq1 ci; echo sq1 n4 t ci sq2 ci; pick generic generic; ...' where walk printed 'ident sq101 ci; echo sq101 n4 t! ci sq102 ci; pick ZZ32 generic; ...', and walk passes it.

**Provenance.** The dispatch edge-case suite's C6 (rows R-1492 and R-1306), settled by the C6 mechanism probe of plan 42 (2026-12-20) with no question for the curator, under P-181 and P-46; way A′ by fork X37 of `CLIMB-BATCH-42.md`; climb batch 42d's rung C6.

### Rung K3 (`rung-compiled-template-rule-cell-names`)

Revival change: none. The rung changes no behaviour of either path: every class file stays as it was (the byte oracle), and the run time answers as before on the compiled pool; the defect that step 4's program shows is recorded, not changed.

### Rung G3 (`rung-names-one-body-accessors`)

**The change.**

- The team's name binding (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:915-941` at `a874948ac`) checked no rule on a dotted and a functional method of one name, and its test `ProjectFortress/compiler_tests/XXX9c.test` pinned `Compiled9.c.fss`'s `ObjFunctional`, a field `x` beside `x(self)` and `m(y: ZZ32)` beside `m(self)` in one body, with 36 errors and none at it. The tree refuses such a type on both paths, '<type> has a functional method and a dotted method named <n>, and a trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance.', whether the pair is declared in one body or inherited (`tests/DottedAndFunctionalOneNameRefused`), and `XXX9c.test` pins two more errors at `Compiled9.c.fss:77:8-19`, 38 in all. The reason: `Specification/advanced/overloading.tex:51-54`, "must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance", and the names chapter, `Specification/basic/declarations.tex:582-596`, under which a dotted and a functional method of one name in one scope fall in no group that may be overloaded.
- The team's compiled checker (`IndexBuilder.scala`, its object fields) gave no setter to an object field declared `x: T := e`, while the team's desugarer (`DesugaringVisitor.makeGetterSetters`) made one and walk ran it, and the team's `tests/setterTest.fss` assigns such a field from outside. The tree gives it a setter on both paths (`NodeUtil.declaresSetter`; `tests/setterTest`, whose `player.thisWon += 18` the compiled checker now accepts under the one library). The reason: the measured failure on the base, 'Player has no setter called thisWon', where walk ran the same program.
- The team's index (`IndexBuilder.scala`, its three field readings) wrote a field's implicit getter and setter over an explicit one of the same name, where the team's desugarer made none beside an explicit one. The tree's index keeps the explicit one (`compiler_tests/ExplicitGetterOfField`, `compiler_tests/XXXSetterTypeNotGetterType`). The reason: `Specification/basic/traits.tex`, "Abstract Field Declarations", an implicit getter or setter "unless there is an explicit" one, and the measured failure, 'NoSuchMethodError', on a program that walk runs.

**Provenance.** Run 3's question on `XXX9c`, answered (a), the letter, by the research of 2026-12-20 (`explorations/reviews/run3-questions-2026-12-20.md`, section 4.4; its read, `run3-questions-fable-read-2026-12-20.md`, section 3), a change from fork X29's narrower default by fork X31; G2's skeptic's F3 and R-1589 for the predicate; climb batch 42d, rung G3.

### Rung D4 (`rung-operator-parameters-second`)

**The change.** The team's specification holds an operator method whose name is an `opr` parameter of its trait or object to the overloading rules "with every operator declaration in the same component" (`Specification/basic/trait-parameters.tex:278-284`; `Specification/basic/overloading.tex:89-96`), followed by the team's note "This restriction will be relaxed." (`overloading.tex:98`). The team's walk checked such a method only through the instances that it makes by rewriting, so a method of a type that its component instantiates nowhere was never checked, and the team's checker held it to no such rule. The tree now reads the rule as relaxed: such a method is checked at each instance that the component makes, at the operator that the instance passes, and at every operator of the component only where no instance fixes the operator; an api, which makes no instance, at every operator that it declares. Walk refuses at load a method of a type that its component instantiates nowhere beside a declaration of the component that the rules refuse (`ProjectFortress/tests/OprParamNoInstanceOverloadRefused.fss`), and the compiled checker does the same and checks each instance at the operator that it passes. The reason: the note marks the letter unfinished, it stands in the team's 2012 restart (`Documentation/Specification/Prose/Language/overloading.tick:100-111`), and the one implementer's word, the team's compiled test `ProjectFortress/other_compiler_tests/OprPa3.fss`, is refused by the letter and accepted by this reading.

**Provenance.** Review-queue item 698, answered (b) by the research of 2026-12-20 (`explorations/reviews/run3-questions-2026-12-20.md`, section 2.4, and its Fable read, section 1); the compiled checker's half landed by climb batch 42c's rung D3 (F-573), walk's half and the text by climb batch 42d's rung D4; its decision record `explorations/compile-ladder/rung-operator-parameters-second/decision-record.md`.

### Rung W4 (`rung-walk-map-member-two-lengths`)

**The change.** The team's library declared on its trait `Map`, and on `IntMap` and `PrefixMap`, a `member` of one key beside a `member` of a key and a default (`Library/Map.fsi:32-35`, `Library/Map.fss:63-74`, `Library/IntMap.fsi:34-35`, `Library/PrefixMap.fsi:51-52`, at e95e207f4e), and its demos and tests called `m.member(k, v)` (`ProjectFortress/demos/wordcount.fss:24`, 17 BirdCount demos, `ProjectFortress/tests/MapTest.fss:63`). The team's walk ran the second for a one-argument call whose argument is a pair. The tree now declares one `member`, of one key, answering a `Maybe`, and a lookup with a default is written `m.member(k).getDefault(v)` (`tests/MapMemberPairKey.fss`; `tests/MapTest.fss:63`). Walk refuses at load, and the compiled checker refuses, a dotted method of one parameter of type `Any` beside one of more parameters whose return type does not fit (`tests/ReturnRuleDottedAnyBesideTwoParamsRefused.fss`), or, where a supertype declares one of the two and the type itself the other, unless a method at the meet is declared (`tests/DottedMethodMeetOwnAnyBesideTwoParamsWalk.fss`). The reason: a dotted call's argument is one tuple (`Specification/basic/overloading.tex`, "Applicability to Dotted Method Calls"), so at an instance whose `Key` holds a pair the two-argument `member` is the more specific, and the Subtype Rule requires its return type `Val` to lie below `Maybe[\Val\]` (`Specification/advanced/overloading.tex`, "Subtype Rule"); the compiled checker refused `Map`'s api, 'Invalid overloading of member in trait Map'.

**Provenance.** Climb batch 42c's question on `Map` and walk's reading across two lengths (rung W3's fork X29), answered (a) by the research of 2026-12-20 (`explorations/reviews/run3-questions-2026-12-20.md`, section 3.4; its Fable read, section 2), with `IntMap` and `PrefixMap` following `Map` by the coordinator's ruling; built by climb batch 42d's rung W4.

### Rung I2 (`rung-library-small-integers-rr64-ranges`)

**The change.**
- The team's sources: the Working Draft says that integer values convert to floating-point values automatically, naming no type (`Specification-1.0-frozen/basic/conversions-coercions.tex:64-66`); the compiler's prelude declares no coercion of an integer type into a float (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`, its RR64), and declares `<<<`, `floorAverage` and `ceilingAverage` on ZZ32, ZZ64, NN32, NN64 and ZZ only, the constants `ZZ32_MIN` to `NN64_MAX` on those four fixed-size types (`Library/CompilerLibrary.fss:643-650`), and `MINNUMMAX` and `MINMAXNUM` on RR64 only (`CompilerBuiltin.fss:915-916`); the operators appendix lists `<<<` only as VERY MUCH LESS-THAN, a chaining comparison (`Specification-1.0-frozen/appendices/operators.tex:476`).
- The tree now: ZZ32, ZZ8, ZZ16, NN8 and NN16 coerce into RR64, NN32, ZZ64, NN64 and ZZ convert only when written, and no integer type coerces into RR32 (`tests/SmallIntegerTypes.fss`, `tests/SmallIntegerNotIntoRR32Refused.fss`); `<<<` is the checked shift on all nine integer types, each of which declares `floorAverage` and `ceilingAverage`, the bounds are constants at all eight fixed widths, and both float types have the two pairs (`tests/NativeHelperShiftPowerWalk.fss`, `tests/IntegerMaxNumMinNum.fss`, `tests/IntegerConversionsWalk.fss`); the specification says so in revision boxes.
- The reason: an exact conversion into a float is a coercion into RR64 where the inference of a call over two integer types keeps one narrowest type: a ZZ16 with an NN16 still infers ZZ32, while a coercion from NN32 would leave a ZZ32 with an NN32 two narrowest types, ZZ64 and RR64, and a coercion into RR32 would make `SQRT` of a ZZ16 single precision, its RR32 declaration the more specific by coercion (the promotion: `Specification/basic/inference.tex`, "The Static Arguments of a Call"; the guard cases `pick(bMin, dMax)` and `dMax + zTwo` in `tests/SmallIntegerTypes.fss`). Each carried design is the team's later word, with nothing in the one library in its place, and is declared at every width so that the integer family behaves alike across widths.

**Provenance.** Review-queue items 21 and 281 (P-74 read anew, P-75 withdrawn) and items 663 (the carry), 664, 665 and 666, answered by the research of 2026-12-20 under the curator's rule of that day; P-196, P-202, P-37; fork X36; rung I's settled fixes I.worker.1 and I.worker.3; climb batch 42d, rung I2.

### Rung A3 (`rung-front-alias-export-third`)

#### The change

1. **A static parameter or a where clause's name beside a type of its reach.** The team's disambiguator lets a static parameter hide a type of its name in the type namespace: `f[\A\](x: A): A` beside a `trait A` loads and runs on both paths (the base's walk and compiled path, R-1592's notes; `compiler/disambiguator/LocalStaticParamEnv.java` at `a874948ac` answers its own parameter first). The tree refuses it, 'Type A is already declared.', and likewise a where clause's type variable or alias so named, a type alias beside an explicit import of its name, and two explicit imports of one type name from two apis, which the team's walk accepts where nothing refers to the name (`tests/TypeAliasDeclaredTwiceRefused`). A name that only an on-demand import offers, the library's too, stays free for a static parameter (`tests/TypeAliasImported`), since a component imports it only where it declares it nowhere (`Specification/basic/components/source-code.tex:246-254`). The reason: "It is also a static error for multiple declarations with overlapping reaches to declare the same name in the same namespace unless the declarations are overloaded or one declaration shadows the other" (`Specification/basic/declarations.tex:427-431`), "No other shadowing is permitted in a Fortress program" (`:533`), and every static-variable declaration declares its name in the type namespace (`:372-374`).
2. **An exported trait's or object's where clause.** The team's compiled export check ignores where clauses: "Where clauses, contracts, and default expressions are ignored for now." (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala` at `a874948ac`, its head comment). The tree compares a trait's or object's own where clause, so a component's `trait Lab[\T\]` does not satisfy an api's `trait Lab[\T\] where { type L = T }` (`compiler_tests/XXXExportTraitWhereClause`). The reason: "A trait or object declaration is satisfied by a declaration that has the same header" (`Specification/basic/components/source-code.tex:393-394`).
3. **An exported alias compared by its scanned text.** The team's compiled export check compares no type alias, and its `equalTypes` answers false for an array or matrix type, which it calls "removed after type checking" (`ExportChecker.scala` at `a874948ac`). The tree compares an api's alias with the component's after ASCII conversion and scanning, so a parenthesis counts and a name counts as written, whatever it denotes (`tests/ExportTypeAliasDiffers`), and compares two array types by their element types and extents. The reason: the footnote, "The declarations are compared after ASCII conversion and scanning, and differences in the characters within whitespace elements is permitted provided they do not change whether the whitespace element is line-breaking" (`Specification/basic/components/source-code.tex:324-329`).

#### Provenance

R-1590, R-1591, R-1592 and R-1593, filed by climb batch 42's run 3 (rung A2 and its skeptic); each settled by the specification as the batch record's section for the rung cites it, with fork X21's reading of the footnote (the text as scanned) and P-197 (aliases as the Working Draft defines them); built by climb batch 42d (run 4), rung A3.

### Rung J (`rung-tests-array-store-barrier`)

Revival change: none. The test is the revival's own (`git log --follow`, first commit `a6c884cd80`), and the change reorders its forks and joins: no specification, team walk, team compiler or team library says or does otherwise, and no program's behaviour changes.


## The merged-diff review's corrections

Made in one commit, "Fold the review's corrections", after the gate's step 7, on the gather's `f4ed6c702d`:

- FACTS: F-276 says when walk refuses a program's operator beside `String`'s as R-342's new line has it, only on the run that analyses the library, and loads it on each run that reads the library back from its cache; F-608 names both copies of the api that keep the two `member`s, `ProjectFortress/BirdyLib/Map.fsi` and `CompilerLibrary/Map.fsi:33-35` (W4's `SKEPTIC.md`, C3).
- The ledger: four rows cite `main`'s lines, R-914 (`Library/FortressLibrary.fss:4981-5002`), R-1647 (`:5399`), R-1653 (`Library/FortressLibrary.fsi:1958`) and R-1655 (`:1833`, `:1843`); a new row, R-1660 (below), and R-1649 names it as its sibling.
- `PLAN.md`: C6's clause on the code generator's line cites `Specification/basic/overloading.tex:319-323`, the passage's lines on `main`; R-1592's clause on the checker's line names gather.1; the code generator's line gains review-routed.1 (below); the fork of R-1649 names R-1660.
- This record: D4's sentences for the skill writer gain two of `references/interpreter.md`, `:95` and `:122`, which R-342's cause makes false of functions named by identifiers; the reason why `tests/MapMemberPairKey.fss` is not on step 7's list ("Left for the coordinator").
- The specification: the Effect of `revival-numbers` (`Specification/appendices/changes.tex:624-627`) gave as the reason why the conversion from `NN32` into `RR64` stays explicit that the decision names only `ZZ32` and the numerals, which I2's reading of the decision made false; it now gives the reason that the decision has, two narrowest types beside the coercion into `ZZ64`.
- review-routed.1, a test owed, for climb batch 43's code-generator rung beside R-1635: the forwarder of C6's `SKEPTIC.md:76`, whose probe "Left for the coordinator" gives with no line of `PLAN.md`. Read again on `main`: `CodeGen.forwardToMember` (`CodeGen.java:10480-10501`) asks `apiDeclarationAbove` alone.
- `PLAN.md`'s clause on R-1595, now closed, expects `tests/NatPowerNegativeExponentWalk.fss` to join step 7's list: it cannot, since the program compiles and is refused when its class loads, where the test's key names walk's refusal at the program's load (Z4's `REPORT.md:138-146`). The gate tried it no more, its files unchanged.

The gate's step 7 ('LISTED 476 PASS 476 FAIL 0 LEAVES 0 GONE 0', 'CANDIDATES 16 JOINS 1', `tests/DottedMethodMeetOwnAnyBesideTwoParamsWalk.fss` joining): the fifteen candidates that failed, each routed.

- Under the one library, the plain tests: `tests/ArrayFactoryNumberTypes.fss` ('Could not check call to operator DOT' at `:40`), R-1653; `tests/IntegerConversionsWalk.fss` and `tests/IntegerMaxNumMinNum.fss` ('Any has no getter called asString'), R-1293; `tests/NativeHelperShiftPowerWalk.fss`, the same, R-1293, and four 'Ambiguous coercion' at `LSHIFT` and `RSHIFT`, R-1277; `tests/MapTest.fss` (`{k |-> v}` at `:36` and `:56`), R-1331; `tests/WordCountSmall.fss` ('Missing parameter type for s', the local `time` at `:85`), R-405; `tests/MapMemberPairKey.fss`, which compiles and is refused when it is linked, at `Library/QuickSort.fss:56` ('Could not check call to operator <' at `(T, T)`), a new row, R-1660: the library's sort of a list compares values of an unbounded type parameter, and its repair waits on the fork of R-1649, since `QuickCheck` sorts a `List[\Any\]` by it. Read against the specification, none of the seven pins as valid a set of declarations that its rules refuse; the lines that R-1653 and R-1293 hold are ill-typed, and the rows say so.
- Under the one library, the expected failures: `tests/XXXFieldGetterTypeRefusedWalk.fss`, R-1639; `tests/XXXFunctionNamedAsImportedVariableWalk.fss`, R-1629; `tests/XXXNakedTraitFieldRefusedWalk.fss`, R-1640; `tests/XXXReturnRuleDottedAnyBesideVarargsRefused.fss`, R-1651, each compiled where its test names a refusal; `tests/XXXOverrideAnyBesideTwoParamsWalk.fss` ('Index 1 out of bounds for length 1' in the code generator), R-1652; `tests/XXXRationalCmpIntegerFirst.fss` ('Could not check call to operator CMP' at `(ZZ32, QQ)`), R-1654; `tests/XXXReturnRuleAnyBesideNullaryRefusedWalk.fss` and `tests/XXXReturnRuleDottedAnyBesideNullaryRefusedWalk.fss`, which the checker refuses as the specification asks, in its own words, 'should be a subtype of the return type of', and not in walk's that the key names, a difference of the two paths that R-1648 and R-1647 hold.
- Under the prelude: the seven plain tests and `XXXRationalCmpIntegerFirst` at names that it does not declare ('ZZ8 is undefined', 'Vector is undefined', 'ImmutableArray is undefined', 'QQ is undefined' and the like), and the prelude's own text is not repaired (P-38); `XXXReturnRuleDottedAnyBesideVarargsRefused`, whose pair the checker accepts (R-1651), in the code generator, 'Can't compile VarArgs yet' (F-390); the other six as under the one library.
