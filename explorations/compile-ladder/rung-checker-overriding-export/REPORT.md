# Rung O of climb batch 38b: the checker's overriding, object expressions and export check

- problem: ledger R-1094, R-1107, R-1108, R-570, R-1097 and R-770, each with its test failing on the base (`explorations/fortress-gap-ledger.md:644`, `:646`, `:647`, `:587`, `:645`, `:620`)
- spec: `Specification/basic/traits.tex:673-684` (section "Method Declarations": inheritance, `override`, the overriding return type); `Specification/basic/components/source-code.tex:372-388` (section "Export Statements")
- precedent: `getterArrow`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:225-235` (a receiver read as its declaring type); the object-expression finders of `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeHierarchyChecker.scala:73-102`; `gatherMethods`, `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1655-1674`
- deviation: R-1107's test is a typecheck, not a compile and run, since the code generator stops at R-1106's wall, `ProjectFortress/compiler_tests/OverrideConditionalExtensionChecker.test:1-3`; R-770 is reported not small and not repaired, `ProjectFortress/src/com/sun/fortress/compiler/desugarer/AbstractDesugarer.java:42-45`
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:1`, `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1`, `Specification/appendices/changes.tex:1`

Three launches of the worker worked this rung. The first made the worktree, ran the base timing, wrote the tests, saw them fail on the base in one harness run, committed R-1094 (`e7f8a7c74`), and made and built R-1107's edit; it was interrupted at 17:46. The second read its transcript and logs, ran none of its whole logs again, went on from its head and wrote this report; the skeptic then fixed the object expression's setter check (`168a1c58e`) and approved the rung (`SKEPTIC.md`). The container was then rebuilt, which took the worktree, its scratch and logs, and the transcripts of the batch's first run; the branch, pushed at `2dcf8005d`, kept every commit. The third launch, after the rebuild, seeded the worktree again from that head, read this report, `record.md` and `SKEPTIC.md`, ran none of the steps they record again, built the head (`ant compileAll`: 'BUILD SUCCESSFUL', 'Total time: 1 minute 34 seconds') and ran the library order (the five jars), and changed only this paragraph, the stages' account below, which had called `307d8a238` the final code, and `record.md`'s finding 3 to match.

## What changed and why

Commits on `wip/rung-checker-overriding-export`, in order:

