<!-- Type-alias probe for P-197 (R-18), 2026-12-17, on base 059a990bb5 (code equal to main's): aliases expanded in the pre-type-checking desugaring phase that walk and the compiled path both run (PreTypeCheckDesugarer.java:79 and :118, new TypeAliasExpander.java), with the index builder (IndexBuilder.scala:188) and the disambiguator (TypeDisambiguator.java forTypeAlias) taught the declaration and one checker lookup (TraitTable.scala:66) taught to skip it; all seven programs behave as the Working Draft says on walk, compiled on the prelude and compiled on the one library, for 142 added and 8 removed lines in 5 files. Finished 2026-12-18: the patch now holds the export check of an api's aliases, the trait table's fix with its test, the one library's double-struck aliases and the rung's tests, and passes the suites and step 7 (section "The patch, finished"). -->

# Type aliases: the probe

Brief: the coordinator's probe brief of 2026-12-17 for P-197 and ledger R-18. Base build
`/home/user/fortress-base42` (`059a990bb5`), worktree `/home/user/fortress-alias` seeded from it,
removed at the end. Patch: `patch.diff` beside this file. Programs: the `Alias*.fss` and
`AliasLib.fsi` beside it; run each from this folder.

## The answer

**Finished (2026-12-18).** `patch.diff` now holds the rung's tests, each seen red on the base, the export check of an api's aliases, the trait table's fix with its own test, and the one library's double-struck aliases; it passes `ant testFast`, `ant testSystem`, the stages and the gate's step 7. Rung A only applies it. See "The patch, finished", at the end.

Aliases work on both paths with one shared expansion, in a phase that both paths already run.
The Working Draft's rule, "All uses of type aliases are expanded before type checking"
(`Specification/basic/types-vals-vars.tex`, "Type Aliases"), names the place: the phase
`PRETYPECHECKDESUGAR`, which sits after name binding and before `TYPECHECK` in both
`interpreterPhaseOrder` and `compilerPhaseOrder` (`compiler/phases/PhaseOrder.java:131`, `:144`).
After it, no phase, walk, the checker or the code generator, sees an alias.

## Where the change goes (paths under `ProjectFortress/src/com/sun/fortress/`)

1. `scala_src/typechecker/IndexBuilder.scala:188`: the declaration enters the unit's index as a
   `TypeAliasIndex` (the class existed, unused) instead of `bug("Not yet implemented")`. 1 line
   and an import. This alone lets the disambiguator bind an alias's name: it already treats every
   `TypeConsIndex` as "a type constructor (trait, object, or type alias)" and makes a `TraitType`
   of it (`compiler/disambiguator/TypeDisambiguator.java`, `handleTypeName`).
2. `compiler/disambiguator/TypeDisambiguator.java`, new `forTypeAlias`: the alias's static
   parameters are put in scope in its right-hand side, as `forTraitDecl` and `forFnDecl` do.
   Without it `type Sized[\T, nat k\] = Box[\T, k\]` would say `T` is undefined. 14 lines.
3. `compiler/TypeAliasExpander.java` (new, 106 lines with comments): a `NodeUpdateVisitor` that
   replaces each `TraitType` whose name denotes an alias by its right-hand side, with the static
   arguments substituted by the existing `StaticTypeReplacer`, and expands the result again. It
   looks an alias up as `TopLevelEnv.typeConsIndex` does: unqualified, own api or exported api in
   the unit's own index, else the imported api's index in the global environment. A stack of the
   aliases being expanded refuses recursion, direct or mutual, as a static error "Recursive type
   alias: R"; a wrong count of static arguments is also an error. A component's alias
   declarations are dropped after expansion (so the code generator never meets one); an api keeps
   its declarations, expanded, because an importer's disambiguation reads them from the api's index.
4. `compiler/PreTypeCheckDesugarer.java:79` (apis) and `:118` (components, first step): the
   expander runs; its errors now flow out of the phase (the api half returned no errors before).
5. `scala_src/typechecker/TraitTable.scala:66`, `findDeclared`: cast every type constructor's
   declaration to `TraitObjectDecl`, so an api that keeps an alias made the checker throw
   `ClassCastException: TypeAlias cannot be cast to TraitObjectDecl` on `compile AliasLib.fss`
   (observed, then fixed). It now skips a declaration that is not a trait or object. 5 lines.

Cost: 5 files, 142 lines added, 8 removed (`git diff --stat`), 106 of them the new class.
The checker's unreachable expansion (`scala_src/types/TypeAnalyzer.scala:716`) stays unreachable:
no `TraitType` naming an alias survives to the checker.

## What works, by path

Seven programs, each run under walk, compiled against the compiler's prelude, and compiled with
`FORTRESS_LIBRARY=one` against the one library (its fourteen components compiled by
`OneLibraryComponents.test` through `junit.sh`, 14 OK, so they also passed the new phase):

| program | what it shows | walk | compiled, prelude | compiled, one library |
|---|---|---|---|---|
| `AliasBasic` | `type Idx = ZZ32` and `type BinOp = (ZZ32, ZZ32) -> ZZ32` in a parameter, a return, a local's type, a closure's parameter | PASS | compile 0, run PASS | compile 0, run PASS |
| `AliasParam` | `type Sized[\T, nat k\] = Box[\T, k\]`, an alias of an alias `type Three[\T\] = Sized[\T, 3\]`, the `nat` read back as a value | PASS | compile 0, run PASS | compile 0, run PASS |
| `AliasLib.fsi`/`.fss`, `AliasUse` | alias declared in an api, used in the api's signature and by an importing component | PASS | compile 0 both, run PASS | compile 0 both, run PASS |
| `AliasOverload` | `g(x: Idx)` beside `g(x: ZZ32)` | refused at load: "fails because their parameter lists have the same types" | refused: "multiple declarations of g with the same parameter type: ZZ32" | the same |
| `AliasRec` | `type R = Wrap[\R\]` | refused: "Recursive type alias: R" | refused, same | refused, same |
| `AliasMutual` | `type A = Wrap[\B\]`, `type B = A` | refused, 2 errors (B at 7:16, A at 8:10) | refused, same | refused, same |

So the overload pair is one declaration twice, as the specification's "do not define new types"
makes it, on every path. Each walk row was run again on the final build; the compiled rows are on
the final build. Before the change, `AliasBasic` under walk gave
`** bug! Not yet implemented: TypeAlias at …AliasBasic.fss:6.1` (reproduced).

## What does not work, or was not tried, and why

- **`where`-clause aliases** (`where { type U = T }`, `Specification/basic/declarations.tex:237`)
  are another node, `WhereTypeAlias`; the expander does not handle them, and the earlier probe's
  "U is undefined" (`explorations/aliases-units-report.md`, p5) stands. A rung would bind them in
  the disambiguator's `where` scope and expand them in the same visitor.
- Not tried: aliases with `bool`, `int`, `opr`, dimension or unit parameters; an alias in a
  `typecase` arm or a pattern; an alias used across two apis; an alias named in an import's
  `as` renaming; a library alias (none exists: the library declared none, since it would have
  stopped both paths).
- The implementing component redeclares an api's alias (`AliasLib.fss` does), as it redeclares
  traits; the export checker compares only traits and objects (`ExportChecker.scala:343-346`),
  so it neither requires nor checks the component's copy. Whether a component must, may or may
  not redeclare an api's alias is not settled by `apis.tex`, which lists `TypeAlias` among api
  declarations (`:29`) and says no more.
- Mutual recursion reports one error per alias in the cycle; cosmetic.
- Not measured: the time of the extra tree walk over every component and api, on every program
  (one `NodeUpdateVisitor` pass and one map lookup per `TraitType`). The skill's checker-time
  check after a change (`references/compiler.md`) belongs to the rung.
- **`ant testFast` was not run.** The change touches a phase that every program runs, so a rung
  must run it; here the cheaper evidence is that the prelude's library order (five compiles, all
  exit 0, all five jars), the one library's fourteen components and walk's library under the
  seven programs all passed through the new phase. Time and the weekly limit stopped it.

