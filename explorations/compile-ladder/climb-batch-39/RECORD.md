<!-- The gather's record of climb batch 39, run 1 of explorations/coordinator/CLIMB-BATCH-39.md: the order of the rungs, their commits on main, the rows and entries written, the merged tree's tests, demos and specification build, the points to report, the items for the curator and where each is, and each rung's revival change for the skill writer. -->

# Climb batch 39: the gather's record

Run 1 of `explorations/coordinator/CLIMB-BATCH-39.md`, rungs G, P, L and K, cut from `d503b733f2`. The gather started from `190640f2dc` on `main`, the record's commits after the base among it; nothing is merged and each branch stays as it is. One launch of the gather worked the batch. Two launches of the worker role worked rung G, and two rung K, each its second taking the first's commits after a restart of the machine (G's REPORT.md, "Two launches"; K's REPORT.md, its opening paragraphs).

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| K | `rung-checker-c5-forms` | `5c2cc11ee7` | `412121e44a` |
| P | `rung-compiled-pair-dispatch` | `10b62e3ff2` | `85e55f6722` |
| L | `rung-library-scalar-float` | `901ae26b94` | `87057ad27f` |
| G | `rung-compiled-generic-bridges` | `f193a83f5d` | `6798813cd3` |

Then `0b248f94dd`, "Close the rows climb batch 39 fixed", and this record's commit.

## The rungs applied, in order

K, P, L, G. No rung lands only with another (`landsOnlyWith` is empty in this batch). Read from `git diff d503b733f2...<branch>` per branch before anything was applied, no file of the code, the library or the tests is shared; G, P and K share one file, `explorations/compile-ladder/gate/suite-compiled.tsv`, and L shares no file with any rung. The lowest line each edits there:

| File | K | P | G |
|---|---|---|---|
| `explorations/compile-ladder/gate/suite-compiled.tsv` | 156 (after 155) | 177 (after 176) | 318 (after 317) |

So K goes before P, and P before G, against the manifest's order G, P, L, K for those three. L shares no file and keeps its third place in the manifest's order. No pair is ordered both ways and no cycle arises. The gather's corrections of `Specification/appendices/changes.tex`, owed by K and P, went into K's and P's commits, each at its own text.

## Conflicts

None. Every hunk of the four patches applied cleanly with `git apply --3way --index`: K's two lines of `suite-compiled.tsv` above P's one and G's three, each at its own text.

## The lines that another rung's hunks moved

- `explorations/compile-ladder/gate/suite-compiled.tsv`: K's two lines and P's one above G's three move G's `tests/restTest.fss`, `restTest2.fss` and `restTest2a.fss` to `:321-323` on the merged tree (`:318-320` on G's branch); K's two lines move P's `tests/ReplicaTest.fss` to `:179` (`:177` on P's branch); K's two stay at `:156` and `:159`.
- No other file is edited by two rungs, and no file that a rung's record cites at a line was moved by another rung's hunk. The rungs' REPORT.md and SKEPTIC.md files keep the lines of their branches, as written; this record, the rows that the gather wrote, the FACTS entries and the gather's entries in `PLAN.md` cite the merged tree.

## The tests on the merged tree

The build of the merged tree (`ant compileAll` on the code of `6798813cd3`, 'BUILD SUCCESSFUL', 'Total time: 58 seconds', both caches folders started again, empty) and the library order (five compiles, `rc=0` each, five jars in `default_repository/caches/bytecode_cache`) came first. Then each landed rung's tests, as the rung last ran them:

- Walk, one call: `explorations/compile-ladder/rung-inference-walk/harness-one.sh /home/user/fortress/tmp/gather/h39` on `ProjectFortress/tests/XXXSubscriptAssignTupleIndexWalk.fss` (K), `SizedScalarExtensionWalk.fss`, `StrToFloatWalk.fss`, `XXXMatrixScalarOwnNumberType.fss` (L) and `XXXGenericMethodWrittenBoundsWalk.fss` (G); no rung has a walk `.test` file:

      # harness-one 2026-12-09T03:55:45Z; tree 6798813cd3; nproc=4; load 2.68 0.83 0.88; ...; FORTRESS_THREADS=4; cache empty
       OK Saw expected exception
      OK (5 tests)