1. `e7f8a7c74`, R-1094 (first launch). `checkOverridingReturnType` read a dotted method's receiver from the index's self type, the meet `T & X` of a self-typed or comprising trait, so at equal parameter types it refused an object's narrower return type. It now reads each receiver as the type that declares it, as `getterArrow` reads a getter's: `declaredReceiverArrow`, `OverloadingChecker.scala:241-250`, called at `:871`. The exclusion test keeps the meet (P-157). Appendix I's two sentences that stated the departure are out.
2. `23ee127db`, R-1107. `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1701-1781`) compared an `override` with a declaration that the type inherits through a conditional `extends` entry without the entry's `where` clause, so `override f(x: ZZ32)` in `trait G[\T\] extends A[\T\] where { T extends ZZ32 }` overrode nothing of `A`'s `f(x: T)`. It now reads what an entry brings under the entry's conditions on the type's static parameters (`heldFor`, `:1743-1751`, from `TypeAnalyzer.conditionalParents`), and keeps a declaration out only where an own declaration excludes it under each entry that brings it (`:1762-1772`). Appendix I's clause that stated the refusal is out.
3. `38fa5fb24`, R-1108 and R-570, one mechanism. The per-provider loop visited only `compilation_unit.typeConses`. It now also visits each object expression of a component (`OverloadingChecker.scala:484-499`), found with the static parameters of the declarations that enclose it (`objectExpressions`, `:548-567`, as `TypeHierarchyChecker`'s finders read them), its methods gathered from its index (`IndexBuilder.buildObjectExprIndex`) as `allMethods` gathers a named type's (the new overload `STypesUtil.allMethodsOfObjectExpr(oi, analyzer)`, `STypesUtil.scala:1947-1958`). The loop's checks moved, unchanged, into one method, `checkProvider` (`OverloadingChecker.scala:527-543`), which both visits call. `providedAndOverridden` takes the index of a type that the trait table does not know (`self`, `indexOf`, `STypesUtil.scala:1713-1714`). The receiver of an object expression's own declaration is the object expression's type, its methods' self type (`receiverOf`, `OverloadingChecker.scala:254-263`): without it the Return Type check, which now reads declaring types, crashed on the first object expression that redeclares an inherited getter or dotted method, 'Not in the trait table: <object expression>' (below).
4. `307d8a238`, R-1097: its test, which passes with commit 3's code.
5. `7b782b5b2`: the XXX test of a new row, NEW-O-1 (below).

## Runs: the failure on the base, the pass after

The base failures, one harness run of the first launch, before its first build (17:38:15; its edit was first built at 17:39:51). The call echoed:

    Expected failure: SelfTypedMethodNarrowedReturn red, its compile refused 'For g, the return type of (Tn[\On\] & {On})->Number ... should be a subtype of the return type of On->ZZ32', its link and run failing after it
    Expected failure: ComprisesDottedMethodNarrowedReturn red, its compile refused '(Q & {R})->Q ... should be a subtype of the ... R->R', its link and run failing after it
    Expected failure: OverrideConditionalExtensionChecker red, its compile refused 'Invalid overloading of f in trait G', its link and run failing after it
    Expected failure: XXXObjectExpressionOverrideNothing red, 'Saw wrong failure': fortress typecheck exits 0
    Expected failure: XXXFunctionalMethodMeetObjectExpression red, its compile stopping at 'emitDesc of type AND(A,B) failed', the key compile_err_contains=Invalid overloading of pick unmet
    Expected failure: XXXObjectExpressionGetterReturnType red, 'Saw wrong failure': fortress typecheck exits 0
    Expected failure: ApiFunctionalMethodOfComprisedObject red, its compile refused by the export check '... due to different method num', its link and run failing after it

`ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests SelfTypedMethodNarrowedReturn.test ComprisesDottedMethodNarrowedReturn.test OverrideConditionalExtensionChecker.test XXXObjectExpressionOverrideNothing.test XXXFunctionalMethodMeetObjectExpression.test XXXObjectExpressionGetterReturnType.test ApiFunctionalMethodOfComprisedObject.test`, tree `dc5a8bd2c` with the tests renamed:

    the return type of (Tn[\On\] & {On})->Number @ ProjectFortress/compiler_tests/SelfTypedMethodNarrowedReturn.fss:6:5-7:1 should be a subtype of the
    Invalid overloading of f in trait G:
    7) ProjectFortress/compiler_tests/ObjectExpressionOverrideNothing(...)AssertionFailedError: Saw wrong failure. typecheck
    emitDesc of type AND(A,B) failed
    Tests run: 15,  Failures: 15,  Errors: 0

R-1107's test was then made a typecheck (below) and seen failing on the old code, `old-fortress.sh /home/user/fortress-base38b <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/OverrideConditionalExtensionChecker.test`, at 17:50:

    Expected failure: OverrideConditionalExtensionChecker red on the old code, its typecheck refused 'Invalid overloading of f in trait G' and 'Invalid override of f in trait G', FAILURES!!! (1 test)
        Invalid overloading of f in trait G:
        (G[\T\], ZZ32)->String @ .../OverrideConditionalExtensionChecker.fss:9:3-35 has the modifier override and does not override any inherited declaration.
    Tests run: 1,  Failures: 1,  Errors: 0