## Walk running the checker instead (the curator's question, weighed, not built)

His words: "Wouldn't now be the time to let the type checker run on walk and help us solve that
part so that the type aliasing is part of the checker and some kind of type annotations on a tree?
Like, this starts to feel like we are duplicating efforts between walk and run, where the shared
part is already built for the compiled path."

- **Nothing is duplicated in this probe.** The expansion is one class, run once, in
  `PRETYPECHECKDESUGAR`, which both phase lists hold (`PhaseOrder.java:131` for walk, `:144` for
  the compiled path); walk and `compile` run the same code on the same tree. The only change on
  one path alone is the checker's `TraitTable` lookup (item 5), which is the checker meeting an
  api's alias, not a second expansion.
- **The specification puts expansion before the checker, not in it.** "All uses of type aliases
  are expanded before type checking." Doing it inside the checker, as `TypeAnalyzer.scala:716`'s
  normalization started to, would leave alias types in the tree for every check that does not
  normalize first (overloading, the export check, the code generator), which is the harder route
  even on the compiled path alone. So even after walk runs the checker, the expansion stays where
  this probe puts it.
- **Walk running the checker is P-12's step, after the switch-over, and is blocked today**, from
  the record (not run here): walk turns the Scala checker off and leaves type checking off
  (`Shell.java:433-434`, R-833); with checking on and Scala off, `StaticChecker` throws "The Java
  version of the type checker is gone now" (R-833); walk has no case for the checker's
  `CoercionInvocation` nodes (F-7, R-833), so it cannot run a checked tree that holds a coercion;
  `fortress typecheck` checks against the compiler's prelude unless `FORTRESS_LIBRARY=one` (P-12,
  F-9); and the checker finds 605 errors in 25 of the 38 library components outside the
  fourteen (F-290), so a walk program that imports one of them would be refused where it runs
  today. The "type annotations on a tree" exist on the compiled path (the checker's typed tree and
  its inserted coercions); walk reading them is exactly that step.
- **Aliases neither need that step nor bring it nearer**: they are a rewrite of types before the
  checker, and walk ignores types it does not dispatch on. The step's cost is R-833 plus F-290's
  errors, independent of aliases.

## To finish as a rung

