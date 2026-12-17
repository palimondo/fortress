<!-- Type-alias probe for P-197 (R-18), 2026-12-17, on base 059a990bb5 (code equal to main's): aliases expanded in the pre-type-checking desugaring phase that walk and the compiled path both run (PreTypeCheckDesugarer.java:79 and :118, new TypeAliasExpander.java), with the index builder (IndexBuilder.scala:188) and the disambiguator (TypeDisambiguator.java forTypeAlias) taught the declaration and one checker lookup (TraitTable.scala:66) taught to skip it; all seven programs behave as the Working Draft says on walk, compiled on the prelude and compiled on the one library, for 142 added and 8 removed lines in 5 files. -->

# Type aliases: the probe

Brief: the coordinator's probe brief of 2026-12-17 for P-197 and ledger R-18. Base build
`/home/user/fortress-base42` (`059a990bb5`), worktree `/home/user/fortress-alias` seeded from it,
removed at the end. Patch: `patch.diff` beside this file. Programs: the `Alias*.fss` and
`AliasLib.fsi` beside it; run each from this folder.

## The answer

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