The passes, each the test's last run after the last change of code (`7b782b5b2`'s code is `307d8a238`'s), `ant testQuick` at 18:05-18:23:

    [junit]  compile .../compiler_tests/SelfTypedMethodNarrowedReturn  OK (time = 39ms)
    [junit]  run .../compiler_tests/SelfTypedMethodNarrowedReturn (1034ms) Passed
    [junit]  run .../compiler_tests/ComprisesDottedMethodNarrowedReturn (645ms) Passed
    [junit]  typecheck .../compiler_tests/OverrideConditionalExtensionChecker  OK (time = 46ms)
    [junit]  typecheck .../compiler_tests/ObjectExpressionOverrideNothing  Saw expected failure
    [junit]  compile .../compiler_tests/XXXFunctionalMethodMeetObjectExpression  Saw expected failure
    [junit]  typecheck .../compiler_tests/ObjectExpressionGetterReturnType  Saw expected failure
    [junit]  compile .../compiler_tests/XXXSelfTypedMethodWidenedReturn  Saw expected failure
    [junit]  typecheck .../compiler_tests/XXXOverloadConditionalExtensionChecker  Saw expected failure

Each passing test was first seen passing alone by `junit.sh`: R-1094's pair 'OK (6 tests)' (17:42), R-1107's 'OK (1 test)' (17:51), R-1108's and R-570's 'OK (2 tests)' (17:56), R-1097's 'OK (1 test)' (17:58), the last with the message 'the return type of T->Number ... should be a subtype of the return type of T->ZZ32'. R-1097's test after commit 3's first form, without `receiverOf`, did not pass: 'UNEXPECTED exception java.lang.RuntimeException: Not in the trait table: <object expression>' (17:56); `receiverOf` repaired it in the same commit.

The first XXX test that the change adds, `XXXObjectExpressionOverrideNothing`, shown red on a deliberate fix, the `override` dropped for one run and restored: 'Expected failure: deliberate change, the override dropped so the program is valid: XXXObjectExpressionOverrideNothing red', and the harness: '1) ...ObjectExpressionOverrideNothing...AssertionFailedError: Saw wrong failure. typecheck', 'FAILURES!!!'.

Whole tracks on the worker's last code (`307d8a238`, with the new XXX test of commit 5 in the tree): `ant testQuick`, 'Tests run: 86, Failures: 0', 'Tests run: 263, Failures: 0', 'Tests run: 1925, Failures: 0', 'BUILD SUCCESSFUL', 'Total time: 17 minutes 33 seconds'; `ant testOneLibrary`, 'Tests run: 75, Failures: 0', 'BUILD SUCCESSFUL'. The head's code is `168a1c58e`'s, the skeptic's setter check: its `ant testQuick`, after that fix, 'Tests run: 86, Failures: 0', 'Tests run: 263, Failures: 0', 'Tests run: 1926, Failures: 0', 'BUILD SUCCESSFUL' (`SKEPTIC.md`); `ant testOneLibrary` did not run again, since the skill asks `ant testQuick` of a checker edit.

## Where the fix belongs, and the precedent

All four fixes are in the compiled checker's overloading stage, the members the section names (`explorations/coordinator/map/modules-and-phases.md`, B.7; the checker's stages, `compiler/StaticChecker.java`). Walk is not touched: it refuses the object-expression cases at load and runs R-1094's and R-1107's programs.