- Tests first, failing on the old code: walk tests `ProjectFortress/tests/TypeAlias*.fss` (plain,
  arrow, parameterized with type and `nat`, alias of alias), refusals with `.test`
  `load_exception_contains=Recursive type alias` and the overload pair, the api in
  `ProjectFortress/test_library/`; compiled `.test` files in `compiler_tests/` and a run test in
  `one_library_tests/`; then this patch, plus `where`-clause aliases if the curator includes them.
- `ant testFast` once, the gate, and the checker-time measure. R-18 becomes fixed; the earlier
  probe's `p5` (`where` alias) gets its own row if left out. Estimate: one small rung.

## Defects found

- `TraitTable.findDeclared` (`scala_src/typechecker/TraitTable.scala:66`) assumes every type
  constructor is a trait or object; any non-trait index in an api's type constructors throws.
  Fixed in the patch; not recorded in the ledger by this probe (it shows only with aliases).

## Questions for the curator

1. **Must a component that exports an api redeclare the api's aliases?** Options: (a) it must, as
   for traits, and the export checker compares the two right-hand sides after expansion; (b) it
   may not need to: the component sees its exported api's aliases; (c) leave it as now, allowed
   and unchecked. The probe does (c).
2. **Do `where`-clause aliases enter the same rung?** (a) yes, the same visitor; (b) a later rung.
3. **Representation by alias name.** `type Byte = BinaryWord[\3\]` (`advanced-lib/binary.tex:540-554`)
   expands before the checker, so the code generator sees only `BinaryWord[\3\]`. An option of
   giving an alias's name its own layout or fast path (say a JVM `byte` because it is called
   `Byte`) is ruled out by P-193 (representation is chosen by type from the one table, never
   observable) and by P-190 (no fast path for a named declaration); it would also contradict the
   specification's "do not define new types". Any `byte` layout has to come from `BinaryWord[\3\]`
   (or `NN8`) itself.

## The patch, finished

The coordinator's follow-up of 2026-12-18 asked to finish this patch, so that climb batch 42's rung A only applies it to the base and lands it through the gate (`coordinator/CLIMB-BATCH-42.md`, "A. Type aliases"). Built in the scratch worktree `/home/user/fortress-aliasfin`, seeded from `/home/user/fortress-base42` (`059a990bb5`), detached, removed at the end. Machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, 2100 MHz, booted 2026-12-18 10:00:25, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1` for direct runs (the harness and the suites force 4). Another session's processes ran on the machine beside these runs (a `git log -S` on one core at 10:36 and 10:42, and a probe worker's builds earlier), so no timing here is final.

**Status: done.** `patch.diff` holds the code, the library lines and the tests, against `059a990bb5`: 26 files, 510 lines added and 9 removed; the code and the library are 8 files, 239 and 9. `git apply --check` passes on the base build. Rung A applies it, runs `ant compileAll` and the library order, and lands it through the gate. What the rung still owes is under "Left for the rung".

### What changed from the probe's patch

- **The export check of an api's aliases** (fork X21; `Specification/basic/components/source-code.tex`, "Export Statements": "Type aliases and dimension, unit, test and property declarations are satisfied only by declarations that are the same"). `ExportChecker.checkTypeAliases` (new, `scala_src/typechecker/ExportChecker.scala`) compares, for each api that a component exports, each of the api's aliases with the component's alias of that name: a missing one gives the export check's "does not define all declarations ... Missing declarations: {type Count = ZZ64 at ...}", and one whose static parameters or type differ gives its "are not matched ... Unmatched declarations: {(type Idx = ZZ32 at ..., due to a different declaration of the type alias)}". `TypeAliasExpander.expand(Component)` calls it, after it has expanded the component and before it drops the component's alias declarations; each api alias is expanded in its own api first (`expandedIn`). The header of `ExportChecker` no longer lists type aliases among the declarations it does not check. See decision 1 for why the check runs in the expander's phase and not in `StaticChecker`'s export stage.
- **The trait table's crash**, as a fix with its own test (below): `TraitTable.findDeclared` skips a type constructor that is no trait or object, the probe's 5 lines, unchanged.
- **The one library's double-struck aliases** (P-197): `type ℤ32 = ZZ32`, `ℤ64`, `ℤ`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32` and `ℝ64`, after `ZZ`'s declaration in `Library/FortressLibrary.fsi` and again, the same, in `Library/FortressLibrary.fss`, under one doc comment. `ℕ32` and `ℝ32` name `FortressBuiltin`'s `NN32` and `RR32`, which every component imports.
- `TypeAliasExpander.java` loses the probe's Oracle copyright header: the revival wrote the file, and the revival's own files carry none (decision 5).

Unchanged from the probe: `IndexBuilder.scala` (an alias enters the index), `TypeDisambiguator.forTypeAlias` (its static parameters in scope), `PreTypeCheckDesugarer.java` (the expander runs on apis and components, its errors flow out of the phase), and the expander's expansion and recursion check.

### The tests, red on the base and green on the patch

