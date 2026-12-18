# Rung E (`rung-compiled-entry-point`): record lines for the gather

`<E>` is the rung's code commit, `f66e759b36` on `wip/rung-compiled-entry-point`, until the gather gives its commit on `main`.

## Findings

- **Compiled, the run time takes the component class's springboard by its whole descriptor, so a program's own top-level `main()` no longer runs in place of `run`.** Holds on the compiled path under either library, at any number of threads. `MainWrapper.main` takes the class's static `main` with no parameters and a `void` result, descriptor `()V` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java:55-63`, called at `:113`), where it took `cl.getDeclaredMethod("main")` by name and parameters (`:96` at the base), which could return the program's `public static FVoid main()`. The springboard keeps its name and the code generator is unchanged (`compiler/codegen/CodeGen.java:724-725`), so no class file changes. Evidence: `one_library_tests/OwnMainBesideRun`, red on the base (`junit.sh ownmain-base`: 'java.lang.ClassCastException: class java.lang.Thread cannot be cast to class com.sun.fortress.runtimeSystem.FortressTaskRunner', 'Tests run: 2,  Failures: 1'), green on `<E>` (`junit.sh ownmain-edit`: '. run ProjectFortress/one_library_tests/OwnMainBesideRun (942ms) PASS', 'OK (16 tests)'); the review's probes `MainName` and `MainNameLast` print `run` under the prelude, the one library and walk on `<E>`. What it means: execution calls `run` on both paths, as the specification (`Specification/basic/components/basic.tex`, "Execute") and both `Executable` apis say; `main` is a free identifier.
- **No program of the tests, the library or the model programs declares a top-level `main`**, so no listed program's run changes (a grep over `ProjectFortress`, `Library`, `CompilerLibrary` and the three programs' folders prints only `OwnMainBesideRun.fss:5`).

## FACTS.md

A new entry under "Execution model", beside F-348:

- **A compiled program starts at its component class's static `main` of descriptor `()V`, the springboard that the code generator writes, which calls `run`; a program's own top-level `main()` is a plain function.** The springboard is written only into a component that exports `Executable` (`compiler/codegen/CodeGen.java:643-646`, `:707-765`), so `fortress run` of any other component stops with `java.lang.NoSuchMethodException: X.main()V`, also where the component declares its own `main()`, which the base ran. `MainWrapper.main` finds it by name, no parameters, `void` result and `static` (`runtimeSystem/MainWrapper.java:55-63`), after the program's classes are initialized (F-348). A program's `main()` compiles to `static FVoid main()` beside it; no compiled Fortress function has a `void` result, so the descriptor singles the springboard out, and a lookup by name and parameters alone does not. Test: `one_library_tests/OwnMainBesideRun`. Detail: `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why" and "2. The test, failing on the base and passing after".

F-348 stays true: `MainWrapper.main` still initializes every component class before `run`.

## Ledger

- R-1493: closed by the gather with `one_library_tests/OwnMainBesideRun`, at `<E>`'s commit on `main`. No whole new line: the change fixes the row whole.
- No new row; no note.

## The record's sentences narrowed (for the gather, outside the specification)

- `explorations/coordinator/map/modules-and-phases.md:423`, "Then it invokes the named class's no-argument `main` (`:96-98`)." Where a program declares `main()`, the class has two such methods; `MainWrapper` invokes the static `main` of descriptor `()V` (`MainWrapper.java:55-63`, `:113-115` at `<E>`).
- `explorations/coordinator/map/compile-path-walkthrough.md:537-539`, "Then it invokes the named class's no-argument `main` (`runtimeSystem/MainWrapper.java:19, 30-46, 94-98`, ...)": the same.

## Specification

No sentence made false: `grep -rn '~1493' Specification --include=*.tex` prints nothing, and no passage names the lookup. `basic/components/basic.tex:171-191` writes `run(args: String...)`, which both apis drop (P-26); this change does not touch it.

## Handover line

- **E.** Rung E (`rung-compiled-entry-point`): compiled, a program's own top-level `main()` no longer runs in place of `run`: `MainWrapper.main` takes the springboard `main` by its descriptor `()V`, its name kept and no class file changed (R-1493; `one_library_tests/OwnMainBesideRun` red on the base with the `ClassCastException` before `run`, green after); no stage, the edit being the run time's.

## Revival change

**The change.** The team's compiled run time started a program by the static method `main` of the component class, found by name and parameters alone (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java:65` at `a874948ac`, `cl.getDeclaredMethod("main")`), while its code generator wrote that method, descriptor `()V`, as a springboard that starts the task pool and calls `run` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:629` there). A program that declared its own top-level `main(): ()` compiled it to a second static `main` of no parameters, returning `FVoid`, and the lookup could take it: under the compiler's prelude the program's `main` ran and `run` never did; under the one library the program died before `run` with 'ClassCastException: class java.lang.Thread cannot be cast to class ...FortressTaskRunner'. The tree now takes the static `main` whose descriptor is `()V`, which no Fortress function has, so `run` runs and `main` is a plain function on both paths (`MainWrapper.java:55-63`; test `one_library_tests/OwnMainBesideRun`). The reason: executing a component calls its `run` (`Specification/basic/components/basic.tex`, "Execute"), both `Executable` apis declare `run(): ()` (`Library/Executable.fsi:16`, `CompilerLibrary/Executable.fsi:16`), `main` is no reserved word (`ProjectFortress/src/com/sun/fortress/parser/Keyword.rats` holds none), and the team's walk prints `run` for the same program.

**Provenance.** R-1493, found by the review of colliding JVM names; fork X13's default (the springboard taken by its descriptor, its name kept), in climb batch 42, run 1, rung E.