- R-1094: `getterArrow` (`OverloadingChecker.scala:225-235`) already read a getter's receiver as its declaring type (F-394); the dotted method follows it. One other site reads a dotted receiver from the self type, `toMethodArrows`, which the exclusion test keeps (P-157).
- R-1107: `TypeAnalyzer.conditionalParents` and `KindEnv.extendsConditions` give the conditions; `Decls.scala:92` holds them while a trait's members are checked. Ways: (a) the per-entry reading taken; (b) the loop's analyzer extended with the trait's own `withExtendsConditions` for all its inherited declarations, as `Decls.scala` does for members, not taken: it would read an unconditional entry's declarations under the condition too; (c) a rewrite of `allMethods`'s replacer to carry the bound, not taken: the bound is a property of the reading, not of the instance.
- R-1108, R-570, R-1097: the team's plan was to lift object expressions to named objects (`AbstractMethodChecker.scala:217`, R-375); that lifting is not needed, since `IndexBuilder.buildObjectExprIndex` already gives an index. Ways: (a) visit each object expression with its index, taken; (b) register the object expressions in the unit's trait table, not taken: the table is shared with the code generator (R-375's lifting); (c) a separate checker for object expressions beside the loop, not taken: it would copy the loop's checks.

## What the specification settles

- R-1094: the Return Type Rule reads the signature, whose `self` is the plain type (`Specification/basic/traits.tex:610-616`, the revision box; P-146, P-157).
- R-1107: a conditional extension holds where its constraints hold (P-151); an `override` "overrides any inherited declaration ... whose parameter type ... is a strict subtype" (`traits.tex:673-678`): `T` bounded by `ZZ32` is.
- R-1108, R-570, R-1097: the rules of "Method Declarations" and the Meet Rule apply to every type that provides methods; an object expression provides them as an object does.
- R-770: not settled for every case (below).

## R-770: not small

The cause is not the object's declaration. A component's trait declaration without a body takes the modifier `abstract` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/AbstractDesugarer.java:42-45`, run by `PreTypeCheckDesugarer.java:124-125`); the api's declaration has none; `equalMember` compares the modifiers (`ExportChecker.scala:969`), and `handleOne`'s abstract branch needs the api's declaration abstract (`:851-853`). A debug copy of `ExportChecker` printed, for the test: 'DEBUG770 mods  / abstract names true params true ret true'. Probes on the final code, each `fortress typecheck`:

- a dotted method `num(): ZZ32` in place of the functional method: refused, 'due to different method num';
- the object's declaration out of the api (the row's workaround): refused the same;
- no `comprises` clause, and no object at all (`trait Q num(): ZZ32 end` in the api and the component): refused the same, also on the old code;
- `abstract num(self): ZZ32` in the api: accepted, rc 0.

The rule: the export section asks a satisfying declaration for each non-abstract method declaration of the exported trait (`source-code.tex:381-388`), and a method declaration "is satisfied by a set of method declarations the union of whose parameter types is the parameter type" (`:413-418`), which asks no body; apis.tex asks "a matching definition ... that includes definitions for all declarations other than the methods or fields declared abstract" (`Specification/basic/components/apis.tex:251-255`); the section's note 2 (`source-code.tex:443`) lets a trait with a `comprises` clause whose listed types define the method satisfy the api's concrete declaration. So the row's own case, with `comprises { R }` and `R` defining `num`, is accepted by the note and the section's text and refused by apis.tex's "definition"; without the clause, the texts differ the same way and no note helps. The repair reaches past `handleOne`: the export check would read the component's `comprises` clause and the listed types' declarations (`equalTraitTypeHeaders`, `:737-760`, sees only the two headers). The row stays open with its whole new line in `record.md`; the question goes to the curator.

## Old code against new

Each on the old code through `old-fortress.sh` and on the final code, `fortress typecheck`, under `timeout -k 5 120`:

- `ApiNoObj` (an api trait's method left abstract in the component): refused on both, 'due to different method num'.
- R-1107's test: refused on the old code, accepted on the new (above).

On the final code only, as probes of the change: `CondOverNothing` (`override f(x: String)` under the condition) refused, 'Invalid override of f in trait G'; `CondOverWiden` (`override f(x: ZZ32): Number` over `f(x: T): ZZ32`) refused, 'the return type of the overriding declaration (G[\T\], ZZ32)->Number ... should be a subtype'; `CondOverload` refused, 'Invalid overloading of f in trait G' (NEW-O-1); `OeNarrowDotted` and `OeNarrowGetter` (an object expression narrowing `Number` to `ZZ32`) rc 0; `OeWidenDotted` refused, 'the return type of T->Number ... should be a subtype of the return type of T->ZZ32'; `OeGeneric` (object expressions inside a generic function and inside a generic trait's method, with a `var` field and a getter) rc 0; `OeFunctional` (an object expression redeclaring an inherited functional method) rc 0. Walk on NEW-O-1's program: prints `G`, rc 0.

## The stages and the checker's time

The count stage, once, on `307d8a238`, the worker's last code (commit 5 adds only a test): `explorations/coordinator/tools/checker-count/run.sh tmp/rung-checker-overriding-export/checker-count-postedit.txt tmp/rung-checker-overriding-export/cc-post`: '#total 0', '#locations 0', '#crash none'. `diff` against `explorations/compile-ladder/climb-batch-38/gate/checker-count.txt` prints nothing.

The distance stage, once, on `307d8a238`: `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-38/gate/distance.txt tmp/rung-checker-overriding-export/distance-postedit.txt` prints 'DISTANCE SAME   0'; '#total 0', '#crash none', '#seconds 379 FortressLibrary 285'. Its `errors.tsv` holds no row, nor does `explorations/compile-ladder/gate/distance-sites.tsv`: no site moved.

Neither table is the final tree's: the skeptic's fix `168a1c58e` changed the checker after both stages started. It moves the per-provider loop's setter check, unchanged, into `checkSetters` (`OverloadingChecker.scala:503-522`), called for each named trait or object as before (`:474`) and now for each object expression too (`:491`). The interpreter's library declares no setter (`grep -n '\bsetter\b' Library/*.fss Library/*.fsi ProjectFortress/LibraryBuiltin/*.fss ProjectFortress/LibraryBuiltin/*.fsi` prints nothing) and holds one object expression, `Library/QuickCheck.fss:474`, with two methods and no `var` field, so the fix gives either stage nothing new to check; this is read in the code, and no run shows it. Neither stage ran again (the brief runs each once); the gate's tables on the merged tree are the record.

The checker's time (compiler.md, "The checker's time"; P-148): the same command, `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, both runs in this worktree, 4 CPUs, Intel Xeon @ 2.10GHz, OpenJDK 25.0.4.1, FORTRESS_THREADS=1:

- `base`: the worktree at `dc5a8bd2c`, clean, seeded from the base build (first launch, 17:35, load 0.82): 'real 2m13.830s'.
- `change`: `307d8a238` (18:03, load 1.35): 'real 2m7.440s'.

The two tables are equal (`diff` prints nothing), and the two `run.txt` files are equal after each run's scratch path is replaced by one word (33 lines each, `diff` prints nothing).

The second pass: a JFR profile of the count stage on `307d8a238` (`JDK_JAVA_OPTIONS=-XX:StartFlightRecording=...,settings=profile`, 10,912 samples). Its top frames (`jfr view hot-methods`): `Walker.walkCases7$` 6.74%, `Walker.walkCases2` 4.83%, `walkCases0` 4.59%, `walkCases5` 4.50%, `walkCases4` 4.19%, `walkCases3` 4.11%, `List.prependedAll` 3.01%, `Statics.anyHash` 2.67%. The rung's own code: the object-expression walk 0 samples, the object-expression provider 0, the conditional reading in `providedAndOverridden` 38 (0.3%), `declaredReceiverArrow` 15 (0.1%). So the profile shows no gain in what the rung adds, and the pass changed no code; no `pass` run, and `change`'s results stand for it. The profile's largest frame of the per-provider loop is older code: `checkOverridingReturnType`'s `returnTypeCheck` at equal parameter types, 739 samples (6.8%); a shortcut there for equal ranges was not taken (decisions).

## The interpreter's suite on the compiled path

The candidates: `tests/OverrideConditionalExtensionWalk.fss`, under each library, refused by the checker on the base (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv:760-761`); no program of the suite stopped at the narrowed-return or object-expression checks ('should be a subtype' does not occur in that count). `explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-checker-overriding-export/suite-list.tsv - tmp/rung-checker-overriding-export/suite tmp/rung-checker-overriding-export/suite-out`:

    FAIL	prelude	tests/OverrideConditionalExtensionWalk.fss	compile exit 1: Exception in thread "main" com.sun.fortress.exceptions.CompilerError:
    FAIL	one	tests/OverrideConditionalExtensionWalk.fss	compile exit 1: Exception in thread "main" com.sun.fortress.exceptions.CompilerError:

Both stop at 'Can't compile an override in a trait or object with static parameters, ...' (R-1106), past the checker. No program joins `explorations/compile-ladder/gate/suite-compiled.tsv`.

## Sentences of the specification made false

`grep -rn '~1094\|~1107\|~1108\|~570\b\|~1097\|~770\b' Specification --include=*.tex` printed three places on the base and prints none now:

- `Specification/appendices/changes.tex:4497-4501` (base): "One check departs from this: where an object's dotted method redeclares a dotted method of such a trait at the same parameter types, the check of their return types reads the trait's receiver as \EXP{T \cap X}, so it refuses the object's narrower return type (row~1094 of the revival's gap ledger)." Made false by R-1094's fix; taken out (`e7f8a7c74`); after: the sentence before it ends the paragraph's checker part, "... but \VAR{D} is not a subtype of \VAR{A}.''."
- `changes.tex:4597-4601` (base): the same sentence, "the intersection" for \EXP{T \cap X}. Taken out (`e7f8a7c74`).
- `changes.tex:6603-6607` (base): "...name a static parameter (row~1106); the compiled type checker reads a declaration that a generic trait inherits under a \KWD{where} clause without that clause's bound, so it refuses an \KWD{override} that overrides the declaration only by that bound, as one whose parameter type is the bound over one whose parameter type is the clause's static parameter (row~1107)." Made false by R-1107's fix; the clause taken out, the sentence's first clause kept whole: "...name a static parameter (row~1106)." (`23ee127db`, now `changes.tex:6593-6595`). NEW-O-1 keeps a reading without the bound in the overloading check of a pair; no sentence states it.

No Appendix I Effect or note on walk states the other rows. `changes.tex:3646` ("It does not check ... object expressions in generic functions", row 665) is the interpreter's coverage check, unchanged.

## Points to report

- Each row's fix: R-1094 `OverloadingChecker.declaredReceiverArrow` and `checkOverridingReturnType` (`OverloadingChecker.scala:241-250`, `:871`); R-1107 `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1701-1781`); R-1108 and R-570 the per-provider loop (`OverloadingChecker.scala:478-499`), `checkProvider` (`:527-543`), `objectExpressions` (`:548-567`), `receiverOf` (`:254-263`), `getterArrow` (`:228`), `STypesUtil.allMethodsOfObjectExpr` (`STypesUtil.scala:1947-1958`) and `providedAndOverridden`'s `self` (`:1705`, `:1713-1714`); R-1097 none beyond R-1108's.
- Each test failing on the base and passing after (above). Promoted: `XXXSelfTypedMethodNarrowedReturn` to `SelfTypedMethodNarrowedReturn`, `XXXComprisesDottedMethodNarrowedReturn` to `ComprisesDottedMethodNarrowedReturn`, `XXXOverrideConditionalExtensionChecker` to `OverrideConditionalExtensionChecker`.
- A row not small: R-770 (above), its whole new line in `record.md`.
- Pinned messages changed: `XXXSelfTypedMethodNarrowedReturn.test` and `XXXComprisesDottedMethodNarrowedReturn.test`, `compile_err_contains=should be a subtype of the`, now compile, link and run with `run_out_contains=PASS`; `XXXOverrideConditionalExtensionChecker.test`, `typecheck_err_contains=Invalid overloading of f in trait G`, now `OverrideConditionalExtensionChecker.test`, `typecheck` alone; `XXXFunctionalMethodMeetObjectExpression.test`, `compile_exception_contains=emitDesc of type AND(A,B) failed`, now `compile_err_contains=Invalid overloading of pick`. No team test or library line is newly refused: the count and the distance stay 0, `ant testQuick` and `ant testOneLibrary` pass.
- The stages' tables, on `307d8a238`, equal the comparand; the skeptic's fix followed them (above). The checker's time 133.8 s before, 127.4 s after, taken by the first and second launches of the worker 28 minutes apart; the skeptic's pair in one session, 129.8 s on the base and 151.8 s on `cf5f6d4db` under a load of 7.40 (`SKEPTIC.md`, item 1).
- Spec sentences made false: three, taken out (above).
- Open rows that cite the files edited, beyond the section's, each staying (P-180; fork X3, which has a rung fix no row beyond its section's): of `OverloadingChecker.scala`, R-817 (the driver on the team demo `trips.fss`), R-835 (the export check, a component's functional method for an api's function), R-1073 (sibling getters), R-545 (CONTESTED, a family over closed traits), R-813 and R-814 (imports), R-894 (CONTESTED), R-918 (the library's implicit import, on the list for the batch after the three runs), R-1096 (crashes on components no stage checks); of `STypesUtil.scala`, R-307 (inference of `bool`, `dim`, `unit` parameters), R-470 (a written static argument's bound), R-853 (specificity by `Bottom`), R-1141 (compiled dispatch, rung D's), R-291 (templates). Each is outside the members the section names.
- Files edited beyond those named: none; `compiler_tests/XXXOverloadConditionalExtensionChecker.fss` and `.test` are a new test.

## Decisions

1. R-1107's test as a typecheck, not a compile and run. Its compile stops at the code generator, 'Can't compile an override in a trait or object with static parameters ...' (R-1106; `junit-r1107` of the first launch, and the suite run above). Ways not taken: a compile test that pins R-1106's wall, which `XXXOverrideOverStaticParameterCompiled` already pins; the row reported not small, though its checker fix is in the function the section names and the typecheck asserts the row's claim whole. The precedent is the team's checker-only form, `compiler_tests/ComprisesWhereOverrideChecker.test` (`typecheck` alone).
2. R-1107 read per `extends` entry (above), not the trait's conditions for every inherited declaration.
3. R-1108: each object expression visited with its index, not lifted (above).
4. An object expression's own receiver read as its methods' self type (`receiverOf`), not as the index's name, which the trait table does not know (the crash above), and not as the extended traits' meet, which would make a narrowing redeclaration refused both ways at equal domains.
5. `allMethodsOfObjectExpr` gained an overload; the old one, which `AbstractMethodChecker.checkObjectExpression` calls and whose result that method ignores (its error is commented out, `AbstractMethodChecker.scala:225-231`), is unchanged. Way not taken: one function changed for both callers, which would change a caller outside the section's files.
6. R-770 reported not small, its test left as on the base (above). Ways not taken: note 2 built in the export check, reading the component's `comprises` clause and its listed types (reaches past `handleOne`, and turns on a question for the curator); the test's api respelled with `abstract`, which passes today and would test nothing of the row.
7. The second pass: no code changed, since the profile shows the rung's code at 0.4% of samples. Way not taken: a shortcut in `checkOverridingReturnType` at equal ranges (6.8% of samples), older code whose results the pass would have to keep and audit (compiler.md, "The checker's time", step 5) beyond the rung's change.
8. The overload beside a conditionally inherited declaration (NEW-O-1) recorded, not fixed: the per-provider loop's overloading check would read each pair under the conditions of the entries that bring it, past the member that R-1107 names (fork X3).

## Defects and their homes

- R-1094, R-1107, R-1108, R-570, R-1097: home 1, repaired, each with the test above.
- The compile of R-1107's program stops at R-1106's wall: home 2, R-1106's own `XXXOverrideOverStaticParameterCompiled`; a note for R-1106 in `record.md`.
- NEW-O-1, a method beside one inherited under a conditional extension refused: home 2, `compiler_tests/XXXOverloadConditionalExtensionChecker.test` (the rule: G extends A only where `T extends ZZ32`, where `f(x: T)` and `f(x: String)` exclude), and a new row.
- R-770: deferred, its XXX test as on the base, `compiler_tests/XXXApiFunctionalMethodOfComprisedObject.test` (home 2), its row rewritten.
- No run shows: none.