Each was written before the patch was applied and run through the harness on the base's code, in runs that ended before the first build of the patch; the two that changed home afterwards were run again on the old code (`old-fortress.sh`). Families as the dispatch edge-case suite asks (`reviews/dispatch-edge-suite-2026-12-17.md`, section 2): one file a family, each case in one file; a refusal in `tests/` carries a key that both paths meet, since the two paths give the same text.

| Test | Cases | On the base | On the patch |
|---|---|---|---|
| `tests/TypeAliasExpansion.fss` | a plain alias at a parameter, a return and a local; an alias of an alias; of an arrow type; of a tuple type; with a type and a `nat` parameter; with a static argument of its own; as a static argument; at a generic's parameter type; as a `typecase` arm, taken and not | red: '** bug! Not yet implemented: TypeAlias at .../TypeAliasExpansion.fss:9.1' | green under walk; step 7: PASS under both libraries, joins under `one` |
| `tests/TypeAliasImported.fss`, with `test_library/TypeAliasApi.fsi` and `.fss` | an api's alias of `ZZ32`, of the api's own trait and of a tuple of aliases, used by an importer; the api's component declares the aliases again, the same | red: '** bug! Not yet implemented: TypeAlias at ProjectFortress/test_library/TypeAliasApi.fsi:11.1' | green; step 7: PASS under both, joins under `one` (by `fortress link`, which builds the helper) |
| `tests/TypeAliasRecursiveRefused.fss` and `.test` (refusal family) | `type R = Wrap[\R\]`; `type A = Wrap[\B\]` with `type B = A`. Key: `load_exception_matches=(?s)(?=.*Recursive type alias: R\b)(?=.*Recursive type alias: A\b)(?=.*Recursive type alias: B\b).*`, every refusal of the family on both paths | red: 'Failed after load', '** bug! Not yet implemented: TypeAlias at .../TypeAliasRecursiveRefused.fss:7.1' | green, 'Saw expected refusal at load'; step 7: refused at compile as its `.test` names, both libraries |
| `tests/TypeAliasOverloadRefused.fss` and `.test` | `g(x: Idx)` beside `g(x: ZZ32)`, one declaration twice. Key: walk's 'fails because their parameter lists have the same types' or the checker's 'There are multiple declarations of g with the same parameter type: ZZ32' | red: 'Failed after load', '** bug! Not yet implemented: TypeAlias at .../TypeAliasOverloadRefused.fss:5.1' | green; step 7: refused as named, both libraries |
| `tests/ExportTypeAliasMissing.fss` and `.test`, api `test_library/ExportTypeAliasMissing.fsi` | the component leaves out the api's `type Count = ZZ64` and declares `type Idx = ZZ32` the same; keys: the message's head (`WIcontains`), 'Missing declarations: {type Count', no 'type Idx' | red under walk on the old code: '** bug! Not yet implemented: TypeAlias at .../ExportTypeAliasMissing.fsi:4.1', rc 1 | green, 'Saw expected refusal at load'; step 7: refused as named, both libraries |
| `tests/ExportTypeAliasDiffers.fss` and `.test`, api `test_library/ExportTypeAliasDiffers.fsi` | the component declares `type Idx = ZZ64` for the api's `ZZ32`, `type Holder[\U\] = (U, ZZ32)` for the api's `Holder[\T\]`, and `type Same[\T\] = (T, String)` the same; keys: the message's head, `Idx` then `Holder`, no 'type Same' | red under walk on the old code: '** bug! Not yet implemented: TypeAlias at .../ExportTypeAliasDiffers.fsi:4.1', rc 1 | green; step 7: refused as named, both libraries |
| `tests/DoubleStruckNumberAliases.fss` | a value at each of the eight library aliases, computed, asserted and printed; `ℚ` at a parameter and a return; `ℤ32` to `ℤ64` by `widen` | red: 'ℤ32 is undefined.' and the like, 12 errors (the harness prints each double-struck letter as `?`) | green under walk, printing 'ℤ32 42' ... 'ℝ64 5.0625'; step 7: PASS under `one`, joins there; under the prelude 13 errors, as expected: the prelude declares no aliases (P-37) |
| `one_library_tests/ExportTypeAliasSame.fsi`, `.fss` and `.test` (`compile`) | the trait table's test: a component that exports an api keeping its aliases, `Idx`, `Boxed[\T\]` and `Tags`, declares them again the same, and the checker compares instances of one generic object (`pick` over `Box[\ZZ32\]` and `Box[\String\]`) beside them; also the export check's accepting case | red: '** bug! Not yet implemented: TypeAlias at .../ExportTypeAliasSame.fsi:8.1'; and on the patch without the trait table's fix, red twice (on the first variant of the patch and on the final code): 'java.lang.ClassCastException: class com.sun.fortress.nodes.TypeAlias cannot be cast to class com.sun.fortress.nodes.TraitObjectDecl', at `TraitTable.findDeclared(TraitTable.scala:66)` from `declaredTypeCons(TraitTable.scala:59)` | green, 'OK (time = 24319ms)', and in the onelibrary track |

