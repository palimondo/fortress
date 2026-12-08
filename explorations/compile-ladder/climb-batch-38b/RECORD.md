<!-- Climb batch 38b's gather record, run 2 of CLIMB-BATCH-38.md: rungs V, T, M and O applied on main in that order and why, their commits, the rows opened, rewritten and closed, the FACTS entries written, the merged tree's tests, the demos and the specification's build, the points to report, the items for the curator and where each is in PLAN.md, and each rung's revival change for the skill writer. -->

# Climb batch 38b: the gather's record

Written at the gather stage of climb batch 38b (2026-12-08), the second of the three runs of `explorations/coordinator/CLIMB-BATCH-38.md`, on run 1's landed tree. All four rungs of this run were approved and landed: O (the checker's overriding, object expressions and export check), T (the checker's typing of expressions), V (walk's overrides and imports) and M (the code generator's object methods, fields and frames). No rung had a repair round; rung T's skeptic contested two of its fixes and its judge upheld both (`compile-ladder/rung-checker-expressions/JUDGE.md`).

**Preconditions.** `dc5a8bd2c61d3ee972a67f429153cbd9dfa71760` is an ancestor of `HEAD` (`git merge-base --is-ancestor`, exit 0), no earlier launch of the gather had recorded its start (`tmp/gather/head-before-batch-38b` was empty), and `git status --porcelain` printed nothing. The batch's commits start after `75ebeead1e6c434aaa62cb931ccedf1c9ee3c52e`, the `HEAD` the gather started from; the 44 commits between the base and it touch only files under `explorations/coordinator/`, `explorations/reviews/` and `.claude/skills/`, which no rung edits. One launch of the gather worked the batch.

**Scratch.** Each patch is `git diff dc5a8bd2c...<branch>`, applied on `main` with `git apply --3way --index`; each applied cleanly. Each rung's `record.md` was folded and taken out of the index and the tree in its rung's commit. The branches are left as they were.

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| V | `rung-walk-overrides-imports` | `31c38c5b36` | `96acaae71a` |
| T | `rung-checker-expressions` | `2103dac7ba` | `bb5ae1091e` |
| M | `rung-codegen-fields-verification` | `15c2bb223f` | `f887682bd4` |
| O | `rung-checker-overriding-export` | `00420bcfc8` | `500cfd04c1` |

Then `a9586c5786`, "Close the rows climb batch 38b fixed", and this record's commit.

## The rungs applied, in order

V, T, M, O. No rung lands only with another (`landsOnlyWith` is empty in this batch). Read from `git diff -U0 dc5a8bd2c...<branch>` per branch before anything was applied, the rungs share one file, `Specification/appendices/changes.tex`, edited by O, V and M, each at its own lines; no file of the code, the library or the tests is shared. The lowest line each edits there:

| File | O | V | M |
|---|---|---|---|
| `Specification/appendices/changes.tex` | 4498 | 2423 | 3150 |

So V goes before M and M before O, against the manifest's O, T, V, M. T shares no file with any rung (the checker's `impls/Misc.scala`, `Decls.scala`, `Functionals.scala` and its tests), so it keeps its place in the manifest, the second; the three rungs that share the file take the other three places in the order of their lines. No pair is ordered both ways and no cycle arises.

## Conflicts

None. Every hunk of the four patches applied cleanly with `git apply --3way --index`; M's hunk of `changes.tex` applied below V's two, and O's three below M's, each at its own text.

## The lines that another rung's hunks moved

- `Specification/appendices/changes.tex`: V's two hunks take out 8 lines net above M's clause, and M's adds 4 above O's hunks. So M's clause of row 724, in the entry "Overloading with static parameters", stands at `:3142-3145` on the merged tree (`:3150-3153` on M's branch), and O's three edits at `:4493`, `:4589` and `:6589-6590` (`:4497`, `:4593`, `:6593-6594` on O's branch). No FACTS entry or ledger row cites these lines.
- No other file is shared, so no other citation of a rung moved. The rungs' REPORT.md and SKEPTIC.md files keep the lines of their branches, as written; this record, the rows the gather wrote and the gather's entries in `PLAN.md` cite the merged tree.
- A sentence that an earlier rung's fix made false: M's new line of R-724 ended "Walk stops at load (723).", which V's fix of R-723 makes false on the merged tree; the line written in M's commit ends "Walk runs it, since R-723's fix."

## The tests on the merged tree

The build of the merged tree, on `500cfd04c1`'s code: `ant compileAll`, 'BUILD SUCCESSFUL', 'Total time: 49 seconds'; it started both default caches folders again ('Caches /home/user/fortress/default_repository/caches started again, empty', and the same for `caches-one`), so the library order ran before the compiled tests (all five compiles 'rc=0', the five jars present).

- The walk tests of the landed rungs, all rung V's, 16 programs and their 2 `.test` files in one call: `explorations/compile-ladder/rung-inference-walk/harness-one.sh /home/user/fortress/tmp/gather/h38b`, naming under `ProjectFortress/tests/` `OverrideKeepsOtherOverloadsWalk`, `AsIfGenericMethodOverloadsWalk`, `DispatchGenericMethodBesidePlain`, `DottedStaticArgsPlainBesideGenericWalk`, `AsIfDottedStaticArgsWalk`, `GenericFunctionalMethodBesidePlainWalk`, `GenericMethodBesideAbstract1`, `2` and `3`, `ImportedCoverMeetRuleWalk`, `FunctionalMethodStaticArgsWalk`, `XXXGenericMethodBesidePlainAtTraitWalk`, `XXXImportedCoverExportedWalk`, `XXXImportsDuplicateSignatureWalk` (with `.test`), `XXXOnDemandImportsMeetWalk` (with `.test`) and `XXXTraitGenericOverrideWalk`:

      # harness-one 2026-12-08T01:21:48Z; tree 500cfd04c1; nproc=4; load 1.21 0.50 0.66; ...; FORTRESS_THREADS=4; cache empty
       Saw expected failure: loaded and ran, not refused at load
      OK (16 tests)

