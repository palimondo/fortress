# Rung H: record lines for the gather

## Findings

1. **The compiled run time's two caches of generic instances now check each hit against what the instance was made for, so each call runs its own instance (R-1490, R-1496 repaired).** Conditions: the compiled path, both libraries, every compiled call of a generic method (its finder's table, keyed by a 64-bit hash of the static arguments' text) and every call through a dispatch method's generic arm or at an opened size (`RTHelpers.loadClosureClass`, keyed by a sum of serial numbers). Evidence: `runtimeSystem/RTHelpers.java:130-135` (`cachedGenericMethodClosure`, the text compared by identity, then `String.equals`), `:187-191` with `:208-213` (the serial numbers compared), `:154-161` (the slower path keeps a colliding instance under the same key, chained); `runtimeSystem/BAlongTree.java:213-229` (`BAlongTree.Instance`); `compiler/codegen/CodeGen.java:4066-4070` (the finder's hit calls the check). A generic dotted method's table is read by its finder and by its dispatch method's generic arm alike (`compiler/OverloadSet.java:2884-2903` name the finder's field), so one key's chain can hold an instance made for a text beside one made for serial numbers, and each reader passes over the other kind (`RTHelpers.java:132`, `:190`; `ProjectFortress/src/com/sun/fortress/runtimeSystem/GenericInstanceTableJUTest.java`, the skeptic's fix `29136281e1`). The test `ProjectFortress/one_library_tests/GenericInstanceCacheCollisions` was red on the base, one run showing both cases:

       FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base2 ProjectFortress/one_library_tests GenericInstanceCacheCollisions.test
       . run ProjectFortress/one_library_tests/GenericInstanceCacheCollisions (1100ms) pick[Tbwdqdhrik?] gives Made[Tewazprsnu?]
       Caused by: java.lang.ClassCastException: class GenericInstanceCacheCollisions$\=Box?GenericInstanceCacheCollisions\%O0? cannot be cast to class GenericInstanceCacheCollisions$\=Box?GenericInstanceCacheCollisions\%O2? (GenericInstanceCacheCo
       FAILURES!!!

   and green on `735cd58eae`:

       FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh final ProjectFortress/one_library_tests OneLibraryComponents.test GenericInstanceCacheCollisions.test
       . run ProjectFortress/one_library_tests/GenericInstanceCacheCollisions (2329ms) pick[Tbwdqdhrik?] gives Made[Tbwdqdhrik?]
       pickAll(p0, p0, p19, p19, p3, p0) gives Marker[O0, O0, O19, O19, O3, O0]
       OK (16 tests)

   The review's probes `LoaderMethodHash` and `LoaderSumKey` print `RIGHT` compiled on both libraries on `735cd58eae`. What it means for the work: a hit costs, for a generic method, one reference comparison more and no string; for a generic arm, one comparison of counts and one per static argument. The tables, their keys and the callers' signatures stay, so K1's `OverloadSet` and `MethodInstantiater` need nothing from it. Detail: `REPORT.md`, "What changed and why" and "Points to report".

2. **Code that writes or reads one of these tables keeps `BAlongTree.Instance` entries, not bare closures.** Conditions: the tables made by `generateGenericMethodClosureFinder`, which a generic dotted method's dispatch method's generic arm reads too, the component's tables of `OverloadSet`'s generic arms of top-level functions and `CodeGen.openedSizeTable`. Evidence: the casts at `RTHelpers.java:130-131`, `:155` and `:189`; read in the code, the test above exercises both. What it means: a new cache of generic instances, or a new reader of these, goes through `RTHelpers`, or the cast at the hit fails.

## The FACTS entry

**The compiled run time's caches of generic instances check each hit against the static arguments that its instance was made for.** On the compiled path, both libraries: a generic method's finder reads its table by a 64-bit hash of the static arguments' text, and a dispatch method's generic arm and an opened-size call read theirs by a sum of serial numbers; a generic dotted method's finder and its dispatch method's generic arm read one table, so a key's chain can hold both kinds. Under each key a table keeps a chain of `BAlongTree.Instance`, each with the text or the serial numbers that it was made for, and a hit compares them, passing over the other kind (`RTHelpers.cachedGenericMethodClosure`, `sameSerialNumbers`). Code that writes or reads such a table keeps `Instance` entries. Tests: `ProjectFortress/one_library_tests/GenericInstanceCacheCollisions`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/GenericInstanceTableJUTest.java`. Detail: `explorations/compile-ladder/rung-runtime-instance-caches-checked/REPORT.md`, "What changed and why".

## Ledger rows

- R-1490: closed by the gather, commit `735cd58eae`, test `ProjectFortress/one_library_tests/GenericInstanceCacheCollisions` (case 1: `pick` at `Tewazprsnu警` and `Tbwdqdhrik彰`, whose texts hash to -3929608742078234921).
- R-1496: closed by the gather, commit `735cd58eae`, test `ProjectFortress/one_library_tests/GenericInstanceCacheCollisions` (case 2: `pickAll` at `O2, O9, O0, O0, O0, O2` and `O0, O0, O19, O19, O3, O0`).
- No other row changes, and no new row.

## Sentences made false

None. No sentence of the specification, FACTS or the skill names these caches (`grep -rn -i cache Specification --include=*.tex`: only the program cache; `grep -rn '~1490\|~1496' Specification --include=*.tex`: nothing).

## The handover line

Rung H landed: the run time's caches of generic instances (a generic method's finder, a dispatch method's generic arm, an opened-size call) keep under each key a chain of `BAlongTree.Instance` and check each hit against the static arguments' text or serial numbers that its instance was made for; R-1490 and R-1496 close with `one_library_tests/GenericInstanceCacheCollisions`.

## Revival change

Revival change: none. The change brings the compiled path to what the specification (`Specification/basic/trait-parameters.tex:22-28`, `:67`: each call's static arguments instantiate its own instance) and walk already give; the team's compiler's unchecked hit was a defect that no source states as a rule, and no rule of the language changes.