The base's runs, as the calls echoed them and as they ended:

    Expected failure: each of the six walk programs is red on the base: the index builder stops each at its type alias, '** bug! Not yet implemented: TypeAlias' (...); DoubleStruckNumberAliases is refused, 'ℤ32 is undefined'.
    explorations/compile-ladder/rung-inference-walk/harness-one.sh .../tmp/h-base <the five programs and two .test files>
    F. interpret tmp/h-base/tests/TypeAliasOverloadRefused
     Failed after load
    com.sun.fortress.exceptions.InterpreterBug: ** bug! Not yet implemented: TypeAlias at tmp/h-base/tests/TypeAliasOverloadRefused.fss:5.1
    Tests run: 5,  Failures: 5,  Errors: 0

`TypeAliasExpansion` failed there another way, 'Missing label from a label expression' at its line 19: it named a function `label`, a reserved word. Renamed `spelled`, it was run again on the base, 'Expected failure: TypeAliasExpansion is red on the base, ...', and gave '** bug! Not yet implemented: TypeAlias at tmp/h-base2/tests/TypeAliasExpansion.fss:9.1', 'Tests run: 1,  Failures: 1'.

    Expected failure: the three compiled tests are red on the base: each compile stops at the index builder, '** bug! Not yet implemented: TypeAlias' (...).
    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh base ProjectFortress/one_library_tests ExportTypeAliasSame.test ExportTypeAliasMissing.test ExportTypeAliasDiffers.test
    . compile ProjectFortress/one_library_tests/ExportTypeAliasSame ** bug! Not yet implemented: TypeAlias at ProjectFortress/one_library_tests/ExportTypeAliasSame.fsi:8.1
    Tests run: 3,  Failures: 3,  Errors: 0

The export refusals were first compiled tests there. A plain compile test whose compile fails is red ('Must satisfy FAIL or fail should not appear in output compile'), so they were renamed `XXX...test`, as the folder's refusal tests are, and seen red on the old code ('Saw wrong failure', both). When walk was seen refusing the same programs with the same text (decision 1), they moved to `tests/` with two-path keys, their apis to `test_library/`, and were seen red under walk on the old code:

    Expected failure: under walk on the base's code, both programs stop at load with '** bug! Not yet implemented: TypeAlias' at the api's first alias, not with the export rule's message that their keys name, ...
    old-fortress.sh /home/user/fortress-base42 .../tmp/old-caches ExportTypeAliasMissing.fss
    ** bug! Not yet implemented: TypeAlias at .../tmp/oldexport/ExportTypeAliasMissing.fsi:4.1
    rc=1

The trait table's run, on the final code with only `TraitTable.scala` taken back to the base:

    Expected failure: on the final code without the trait-table fix, ExportTypeAliasSame is red: 'ClassCastException: ... TypeAlias cannot be cast to ... TraitObjectDecl'.
    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh nofix2 ProjectFortress/one_library_tests ExportTypeAliasSame.test
    java.lang.ClassCastException: class com.sun.fortress.nodes.TypeAlias cannot be cast to class com.sun.fortress.nodes.TraitObjectDecl (...)
    Tests run: 1,  Failures: 1,  Errors: 0

The first `XXX` test, `XXXExportTypeAliasMissing.test`, was also run once with `type Count = ZZ64` added to its component and then restored: red, 'Saw wrong failure'. It is gone with the move; its program is `tests/ExportTypeAliasMissing.fss`.

The passing runs on the final code: `harness-one.sh` over the four walk families and the library test, 'OK (5 tests)', and over the two export refusals, 'OK (2 tests)'; `junit.sh` over `ExportTypeAliasSame.test` under the one library, 'OK (1 test)'; and the suites and step 7 below. On the first variant of the export check (decision 1), `OneLibraryComponents.test` with the library's aliases and the three compiled tests of that moment gave 'OK (17 tests)', `FortressLibrary` compiled in 171 s; on the final code the onelibrary track compiles the fourteen again.

### The excluded forms, run

Programs beside this report, run under walk and compiled on both libraries, on the patch: walk and the one library on the first variant of the export check (decision 1), whose expander is the final one's, the prelude on the final code:

| program | walk | compiled, prelude | compiled, one library |
|---|---|---|---|
| `AliasWhere.fss`, `same[\T\](x: U): U where { type U = T } = x` | refused, 'U is undefined.' at 5:14 and 5:18 | the same, 2 errors | the same, 2 errors |
| `AliasIntParam.fss`, `type Shifted[\int j\] = Shift[\j\]` at `Shifted[\(0 - 2)\]` | PASS | PASS | PASS |
| `AliasOprParam.fss`, `type Combiner[\opr OP\] = Folder[\OP\]` at `Combiner[\+\]` | PASS | PASS | PASS |
| `AliasBoolParamNoCall.fss`, `type Flagged[\bool c\] = Flag[\c\]` at a parameter type | PASS | compiles; the run stops, 'NoClassDefFoundError: true$RTTIc' (R-763) | the same |
| `AliasBoolParam.fss`, the same with `f.isOn()` called | PASS | not run | the checker crashes, 'ClassCastException: ... TraitType cannot be cast to ... BoolExpr' in `StaticTypeReplacer.replaceIn` from `FnNameInfo.normalizedSchema` (R-764's site) |

So only the `where`-clause alias is a gap of aliases: draft row W below. An `int` and an `opr` parameter work on every path. A `bool` parameter's alias expands on every path (walk runs both programs; the compiled path compiles the one without the call), and the compiled path then stops where it stops without an alias: the same program with `Flag[\true\]` written in place of the alias crashed the checker with the same `ClassCastException` (run once, one library). That crash, at a dotted method without static parameters of its own on a receiver whose type has a `bool` static argument, is wider than R-764's claim, which names a method's own `bool` parameter: draft note N below.

### The checker's time (P-148)

The count stage, `explorations/coordinator/tools/checker-count/run.sh <tmp>/count/<N>.txt <tmp>/count/<N>`, once for the base build and once for the change (code state of local commit `061324622a`, whose code is the final patch's; the tests moved after it), one after the other, nothing else of this work beside them:

- base: 'real 2m14.717s', load at start 2.18 3.67 3.37;
- change: 'real 1m58.825s', load at start 3.64 3.07 3.19, with another session's `git log -S` on one core.

The two tables are equal (`diff` prints nothing; `#total 0`, `#locations 0`, `#crash none`, `#shadow matches the tracked StaticChecker`), and so are the two `run.txt` files, 34 lines each, after each run's tree path is replaced by `TREE`. Both equal the last landed gate's table (`compile-ladder/climb-batch-41/gate/checker-count.txt`). No slowdown.

The second pass: a JFR profile (`-XX:StartFlightRecording=settings=profile`) of the change's count-stage checker, from fresh caches, 7,819 execution samples. The expander is in 4 of them (0.05 %), `PreTypeCheckDesugarer.desugarComponent` in 7, `desugarApi` in 2, `ExportChecker.checkTypeAliases` in none, `TraitTable.findDeclared` in 9. The top frames by self time: `Walker.walkCases7$` 8.1 %, `ASTGenHelper$.scalaify` 6.2 %, `Walker.walkCases5` 4.6 %, `walkCases4` 4.3 %, `walkCases3` 3.5 %, `walkCases6` 3.3 %, `BoxesRunTime.equals2` 3.0 %. So the profile shows no gain in the new code, and the pass changed nothing: no `pass` run, no memo to audit.

The distance stage, `explorations/coordinator/tools/distance/run.sh`, once on the change: `#total 0`, every `#kind` 0, `#crash none`, `#shadow every shadow edit matched the tracked sources`, equal to the last landed gate's `distance.txt` but for its `#seconds` (224 here, `FortressLibrary` 145, beside the library order and step 7; 165 at the landing, on a 2.30 GHz host) and `#machine`.

### The whole tracks and step 7, on the final code

- `ant testFast`: 'BUILD SUCCESSFUL', 'Total time: 22 minutes 26 seconds' (beside the demo driver, which ran under `nice`). Compiler track 2,119 tests, library 86, othercompiler 263, onelibrary 244, misc 512 in 67 classes, each with 0 failures and 0 errors; `MethodSizeJUTest` 'Tests run: 2, Failures: 0'. The onelibrary track is `OneLibraryJUTest` over `one_library_tests/`, `OneLibraryComponents.test` first, which is what `ant testOneLibrary` runs, in the same JVM and caches: it stands for that target on this code state, which was not run a second time. Against the last landed gate: onelibrary 243 then, and the patch adds `ExportTypeAliasSame`; compiler 2,114 and misc 507 then, the differences the base's own (the patch adds no test there; misc gains `JvmFlagsJUTest`, 5 tests, on the base).

- `ant testSystem`: 'BUILD SUCCESSFUL', 'Total time: 12 minutes 3 seconds' (beside step 7). Shards 269, 257, 263 and 266 tests, 1,055 in all, each 'Failures: 0, Errors: 0'; the last landed gate had 1,048, and the patch adds 7 programs.
- Step 7, `explorations/coordinator/tools/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv 059a990bb5 tmp/s7/work tmp/s7/out`, with the gate's step 3 copies of the caches, 41 min 35 s beside `testSystem`, `EXIT=0`:

      LISTED	408	PASS 408	FAIL 0	LEAVES 0	GONE 0
      CANDIDATES	7	JOINS 7
      JOINS	one	tests/DoubleStruckNumberAliases.fss
      JOINS	one	tests/ExportTypeAliasDiffers.fss
      JOINS	one	tests/ExportTypeAliasMissing.fss
      JOINS	one	tests/TypeAliasExpansion.fss
      JOINS	one	tests/TypeAliasImported.fss
      JOINS	one	tests/TypeAliasOverloadRefused.fss
      JOINS	one	tests/TypeAliasRecursiveRefused.fss

  The gate writes the joins into the list at the landing; the patch does not edit the list.

- The demo driver (`tests-running.md`, "Outside the gate": the patch edits a phase that both paths run and the interpreter's library), `bash tmp/run-demos.sh tmp/demos` under `nice`, beside `testFast`: 'demos: 52 run, 52 reached their end', `EXIT=0`.

### Decisions

1. **The export check of aliases runs in the expander's phase, on both paths**, from `TypeAliasExpander.expand(Component)`, with its code in `ExportChecker.checkTypeAliases`. The alternative built first put it in the checker's export stage: `StaticChecker` set a component's aliases aside before checking it and passed them to `ExportChecker.checkExports`. It worked (the same tests passed), but `StaticChecker.java` is outside rung A's files (fork X3), and both gate stages shadow it: the count stage compiles its own copy, which then failed ('method checkExports in class ExportChecker cannot be applied to given types', the run's `javac.txt`), and the distance stage's `add-patch.py` anchors on the same line. A third way, keeping a component's aliases through the checker and dropping them after, would need cases in the checker's `Decls.scala` (whose `checkDecls` throws 'not yet implemented' on a declaration it has no case for, `scala_src/typechecker/impls/Decls.scala:360`) and in the code generator, which rungs K1 and H edit; read in the code, not built. The way taken keeps rung A in its six files. Its consequence: walk refuses such a component too, with the same text (runs above), so walk now checks a component's aliases against its api, and nothing else of the api (R-841 stands for the rest); and in the count stage, a library alias that differs would show as `#stopped`, an error before the checker, not in the export column (by the script's reading of such errors, `checker-count/run.sh`'s header; not run). No decision of the curator covers where the check runs; P-180 asks for one answer on both paths, which this gives.
2. **Declarations are compared with their aliases expanded**, each in its own unit, by the checker's `equalTypes` and `equalListStaticParams`. The specification compares the text ("compared after ASCII conversion and scanning", the footnote of "Export Statements"), so a component's `type A = B`, `B` its alias of `ZZ32`, satisfies an api's `type A = ZZ32` here, though the texts differ. Comparing as written needs the api's alias declarations kept unexpanded, which the checker then meets (`TypeWellFormedChecker` walks an api's `TypeAlias`, and an unexpanded one names aliases). Static parameters compare by name, as the export check compares them elsewhere (R-836). No decision covers it; the expanded reading is the one built.
3. **The export refusals' home is `tests/`** (form R of the dispatch edge-case suite): one program each, with keys that both paths meet, its api in `test_library/`; step 7 holds the compiled path to them under both libraries. `ExportTypeAliasSame` stays a compiled test of `one_library_tests/`, since the crash it guards is the checker's, which walk does not run.
4. **`ExportTypeAliasSame` is the trait table's test**, and also the export check's accepting case: one program, red on the patch without the fix and green with it. The crash needs only an alias in the table and a lookup of a trait by name (`TypeAnalyzer.scala:269`); which comes first depends on a hash set's order of identity hashes (`TraitTable.iterator`), read in the code, not measured. The test compares instances of a generic object to reach the lookup; it was red in both of its runs without the fix.
5. **No copyright header on `TypeAliasExpander.java`.** The probe gave it Oracle's; the revival wrote the file, and the revival's added sources carry none (`compiler/codegen/ArmInLineJUTest.java` and others).
6. **The `int`, `opr` and `bool` alias programs are not tests of the patch**: rung A's section puts those forms outside the rung. `int` and `opr` work everywhere, so they need no row; whether the rung adds them to `TypeAliasExpansion` is a decision not taken (question 2).

### Defects

- Fixed by the patch: R-18 (both paths stop at an alias), with every test above; the trait table's crash on an api that keeps an alias, which the probe found and no row holds (`ExportTypeAliasSame`).
- Draft row W (the `where`-clause alias), for the ledger's section 2:

      | ? | a type alias declared in a `where` clause is undefined where its declaration uses it, on both paths: `same[\T\](x: U): U where { type U = T } = x` gives 'U is undefined.' at the parameter and the return type, under walk at load and in the compiled checker on both libraries | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/trait-parameters.tex`, "Where Clauses" | `explorations/compile-ladder/plan-42/probes/type-aliases/AliasWhere.fss` | type-alias probe, plan 42 | siblings: R-18. The clause holds a `WhereTypeAlias` (`ProjectFortress/astgen/Fortress.ast`), which the disambiguator binds in no scope of its declaration and `compiler/TypeAliasExpander.java` (this probe's patch, against 059a990bb5) does not expand. Workaround: a top-level alias with the same static parameters. |

- Draft note N, for R-764: "The same crash at a dotted call of a method without static parameters of its own, on a receiver whose type has a `bool` static argument: `f.isOn()` for `f: Flag[\true\]` and `object Flag[\bool b\]() isOn(): Boolean = b end`, one library, with or without a type alias (type-alias probe, plan 42, `AliasBoolParam.fss`)."
- R-18's citation of `TypeAnalyzer.scala:703` is stale: the unreachable expansion is at `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:716`, and stays unreachable.

### The open rows that cite the files the patch edits (P-180, fork X3)

From `python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE`, run on `main` during this work:

- `PreTypeCheckDesugarer.java`, `TypeAliasExpander.java` (new): none.
- `IndexBuilder.scala`: R-18, which the patch fixes; R-1500 (a function named `coerce_...`, rung L's); R-122 (`property` declarations, which the same `match` still refuses, outside aliases).
- `TypeDisambiguator.java`: R-781 (contracts and `throws` dropped), another construct.
- `TraitTable.scala`: R-1087 (a matrix return type under the prelude), another lookup.
- `ExportChecker.scala`: R-769, R-834, R-835, R-836, R-844, R-1264, R-1348, each on functions, methods or objects, which the alias check does not touch; R-834 and R-1348 are `CONTESTED`.
- `Library/FortressLibrary.fsi` and `.fss`: 106 rows, on the library's numbers, arrays, operators, ranges and reductions; none names an alias or a spelling of a type (a grep of their lines), and the patch adds declarations without changing one, so each stays.

### Sentences of the specification made false

- `Specification/basic/types-vals-vars.tex:18-19`, `\note{Dimensions and units, type aliases, and some types in \secref{types-libraries} are not yet supported.}`; after: "Dimensions and units, type aliases in \KWD{where} clauses, and some types ...".
- `Specification/basic/declarations.tex:17-20`, "Qualified names, dimensions and units, tests and properties, where clauses, keyword and varargs parameters, and type aliases are not yet supported."; after: "... and type aliases in \KWD{where} clauses ...".
- `Specification/fortress/preamble.tex:106`, `\item type aliases` in the list of what the implementation lacks; after: `\item type aliases in \KWD{where} clauses`. Appendix I's entry for that list (`appendices/changes.tex`, its Effect from `:6773`) names each limit by its row and has no sentence on aliases; with draft row W added it would gain one.
- `basic/components/source-code.tex:323-330` holds, with decision 2's reading of "the same".

### For FACTS

- **Type aliases expand in the pre-type-checking desugaring, on both paths** (`compiler/TypeAliasExpander.java`, run from `PreTypeCheckDesugarer`): after it no phase meets an alias; a component's alias declarations are dropped there, an api's kept, expanded. Limits: a `where`-clause alias is undefined (draft row W); a `bool` parameter alias meets R-763 and R-764 on the compiled path. Evidence: the tests above; `int` and `opr` aliases by the probe programs. Detail: this section.
- **A component that exports an api declares each of the api's aliases again, the same, or both paths refuse it**, in that phase, with the export check's two messages. Limits: compared with aliases expanded (decision 2); walk checks nothing else of the api (R-841). Evidence: `tests/ExportTypeAliasMissing`, `tests/ExportTypeAliasDiffers`. A later worker would look for the refusal in the checker's export stage, and in the count stage's export column, and find neither.
- **The one library spells each number type also as a double-struck alias**, `ℤ32` to `ℝ64`, in `FortressLibrary`'s api and component. Evidence: `tests/DoubleStruckNumberAliases`. The prelude declares none, so a compiled program that writes one needs `FORTRESS_LIBRARY=one`.
- **The checker's trait table looks a trait up by name across every type constructor of the unit and of every api** (`TraitTable.iterator`, `findDeclared`), aliases among them; it skips one that is no trait or object. Evidence: `one_library_tests/ExportTypeAliasSame`.

### Rules for the skills

- An edit of `StaticChecker.java` that changes the export check's call, or the lines that the shadows anchor on, also needs the count stage's shadow copy and checksum (`tools/checker-count/shadow-src/`, `run.sh`) and the distance stage's anchors (`tools/distance/add-patch.py`) changed with it: otherwise the count stage's `javac` fails and the distance stage reports `#shadow STALE`. Evidence: decision 1's run.
- A plain compile test of a compiled test folder whose compile fails is red whatever its `compile_err_*` keys; a refusal there is an `XXX`-named `.test`. Evidence: the first run of the export tests, 'Must satisfy FAIL or fail should not appear in output compile'.
- `label` is reserved: a function of that name fails at parse, 'Missing label from a label expression'. Evidence: `TypeAliasExpansion`'s first base run.
- Skill sentences the patch makes false, for the rung's `record.md`: `interpreter.md`, "What walk checks", "Walk compares no component with the apis that it exports", now except a type alias; `library.md`, "Designing a change", the export check's list, to which aliases add a line (checked before the checker, on both paths); `compiler.md`, "The checker's time", the stages, where an alias's export error comes before stage 1. `SKILL.md`'s phase list names no pre-type-checking desugaring, where the expansion runs.

### Left for the rung

- Apply `patch.diff` to the base, `ant compileAll`, the library order, and the gate; the gate's step 7 lands the seven joins.
- The gather: close R-18 with these tests (and note its stale `TypeAnalyzer.scala` line); add draft row W; add note N to R-764, or a row if the gather judges it a separate defect.
- The specification's three sentences above, and the skill's, in the rung's report.
- The questions below.

### Questions for the curator

1. **Decision 2: is "the same" for an exported alias its text, or its expansion?** (a) the expansion, as built: an alias and its expansion are one type, which the specification also says; (b) the text, as the footnote reads: it needs the api's declarations kept unexpanded beside the expanded ones. The patch does (a).
2. **Do `int` and `opr` parameter aliases get test cases now?** They work on every path (the table above). (a) add them to `TypeAliasExpansion` in rung A; (b) leave them to the rung that builds `where`-clause aliases. The patch does (b), as rung A's section excludes the forms.
3. **Decision 1: may walk check an api's aliases when it checks nothing else of the api?** (a) yes, as built: one answer on both paths for aliases (P-180), R-841 open for the rest; (b) no: the alias check moves to the checker's export stage, with the two gate tools changed beside `StaticChecker`. The patch does (a).