- `compiler_tests`, one call, the compile and link tests first: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh gather39c ProjectFortress/compiler_tests` on K's seven files (`ExportCoverGenericSameReturn`, `FieldInitializerReadsEarlierFieldLink`, `GenericReferenceBesideGenericCall`, `ObjectFieldWithoutType`, `XXXExportCoverGenericWiderReturn`, `XXXFieldInitializerReadsEarlierField`, `XXXObjectExpressionFieldWithoutType`), P's twelve (`DispatchGenericTupleArmLink`, `DispatchMethodArmRungGLink`, `DispatchMethodArmRungG`, `GenericBesidePlainStaticLink`, `GenericBesidePlainStatic`, `InheritedGenericBesidePlainMethodLink`, `OverloadedMethodTupleParameterCompiledLink`, `OverloadedMethodTupleParameterCompiled`, `XXXDispatchGenericTupleArm`, `GenericInstanceReturnOnlyLink`, `XXXGenericInstanceReturnOnly`, `XXXInheritedGenericBesidePlainMethod`), L's `ExclusionSizedVectorScalar` and G's seven (`GenericNarrowThroughLaterSupertrait`, `InheritedGenericMethodCalledByNameLink`, `InheritedGenericMethodCalledByName`, `NullaryBigOperatorArgument`, `OverrideBridgeInheritedTargetLink`, `OverrideBridgeInheritedTarget`, `TupleBridgeThroughLaterSupertrait`):

      . run ProjectFortress/compiler_tests/TupleBridgeThroughLaterSupertrait (543ms) PASS
      OK (39 tests)

- `other_compiler_tests`, one call, the two team tests that P's and G's FACTS entries name: `ONE_JVM=1 ... junit.sh gather39o ProjectFortress/other_compiler_tests toops.test GenMet567.test`:

      . run ProjectFortress/other_compiler_tests/toops (555ms) ss
      . run ProjectFortress/other_compiler_tests/GenMet5 (591ms) b cat
      OK (11 tests)

- `one_library_tests`, one call, `FORTRESS_LIBRARY=one ONE_JVM=1 ... junit.sh gather39one ProjectFortress/one_library_tests` with `OneLibraryComponents.test` first, then K's two, P's seven, L's four and G's nine, each run test after the link test of its component:

      . run ProjectFortress/one_library_tests/XXXOneLibraryRangeTwoDimensionSubscript (1600ms) REACHED
      PASS
      Did not see expected failure
      Tests run: 47,  Failures: 1,  Errors: 0

  The one failure is rung P's expected failure of R-1351, a two-dimensional range subscripted by a pair: on the merged tree it runs, repaired by G's forwarding of a later supertrait's tuple-joining bridges (`laterSupertraitBridges`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1331-1379`), as P's record expected it might. By P's settled item (P.worker.1, P.skeptic.1), the gather promoted it to `ProjectFortress/one_library_tests/OneLibraryRangeTwoDimensionSubscript` (its `.fss`, `.test` and `Link.test`, the `println("REACHED")` dropped as G's promotions drop it, every assertion kept), and ran the pair again on the same tree: `FORTRESS_LIBRARY=one ONE_JVM=1 ... junit.sh gather39p ProjectFortress/one_library_tests OneLibraryRangeTwoDimensionSubscriptLink.test OneLibraryRangeTwoDimensionSubscript.test`:

      . run ProjectFortress/one_library_tests/OneLibraryRangeTwoDimensionSubscript (2255ms) PASS
      OK (3 tests)

  Its red run on the base is P's (P's REPORT.md, "The tests, failing and passing" and "Programs run old against new", `ProbeRange2D`: 'AbstractMethodError: Receiver class RangeInternals$CompactFullRange2D ...' on the old code and on P's). Every other test of the call passed, its expected failures seen.

No whole track ran: the gate's `testFast` and `testSystem` run them on this code.

## The demos and the specification

- The 52 team demos under walk, after the last edit of code (rung L edits the interpreter's library): the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", run as `bash tmp/run-demos.sh tmp/gather/demos39` from 03:55 to 04:24 UTC on `6798813cd3`'s code, while the merged tree's tests and the specification's build ran beside it:

      demos: 52 run, 52 reached their end
      EXIT=0

  `Generator2Demo` reached its end on this run, 'max sum of subs of x filtered by flat4 and ascending = 5' (R-986 stops it on some of its random data). So no demo stops by the batch's change. The run of `tennisRanking` writes `ProjectFortress/demos/tennis051707`, its output file, which the gather removed.

The specification, built once on `main`'s text after its last edit, P's commit `85e55f6722` (`cd Specification/fortress && ./ant genSource && ./ant tex`): 'BUILD SUCCESSFUL' twice, and `grep -c 'LaTeX Warning: Reference\|LaTeX Warning: Label .* multiply defined\|LaTeX Warning: There were multiply-defined labels\|^! Undefined control sequence' Specification/fortress/fortress.log` printed 0. The PDF is copied to `tmp/gather/fortress-batch-39.pdf` for the commit stage; the build's files were removed. No commit after it changes `Specification/`.

## Rows opened

| Row | Rung | Section | Claim |
|---|---|---|---|
| 1349 | K | 12 | compiled, an object's field whose initializer reads a field declared before it dies when the object is built, 'NoClassDefFoundError: CONST', with or without types (`compiler_tests/XXXFieldInitializerReadsEarlierField.test`) |
| 1350 | K | 12 | the compiled checker refuses an object expression's field declared without a type, 'Cannot handle (LValue ...' (`compiler_tests/XXXObjectExpressionFieldWithoutType.test`) |
| 1351 | P | 9 | compiled against the one library, a two-dimensional range subscripted by a pair dies, `r[(2,3)]` for `r = (1,2)#(3,4)`, 'AbstractMethodError ... CompactFullRange2D'; closed on the merged tree by G's commit, its test promoted (`one_library_tests/OneLibraryRangeTwoDimensionSubscript.test`) |
| 1352 | P | 5 | compiled against the one library, a list comprehension dies at its unwrapping, 'CastError' at `upward`'s cast, since `CVSingleton(a: Any)` makes `Singleton[\Any\]` (`one_library_tests/XXXOneLibraryListComprehension.test`) |
| 1353 | P (skeptic) | 5 | a compiled dispatch method's generic arm whose member's one parameter is a pair dies at its call, 'ClassCastException' to the one-parameter arrow (`compiler_tests/XXXDispatchGenericTupleArm.test`) |
| 1354 | P (skeptic) | 5 | an object's own method beside a generic method that it inherits dies compiled where a call reaches the inherited arm, 'IndexOutOfBoundsException' in the class loader (`compiler_tests/XXXInheritedGenericBesidePlainMethod.test`) |
| 1355 | L | 5 | the compiled checker refuses a generic operator between a type that extends a self-typed trait at itself and the type's element, beside the trait's own operator; closed by L's commit (`compiler_tests/ExclusionSizedVectorScalar.test`) |
| 1356 | L (skeptic) | 9 | under walk, a `Matrix` at a program's own number type raises `CastError` at each operation that casts `map`'s result to `Matrix`, the scalar `DOT`, `+`, `-`, `MIN` and `MAX` among them (`tests/XXXMatrixScalarOwnNumberType.fss`) |
| 1357 | G | 12 | compiled against the one library, a `String` read through `Indexed[\Char,ZZ32\]` dies at `indices`, 'AbstractMethodError': the payload object's class lacks its traits' classes' bridges (`one_library_tests/XXXOneLibraryRunStringIndicesThroughIndexed.test`) |
| 1358 | G (skeptic) | 4 | under walk, a dotted call that writes a generic method's static argument does not read the declarations' bounds (`tests/XXXGenericMethodWrittenBoundsWalk.fss`) |

Each was added with `ledger.py add` from its rung's `record.md`, its placeholder (`NEW-K-1`, `NEW-K-2`, `NEW-P-1` to `NEW-P-4`, `NEW-L-1`, `NEW-L-2`, `NEW-G-1`, `NEW-G-2`, in that order) replaced by its number in the rung's REPORT.md and SKEPTIC.md before the rung's commit; no test or code file cited a placeholder. The rung's `record.md` named each section; for `NEW-P-1` and `NEW-P-2`, whose record left 5 or 9 to the gather, 1351 went to 9 beside R-1234 and 1352 to 5 beside R-1278.

## Rows rewritten or noted

- R-1054, R-699 and R-538 (P): the rung's whole new lines; R-1054's one-library sites widened to `Array2`, `Array3`, `FullRange2D` and `FullRange3D` before its close; R-699's death moved past load, 'NoClassDefFoundError: P$RTTIc'; R-538's death gone, its wrong instance kept.
- R-1342 (L): narrowed to its `Vector` half, `NEGATIVE-BOUNDED`, its reproducer `one_library_tests/XXXSizedScalarExtensionVectorChecked.test`; its `Matrix` half landed.
- R-1264 (L): its library instance gone with R-1263's fix, its claim the rung's probe `ExportExtraOverload`, reproducer `none`.
- R-1152 (L, the skeptic's probe): the double rounding through `strToFloat` added to its claim; it stays `CONTESTED`.
- R-52 (L's skeptic, left for the gather): `RETIRED`. Its claim, that the library's `Vector` and `Matrix` carry a user element type in full under `extends Number`, is falsified under walk: a matrix's `scale` at `value object Nm extends { Number, MultiplicativeRing[\Nm\] }` raises `CastError` at `Library/FortressLibrary.fss:3137` at the base, and a matrix plus such a number since L's change (R-1356), by R-729's cause; its reproducer the skeptic's `tests/XXXMatrixScalarOwnNumberType.fss`. A narrower positive claim was not written, since the claim's other parts were not run again on this tree.
- R-1280 (G): not small; the rung's whole new line as its skeptic corrected it, `library bug (library)`, `NEGATIVE-VERIFIED`, its reproducer `one_library_tests/XXXOneLibraryRunRangeEvery.test`.
- R-1171 (G): noted, `L07Mat2` with the verifier off now writes `m[i,j] :=` and dies at its read.
- The merged-diff review's corrections, by `ledger.py rewrite`: R-1171, whose line said that the library's matrices stop first at R-1054 with the verifier on, false since P's commit (P's REPORT.md, "The ladder": `V04bMatSized` and four more stop at R-1171 with the verifier on); R-1356, whose line said that a matrix dies at load compiled, false since P's commit, now on both paths (the gate's step 7: compiled under the one library the run raises `CastError` at the sized `+`); R-1342, its notes cut, and `tests/SizedScalarExtensionWalk.fss:8-23` named, which the gate's step 7 shows refused compiled under the one library by its cause.

## Rows closed

Each by its rung's commit on `main` and its test, which passed on the merged tree above (`0b248f94dd`):

- K, `412121e44a`: R-837, `compiler_tests/ObjectFieldWithoutType.test`; R-1174, `one_library_tests/UnsizedRankTwoSubscriptAssign.test`; R-1341, `one_library_tests/VarargsReturnFromApi.test`; R-1339, `compiler_tests/GenericReferenceBesideGenericCall.test` (fork K1 at its default, below); R-1332, `compiler_tests/XXXExportCoverGenericWiderReturn.test` (its form: the refusal).
- P, `85e55f6722`: R-1054, `compiler_tests/OverloadedMethodTupleParameterCompiled.test` (also `one_library_tests/OneLibraryRunMatrixSizes.test`, `OneLibraryRunRankThreeArray.test`); R-1278, `one_library_tests/OneLibraryRunCovariantAppend.test`; R-496, `compiler_tests/GenericBesidePlainStatic.test`; R-495, `compiler_tests/DispatchMethodArmRungG.test`, its close noting that its notes' other case is R-1354.
- L, `87057ad27f`: R-1343, `tests/StrToFloatWalk.fss` (also `one_library_tests/OneLibraryRunStrToFloatExponent.test`); R-1263, `one_library_tests/OneLibraryRunPrintTupleFour.test`; R-1355, `compiler_tests/ExclusionSizedVectorScalar.test`.
- G, `6798813cd3`: R-1169, `compiler_tests/NullaryBigOperatorArgument.test`; R-643, `compiler_tests/InheritedGenericMethodCalledByName.test`; R-1170, `one_library_tests/OneLibraryRunArrayMapThroughArray.test`; R-1234, `compiler_tests/TupleBridgeThroughLaterSupertrait.test`; R-1140, `one_library_tests/OneLibraryRunAssertMessage.test`; R-1281, `compiler_tests/OverrideBridgeInheritedTarget.test`; and R-1351, rung P's row, which G's forwarding repairs on the merged tree, by the promoted `one_library_tests/OneLibraryRangeTwoDimensionSubscript.test`.

Not closed: R-1342, its `Vector` half; R-1280, not small, its repair the library's. `ledger.py landing-check d503b733f2` printed 'd503b733f..HEAD: no finding'.

## FACTS entries

- K (`412121e44a`): F-452 added ("The compiled checker sees a subscripted assignment only as the method call that the desugaring before it writes ..."), the rung's hand-over; F-282 rewritten (the cover reads the covering return type at the covered declaration's instance, R-1332's fix), F-365 (the row lift's form now linked and run, and the retry's second pass at fork K1's default), F-370 (a varargs parameter's return type from the api).
- P (`85e55f6722`): F-453 added ("A compiled dispatch method's arm for a member whose one parameter is a tuple tests and passes the tuple as the dispatch method takes it."); F-376 rewritten, its subject widened to R-1278's cast, as the rung's record gave it; F-378, F-136, F-273, F-443, F-449, F-450 and F-451, each sentence that the record quoted as false, in its words.
- L (`87057ad27f`): F-454 added ("The compiled checker's exclusion test reads as empty a meet whose constraint makes a type parameter equal to a trait type that holds it."); F-75 (the positional rule's comparison of a size with a type parameter, R-1342) and F-119 (the scalar extension is sixteen declarations) rewritten.
- G (`6798813cd3`): F-455 added ("A compiled class holds the bridges of each of its supertraits, the first or a later one ..."), the landed form with the second worker launch's bounds comparison (`deddc90f83` on the branch) and its two limits; F-436, F-443 and F-451 rewritten in the record's words, F-443 gaining R-1357's death.
- Step 7: no entry re-mapped. Each FACTS citation of a file that `git diff --name-only d503b733f2 HEAD` prints was read against `git diff -U0 d503b733f2 HEAD` on that file: the only citations of lines that a hunk moved are this batch's own new entries, F-452 to F-455, which cite the merged tree; every other citation is above every hunk of its file (`Library/FortressLibrary.fss:1153`, `:2007`, `:2809`; `Specification/basic/overloading.tex:149-151`) or at the team's commit (`a874948ac:Library/FortressLibrary.fss:4290-4294`, `a874948ac:Library/FortressLibrary.fsi:2469-2477`).

## Each rung: the skeptic's fixes and rulings, and the gather's corrections

### Rung K, `rung-checker-c5-forms` (`412121e44a`)

- Two launches of the worker. Skeptic's corrections, no fix of the code: `5915177b73` (R-837's third site, the field checker extended with each field at its checked type, gated: R-1349's test pair's earlier field now leaves out its type, `compiler_tests/XXXFieldInitializerReadsEarlierField.fss`); `7e7e41f530` (R-1339's test links and runs its program, its asserts at 4 now checked); `227259bb9d` (walk's half of review-queue item 579, `tests/XXXSubscriptAssignTupleIndexWalk.fss`, for run 3's rung V, and the record's finding 10); `94445f8407` (F-365's sentence on the row lift, false once the test runs, quoted in the record with its words).
- No contested ruling. No `leftForGather` item.
- The gather's corrections: the specification sentences that K's REPORT.md, section 5, lists, in its words, each clause read against the code: `Specification/basic/inference.tex:149-157` (the retry's second pass, `retypedApplication`, `impls/Functionals.scala:1309-1361`), the Appendix I Change sentence of `revival-expected-contexts` (`changes.tex:2521-2528`, the same clause) and R-1332's Effect (`changes.tex:4920-4925`, `ExportChecker.returnBelowAtInstance`, `ExportChecker.scala:647-662`); K's REPORT.md, section 13, now points to this record's revival changes, since `record.md` is folded and not landed.

### Rung P, `rung-compiled-pair-dispatch` (`85e55f6722`)

- One launch. Skeptic's corrections, no fix of the code: `1c35da5da7` (`OverloadedMethodTupleParameterCompiled.fss:5-9`: `Pairs` restored to R-1054's own case, 12 and 99, the calls at `Any` moved to `PairsAtAny`, the comments inside `run()` dropped); `315e6bb7d2` (R-1353 and R-1354, each with an `XXX` run test and its link test, and the record's findings and limits that name them).
- No contested ruling. No `leftForGather` item.
- The gather's corrections: the two sentences on R-496 that P's REPORT.md, "Sentences of the specification made false", lists, in its words: the `revival-dispatch` box (`Specification/basic/overloading.tex:347-348`) keeps its first half, and the Effect's sentence (`changes.tex:3454-3455` at the base) goes, each checked against `compiler_tests/GenericBesidePlainStatic`, which passes above. On the merged tree, R-1351's expected failure promoted and R-1351 closed (above).

### Rung L, `rung-library-scalar-float` (`87057ad27f`)

- One launch. Skeptic's corrections, no fix of the code: `1649403777` (the revival change's account of the team's `strToFloat`, R-140's overflow and R-1152's double rounding named; findings 8 and 9, R-1356 and R-1152's new line); `1d05fa64e8` (R-1356's home-2 test `tests/XXXMatrixScalarOwnNumberType.fss`, the row `NEGATIVE-VERIFIED` with it).
- No contested ruling.
- `leftForGather`: R-52, retired as above.

### Rung G, `rung-compiled-generic-bridges` (`6798813cd3`)

- Two launches of the worker; the second repaired the first's R-1140 form (`deddc90f83` on the branch), which `ant testQuick` showed turning two team tests of `other_compiler_tests/GenMet567` red. Skeptic's correction, no fix of the code: `38ca7961ed` (R-1280 recorded in home 2, `library bug (library)`, with `one_library_tests/XXXOneLibraryRunRangeEvery.test`, its whole new line; walk's defect of a written static argument, R-1358, with `tests/XXXGenericMethodWrittenBoundsWalk.fss`).
- No contested ruling. No `leftForGather` item.

### Text mismatches

None. No rung edits the specification; the gather's corrections state what the landed code does, and no rung's code disagrees with another rung's text.

## Files written from the journal

None. Each branch carried its REPORT.md, record.md and SKEPTIC.md, none of them only the word "committed", and no rung had a repair round or a judge, so no file was composed. No rung has a decision record. Each `record.md` was folded and not landed.

`filesMissing`: none.

## Not landed

None: every rung of this batch was approved and landed.

## Handover lines

- Rung K: Rung K (climb batch 39, run 1) landed R-837, R-1174, R-1341, R-1339 (fork K1, default (a)) and R-1332 in the compiled checker, stages unchanged at 0 and 0, and filed R-1349 (a field initializer that reads an earlier field, the code generator's) and R-1350 (an object expression's field without a type, `impls/Misc.scala`); the specification's `inference.tex:149-155` and Appendix I's `changes.tex:4920-4923` said less than the checker does, and the gather's corrections in its commit (`inference.tex:149-157`, `changes.tex:2521-2528`, and R-1332's Effect, `:4938-4943` after the review's corrections) say what it does.
- Rung P: Rung P landed R-1054 (the tuple arm of a dispatch method, in both its forms) and R-1278 (a generic arm's answer cast to the range), which also closed R-495 and R-496 and moved R-699; the one library's matrices and rank-3 arrays load with the verifier on, and on P's branch, before G's fixes of R-1234 and R-1170 were merged, the ladder's 32 programs behind R-1054 met R-1234 (19), R-1171 (5), R-1170 (2) and R-1173 (1), 5 running; R-1351, a 2-D range's pair subscript, filed as an expected failure, runs on the merged tree by G's forwarding, its test promoted and the row closed (`0b248f94dd`), and R-1352, a list comprehension's unwrapping at `CVSingleton`'s `Any`, is the wall behind R-1278 for `simpleBig`; `tests/ReplicaTest.fss` joins the compiled suite's list.
- Rung L: Climb batch 39 rung L landed `strToFloat`'s exponent (R-1343), String's `||` at four to six in the api (R-1263), the exclusion test's fixed-point reading (R-1355) and a `Matrix` and a number that keep the matrix's size (R-1342's half); R-1342's `Vector` half waits, P-45's positional rule refusing the top-level form, with functional methods of trait `Vector` the way within the record (REPORT.md, section 4).
- Rung G: Climb batch 39, rung G: the code generator fixes R-1169, R-643, R-1170, R-1234, R-1140 and R-1281 (`compiler/codegen/CodeGen.java`: forOpExpr, genericMethodFinderName, laterSupertraitBridges, overrideBridges); the ladder's rank 1 runs compiled (`L10SumArr`, `L11MaxArr`, `L14VecArith`), `V05Times` to `V11Log` stopped on G's branch only at the matrices' load wall (R-1054), which P's commit repairs, and pass with the verifier off, and `L07Mat2` with the verifier off stops at the read (R-1171); R-1280 stays open, its cause traced to the library's `LeftRange2D`; a payload object's missing bridges filed as R-1357.

## Points to report

Every point below is reversible and holds no push (`holdsPush` false, `cannotBeUndone` false for each, by its rung's list). Lines are on the merged tree unless a commit is named.

### Rung K

- Each row's fix as made: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Thunker.scala:86-96`, `:131-155` (`typedFields`); `impls/Decls.scala:160-181`; `impls/Functionals.scala:1309-1361` (`retypedApplication`, `counted`), `:1902-1962` (`subscriptAssignmentAtOneIndex`, `checkMethodInvocation`); `ApiTypeExtractor.scala:138-158` (`forParams`); `ExportChecker.scala:633-664` (`returnBelow`, `returnBelowAtInstance`).
- Each test failing on the base and passing after: K's REPORT.md, section 2, and SKEPTIC.md, section 5; promoted `compiler_tests/XXXObjectFieldWithoutType` to `ObjectFieldWithoutType` (`ProjectFortress/compiler_tests/ObjectFieldWithoutType.test:1-6`).
- Each line of a test whose asserted value changed: `ObjectFieldWithoutType.test:3-6` (was `compile_err_contains=Must provide type for initializer`; now `compile`, `link`, `run`, `run_out_contains=PASS`) and `ObjectFieldWithoutType.fss:13-14` (asserts total 6 and `sz` 5; was total 5).
- A library line that the checker now accepts: `Library/PureList.fss:499`, K.reserved.1 below.
- The stages and the checker's time: count `#total 0`, equal to `climb-batch-38c/gate/checker-count.txt`; distance 'DISTANCE SAME   0'; the count stage 128.5 s on the base and 144.6 s on the change (worker), 104.7 s and 112.8 s (skeptic), results equal (K's REPORT.md, section 7; SKEPTIC.md, section 1).
- The sentences of the specification made false: `inference.tex:149-155` and `changes.tex:4920-4923` at the base, false, and `changes.tex:2519-2525`, incomplete; corrected by the gather in K's commit (above).
- Open rows that cite a file edited stay (P-180; fork X3): K's REPORT.md, section 11 (`Decls.scala`: R-773, R-1010, R-781; `Functionals.scala`: 25 rows; `ExportChecker.scala`: R-769, R-770, R-834, R-835, R-836, R-844, R-1264, R-1348).
- Files edited beyond those named: `explorations/compile-ladder/gate/suite-compiled.tsv:156`, `:159` (two programs that pass under the one library on the base and the head alike); the skeptic's `ProjectFortress/tests/XXXSubscriptAssignTupleIndexWalk.fss:1`.

### Rung P

- Each row's fix as made: R-1054 in `OverloadSet.generateCall` (the descriptor's count, the one-value tuple arm, the elements' offset) and the new `pushTupleElements`; R-1278 in `OverloadSet.armResultIsCastToRange` and the new `namesStaticParameter` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1451-1500`, `:1550`, `:1887-1892`, `:1904-1907`, `:1931-1947`, `:2102-2128`).
- Each test failing on the base and passing after: P's REPORT.md, "The tests, failing and passing", and SKEPTIC.md, "What I checked", item 2; promoted `XXXOverloadedMethodTupleParameterCompiled` to `OverloadedMethodTupleParameterCompiled`, `XXXGenericBesidePlainStatic` to `GenericBesidePlainStatic` and `XXXDispatchMethodArmRungG` to `DispatchMethodArmRungG`.
- The ladder's programs of the rows, on P's branch (`44676da5ae`), before the merge: of the 32 behind R-1054's load wall, 5 run (`L13Sizes`, `V14Transpose3`, `V16TransposeOp3`, `V19Row3`, `V16bTransposeOp3Api`), 19 stop at R-1234, 5 at R-1171, 2 at R-1170 and 1 at R-1173 (P's REPORT.md, "The ladder"). G's commit repairs R-1234 and R-1170 on the merged tree; the ladder's run on the landed build is the coordinator's (below).
- Each line of a test whose asserted value changed: `ProjectFortress/compiler_tests/XXXGenericInstanceReturnOnly.test:3`, `run_out_does_not_contain=REACHED` to `run_out_contains=REACHED`; the promoted tests' keys `REACHED` or `VerifyError` to `link`, `run`, `run_out_contains=PASS`, every assertion kept; `OverloadedMethodTupleParameterCompiled.fss:5-19` keeps `Pairs` with 12 and 99 and adds `PairsAtAny` and `TwoPairs`.
- The sentences of the specification made false: `Specification/basic/overloading.tex:347-349` and `Specification/appendices/changes.tex:3454-3455` at the base; corrected by the gather in P's commit (above).
- Open rows that cite a file edited stay (P-180; fork X3): R-509, R-854, R-851, R-448, R-499, R-538, R-699, R-724, R-1086, R-1228 (P's REPORT.md, "Points to report") and R-1353.
- Files edited beyond those named: the three sibling compiler tests (R-495, R-496, R-699), `explorations/compile-ladder/gate/suite-compiled.tsv:179`, and the skeptic's six files in `ProjectFortress/compiler_tests`: `XXXDispatchGenericTupleArm.fss` and `.test`, `DispatchGenericTupleArmLink.test`, `XXXInheritedGenericBesidePlainMethod.fss` and `.test`, `InheritedGenericBesidePlainMethodLink.test`.
- Reserved points reached: P.reserved.1 to P.reserved.3, below. `other_compiler_tests/toops` went red at `d227cd852b` and green on the final code, so its net change is none (it passes above).

### Rung L

- Each row's fix as made, each declaration added: `Library/FortressLibrary.fss:4905-4922` (`strToFloat`); `Library/FortressLibrary.fsi:2883-2890` and `Library/FortressLibrary.fss:3313-3343` (`Matrix`'s `+`, `-`, `MIN` and `MAX` with a `T`, both ways); `Library/FortressLibrary.fsi:2658-2660` (`String`'s `||` at four to six); `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:516`, `:529-556` (`forcesCycle`).
- Each test failing on the base and passing after: L's REPORT.md, section 2, and SKEPTIC.md, "What I checked", item 2; `SizedScalarExtensionWalk` is a guard, green on the base and the head; `XXXSizedScalarExtensionVectorChecked` is green on both and was shown red once.
- The row not small: R-1342's `Vector` half, refused by P-45's positional rule (`ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:201-215`; `OverloadingChecker.scala:1008-1011`); its whole new line above.
- R-1342's refusal by the checker: R-1355, the bounds reading giving `X = T = Vec[\T,s\]`, which the unifier refuses as a fixed point (`typechecker/Formula.scala:733-736`), read as not empty; repaired at `TypeSchemaAnalyzer.scala:516`, `:529-556`.
- Each line of a test or of the library whose text changed: `ProjectFortress/tests/StrToFloatWalk.fss:1` (the comment; its five asserts kept, five added); `Library/FortressLibrary.fsi:2867-2870` and `:2875-2877` (the block's comments); L's REPORT.md, section 11.
- The stages and the checker's time: count `#total 0`, `#crash none`, equal to `climb-batch-38c/gate/checker-count.txt`; distance 'DISTANCE SAME   0'; timing 1m47.930s on the base and 2m1.267s on the change (worker), 1m37.447s and 1m39.748s (skeptic), tables and `run.txt` equal.
- The sentences of the specification made false: none. F-119 was false; rewritten (above).
- Open rows that cite a file edited stay: R-853, R-1264 (rewritten), R-1152 (rewritten), R-923, R-729 (L's REPORT.md, section 10).
- A file edited beyond those named: the skeptic's `ProjectFortress/tests/XXXMatrixScalarOwnNumberType.fss`, a walk test.
- Reserved points: walk's choice at microGPT's `v + c` and `c - v` is unchanged, since no `Vector` declaration landed ('v-max 0.0 0.0 vector true', old = new); at a `Matrix` of the eight number types, a view of `PView`'s shape and a transposed matrix among them, old = new at 1 and 4 threads (`MatrixScalarProbe`); no program of the gated tracks changes its verdict or its printed value (the 20 matrix tests of `ProjectFortress/tests/`, 'OK (20 tests)'; `ArrayScalarExtension`, `printTests` and `TransposedMatrixAndFreeze` print alike on the old and the new code under walk). One behaviour of the reserved kind outside the gated tracks: L.reserved.1, below.

### Rung G

- Each row's fix as made: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:6246-6267` (`forOpExpr`), `:3375-3397` and `:8016-8017` (`genericMethodFinderName`, `forMethodInvocation`), `:1121-1129` and `:1313-1431` (`dumpMethodChaining`, `laterSupertraitBridges`, `parameterTypesAtInstance`, `genericNarrowingFinder`), `:1287-1311` (`overrideBridges`), `:1907` (`dumpOverloadedMethodChaining` calls `genericNarrowingFinder`).
- Each test failing on the base and passing after: G's REPORT.md, "The failing runs and the passing runs"; promoted `compiler_tests/XXXInheritedGenericMethodCalledByName` to `InheritedGenericMethodCalledByName`, `one_library_tests/XXXOneLibraryRunAssertMessage` to `OneLibraryRunAssertMessage`, `compiler_tests/XXXOverrideBridgeInheritedTarget` to `OverrideBridgeInheritedTarget`; the expected failures `one_library_tests/XXXOneLibraryRunRangeEvery.test` and `tests/XXXGenericMethodWrittenBoundsWalk.fss` (the skeptic's) and `one_library_tests/XXXOneLibraryRunStringIndicesThroughIndexed.test` (R-1357).
- The row not small: R-1280 (`Library/RangeInternals.fss:266`, `:646`, `:749-751`; `Library/FortressLibrary.fsi:2406`); its whole new line above.
- The ladder's programs of the rows, on G's branch (`deddc90f83`), before the merge: `L10SumArr`, `L11MaxArr` and `L14VecArith` 'stage=passes'; `V05Times` to `V11Log` 'stage=classload verifier-off=passes' (R-1054, which P's commit repairs); `L07Mat2` 'stage=classload verifier-off=fails' at the read (R-1171) (G's REPORT.md, "Programs run old against new"; before: `compile-ladder/plan-38/probes/ladder.md:42`, `:46`, `:48`, `:52`, `:69`).
- Each line of a test whose asserted value changed: none; the three promotions removed `println("REACHED")` and renamed components and keys.
- The sentences of the specification made false: none (`grep -rn '~1169\b\|~643\b\|~1170\b\|~1234\b\|~1281\b\|~1140\b\|~1280\b' Specification --include=*.tex` prints nothing).
- Open rows that cite a file edited stay (P-180; fork X3): G's REPORT.md, "Open rows that cite the edited file": 46 rows cite `CodeGen.java`; R-1140 and R-1281 close, 44 stay.
- Files edited: `CodeGen.java` and the rung's tests; `explorations/compile-ladder/gate/suite-compiled.tsv:321-323`; nothing under `Library/` or `ProjectFortress/LibraryBuiltin/`; beyond the section's folders, the skeptic's walk test `ProjectFortress/tests/XXXGenericMethodWrittenBoundsWalk.fss:1` and `one_library_tests/XXXOneLibraryRunRangeEvery.fss:1` with its two `.test` files.
- Reserved points reached: G.reserved.1 and G.reserved.2, below; `other_compiler_tests/GenMet567` went red at `f87befa433` and green at `deddc90f83`, so its net change is none (it passes above).

### The reserved points filed

Each landed with its default, as landed, by the coordinator's rule for a reversible reserved point (`explorations/coordinator/climb-batch-workflow.md`, "Reserved points."); none is consequential (no model line; no line of the library that microGPT's three programs call changes its answer at the eight number types), so none is an entry of `PLAN.md`.

- G.reserved.1: `tests/restTest.fss`, `tests/restTest2.fss` and `tests/restTest2a.fss` (`SUM x` over a varargs parameter, R-1169's form) pass compiled under the one library, where the old code died 'IncompatibleClassChangeError: Class ...FVoid does not implement ...'; they join step 7's list at `explorations/compile-ladder/gate/suite-compiled.tsv:321-323`, by `forOpExpr` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:6246-6267`). Default: as landed.
- G.reserved.2: on the merged tree, a two-dimensional range subscripted by a pair runs compiled under the one library, `r[(2,3)]` giving `(3, 5)` (`ProjectFortress/one_library_tests/OneLibraryRangeTwoDimensionSubscript.fss:6-9`), where the base and P's branch died, 'AbstractMethodError: Receiver class RangeInternals$CompactFullRange2D ...', by `laterSupertraitBridges` (`CodeGen.java:1331-1379`); rung P's expected failure turned red, 'Did not see expected failure', and the gather promoted it (`0b248f94dd`), closing R-1351. Default: as landed.
- P.reserved.1: `tests/ReplicaTest.fss` passes compiled under the one library, where the base printed its four `OK` lines and died, 'VerifyError: Bad local variable type' in `Array2`'s dispatch (R-1054); it joins step 7's list at `explorations/compile-ladder/gate/suite-compiled.tsv:179`, by `OverloadSet.generateCall` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1451-1500`). Default: as landed.
- P.reserved.2: `compiler_tests/XXXGenericInstanceReturnOnly` loads, prints `REACHED` and dies, 'NoClassDefFoundError: P$RTTIc', where the base failed verification, 'VerifyError: Bad return type'; its key rekeyed (`ProjectFortress/compiler_tests/XXXGenericInstanceReturnOnly.test:3`), by `armResultIsCastToRange` (`OverloadSet.java:2102-2128`); R-699 rewritten. Default: as landed.
- P.reserved.3: `tests/simpleBig.fss` compiled under the one library dies later, 'CastError' at `upward`'s cast (`Library/CovariantCollection.fss:15-17`, R-1352), where the base died at `APPCOV`'s cast, 'ClassCastException' (R-1278); it is on step 7's list neither before nor after. Default: as landed.
- L.reserved.1: under walk, a `Matrix` at a program's own number type plus a number raises `CastError` at the rung's sized `+` (`Library/FortressLibrary.fss:3315`), where the base's unsized block answered a plain `Array2` with the right elements: `matrix[\Nm,2,2\](Nm(5)) + Nm(2)` for `value object Nm extends { Number, MultiplicativeRing[\Nm\] }` (`ProjectFortress/tests/XXXMatrixScalarOwnNumberType.fss`; R-1356); at the eight number types walk answers the same values and a `Matrix` before and after. Default: as landed.
- K.reserved.1: the checker now accepts `Library/PureList.fss:499` (`ls = leafSize(a) + leafSize(b)`, a field without a type), and the one-library compile of `PureList`, which stopped there, reads the whole component and refuses 64 errors at 63 lines from `:101` to `:979` (`explorations/compile-ladder/rung-checker-c5-forms/REPORT.md:32-41`); `PureList` is in neither stage; by `Thunker.typedFields` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Thunker.scala:131-155`). Default: as landed.

## Items for the curator, and where each is in `PLAN.md`

Each was read against POSITIONS, FACTS, its ledger row, the batch record's forks and the batch workflow's manual before it was filed, and given the test of the brief's "Points to report": only a fork or an ask is filed for him. None holds a launch. The list for the batch after is phase 4's list "Beside the steps" (PLAN, "Where we stand", "Next"); this gather's clauses close its lines "The checker", "Walk", "The code generator" and "The library", each opening "Climb batch 39's gather adds".

| Items | Kind | Where | Entry, by its opening words |
|---|---|---|---|
| K.worker.1, K.skeptic.1 | ask (two ways, the default reads P-51 anew) | "Off the path, parked", "Climb batch 39, listed for his review" | "K.worker.1 and K.skeptic.1 of climb batch 39's rung K (R-1339, closed by the batch; fork K1 ...", review-queue item 648 |
| K.worker.2, K.skeptic.2 | settled fix, done | the gather's corrections in K's commit | done in `412121e44a` |
| K.worker.3, K.skeptic.3 | settled fix (`Specification/basic/objects.tex`, "Field Declarations") | phase 4, "The checker" | "Climb batch 39's gather adds ...: R-1350, an object expression's field declared without a type" |
| K.worker.4, K.skeptic.4 | settled fix (`objects.tex:303-309`) | phase 4, "The code generator" | "Climb batch 39's gather adds ...: R-1349, an object's field initializer that reads a field declared before it" |
| K.worker.5, K.skeptic.6 | form | "Left for the coordinator", below | not filed |
| K.skeptic.5 | settled fix (P-156; the triage's answer to item 579) | phase 4, "Into climb batch 39, beside its target", held already: "The review-queue triage's 33 fixes, by area", run 3's rung V (`coordinator/CLIMB-BATCH-39.md`, section 4, V) | not written again |
| P.worker.1, P.skeptic.1 | settled fix (fork G1's forwarding) | done on the merged tree: the test promoted, R-1351 closed | done in `0b248f94dd` |
| P.worker.2, P.skeptic.2 | settled fix (P-48) | phase 4, "The library" | "Climb batch 39's gather adds ...: R-1352, a compiled list comprehension that dies at its unwrapping" |
| P.skeptic.3 | settled fix (fork P1, F-378, `overloading.tex`, "Overloading Resolution") | phase 4, "The code generator" | "R-1353, a dispatch method's generic arm whose member's one parameter is a pair" |
| P.skeptic.4 | settled fix (`overloading.tex`, "Applicability to Dotted Method Calls") | phase 4, "Beside the steps", the line that held the defect already (`PLAN.md:111`), its row's number added by a clause in this record's commit | "From the generic-`distribute` probe ...", its clause "Climb batch 39's gather adds ...: its row is R-1354" |
| P.skeptic.5 | settled fix (P-180) | the skill writer's at the landing, as `coordinator/CLIMB-BATCH-39.md`, "For the skill writer", "After run 1", lists it; "Left for the coordinator", below | not filed |
| L.worker.1, L.skeptic.1 | settled fix (P-27, P-45) | phase 4, "The library" | "R-1342's `Vector` half, `+`, `-`, `MIN` and `MAX` between a `Vector[\T,n\]` and a `T` declared as functional methods of trait `Vector`" |
| L.worker.2, L.skeptic.2 | settled fix (`Specification/basic/components/source-code.tex:442-447`) | phase 4, "The checker" | "R-1264, the export check's leniency" |
| L.skeptic.3 | settled fix (`Specification/basic/expressions/aggregate.tex:152-155`, `:165-166`) | phase 4, "The library" | "R-1356, `array1` and `array2` building a vector or a matrix at a program's own number type" |
| G.worker.1, G.skeptic.1 | settled fix (`Specification/basic/traits.tex:583-592`, `:640-643`, `:678-679`) | phase 4, step 2's other walls, held already (`PLAN.md:55`) | "The other walls of a compiled run under the one library that F-443 names: ... R-1280, a rank-2 range's `every`" |
| G.worker.2, G.skeptic.2 | settled fix (`traits.tex:583-592`) | phase 4, "The code generator" | "R-1357, a payload object's class, as `FlatString`'s over `FJavaString`" |
| G.skeptic.3 | settled fix (`Specification/advanced/overloading.tex:536-538`, P-45) | phase 4, "Walk" | "Climb batch 39's gather adds ...: R-1358, a dotted call that writes a generic method's static argument" |
| G.reserved.1, G.reserved.2, P.reserved.1, P.reserved.2, P.reserved.3, L.reserved.1, K.reserved.1 | landed at their defaults by the rule for a reversible reserved point, not consequential (above) | this record, "The reserved points filed" | not filed |

### The gather's own points

None. No rung's text disagrees with another rung's code, and no item that this gather found leaves two defensible answers: R-52's retirement follows from its skeptic's runs and the ledger's template (`RETIRED`, "a source's claim falsified here"), and R-1351's promotion from rung P's settled item.

### Not put into `PLAN.md`

None.

## Left for the coordinator

- `coordinator/CLIMB-BATCH-39.md`, "After the landing": the ladder run again on the landed build (`compile-ladder/plan-38/probes/ladder.sh`), its count and its walls reported to the curator, since the merged tree holds G's and P's fixes together, which neither rung's ladder run saw (the 32 programs behind R-1054 met R-1234 and R-1170 on P's branch, which G repairs; the merged tree also runs R-1351's subscript); PLAN's phase 4 line for run 1 and "Next"; the review queue's fork K1, queued already as item 648 (`explorations/coordinator/review-queue.md:20`, `:74`), at its default as landed; the post-batch review.
- Step 7's list (`explorations/compile-ladder/gate/suite-compiled.tsv`), as the record gives it after run 1: no program leaves it; G's `tests/restTest.fss`, `restTest2.fss` and `restTest2a.fss` (`:321-323`), P's `tests/ReplicaTest.fss` (`:179`) and K's `tests/NumeralTypeStaticArgumentWalk.fss` and `tests/NumeralTypeWrittenWalk.fss` (`:156`, `:159`) joined it in the rungs' commits; L's `tests/StrToFloatWalk.fss` was on it already (`:183`). The gate's commit stage lands the list it rewrites.
- K.worker.5 and K.skeptic.6, a question of form: the compiled suite's driver links only programs that import a `test_library` helper (`explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh:91-96`), so a program that imports a `Library` component outside the fourteen, as `tests/SkipListTest.fss`, always dies at that component's class; linked by hand, `SkipListTest` stops at `Library/PureList.fss`'s 64 errors (K.reserved.1). For the coordinator's tools.
- The skill's passage that the batch makes false, for the skill writer, as `coordinator/CLIMB-BATCH-39.md`, "For the skill writer", "After run 1", lists it (P.skeptic.5, settled by P-180): `references/compiler.md`, "Traps of the compiled path", "an object's method overloaded at a pair and at another type fails the JVM's verification (ledger R-1054). Give the two methods two names;", false since P's commit.
- The FACTS entries that `coordinator/CLIMB-BATCH-39.md`, "For the record-landing workflow", "After run 1", names (F-443, F-451, F-436, F-378, F-449, F-450, F-282, F-370) are rewritten in the rungs' commits (above); `ledger.py landing-check` finds none that states a row's status otherwise. P-27, P-41, P-51, P-157, P-180 and P-182 stay true.
- `PLAN.md:55` holds R-1280 among step 2's other walls, whose repair G traced to the library (`Library/RangeInternals.fss:646`, `BoundedRange2D` answering its own `every`, settled by `Specification/basic/traits.tex:583-592`); the merged-diff review's corrections add to the line that its repair is the library's (G.worker.1, G.skeptic.1). `PLAN.md:111`, which held R-1354's defect with no row, gains the row's number in this record's commit (P.skeptic.4).
- A defect read in the code with no run that shows it: P's SKEPTIC.md:19, `namesStaticParameter` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2114-2128`) reads type and size references only, so a `bool` or `opr` static parameter of the arm in its return type is not read. The probe owed: a compiled dispatcher with a plain principal member beside a generic arm whose declared return type names the arm's own `bool` or `opr` static parameter, linked and run with the verifier on, to see whether the arm's answer is still cast to a class named at that parameter. No row: no run shows it.
- Every new row of this batch that stays open has a home on the list for the batch after: R-1349, R-1350, R-1352, R-1353, R-1356, R-1357 and R-1358 in the clauses of the rungs' commits, R-1354 in the clause of this record's commit at `PLAN.md:111`; R-1351 and R-1355 are closed.

## PLAN.md and review-queue.md lines that name a closed row

Printed after `0b248f94dd` by `N=$(git diff -U0 d503b733f29d7f3df06653c40233f484219a9623 HEAD -- explorations/fortress-gap-ledger.md | sed -n 's/^+| \([0-9]\{1,\}\) | .* | \(FIXED\|DUPLICATE\|RETIRED\) | .*/\1/p' | sort -un | paste -sd'|'); [ -z "$N" ] || grep -n -w -E "R-($N)" explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md`, the closed rows being 52, 495, 496, 643, 837, 1054, 1140, 1169, 1170, 1174, 1234, 1263, 1278, 1281, 1332, 1339, 1341, 1343, 1351 and 1355. None is changed here; each is for the coordinator's pass at the landing. Line numbers are of this record's commit.

- `explorations/coordinator/PLAN.md:46` (R-1169, R-643, R-1170, R-1140): phase 4's step 2, "Rank 1: R-1169, a nullary big operator as another call's argument ...; R-643, a `Vector`'s `+` and `-`; and R-1170, ... also the cause of R-1140", states rank 1 as to come; G closed all four.
- `explorations/coordinator/PLAN.md:47` (R-1054): step 2's "Ranks 2 and 3: R-1054's form in the library's own `Array2` and `Array3`, the model's first wall ... then R-1234, the write `m[i,j] :=` on `Matrix`, and R-1171": R-1054 (P) and R-1234 (G) are closed; R-1171 stays, run 2's.
- `explorations/coordinator/PLAN.md:55` (R-1278): step 2's other walls, "The other walls of a compiled run under the one library that F-443 names: R-1278, a dispatch method's generic arm cast at the arm's own return type; R-1279; R-1280 ...": R-1278 is closed by P; R-1279, R-1280 (its repair now traced to the library), R-1161 and R-995 stay.
- `explorations/coordinator/PLAN.md:94` (R-1332): "Into climb batch 39, beside its target", "The export check's cover of a generic declaration: ... filed R-1332 and R-1333 ...; R-1332's gated test is owed here": K closed R-1332 with `compiler_tests/XXXExportCoverGenericWiderReturn.test`; R-1333 stays, run 2's.
- `explorations/coordinator/PLAN.md:95` (R-837): "The checker" line, "R-837, an object's field without a type": R-837 is closed by K; the line's other rows and this gather's added clause stay.
- `explorations/coordinator/PLAN.md:96` (R-1332): "R-1332, the export check's cover with no return clause at a generic declaration: ... the check is to refuse the component ...": done by K, R-1332 closed.
- `explorations/coordinator/PLAN.md:98` (R-1054, R-1281): "The code generator" line, "R-1166, a pair-valued call at a parameter of type `Any`, beside R-1054" and "R-1106, R-1230 and R-1281, `override` with static parameters and a bridge through a supertrait other than the first": R-1054 (P) and R-1281 (G) are closed; R-1166, R-1106 and R-1230 stay.
- `explorations/coordinator/PLAN.md:111` (R-495): "From the generic-`distribute` probe (`perf-probes/generic-distribute/REPORT.md` section 7; R-495's family): ... dies at the generic arm in the class loader": R-495 is closed by P; the defect the line names stays, now R-1354.
- `explorations/coordinator/PLAN.md:132` (R-495, R-496): phase 5's line on the code generator's other gaps, "generic dotted methods' dispatch (R-495), a dispatcher that is not a template (R-496), and R-499's answers, repaired beside R-496's": R-495 and R-496 are closed by P's R-1278 cast; R-499 stays.
- `explorations/coordinator/PLAN.md:379` (R-1339): this gather's entry for K.worker.1 and K.skeptic.1, "R-1339, closed by the batch": the row is closed, the question on fork K1 stands.
- `explorations/coordinator/review-queue.md:20` (R-1339): item 648 at the queue's head, "A generic function passed at an arrow-typed parameter beside a generic call (R-1339) ... Default: instantiated": landed at that default; the question stands.
- `explorations/coordinator/review-queue.md:74` (R-1339): item 648's entry, "C5 met it: `app(half, v)` checks, `app(half, same(v))` is refused, and walk runs both": the call now checks, links and runs (`compiler_tests/GenericReferenceBesideGenericCall`).
- `explorations/coordinator/review-queue.md:78` (R-1339): item 648's home, "R-1339; `coordinator/CLIMB-BATCH-39.md`, section 3, fork K1; P-51": R-1339 is closed.
- `explorations/coordinator/review-queue.md:398` (R-1054): item 584, "Three tuple forms that still fail on the compiled path (R-1054, R-1055 and R-1056)": R-1054 is closed by P; R-1055 and R-1056 stay.
- `explorations/coordinator/review-queue.md:497` (R-1174): item 579, "Fix for climb batch 39: R-1174, the compiled half on the unsized `Array`; no row for walk's half": R-1174 is closed by K; walk's half has its expected failure `tests/XXXSubscriptAssignTupleIndexWalk.fss`, for run 3's rung V.
- `explorations/coordinator/review-queue.md:541` (R-496): item 159, "R-499 holds it, and PLAN's phase 5 repairs it beside R-496's dispatcher": R-496 is closed by P; R-499 stays.

## Revival changes, for the skill writer

### Rung K, `rung-checker-c5-forms`: the checker's forms that C5 met

#### The change

1. A field without a type. The team's compiled checker refuses an object's field declared without a type, 'Must provide type for initializer' (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Thunker.scala:91` at `a874948ac`). The tree now gives such a field its initializer's type, for the object's methods, its later fields and its getter (`compiler_tests/ObjectFieldWithoutType`). The reason: the grammar lets a field be written `BindIdOrBindIdTuple = Expr`, "syntactically identical to a top-level variable declaration ... with the same meanings attached" (`Specification/basic/objects.tex:264`, `:295-297`); walk runs such a field. An object expression's field is still refused, and a field initializer that reads an earlier field still dies compiled.
2. A pair subscript assignment. The team's desugaring writes `a[b,c] := e` as `a._[_]:=(e,b,c)` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/AssignmentAndSubscriptDesugarer.scala:118` at `a874948ac`), which only a declaration taking the subscripts apart accepts. The tree's checker, where that call does not check, passes the subscripts as one tuple index, `a._[_]:=((e, (b, c)))`, so `a[p,q] := v` checks on an array whose index is a pair, as `a[p,q]` reads it (`one_library_tests/UnsizedRankTwoSubscriptAssign`). The reason: a tuple of `Index` types is an `Index`, so the read passes one index (`Library/FortressLibrary.fsi:1537`, `opr[i:I]:=(v:E)` at `I = (ZZ32, ZZ32)`); the refusal was '(ZZ32, (ZZ32, ZZ32))->() is not applicable to an argument of type (ZZ32, ZZ32, ZZ32)'.
3. A varargs function's return type from its api. The team's `ApiTypeExtractor` says "Varargs types are not yet handled" (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ApiTypeExtractor.scala:33` at `a874948ac`). The tree now lets an exported function with a varargs parameter leave out the return type that its api gives (`one_library_tests/VarargsReturnFromApi`). The reason: the checker refused such a component, 'does not define all declarations', or dropped its varargs parameter, 'Variable 'ys' not found.', where walk runs it; `Specification/basic/components/type-inference.tex`, "Type Inference for Components", excludes no parameter kind.
4. A generic function passed beside a generic call. The revival's text before this change typed such an argument again only against a parameter type instantiated "by the arguments that are not so typed and by the expected type of the enclosing call alone" (`Specification/basic/inference.tex:149-155` at `d503b733f2`); the text now adds the clause that the change builds (`Specification/basic/inference.tex:149-157`). The tree's checker, where no declaration is applicable so, instantiates the parameter types also by the first types of the arguments checked again that are calls, so `app(half, same(v))` type checks as `app(half, v)` does (`compiler_tests/GenericReferenceBesideGenericCall`). The reason: the call was refused, 'Could not check call to function app ... not applicable to an argument of type (Box[\n\]->Box[\n\], Box[\3\])', though the same call with a variable of that type checks; walk runs both.
5. The export cover's return clause at a generic declaration. The team's export check of 2012 asks the component only for the exported declarations that no wider one covers under the Return Type Rule, reading no return clause (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:279` at `a874948ac`). The tree now reads the covering declaration's return type at the instance that the covered one's parameter types give it, so an api's `f[\T\](x: T): Object` no longer covers its `f(x: ZZ32): ZZ32` (`compiler_tests/XXXExportCoverGenericWiderReturn`) and `f[\T\](x: T): T` still does (`compiler_tests/ExportCoverGenericSameReturn`). The reason: the text asks each satisfying declaration's return type to be a subtype of the exported one's (`Specification/basic/components/source-code.tex`, "Export Statements"); a component meeting the narrower declaration by the generic one compiled, and an importer's `f(3)` died, 'NoSuchMethodError'.

#### Provenance

Climb batch 39, run 1, rung K, on the curator's go for the batch. Rows R-837, R-1174, R-1341, R-1339 and R-1332 of the gap ledger, from the C5 draft and the plan-39 owed-rows probe. 1: fork K2's default and `objects.tex`. 2: fork K2's default, P-156 and review-queue item 579, settled by the triage of 2026-12-08. 3: fork K2's default and F-370. 4: fork K1's default (a), the coordinator's reading of P-51, queued for the curator as consequential and reversible. 5: fork K2's default, P-182's cover and R-1333's reading of the cover at the call's instance.

### Rung P, `rung-compiled-pair-dispatch`: a dispatch method's arm for a pair

Revival change: none. The change repairs the code generator's dispatch methods toward what the specification (`Specification/basic/overloading.tex`, "Applicability to Dotted Method Calls" and "Overloading Resolution") and walk already give; no rule of the language, no library declaration and no behaviour of walk changes.

### Rung L, `rung-library-scalar-float`: the library's sized scalar extension and its float reader

#### strToFloat reads a sign and an exponent

**The change.** The team's library read a decimal string by summing every character's code point but the point's as a digit, `strToFloat(s: String): RR64` with no sign and no exponent, its powers of ten in `ZZ32` (`Library/FortressLibrary.fss:4192-4197` at `a874948ac`), so a mantissa of ten digits or more overflowed (R-140); once R-140's fix summed the digits exactly, `"4.760494799422893E-5"` read as 4.760494799422895 with no error. The tree reads a leading `-` or `+` as the sign and an exponent after `E` or `e` with its sign, and converts the decimal's exact value into `RR64` by `QQ`'s `asRR64`, which rounds it once where its reduced numerator and denominator are exact doubles and can round twice elsewhere (R-1152) (`Library/FortressLibrary.fss:4905-4922`); `ProjectFortress/tests/StrToFloatWalk.fss` (walk) and `ProjectFortress/one_library_tests/OneLibraryRunStrToFloatExponent` (compiled) show it. The reason: microGPT's weight files write numbers in E-notation (`explorations/apl/reference/dzaima/w/wte.txt`, `¯4.760494799422893E¯5`), and the reading before this change gave a wrong weight with no error, on both paths (the probe `explorations/run-c5/probes/C5StrToFloatExp.fss`).

**Provenance.** R-1343, from the C5 draft; the exponent's reading follows the batch's section for its rung, the sign's an earlier fix (R-140); climb batch 39.

#### The api's String declares || at tuples of four to six

**The change.** The team's api declared `String`'s `opr ||` at `()`, pairs and triples (`Library/FortressLibrary.fsi:2341-2342` at `a874948ac`), while its component declared it also at tuples of four, five and six elements (`Library/FortressLibrary.fss:4027-4031` at `a874948ac`). The tree's api declares all six (`Library/FortressLibrary.fsi:2655-2660`), so a compiled `println` of such a tuple prints it (`ProjectFortress/one_library_tests/OneLibraryRunPrintTupleFour`). The reason: the specification forbids a component's trait to overload an exported member with members its api does not export (`Specification/basic/components/source-code.tex:442-447`), and compiled against the api, `FlatString` lacked the three and the run died, 'AbstractMethodError'.

**Provenance.** R-1263, from item 616's probes; climb batch 39.

#### The checker accepts a sized operator beside a self-typed group's own

**The change.** The team's compiled checker read exclusion between two overloads by existential reduction without the static parameters' bounds (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala` at `a874948ac` has no bounds reading), so it refused a generic operator between a type that extends a self-typed trait at itself and the type's element beside the trait's own operator, as `+[\T, nat n, nat m\](Matrix[\T,n,m\], T)` beside `AdditiveGroup`'s `+`. The tree accepts it (`ProjectFortress/compiler_tests/ExclusionSizedVectorScalar`): read with the bounds, a value of both domains needs a type equal to its own vector's element, which no finite type is. The reason: by the rule that a type extends at most one instantiation of a parameterized trait (`Specification/basic/traits.tex:390-395`), no value fits both, so the pair is valid by the overloading rules; the checker refused it, 'Invalid overloading of +'.

**Provenance.** Fork L1 of the batch, at its default, building P-157's reading of the vectors' scalar operators; R-1355; climb batch 39.

### Rung G, `rung-compiled-generic-bridges`: the code generator's generic methods and inherited bridges

Revival change: none. The change makes the compiled path run, as walk runs them and as `Specification/basic/traits.tex:583-592` and `reductions.tex:114-115` describe, programs on which the code generator died; no rule of the language, no sentence of the specification and no declaration of the library differs from the team's sources.