- The compiled tests of `compiler_tests/` that the batch added or changed, 31 `.test` files in one call, each run test after the link test that builds its component: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh c38b ProjectFortress/compiler_tests` with O's `ComprisesDottedMethodNarrowedReturn`, `SelfTypedMethodNarrowedReturn`, `OverrideConditionalExtensionChecker`, `XXXFunctionalMethodMeetObjectExpression`, `XXXObjectExpressionDottedReturnType`, `XXXObjectExpressionGetterReturnType`, `XXXObjectExpressionOverrideNothing`, `XXXObjectExpressionSetterGetterType`, `XXXOverloadConditionalExtensionChecker`, `XXXSelfTypedMethodWidenedReturn`; T's `EnsuresOutcomeBound`, `TryFinallyValueCompiled`, `TypecaseNarrowsVariable`, `TypecaseNestedTupleUnderAny`, `TypecaseUnrelatedClauseMembers`, `TypecaseUnrelatedClauseRuns`, the team's `XXX9af`, `XXXOutcomeInNestedRequires`, `XXXOutcomeOutsideEnsures`, `XXXOverrideReturnTypeTieNoValueCall`, `XXXTypecaseNarrowsToIntersection`, `XXXTypecaseNestedTupleExcluded`; M's `ExtendsGenericAtNestedTuple`, `FieldTupleBindingCompiledLink`, `FieldTupleBindingCompiled`, `PairCallAtAnyCompiledLink`, `XXXPairCallAtAnyCompiled`, `TupleStaticArgDispatchCompiledLink`, `XXXTupleStaticArgDispatchCompiled`, `TypecaseNestedPatternNameCompiled`, `XXXTypecaseParenthesizedElementPattern`:

      # junit.sh c38b 2026-12-08T01:22:43Z; nproc 4; Intel(R) Xeon(R) Processor @ 2.10GHz; 2100.000 MHz; load at start 3.28 1.26 0.91; ...; FORTRESS_THREADS=4; tree 500cfd04c1
      . run ProjectFortress/compiler_tests/TypecaseNestedPatternNameCompiled (717ms) PASS
      OK (43 tests)

- The compiled tests of `one_library_tests/`, rung T's, with `FORTRESS_LIBRARY=one` and `OneLibraryComponents.test` named first: `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh o38b ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryNumeralArrayLiteral.test XXXNumeralArrayLiteralMixedElement.test XXXNumeralArrayLiteralWiderElement.test`:

      # junit.sh o38b 2026-12-08T01:23:32Z; nproc 4; Intel(R) Xeon(R) Processor @ 2.10GHz; 2100.000 MHz; load at start 2.61 1.39 0.98; ...
      . typecheck ProjectFortress/one_library_tests/OneLibraryNumeralArrayLiteral  OK (time = 166ms)
      OK (17 tests)

- No whole track ran: the gate's `testFast` and `testSystem` run them on this code. No row of this batch has the checker count or the distance stage as its test; O and T each ran both stages on their own code (their REPORT.md files and SKEPTIC.md files, "Points to report", below), and the gate's tables on the merged tree are their check, O's skeptic's setter check `168a1c58e` and T's skeptic's fixes `4b6d14689` and `32835391a` among it.

## The demos and the specification

- The 52 team demos under walk, after the last edit of code (rung V edits walk): the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", run as `bash tmp/run-demos.sh tmp/gather/demos38b` from 01:23 UTC on `500cfd04c1`'s code, while the compiled tests and the specification's build ran beside it:

      demos: 52 run, 52 reached their end
      EXIT=0

  It ended at 01:55 UTC. `Generator2Demo` reached its end ('max sum of subs of x filtered by flat4 and ascending = 3'). The run of `tennisRanking` writes `ProjectFortress/demos/tennis051707`, its output file, which the gather removed. No demo stops, so V's reserved point "a demo that no longer reaches its end" is not reached.

- The specification, built once on `main`'s text after the last edit under `Specification/` (`500cfd04c1`, rung O's): `( cd Specification/fortress && ./ant genSource && ./ant tex )`, both 'BUILD SUCCESSFUL' ('Total time: 40 seconds', 'Total time: 49 seconds'); the log's count of reference, label and undefined-control-sequence warnings is 0, 'Output written on fortress.pdf (731 pages, 2561409 bytes)'. The PDF is copied into the gather's scratch for the commit stage, as the brief asks, and the build's files are removed (`git clean -fXq -- Specification`).

## Rows opened

| Row | Rung | Placeholder | Section | Claim |
|---|---|---|---|---|
| 1287 | V | NEW-V-1 | 4 | `Library/QuickCheck.fss`'s on-demand imports of `List` and `Set` put two `singleton[\E\](e: E)` of one signature in its overload set, which the No Duplicates Rule refuses; walk loads it |
| 1288 | V | NEW-V-2 | 4 | a unit that imports `Set` and `Map` on demand and writes a set aggregate holds two `opr {}` that both take no element, refused by the overloading rules; walk loads it |
| 1289 | V (its skeptic) | NEW-V-3 | 4 | under walk a generic dotted method `g[\U\](x: U)` beside a plain one at a trait type inside its declared domain is refused at load |
| 1290 | V (its skeptic) | NEW-V-4 | 4 | under walk a call of a functional method that writes static arguments runs the receiver's plain functional method beside an inherited generic one |
| 1291 | V (its second skeptic) | NEW-V-5 | 4 | under walk a trait's override with static parameters of its own whose bound names a type overrides nothing |
| 1292 | T | NEW-T-1 | 5 | where the overloading check would refuse an override's return type, a later call of a library declaration on the pair's tie is refused 'Ambiguous call' and the checker stops before the override's refusal (run 1's review's finding 1) |
| 1293 | T | NEW-T-2 | 12 | seventeen programs of `ProjectFortress/tests/` read `asString` on a `typecase`'s variable of type `Any` in its `else` clause, refused by the checker against the one library; walk runs them |
| 1294 | T (its skeptic) | NEW-T-3 | 12 | the checker types a `typecase` variable at its own type, not at the intersection, in a clause not below its type |
| 1295 | T (its skeptic) | NEW-T-4 | 7 | against the one library the checker refuses an array literal of numerals beside a `ZZ32` value or a negated numeral at a `ZZ32` array type |
| 1296 | T (its skeptic) | NEW-T-5 | 7 | an untyped binding of an `if` or a `try` whose branches end in an integer and a radix-point numeral differs between the paths (`CONTESTED`) |
| 1297 | T (its skeptic's second launch) | NEW-T-6 | 14 | the checker hides an enclosing `ensures` clause's `outcome` from the requires clause of a function declared inside that clause's expression |
| 1298 | T (its skeptic's second launch) | NEW-T-7 | 12 | on the compiled path a call of a value of static type `Any` is reported nowhere, and the compile writes no jar |
| 1299 | M | NEW-M-1 | 12 | a compile whose Java import is refused leaves the refusal in its JVM, so every later link there fails |
| 1300 | M (its skeptic) | NEW-M-2 | 12 | a generic dispatch that reads the static argument of an object extending a generic trait at a tuple or arrow type dies in the object's RTTI |
| 1301 | M (its skeptic) | NEW-M-3 | 11 | the checker refuses a `typecase` clause whose element pattern is one parenthesized name with its type |
| 1302 | O | NEW-O-1 | 5 | the checker refuses a method that a generic trait declares beside one it inherits under a conditional extension whose bound makes the two exclude |
| 1303 | O (its skeptic) | NEW-O-2 | 3 | the checker does not check that an object expression defines each abstract method that it inherits |
| 1304 | O (its skeptic) | NEW-O-3 | 3 | walk does not check a setter's parameter type against its getter's return type, which the checker does |

Each placeholder is replaced by its number in the rung's REPORT.md, SKEPTIC.md and JUDGE.md before the rung's commit, save where those files quote a command's output that printed the placeholder (M's REPORT.md, "Two launches"); no test or source file named one.

## Rows rewritten

- R-1146, R-1147 and R-1267 (V): the lines of V's record.md, "Rows rewritten". R-1146 stays open for a unit that never refers to the name (`tests/XXXImportedCoverExportedWalk.fss`); R-1147 and R-1267 stay open behind R-1287 and R-1288, the check of a single import made and withdrawn (`dae037f67`, `ad7490902` on V's branch), their reproducers the expected failures `XXXImportsDuplicateSignatureWalk` and `XXXOnDemandImportsMeetWalk`.
- R-1151 (T): its agreeing cases fixed; the row now holds the cases where the declared element type is not the numerals' default, `CONTESTED`, its reproducer `one_library_tests/XXXNumeralArrayLiteralWiderElement.test`. R-837 (T): not small, its three sites (`Thunker.scala:91`, `impls/Decls.scala:163-164` and `:177-178`, `compiler/index/FieldGetterMethod.java:31-34`).
- R-724, R-1166 and R-368 (M): not small, the lines of M's record.md; R-724's last sentence corrected by the gather for V's fix of R-723 (above). R-1250 and R-917 (M): a note each.
- R-770 (O): not small, `CONTESTED` by its skeptic's correction `5011159a5`, its cause the component's desugared `abstract` against the api's declaration. R-1106 (O): its line gains the override under a conditional extension, which stops at the same wall.
- R-1304 (the gather): `CONTESTED` as the skeptic filed it, now `NEGATIVE-VERIFIED`: the team's checker states the rule that a setter's parameter type is its getter's return type (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala` at `a874948ac`, `:291-304`), pinned by the team's `ProjectFortress/compiler_tests/XXX6h.test`, which P-26 reads as the language's rule (O.worker.4 and O.skeptic.4, below). In this record's commit.

## Rows closed

In `a9586c5786`, each by its rung's commit on `main` and its test, which passed on the merged tree above:

| Row | Rung | Commit | Test |
|---|---|---|---|
| 1109 | V | `96acaae71a` | `ProjectFortress/tests/OverrideKeepsOtherOverloadsWalk.fss` |
| 1126 | V | `96acaae71a` | `ProjectFortress/tests/AsIfGenericMethodOverloadsWalk.fss` |
| 760 | V | `96acaae71a` | `ProjectFortress/tests/DispatchGenericMethodBesidePlain.fss` |
| 744 | V | `96acaae71a` | `ProjectFortress/tests/DottedStaticArgsPlainBesideGenericWalk.fss` |
| 723 | V (beyond its section's list) | `96acaae71a` | `ProjectFortress/tests/GenericFunctionalMethodBesidePlainWalk.fss` |
| 1156 | T | `bb5ae1091e` | `ProjectFortress/compiler_tests/TryFinallyValueCompiled.test` |
| 1128 | T | `bb5ae1091e` | `ProjectFortress/compiler_tests/TypecaseNarrowsVariable.test` |
| 460 | T (the same defect's older row) | `bb5ae1091e` | `ProjectFortress/compiler_tests/TypecaseNarrowsVariable.test` |
| 1165 | T | `bb5ae1091e` | `ProjectFortress/compiler_tests/TypecaseNestedTupleUnderAny.test` |
| 1162 | T | `bb5ae1091e` | `ProjectFortress/compiler_tests/EnsuresOutcomeBound.test` (with `XXXOutcomeOutsideEnsures.test`) |
| 1104 | M | `f887682bd4` | `ProjectFortress/compiler_tests/FieldTupleBindingCompiled.test` |
| 1158 | M | `f887682bd4` | `ProjectFortress/compiler_tests/ExtendsGenericAtNestedTuple.test` |
| 1258 | M | `f887682bd4` | `ProjectFortress/compiler_tests/TypecaseNestedPatternNameCompiled.test` |
| 1094 | O | `500cfd04c1` | `ProjectFortress/compiler_tests/SelfTypedMethodNarrowedReturn.test` (and `ComprisesDottedMethodNarrowedReturn.test`) |
| 1107 | O | `500cfd04c1` | `ProjectFortress/compiler_tests/OverrideConditionalExtensionChecker.test` |
| 1108 | O | `500cfd04c1` | `ProjectFortress/compiler_tests/XXXObjectExpressionOverrideNothing.test` |
| 570 | O | `500cfd04c1` | `ProjectFortress/compiler_tests/XXXFunctionalMethodMeetObjectExpression.test` |
| 1097 | O | `500cfd04c1` | `ProjectFortress/compiler_tests/XXXObjectExpressionGetterReturnType.test` (its dotted form `XXXObjectExpressionDottedReturnType.test`) |

R-1146, R-1147, R-1267, R-1151, R-837, R-724, R-1166, R-1250 and R-770 stay open, rewritten or noted (above). `ledger.py landing-check dc5a8bd2c61d3ee972a67f429153cbd9dfa71760` prints 'dc5a8bd2c..HEAD: no finding', before and after `a9586c5786`.

## FACTS entries

Written with `record.py apply`, each from its rung's record.md, in its rung's commit:

- V (`96acaae71a`): F-439 added under "Landed semantics", walk's check of a unit's own overloads with its imported declarations where it refers to the name, and its comparison of no import that declares a name once; F-400, F-405, F-242, F-433 and F-429 rewritten to the true words of V's record.md, F-400's walk sentence stating the second skeptic's form (an override with static parameters of its own, `35b3eb4fc`), its detail pointing to V's SKEPTIC.md, "The second launch (judged `e3fcc0531`)".
- T (`bb5ae1091e`): F-440 added under "Landed semantics", the checker's typing of a `try`, a `typecase`'s variable, a nested tuple pattern, `outcome` and a numerals' array literal, its detail for the rebinding and `outcome`'s scope pointing to T's SKEPTIC.md, "Finding 1, ..." and "Finding 2, ...", the skeptic's fixes that its judge upheld; F-380, F-396 and F-408 rewritten.
- M (`f887682bd4`): F-441 added under "The harness and the gate", a refused Java import that stays in its JVM; F-268 rewritten (R-1158 fixed; the limit of R-1300, the skeptic's) and F-417 (a nested pattern's names bound compiled).
- O (`500cfd04c1`): F-442 added under "The checker and the one library", each object expression checked as a provider, its detail for the setters pointing to O's SKEPTIC.md, "Findings and fixes", the skeptic's fix `168a1c58e`; F-225, F-394, F-88 and F-80 rewritten.
- The gather (`a9586c5786`): F-71 rewritten. Its sentence "In the shorthand form the compiled checker does not narrow `x`: it refuses a clause that uses `x` as a `T`, and such a clause runs under walk only (R-460)", and its title's "only the clause-binding form gives it on both paths", were made false by T's fix of R-1128 and R-460, which T's record did not list; the entry now states the shorthand's narrowing at a clause below the variable's type and R-1294 for an intersection.

The FACTS citations that the batch's hunks moved: for each file that `git diff --name-only dc5a8bd2c HEAD` prints outside `explorations/`, 126 files, every FACTS entry that cites a line of it, by its whole path or its last parts, as `FILE:N` or `FILE:N-M`, was listed by a scan of `FACTS.md`; the only such entry is F-439, written by this gather against the merged tree (`interpreter/evaluator/BuildTopLevelEnvironments.java:179`, the `addOverload(..., true)` of an import that declares a name once), whose line holds. No entry is re-mapped. `record.py check --base 75ebeead1e` prints '0 failures'; what it reports beside are earlier entries' blocks.

## Each rung: the skeptic's fixes and rulings, and the gather's corrections

### Rung V, `rung-walk-overrides-imports` (`96acaae71a`)

- First launch: `eaa3114b7`, fix: a dotted call on a receiver assumed at a trait instantiates the trait's generic methods at its written static arguments, where `9dd37a250` stopped, 'No matches for instantiation of overloaded method tk' (`tests/AsIfDottedStaticArgsWalk.fss`). `b2e0d77bf`, correction: R-1146 stays open for a unit that never refers to the name (`tests/XXXImportedCoverExportedWalk.fss`), R-1289 and R-1290 with their tests. `8cab3b87e`, correction: `OverrideKeepsOtherOverloadsWalk` asserts that an object's override keeps an inherited generic method it does not override. `05a27725b`: `Specification/basic/inference.tex:342` names the ledger at row 762.
- Second launch: `35b3eb4fc`, defect: R-1109's fix left an object's generic override overriding nothing, so the inherited `f(x: ZZ32)` ran where the base ran the override ('B.f(n) A' where the base printed 'B.f(n) B'); `Constructor.overriddenBy` now reads an override with static parameters of its own on its declared domain (`Constructor.java:786-814`, `OverloadedFunction.instanceHolding`). `bc16f6191`, correction: its trait form under a bound that names a type stays, R-1291 with `tests/XXXTraitGenericOverrideWalk.fss`; REPORT.md and record.md brought up to the fix.
- No contested ruling. No `leftForGather` item. The sentences of the specification that V's fixes make false were edited by the rung (`99cb77a8d`; `changes.tex:2423-2425` and `inference.tex:340-342` on the merged tree).

### Rung T, `rung-checker-expressions` (`bb5ae1091e`)

- First launch: `4b6d14689`, fix, contested: R-1128's rebinding kept to a clause whose type is strictly below the variable's, since at an intersection programs that the base ran were refused, failed the JVM's verification or died (R-1072, R-1067, R-559); `32835391a`, fix, contested: `outcome` in scope of an ensures subclause's expression only, not the requires clause, a provided subclause or the invariant; `99ac99a17`, correction: R-460's case in `TypecaseNarrowsVariable`; `8382a4915`, corrections and rows R-1294, R-1295 and R-1296.
- The judge (`JUDGE.md`, "Decision: stands"): both contested fixes upheld, `e7e92911d`.
- Second launch: `f77ecf103`, correction: `compiler_tests/XXXOutcomeInNestedRequires` (R-1297, the judge's item 2 now run), a type parameter's case in `XXXTypecaseNarrowsToIntersection` and R-1294's claim, and R-1298.
- No `leftForGather` item. No sentence of the specification is made false (T's REPORT.md, "Sentences of the specification made false"). The gather's correction: F-71 (above).

### Rung M, `rung-codegen-fields-verification` (`f887682bd4`)

- First launch: `d3533f7b7`, correction: the expected failures of two defects that the skeptic's programs measured, `XXXTupleStaticArgDispatchCompiled` with its link test (R-1300) and `XXXTypecaseParenthesizedElementPattern` (R-1301); `78f56c1f2` and `d7bc999f9`, corrections of the record, R-368's line (the import, not the wrapper generator, refuses a public method over another Java package's type) and R-1301's notes.
- Second launch: `df9bcdc57`, correction: R-724's line names `makeTypeStructure`'s cast to `DeclaredMethod` (`OverloadSet.java:1359`), and REPORT.md says that the worktree held the base's build; `bfba1ab05`, correction: `TypecaseNestedPatternNameCompiled.fss:1` and REPORT.md cite of `typecase.tex` only what the section says.
- No contested ruling. No `leftForGather` item. No sentence of the specification is made false; R-724's clause is added to Appendix I's entry "Overloading with static parameters" (`changes.tex:3142-3145` on the merged tree). The gather's correction: R-724's walk sentence (above).

### Rung O, `rung-checker-overriding-export` (`500cfd04c1`)

- First launch: `168a1c58e`, defect: an object expression's setter was not checked against its getter, as a named object's is; `checkSetters` (`OverloadingChecker.scala:506-522`), `compiler_tests/XXXObjectExpressionSetterGetterType.test`; `cefbe38fa`, `ca96a6564` and `5b19a30c2`, corrections of a test's citation and the record, R-1303 and R-1304.
- Second launch: `95088e824`, correction: R-1097's dotted form, repaired by the rung, gets its gated test, `compiler_tests/XXXObjectExpressionDottedReturnType.test`; `5011159a5`, correction: R-770's new line `CONTESTED`, its case turning on the export section's note 2 against `apis.tex`, and two code citations past their members' ends; `73390d05e`, correction: REPORT.md names the whole-suite run on the head's code, `168a1c58e`'s.
- No contested ruling. No `leftForGather` item. The sentences of the specification that O's fixes make false were edited by the rung (`changes.tex:4493`, `:4589`, `:6589-6590` on the merged tree). The gather's correction: R-1304 (above).

### Text mismatches

None. O's, V's and M's edits of Appendix I each state its own path after the whole batch: no other rung's code reaches the clauses they took out or added, and V's fix of R-723 is named by no sentence of the specification (`grep -rn '~723\b' Specification --include=*.tex` prints nothing). T edits no text; its typing of a numerals' array literal at the numerals' default reads `Specification/basic/expressions/aggregate.tex:132` with P-173, as its REPORT.md says, and R-1151's open cases are T.worker.1's question.

## Files written from the journal

None. Each branch carried its REPORT.md, record.md and SKEPTIC.md, none of them only the word "committed", and no rung had a repair round, so no `journal-text.py` command ran. T's branch carries its JUDGE.md too, landed in T's commit.

## Not landed

None: every rung of this batch was approved and landed.

## Handover lines

- Rung V: Climb batch 38b rung V (`wip/rung-walk-overrides-imports`): walk's override keeps the declarations it does not override (R-1109), a generic method's types are read with its own static parameters (R-1126, R-760, R-723), a unit's own overloads are checked with its imports where it refers to the name (R-1146, left open for a unit that does not), and a dotted call's written static arguments leave a plain method out (R-744), also on a receiver assumed at a trait (the skeptic's fix); R-1147 and R-1267 stay open behind the library's QuickCheck and the Set and Map aggregate pair (R-1287, R-1288), their tests expected failures; the skeptic's R-1289 and R-1290 are walk's generic dotted method beside a plain one at a trait type and a functional method's written static arguments; the second skeptic's fix makes an override with static parameters of its own override what its declared domain holds, and R-1291 is its trait form under a bound that names a type.
- Rung T: Rung T of climb batch 38b: R-1156, R-1128 (with R-460), R-1165 and R-1162 fixed, R-1151 in part, each in its own commit with its test, the rebinding and `outcome`'s scope narrowed by the skeptic; R-837 not small, three sites, its line rewritten; R-1292 filed for run 1's review's finding 1, R-1293 for the seventeen suite programs' `else => v.asString`; R-1294, R-1295, R-1296, R-1297 and R-1298 for the skeptic's measured defects; the count and the distance unchanged on 26e4a735c and on the final code, e7e92911d.
- Rung M: Climb batch 38b's rung M fixed R-1104, R-1158 and R-1258 in `CodeGen.java`, each with its gated test, and reported R-724, R-1166 and R-1250 not small, each with its whole new line or note: R-724's fix reaches into `OverloadSet.generateCall`'s self handling (a probe passes), R-1166's cause is a pair-valued call at a parameter of type `Any` (a new `XXX` test), and R-1250's test cannot be gated while a refused Java import stays in its JVM (R-1299); `tests/TypecaseTypeOnlyElementWalk.fss` now passes compiled under both libraries.
- Rung O: Rung O of climb batch 38b: R-1094, R-1107, R-1108, R-570 and R-1097 fixed in the compiled checker (a redeclared dotted method's receiver read as its declaring type; an override read under a conditional extension's bound; each object expression checked as a provider); R-770 reported not small (the export check compares the component's desugared `abstract` with the api's declaration; note 2 against apis.tex, for the curator); R-1302 filed; count and distance 0, checker 133.8 s before, 127.4 s after. The skeptic added the object expression's setter check (`168a1c58e`) and filed R-1303 and R-1304; its second launch added the test of R-1097's dotted form (`95088e824`) and filed R-770's new line `CONTESTED`.

## Points to report

Every point below is reversible and holds no push (`holdsPush` false, `cannotBeUndone` false for each, by its rung's list). Lines are on the merged tree unless a commit is named.

### Rung V

- Each row's fix as made, by file and member (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/`): R-1109, `values/Constructor.java`, `finishInitializing` and `accumulateEnvMethods` (`:266-271`), and the second skeptic's `overriddenBy` for an override with static parameters of its own (`:786-814`); R-1126, R-760 and R-723, `values/GenericMethod.java`, `finishInitializing` (`:139-159`); R-1146 for a unit that refers to the name, `BuildTopLevelEnvironments.for_RewriteFnOverloadDecl`'s pass 2 (`BuildTopLevelEnvironments.java:137-147`) and `OverloadedFunction.checkedWithImports`; R-744, `values/DottedMethodApplication.java`, `genericOverloadsAt` and `typeApply` (`:171-205`), with the first skeptic's `:189-191`.
- Each test failing on the base and passing after: the failing runs at 18:48:41 to 18:50:00 UTC on `dc5a8bd2c` (V's REPORT.md, section 2); promoted `XXXOverrideKeepsOtherOverloadsWalk`, `XXXAsIfGenericMethodOverloadsWalk`, `XXXDispatchGenericMethodBesidePlain`, the team's `XXXgenericMethod1`, `2` and `3` (to `GenericMethodBesideAbstract1`, `2`, `3`) and `XXXGenericFunctionalMethodBesidePlainWalk`; `ImportsDuplicateSignatureWalk` and `OnDemandImportsMeetWalk` written plain and turned into expected failures (`ad7490902`).
- Rows not small: R-1147 and R-1267 (the check of a single import refuses `Library/QuickCheck.fss:478` and two team tests, R-1287, R-1288); R-1146 in part; R-1291, the second skeptic's.
- Each line of a test that changed: `ProjectFortress/tests/DispatchGenericMethodBesidePlain.fss:4` and `OverrideKeepsOtherOverloadsWalk.fss:1`, each comment line respelled with its assertions kept and new ones added; the promoted tests' component lines, as `GenericMethodBesideAbstract1.fss:12`.
- Walk's suite: `ant testSystem` on `35b3eb4fc`'s code, 'Tests run: 229 / 240 / 241 / 235, Failures: 0', 945 tests, 'BUILD SUCCESSFUL' (V's SKEPTIC.md, "Walk's suite after my fix").
- The sentences of the specification made false: `changes.tex:2423-2425` and `inference.tex:340-342`, R-760's, R-744's and R-1126's clauses taken out (`99cb77a8d`).
- Open rows that cite a file edited and stay (P-180; fork X3): V's REPORT.md, section 8, `Constructor.java`'s fourteen and `OverloadedFunction.java`'s twenty-six, each its own mechanism.
- Files edited beyond those named: the team's `ProjectFortress/tests/XXXgenericMethod1.fss`, `2`, `3` and R-723's test, renamed (`ce21edadb`); the skeptic's `XXXTraitGenericOverrideWalk.fss`. R-723 closed beyond the section's list.
- Reserved points of the section (a model line; a program of walk's suite that changes its verdict, besides the rung's tests; a value that walk prints that changes; a demo that no longer reaches its end): three reached, V.reserved.1 to V.reserved.3, below. No model line; the demos as above.

### Rung T

- Each row's fix as made, by file and member (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/`): R-1156, `Misc.scala`'s `STry` case (`:807`) and `Functionals.scala`'s `tupleJoin`, `numeralResult`, `joinNumerals` and `joinInto` (`:1472`, `:1530`, `:1546`, `:1568`); R-1151 in part, `Misc.scala`'s `SArrayElements` case (`:897-898`), `numeralsAtDefault` (`:1002-1023`) and `Misc`'s self type (`:60`); R-1128 with R-460, `Misc.scala`'s `STypecase` case (`:684`) and `checkClause` (`:341-349`), `cee49adc0` narrowed by `4b6d14689`; R-1165, `getTypeAndIdTyList` (`:291`); R-1162, `Decls.scala`'s `SFnDecl` case (`:226-253`) and `Misc.scala`'s `SContract` case (`:184-201`, `32835391a`).
- Each test failing on the base and passing after: `junit.sh` base runs on `dc5a8bd2c`, 'Right-hand side has type OR((),ZZ32), but declared type is ZZ32.', 'Any has no getter called asZZ32', 'Tests run: 6,  Failures: 6'; `ant testQuick` on the final code, 'Tests run: 1928, Failures: 0'; `ant testOneLibrary` on `e7e92911d`, 'Tests run: 78, Failures: 0'. Promoted `XXXTryFinallyValueCompiled`, `XXXTypecaseNestedTupleUnderAny`, `XXXEnsuresOutcomeBound`, each to its plain name.
- A row not small: R-837, three sites, its new line written (above).
- A test line whose pinned message changed, the team's: `ProjectFortress/compiler_tests/XXX9af.test:19-20`, before 'Could not assign an expression of type OR(NaturalNumeral[\\1,10,4\\],String) to variable z of type String.' at `Compiled9.af.fss:19:10-26:6`, after 'A finally clause has type NaturalNumeral[\\1,10,4\\], but it must have () type.' at `:25:7`; the verdict unchanged, green before and after.
- Run 1's review's finding 1: `compiler_tests/XXXOverrideReturnTypeTieNoValueCall.test`, passing on the base with today's message ('Ambiguous call to function println', 'Saw expected failure'); its row R-1292.
- The two stages and the checker's time: on `e7e92911d` the count '#total 0', equal to `compile-ladder/climb-batch-38/gate/checker-count.txt`, and 'DISTANCE SAME   0'; the count stage timed 172.2 s on the base and 173.3 s on `e7e92911d` (third worker launch), the skeptic's 'real 1m34.886s' and 'real 1m36.207s' (T's SKEPTIC.md, "The second launch: what I checked, and how").
- No sentence of the specification is made false.
- Open rows that cite a file edited and stay (fork X3): T's REPORT.md, "Points to report", 8; R-1286's way is the curator's (review-queue item 632).
- Files edited beyond those named: the team's `XXX9af.test`; inside `Misc.scala`, its self type and `numeralsAtDefault`.
- Reserved points of the section (a model line; a line of the library or of a team test whose verdict under the checker changes): none reached. No model line; the count and the distance are unchanged, and `XXX9af`'s verdict is unchanged.

### Rung M

- Each row's fix as made, by file and member (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`): R-1104, `forObjectDeclPrePass`'s field initialisation (`:5437-5486`) and the new `TupleBindingFields` (`:349-379`); R-1158, `generateTypeReference` (`:6899-6904`) and the new `generateTupleTypeReference`, `generateArrowTypeReference` and `generateElementTypeReference` (`:6983-7034`); R-1258, `bindElementsAndGenerateClauseBody` and `namesTupleElements`, and the new `bindElements` and `namesNestedElements` (`:2788-2844`).
- Each test failing on the base and passing after, the verifier on: `junit.sh` base run at 19:12:04 UTC, 'Tests run: 11,  Failures: 8'; `ant testQuick` at `9529a3f89`, 'Tests run: 1924, Failures: 0, Errors: 0'. Promoted `XXXFieldTupleBindingCompiled` and `XXXExtendsGenericAtNestedTuple`; `TypecaseNestedPatternNameCompiled` new; the promotions of `XXXGenericFunctionalMethodBesidePlain` (R-724) and `one_library_tests/XXXOneLibraryTryIgnorePair` (R-1166) undone; `XXXPairCallAtAnyCompiled` new.
- Rows not small: R-724 (its fix reaches `OverloadSet.generateCall` and `makeTypeStructure`), R-1166 (its cause the call's argument, not `forTry`'s frames), R-1250 (its test cannot be gated, R-1299, its fix reverted in `9529a3f89`).
- The compiled tracks and the onelibrary track on the final code: `ant testQuick` at `9529a3f89`, 'BUILD SUCCESSFUL', 1924, 86 and 263 tests, none failing; `ant testOneLibrary`, 'Tests run: 75, Failures: 0, Errors: 0'; no code changed after `9529a3f89`.
- Step 7's runner on three programs, at `9529a3f89`: 'LISTED	6	PASS 2	FAIL 4	LEAVES 0	GONE 0'; `tests/TypecaseTypeOnlyElementWalk.fss` passes under both libraries, `GenericFunctionalMethodsExcludingWalk.fss` and `GenericTraitFunctionalMethodsNestedWalk.fss` fail under both, 'ClassCastException' (R-724).
- No sentence of the specification is made false; R-724's clause added (`changes.tex:3142-3145`).
- Open rows that cite `CodeGen.java` and stay (P-180; fork X3): 44 open rows, M's REPORT.md, "Open rows that cite the files edited".
- Files edited beyond those named: none; `FortressMethodAdapter.java` and its helpers under `nativeHelpers/` edited and reverted, net unchanged.
- Reserved points of the section (a model line; a program of the compiled tracks that changes its verdict, besides the rung's tests): none reached. No model line; every track green and no `XXX` test turned red.

### Rung O

- Each row's fix as made, by file and member (`ProjectFortress/src/com/sun/fortress/scala_src/`): R-1094, `typechecker/OverloadingChecker.scala`, `declaredReceiverArrow` (`:241-250`) and `checkOverridingReturnType` (`:871`); R-1107, `useful/STypesUtil.scala`, `providedAndOverridden` (`:1701-1781`); R-1108, R-570 and R-1097, `checkProvider` (`:527-547`), `objectExpressions` (`:548-567`), `receiverOf` (`:258-263`) and `STypesUtil.allMethodsOfObjectExpr` (`:1947-1958`), and the skeptic's `checkSetters` (`:506-522`).
- Each test failing on the base and passing after: `junit.sh` base run, 'Tests run: 15,  Failures: 15,  Errors: 0'; `ant testQuick` on `168a1c58e`'s code, 'Tests run: 1926, Failures: 0', 'BUILD SUCCESSFUL'. Promoted `XXXSelfTypedMethodNarrowedReturn`, `XXXComprisesDottedMethodNarrowedReturn` and `XXXOverrideConditionalExtensionChecker`, each to its plain name; the skeptics' `XXXObjectExpressionSetterGetterType` and `XXXObjectExpressionDottedReturnType`.
- A row not small: R-770, its cause the component trait's desugared `abstract` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/AbstractDesugarer.java:42-45`) against the api's declaration (`ExportChecker.scala:969`), its line now `CONTESTED`.
- Each line of a test whose pinned behaviour changed, all the revival's: the promoted tests' keys; `compiler_tests/XXXFunctionalMethodMeetObjectExpression.test:1-3`, from 'compile_exception_contains=emitDesc of type AND(A,B) failed' to 'compile_err_contains=Invalid overloading of pick'. No team test's message changed: `XXX6h` and `XXXGetterReturnTypeNotSubtype` give the same message on the old code and the head ('OK (4 tests)'), and seventeen team object-expression tests typecheck the same.
- The two stages and the checker's time: on `307d8a238`, before the skeptic's fix, count '#total 0' and 'DISTANCE SAME   0', 133.8 s on the base and 127.4 s after; on the head `f2d2085e4` the skeptic's count, 'real 1m34.982s' on the base and 'real 1m41.931s' on the head, the tables equal to `compile-ladder/climb-batch-38/gate/checker-count.txt`.
- The sentences of the specification made false: R-1094's sentence twice and R-1107's clause taken out (`changes.tex:4493`, `:4589`, `:6589-6590`); `grep -rn '~1094\|~1107\|~1108\|~570\b\|~1097\|~770\b' Specification --include=*.tex` prints nothing.
- Open rows that cite a file edited and stay (P-180; fork X3): R-817, R-835, R-1073, R-545, R-813, R-814, R-894, R-918, R-1096 of `OverloadingChecker.scala`; R-307, R-470, R-853, R-1141, R-291 of `STypesUtil.scala`; each outside the members the section names.
- Files edited beyond those named: none; new tests only.
- Reserved points of the section (a model line; a line of the library or of a team test that the checker now refuses or now accepts; a team test's pinned message changed): none reached.

### The reserved points filed

Each landed with its default, as landed, by the coordinator's rule for a reversible reserved point; none is consequential (no model line, and no line of the library that microGPT calls: microGPT's components declare no `override` and no generic method, `explorations/coordinator/CLIMB-BATCH-38.md`, "The measures"), so none is an entry of `PLAN.md`.

- V.reserved.1: four programs of walk's suite change their verdict, besides the rung's own tests: the team's `ProjectFortress/tests/XXXgenericMethod1.fss`, `XXXgenericMethod2.fss`, `XXXgenericMethod3.fss` and the revival's `XXXGenericFunctionalMethodBesidePlainWalk.fss`, each 'Missing type T' on the old code, now load and pass, promoted to `GenericMethodBesideAbstract1.fss`, `2`, `3` and `GenericFunctionalMethodBesidePlainWalk.fss` (`ce21edadb`), by R-1126's and R-760's fix (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericMethod.java:139-159`). Default: as landed.
- V.reserved.2: values that walk prints where it stopped: R-744's own form, `Sm[\ZZ32\].distribute[\Lifted[\ZZ32\]\](Mx[\ZZ32\])`, prints `NoPair[Lifted[ZZ32]]` where it stopped, 'Don't actually resolve overloading of generic methods yet.' (V's REPORT.md, section 4), by `DottedMethodApplication.genericOverloadsAt` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/DottedMethodApplication.java:171-205`); and an object's override over an inherited `f(x: String)` now runs it, where walk stopped, 'Unification error' or 'Meet(String, Number) not a singleton' (V's SKEPTIC.md, "Programs, old against new"). Default: as landed.
- V.reserved.3: a value that walk prints changes: a trait's unbounded generic `override f[\U\](x: U)` now overrides an inherited `f(x: ZZ32)`, so the skeptic's `SkTraitGenOverride` prints 'B.f(n) M' where the base printed 'B.f(n) A' (V's SKEPTIC.md, "Programs, old against new", and finding 2), by `Constructor.overriddenBy` read on the declared domain (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:786-814`). Default: as landed.

## Items for the curator, and where each is in `PLAN.md`

Each was read against POSITIONS, FACTS, its ledger row, the batch record's forks and the batch workflow's manual before it was filed. None holds a launch. The list for the batch after is phase 4's list "Beside the steps" (PLAN, "Where we stand", "Next"); this gather's clauses close its lines "The checker", "Walk", "The library" and "Test edits that the static rules ask", each opening "Climb batch 38b's gather adds".

| Items | Where | Entry, by its opening words |
|---|---|---|
| O.worker.1, O.skeptic.1 | "Off the path, parked", "Climb batch 38b, listed for his review": whether a component's declaration without a body satisfies an api's by note 2 (`Specification/basic/components/source-code.tex:443`) or must be a definition (`apis.tex:251-255`) is settled by no entry; P-182 rules on a wider declaration, not on one without a body | "O.worker.1 and O.skeptic.1 of climb batch 38b's rung O, asked" |
| O.worker.2, O.skeptic.2 | settled by R-1107's own claim and reproducer: the row's claim is the checker's refusal, its reproducer the typecheck `XXXOverrideConditionalExtensionChecker`, promoted, and the compile's wall is R-1106's, whose new line names this override (`ProjectFortress/compiler_tests/OverrideConditionalExtensionChecker.test:1-3`); the close stands, no work owed | not filed |
| O.worker.3, O.skeptic.3 | settled by P-151 (a type is a conditional entry's type only where its condition holds), so a declaration that an unconditional entry also brings is inherited everywhere, as the checker's reading per entry has it (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1762-1772`); walk's run is R-1214's; its work on the list for the batch after, phase 4, "Walk" | "R-1214, walk's `override` that overrides an inherited declaration only by a conditional extension's bound" |
| O.worker.4, O.skeptic.4 | settled by P-26: the team's checker states the rule (`OverloadingChecker.scala` at `a874948ac`, `:291-304`; the team's `ProjectFortress/compiler_tests/XXX6h.test`), as the note of `Specification/basic/traits.tex:442` gives it; R-1304 rewritten `NEGATIVE-VERIFIED`; its work on the list, phase 4, "Walk" | "R-1304, walk's check at load that a setter's parameter type is its getter's return type" |
| T.worker.1, T.skeptic.2 | "Off the path, parked", "Climb batch 38b, listed for his review": P-173 names no aggregate's element as a place that fixes a type, and R-1151 is `CONTESTED`; no microGPT line writes a numerals' array literal | "T.worker.1 and T.skeptic.2 of climb batch 38b's rung T, asked" |
| T.worker.2, T.skeptic.3 | held already: "Off the path, parked", "Climb batch 38, listed for his review", judge-review.1 (review-queue item 632), and phase 4's "The checker" line, "R-1286 and the row of finding 1", which is R-1292; not written again | "judge-review.1 of climb batch 38's merged-diff review's judge, told and asked" |
| T.worker.3, T.skeptic.4 | settled by P-12 (walk's programs are checked after the switch-over) with the one library's and the specification's `Any`, which declares no `asString` (`ProjectFortress/LibraryBuiltin/AnyType.fsi:14`; `Specification/basic-lib/objects.tex`, "Objects"), as R-1274, R-1275 and R-1276 are respelled; its work on the list, phase 4, "Test edits that the static rules ask" | "R-1293, the seventeen programs of `ProjectFortress/tests/`" |
| T.worker.4, T.skeptic.5 | settled by fork X3 (`coordinator/CLIMB-BATCH-38.md:680`) and the judge's ruling 1 (`compile-ladder/rung-checker-expressions/JUDGE.md`, "Ruling 1"): R-1294 holds the rest; its work on the list, phase 4, "The checker" | "R-1294, a `typecase`'s variable narrowed at a clause whose meet with it is an intersection" |
| T.worker.5 | done in `bb5ae1091e`: the skeptic's second launch ran it (`f77ecf103` on T's branch), `compiler_tests/XXXOutcomeInNestedRequires.test` and R-1297 | not filed |
| T.skeptic.1 | settled by P-180 and `Specification/basic/functions.tex:519-521`, which scope an enclosing `outcome` over the whole ensures expression: way (a) is the repair, way (b) keeps the defect; its work on the list, phase 4, "The checker" | "R-1297, the contract's check split in `impls/Decls.scala`" |
| T.worker.6, T.skeptic.6 | "Off the path, parked", "Climb batch 38b, listed for his review": F-342 counts a join's branches among the places that fix no type, P-173 gives numerals that fix a type parameter their narrowest default, and no entry says which an `if`'s branches are | "T.worker.6 and T.skeptic.6 of climb batch 38b's rung T, asked" |
| V.worker.1, V.skeptic.1 | settled by P-26 read over the team's checker (`Functionals.scala:1894-1895`), as the owed checks read it (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, section 2) and as the batch record gives R-744 "left his list ... a default that informs him" (`coordinator/CLIMB-BATCH-38.md`, "The consequential fork"); R-1290's work on the list, phase 4, "Walk" | "R-1290, a call of a functional method that writes static arguments" |
| V.worker.2, V.skeptic.2 | settled by P-181 and `Specification/basic/components/source-code.tex:257-259`: the set that a unit declares and imports satisfies the overloading rules, so a unit that imports both excepts the one that it does not call, as R-101's `BIG CUP`; its work on the list, phase 4, "The library" | "R-1287 and R-1288, `Library/QuickCheck.fss:9-10`'s on-demand imports" |
| V.reserved.1, V.reserved.2, V.reserved.3 | landed at their defaults by the coordinator's rule for a reversible reserved point, not consequential (above) | not filed |

### The gather's own points

None. No rung's specification text disagrees with another rung's code (above).

### Not put into `PLAN.md`

None.

## Left for the coordinator and the skill writer

- Step 7's list (`explorations/compile-ladder/gate/suite-compiled.tsv`), as `coordinator/CLIMB-BATCH-38.md`, "After the landing", gives it after run 2: `tests/TypecaseTypeOnlyElementWalk.fss` passes compiled under both libraries at M's `9529a3f89` and goes back on the list under `one`; `GenericFunctionalMethodsExcludingWalk.fss` and `GenericTraitFunctionalMethodsNestedWalk.fss` stay off (R-724). The list still names V's renamed files `tests/XXXDispatchGenericMethodBesidePlain.fss`, `XXXOverrideKeepsOtherOverloadsWalk.fss` and `XXXgenericMethod1` to `3`, left to the gate, which drops a gone file (V's REPORT.md, section 8).
- Phase 4's "The checker" line names "R-1286 and the row of finding 1 of `reviews/batch-38-review.md`"; that row is R-1292.
- R-1304's question is settled by P-26 (above); a rung that repairs it closes it as a plain row.
- The skill's sentences that the batch makes false, for the skill writer: `references/compiler.md`, "The checker's gaps", the Return Type Rule's bullet, its sentences on an object expression's getter or dotted method (R-1097) and on a narrower return type below a self-typed trait (R-1094), both now false (O); `references/compiler.md`, "What the compiled path cannot compile yet", "Where a tuple's element type, or an arrow's parameter or result type there, is itself a tuple or an arrow type, as in `Holder[\((String, ZZ32), ZZ32)\]`, the code generator crashes (ledger R-1158)", now false (M). The rungs' rules for the skills: a gated compiled test may not assert a refused Java import (R-1299), and a public helper method over another Java package's unmapped type is refused by the import (M's REPORT.md, "For FACTS, commands, rules for the skills"); a pair-valued call at a parameter of type `Any` passes its second element (R-1166); a `typecase` clause ending in a numeral at a declared type meets R-340 at the link (T's REPORT.md, "Rules for the skills"); the old code cannot run a walk test whose apis are new in `test_library/` unless the program and its apis are copied into one folder (V's REPORT.md, sections 13 and 14).

## PLAN.md and review-queue.md lines that name a closed row

Printed after `a9586c5786` by `N=$(git diff -U0 dc5a8bd2c61d3ee972a67f429153cbd9dfa71760 HEAD -- explorations/fortress-gap-ledger.md | sed -n 's/^+| \([0-9]\{1,\}\) | .* | \(FIXED\|DUPLICATE\|RETIRED\) | .*/\1/p' | sort -un | paste -sd'|'); [ -z "$N" ] || grep -n -w -E "R-($N)" explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md`, the closed rows being 460, 570, 723, 744, 760, 1094, 1097, 1104, 1107, 1108, 1109, 1126, 1128, 1156, 1158, 1162, 1165 and 1258. None is changed here; each is for the coordinator's pass at the landing:

- `explorations/coordinator/PLAN.md:122` (R-723): phase 5's line on the code generator's gaps lists "724 (walk's side, R-723)" as open; R-723 is closed, R-724 stays.
- `explorations/coordinator/PLAN.md:262` (R-723, R-760): "The other candidates of item 18 ... open among them, R-444, ..., R-723, ..., R-760, ...": both closed.
- `explorations/coordinator/review-queue.md:19` (R-1094): "The batch after the three runs of climb batch 38 ... R-1094's dotted form, in run 2's rung O": done, R-1094 closed.
- `explorations/coordinator/review-queue.md:253` (R-1094): "Needed by: the batch after the three runs of climb batch 38, whose list repairs R-1094's dotted form ... climb batch 38b's rung O takes R-1094": done.
- `explorations/coordinator/review-queue.md:1020` (R-1094): item 610, "only the repair's batch is open; R-1094 holds it": the repair landed.
- `explorations/coordinator/review-queue.md:1025` (R-1094): item 615, "One sentence of Appendix I that no rung edited now names R-1094": rung O took that sentence out.
- `explorations/coordinator/review-queue.md:1046` (R-570): item 64, "R-570 holds the gap; no compiled program runs an object expression yet (R-375)": R-570 is closed; R-375 stays.
- `explorations/coordinator/review-queue.md:1441` (R-570): "the checker's half is R-570, a (c) item": closed.
- `explorations/coordinator/review-queue.md:1487` (R-460): "Parked lines that ask nothing: ... R-460; ...": closed.

## Revival changes, for the skill writer

Each rung's "Revival change" section, both its parts word for word, from its record.md as the branch holds it, its placeholders replaced by their rows' numbers.

### Rung V, `rung-walk-overrides-imports`: walk's overrides and imports

The change:

- The team's walk gathered no inherited declaration of a name that an object's `override` declaration names (`Constructor.java` at `a874948ac`, `:450`, `alreadyOverridden.contains(s)`). The tree now leaves out only the inherited declarations that the override overrides, whose parameter types lie strictly below its own, or, for an override with static parameters of its own, inside its declared domain, and keeps the others of the name: `tests/OverrideKeepsOtherOverloadsWalk.fss`. Reason: "Such a declaration overrides any inherited declaration with the same name ... whose parameter type ... is a strict subtype of the overriding declaration's parameter type" (`Specification/basic/traits.tex:673-677`); the compiled path keeps them (`compiler_tests/OverrideBridgesCompiled`); measured: 'Unification error: Closure/Constructor for f param 1 (other:Number) got arg "s" of type String'.
- The team's walk read a generic method's parameter types without its own static parameters (`GenericMethod.java` at `a874948ac`, `:133`, "Inject type parameters into environment as symbolics", left as a TODO), so an object or trait that overloads a generic method beside a plain one, and a receiver assumed at a trait of two generic dotted methods, stopped, 'Missing type T'. The tree reads them with the static parameters as symbolic types: `tests/DispatchGenericMethodBesidePlain.fss`, `AsIfGenericMethodOverloadsWalk.fss`, `GenericFunctionalMethodBesidePlainWalk.fss`, `GenericMethodBesideAbstract1.fss`. Reason: "A set of overloaded declarations, some or all of which have static parameters, is a valid overloading when every pair $d_1$, $d_2$ of them satisfies the following three rules" (`Specification/advanced/overloading.tex:543-545`), which these pairs satisfy, and the compiled checker accepts each of these programs against the one library (`fortress typecheck`, no message).
- The team's walk checked a unit's own declarations of a name as a set apart from the declarations it imports, so an imported declaration at their meet did not cover it. The tree checks them in one set where the unit refers to the name: `tests/ImportedCoverMeetRuleWalk.fss`. Reason: "The set of all declarations that are declared or imported (either explicitly or on demand) by a component must satisfy the overloading rules" (`Specification/basic/components/source-code.tex:257-259`).
- The team's walk stopped at a dotted call that writes static arguments to a name that its receiver overloads by a plain method and a generic one, 'Don't actually resolve overloading of generic methods yet.' (`DottedMethodApplication.java` at `a874948ac`, `:130`). The tree runs the instances of the generic methods whose static parameters take the arguments, the plain method left out: `tests/DottedStaticArgsPlainBesideGenericWalk.fss`. Reason: the team's checker types such a call only against the declarations that the arguments instantiate ("Check all the overloadings and filter out any that have the wrong number or kind of static parameters.", `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1894-1895`), and the team's walk runs a top-level call so (`OverloadedFunction.java`'s factory of instances).

Provenance: the rows R-1109, R-1126, R-760, R-1146 (for a unit that refers to the name) and R-744 of climb batch 38b's rung V, by its fork V1's defaults; R-723 closed with R-760's fix; the reading of written static arguments is F-433's, from the owed checks of climb batch 35b's review (`explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, section 2), under P-26, which the curator has not decided.

### Rung T, `rung-checker-expressions`: the checker's typing of expressions

**The change.**

- The team's compiled checker typed a `try` as the join of its block's, its `catch` clauses' and its `finally` clause's types (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:755` at a874948ac, 'the resulting type is the join of try, catches, and finally'), and its test `compiler_tests/XXX9af.test` pinned the assignment error that the join gave a `finally 4`. The tree checks the finally block at `()` and types the `try` by its block and `catch` clauses (`compiler_tests/TryFinallyValueCompiled`; `XXX9af.test` now pins 'A finally clause has type NaturalNumeral[\1,10,4\], but it must have () type.'). Reason: `Specification/basic/expressions/try.tex`, "Try Expressions": "The type of this expression block must be ()", and the type of a `try` "is the union of the type of the try block and the types of all the right-hand sides of the catch clauses".
- The team's compiled checker typed the variable of a `typecase` without a binding at its original type in every clause, binding only a clause's own name at the meet (`impls/Misc.scala:326-336` at the team's a874948ac), so with `v: Any` the clause `ZZ32 => v.asString` was refused, 'Any has no getter called asString'. The tree rebinds it in each clause whose type is strictly below its own, at that type, the meet of the two (`compiler_tests/TypecaseNarrowsVariable`); at an intersection it keeps its type (R-1294). Reason: `typecase.tex`, "Typecase Expressions": "within that clause, the static type of the variable is the intersection of its original type and the guarding type"; walk runs such a clause.
- The team's compiled checker refused as unreachable a tuple pattern nested at an element of static type `Any` (`impls/Misc.scala:306` at a874948ac, `getTypeAndIdTyList`). The tree reads it against a tuple of `Any` (`compiler_tests/TypecaseNestedTupleUnderAny`). Reason: a value of `Any` can be a tuple, and walk takes the clause for `(3, ("k", 4))`.
- The team's compiled checker checked a function's contract with no binding of `outcome` (`impls/Decls.scala:196` at a874948ac), 'Variable 'outcome' not found'. The tree binds it at the function's return type in each ensures subclause's expression (`compiler_tests/EnsuresOutcomeBound`, `XXXOutcomeOutsideEnsures`). Reason: `functions.tex`, "Function Contracts", `:519-522`, "A outcome variable is implicitly bound to a return value of the function and is in scope of the expression preceding the provided subclause".
- `Specification/basic/expressions/aggregate.tex`, "Array Expressions", types an array literal at "the union type of the types of the element expressions". The tree types a literal whose elements are all numerals at the narrowest default type that holds them all, so `[1 2.5]` is an `Array1[\RR64,0,2\]`, not one of the union of `ZZ32` and `RR64` (`one_library_tests/OneLibraryNumeralArrayLiteral`). Reason: a numeral takes its default where nothing fixes its type, and numerals that one type parameter takes together take the narrowest default that holds every value (P-173); walk binds `g: RR64[3] = [0.0 1.0 3.14]`, which the checker refused.

**Provenance.** Rung T of climb batch 38b (`explorations/coordinator/CLIMB-BATCH-38.md`, section 4, T), fork T1's default, for rows R-1156, R-1128, R-1165, R-1162 and R-1151; the array literal's reading follows P-173.

### Rung M, `rung-codegen-fields-verification`: the code generator's object methods, fields and frames

Revival change: none. Each fix makes the compiled path do what the specification says and walk already does (a field's tuple binding evaluated once, `objects.tex`, "Field Declarations"; an instance of a generic trait at a nested tuple or arrow; a `typecase` clause's nested names bound): no rule of the language changes, and no source of the team is departed from but the team's code generator, whose failures these were.

### Rung O, `rung-checker-overriding-export`: the checker's overriding, object expressions and export check

The change: the team's compiled checker checked the overloading, override and return-type rules per provider only for the named traits and objects of a unit (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala`, its loop over `compilation_unit.typeConses`), and planned to lift object expressions to named objects (`AbstractMethodChecker.scala:217`, "This doesn't work, but the eventual plan is to lift all object expressions to become top-level objects with generated names."). The tree now checks each object expression as a provider too: an `override` there that overrides nothing, a pair of functional methods that only it provides with nothing at their meet, a getter or a dotted method that widens the inherited one's return type, and a setter whose parameter type is not its getter's return type are refused (`compiler_tests/XXXObjectExpressionOverrideNothing`, `XXXFunctionalMethodMeetObjectExpression`, `XXXObjectExpressionGetterReturnType`, `XXXObjectExpressionDottedReturnType`, `XXXObjectExpressionSetterGetterType`). The reason: the rules of `Specification/basic/traits.tex`, "Method Declarations", and of the Meet Rule apply to every type that provides methods, and walk refuses at load the `override` that overrides nothing and the pair with nothing at its meet ('Invalid override of f in *objectexpr_ObjectExpr ...', 'Invalid overloading of pick'). (The review's correction: the record.md text said that walk refuses all five programs; walk runs the widened getter or dotted method, as it does in a named object (R-1305), and the setter (R-1304), `compile-ladder/rung-checker-overriding-export/SKEPTIC.md`, the table of the second launch, `Sk2OeWidenDotted`, and of the first, `SkOeSetter`.)

Provenance: ledger R-1108, R-570 and R-1097; fork O1 of `explorations/coordinator/CLIMB-BATCH-38.md`, "Forks the batch takes" ("each object expression is checked as a provider, as a named object is"); climb batch 38b, rung O. The changes for R-1094 and R-1107 restore what the specification and the revival's own decisions (P-146, P-157, P-151) already said, and depart from no team source.
