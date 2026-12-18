# Rung H: the run time's two instance caches checked on a hit (R-1490, R-1496)

- problem: the review of colliding JVM names, `explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md:8-32` (findings 1 and 2), its probes `LoaderMethodHash.fss` and `LoaderSumKey.fss`; ledger R-1490 (`fortress-gap-ledger.md:321`) and R-1496 (`:783`)
- spec: `Specification/basic/trait-parameters.tex:22-28` and `:67` ("Static parameters may be instantiated with static expressions"; "Type parameters are instantiated with types"): each call names its own instance; no sentence names a cache (`grep -rn -i 'cache' Specification --include=*.tex` prints only the program cache of `preliminaries/overview.tex:91`, `:132` and Appendix I)
- precedent: the team's lock-and-recheck of the miss path, `runtimeSystem/RTHelpers.java:136-141` at the base, kept and widened to compare what each entry was made for; the class loader's own cache keyed by the whole class name (`runtimeSystem/InstantiatingClassloader.java:259-265`), whose key cannot confuse two instances; the team's `RttiTupleMap`, a cache keyed by a tuple of RTTIs, whose hit compares each element by identity (`runtimeSystem/RttiTupleMap.java:91-101`), as `sameSerialNumbers` compares each serial number
- deviation: a table's data is now a chain of `BAlongTree.Instance` (`runtimeSystem/BAlongTree.java:213-229`), not the bare closure; the finder's hit calls `RTHelpers.cachedGenericMethodClosure` (`compiler/codegen/CodeGen.java:4066-4070`) in place of `BAlongTree.get(J)`
- historical: `ProjectFortress/src/com/sun/fortress/runtimeSystem/RTHelpers.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/BAlongTree.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java` (all three in the team's tree, `git cat-file -e a874948ac:...`; RTHelpers and BAlongTree unchanged since the team before this rung, the finder last changed by the team, 5a68404fdf, 2012-07-19)

One launch worked this rung. Commits: `e539cd7ebb` (step 1, the test), `735cd58eae` (step 2, the check), and the commit of this report.

## What changed and why

Two caches of generic instances in the compiled run time returned the entry for a key without checking it.

1. A generic method's instances. Each call pushes a 64-bit hash of its static arguments' text and the text (`CodeGen.emitFindGenericMethodClosure`, `compiler/codegen/CodeGen.java:9248-9251` now, `:9246` at the base); the method's finder (`generateGenericMethodClosureFinder`) read its table by the hash and returned any entry. Now the finder calls `RTHelpers.cachedGenericMethodClosure(table, hash, text)` (`runtimeSystem/RTHelpers.java:130-135`), which walks the instances kept under the key and returns the one whose `madeFor` is the call's text, by identity first (`i.madeFor == sig`), then `String.equals`; else `null`, and the finder goes on, as on a miss, to `findGenericMethodClosure`, which passes the text to `loadClosureClass` (`:101`, `:120`).
2. A dispatch method's generic arm, and an opened-size call. `RTHelpers.loadClosureClass(BAlongTree, String, RTTI[])` keys an instance by a sum of serial numbers times a constant for each place and returned any entry under the sum. Now its hit walks the instances under the key and returns the one whose serial numbers are the call's (`:187-191`, `sameSerialNumbers` at `:208-213`); a miss passes the serial numbers to `loadClosureClass` (`:201-204`). A generic dotted method's table is read by its finder (item 1) and by its dispatch method's generic arm alike (`compiler/OverloadSet.java:2884-2903` name the finder's field), so a key's chain can hold an instance made for a text beside one made for serial numbers; the arm's hit passes over an entry made for a text (`:190`, the skeptic's fix `29136281e1`).
3. The slower path, `loadClosureClass(long, BAlongTree, String, Object)` (`:147-178`): it loads the class wanted, then under the table's lock looks again for an instance made for the same (`Objects.deepEquals`, which compares two texts or two arrays of serial numbers), and where none is there, makes the instance and keeps it at the head of the key's chain (`t.put(l, new BAlongTree.Instance(madeFor, o, first))`). An instance made for other static arguments under the same key stays in the chain, so each colliding instance is made once and found again on the fast path.
4. The entry: `BAlongTree.Instance` (`runtimeSystem/BAlongTree.java:213-229`), with `madeFor`, `instance` and `next`, all final, so a reader without the lock sees a whole chain through the tree's volatile root.

The tables, their keys and every caller's signature stay; no string is built on a hit.

## The test, its failure and its pass

The test is one family file, `ProjectFortress/one_library_tests/GenericInstanceCacheCollisions.fss`, with `GenericInstanceCacheCollisions.test` (`link`, `run`, `run_out_contains=PASS`); no family of generic-instance run tests was in `one_library_tests/` (its 287 files listed; the nearest, `OneLibraryRunTupleElementsThroughGenericTrait` and `OneLibraryRunGenericAsString`, test a method's or a function's body, not its instances). Case 1, from `LoaderMethodHash.fss`: an object `Holder` with `pick[\X\](): Any = Made[\X\]`, called at two objects whose texts hash alike in this component. Case 2, from `LoaderSumKey.fss`: `pickAll` over six `Box`es, the probe's twenty objects `O0` to `O19` declared and touched in the probe's order. The program prints case 1's result before case 2 runs, so that one run on the base shows both failures, then asserts all four calls.

The two names, found with the review's `HashCollide.java` (`java HashCollide '⟦GenericInstanceCacheCollisions$Holder,GenericInstanceCacheCollisions$' '⟧' 11 1048576 7`, its third pair) and checked with its check:

    ⟦GenericInstanceCacheCollisions$Holder,GenericInstanceCacheCollisions$Tewazprsnu警⟧ -> -3929608742078234921
    ⟦GenericInstanceCacheCollisions$Holder,GenericInstanceCacheCollisions$Tbwdqdhrik彰⟧ -> -3929608742078234921

and in the compiled jar (`javap -c -p -cp default_repository/caches-one/bytecode_cache/GenericInstanceCacheCollisions.jar GenericInstanceCacheCollisions`), before each call:

    6: ldc2_w        #154                // long -3929608742078234921l
    29: ldc2_w        #154                // long -3929608742078234921l

The failing run, on the base's code (`cc98657cc4` with the test only), through the harness. The first base run's `Expected failure:` line named the cast as between two instances of `Marker`; the run showed it between two `Box`es, since the first call's instance, made for `O2, O9, O0, O0, O0, O2`, casts its first argument, a `Box[\O0\]`, to its parameter type `Box[\O2\]` before any `Marker` is made. So the line was corrected and the test run again on the base before the edit:

    echo "Expected failure: on the base's code the link passes and the run test is red: the run prints 'pick[Tbwdqdhrik彰] gives Made[Tewazprsnu警]' (case 1: ...), then dies in pickAll's second call with 'ClassCastException: class GenericInstanceCacheCollisions$\=Box⟦...O0⟧ cannot be cast to class ...Box⟦...O2⟧' (case 2: ...), with no PASS"
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base2 ProjectFortress/one_library_tests GenericInstanceCacheCollisions.test

    . run ProjectFortress/one_library_tests/GenericInstanceCacheCollisions (1100ms) pick[Tbwdqdhrik?] gives Made[Tewazprsnu?]
    Caused by: java.lang.ClassCastException: class GenericInstanceCacheCollisions$\=Box?GenericInstanceCacheCollisions\%O0? cannot be cast to class GenericInstanceCacheCollisions$\=Box?GenericInstanceCacheCollisions\%O2? (GenericInstanceCacheCo
    Failed to satisfy run_out_contains; expected
    FAILURES!!!
    Tests run: 2,  Failures: 1,  Errors: 0

(The harness's output prints `?` for each character outside Latin-1.)

The passing run, the last after the last change of code (`735cd58eae`'s code, built, the one library's fourteen components compiled first):

    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh final ProjectFortress/one_library_tests OneLibraryComponents.test GenericInstanceCacheCollisions.test

    . run ProjectFortress/one_library_tests/GenericInstanceCacheCollisions (2329ms) pick[Tbwdqdhrik?] gives Made[Tbwdqdhrik?]
    pickAll(p0, p0, p19, p19, p3, p0) gives Marker[O0, O0, O19, O19, O3, O0]
    PASS
    OK (16 tests)

The machine line: `nproc 4; Intel(R) Xeon(R) Processor @ 2.10GHz; 2100.000 MHz; load at start 1.72 1.25 0.82; FORTRESS_THREADS=4`. At one thread, as the skill asks of a change of shared mutable state, on the same code: `FORTRESS_LIBRARY=one FORTRESS_THREADS=1 ../bin/fortress run GenericInstanceCacheCollisions` prints the same three lines and exits 0.

## Programs run on the new code

The review's runs on the base are the before (`loader-runtime-verified.md`, findings 1 and 2: `WRONG: the second call ran the first call's instance`, and `ClassCastException: class LoaderSumKey$\=Box⟦LoaderSumKey\%O0⟧ cannot be cast to ...O2⟧`, on both libraries). On the final code, from a copy of the probes under the worktree's `tmp/`:

    bin/fortress compile LoaderMethodHash.fss && bin/fortress run LoaderMethodHash      (prelude; the same with FORTRESS_LIBRARY=one)
    pick[Tvouafossg深] gives Marker[Tvouafossg深]
    pick[Tybrndbggz靯] gives Marker[Tybrndbggz靯]
    RIGHT

    bin/fortress compile LoaderSumKey.fss && bin/fortress run LoaderSumKey             (prelude; the same with FORTRESS_LIBRARY=one)
    first call done
    RIGHT

Each prints `RIGHT`, exit 0, on both libraries. A scratch copy of the test with each call repeated after the collision, in alternating order (a hit whose instance is second in its key's chain), prints the right instance for each of the six calls, at one thread and at four:

    again: Made[Tewazprsnu警] Made[Tbwdqdhrik彰] Made[Tewazprsnu警]
    again: Marker[O2, O9, O0, O0, O0, O2] Marker[O0, O0, O19, O19, O3, O0] Marker[O2, O9, O0, O0, O0, O2]
    PASS

## Where the fix belongs, and the precedent search

The defect is in the run time's two tables and the finder that the code generator writes to read one of them (`map:modules-and-phases.md#B.11 The runtime`; the brief's files). Walk keeps no such cache. The check belongs where the hit is read: in the finder's hit, which now calls one method of `RTHelpers`, and in the generic arm's hit inside `RTHelpers.loadClosureClass`. Both checks and both makers of entries sit in `RTHelpers`, the entry's shape in `BAlongTree.java`.

Precedent search: no earlier change repaired an unchecked hit of a hashed cache (`git log` of `RTHelpers.java` and `BAlongTree.java` shows no change since the team; the ledger find of the review: none; R-415 made the serial counter atomic, another defect). In `RTHelpers.java` the two readers of a table are the only hashed lookups: `getRTTIclass` builds the class name and asks the class loader, whose cache is keyed by the whole name. So no other site of the defect in its file: 0. The team's own pattern on the miss path, load outside the lock and look again under it (`RTHelpers.java:136-141` at the base), is kept and now compares what the entry was made for.

## What the specification settles

Each call names its own instance (`basic/trait-parameters.tex:22-28`, `:67`), walk runs each, and P-180 makes the paths' difference a defect. The specification names no cache, so it says nothing of how one is checked. `grep -rn '~1490' Specification --include=*.tex` and `grep -rn '~1496' Specification --include=*.tex` print nothing.

## Sentences of the specification made false

None. No sentence of `Specification/` names these caches, and no sentence names R-1490 or R-1496 (the two greps above). One code comment outside this rung's declarations reads as if a key named one instance: `CodeGen.openedSizeTable`'s comment, "The key, the hash of the static arguments' descriptors (RTHelpers.loadClosureClass), names one instance of the one callee of the call" (`compiler/codegen/CodeGen.java:10212-10213`). It was not true at the base either, since a sum can collide; now a key names a chain of instances, each checked. The declaration is not this rung's (the brief's "Not: ... the tables' creation"), so the comment stays.

## The stages, the suites and step 7's list

- The stages: none, by the section ("The stages. None: your edits are in the code generator's finder and the run time"). STAGE_BLIND files: `ProjectFortress/src/com/sun/fortress/runtimeSystem/RTHelpers.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/BAlongTree.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java` (`generateGenericMethodClosureFinder` and its doc comment only), and the test files `ProjectFortress/one_library_tests/GenericInstanceCacheCollisions.fss` and `.test`. No file beyond those that the section names.
- Whole suites: none. The edit is in the code generator and the run time, for which the skill asks the rung's own tests and, where the change is near transactions, top-level mutable state or the class loader's first load, the four-thread atomic runs; the caches are none of these, so no atomic run (the section: "No atomic run asked here"). The test ran at four threads (the harness) and at one.
- Step 7's list: no program of `ProjectFortress/tests/` is known to stop at a collision of these caches: the survey's report names no `ClassCastException` among the run-phase stops (`explorations/compile-ladder/suite-compiled-2026-11-24/REPORT.md`, "Where the rest stop"; `grep -ci classcast` of its `programs.tsv` and `analysis.txt`: 0), and an accidental collision of the hash needs about 2^32 instances of one method (`loader-runtime-verified.md`, finding 1, "Reach"). So the list of programs that the change can make pass is empty, and `run.sh` was not run on one.
- The demo driver: not run; the change is not in walk, a shared phase or a library.

## Points to report

1. **Each case, failing and passing.** Case 1 (R-1490) and case 2 (R-1496) of `one_library_tests/GenericInstanceCacheCollisions.fss`, both failing in one harness run on the base with the expected failure echoed, and passing after (the runs above). The colliding names: `Tewazprsnu警` and `Tbwdqdhrik彰`, both texts hashing to -3929608742078234921 in this component. The family file is new, since none was there.
2. **The check as made.** A generic method's hit: `RTHelpers.cachedGenericMethodClosure` (`RTHelpers.java:130-135`) compares the static arguments' text that the instance was made for with the call's, `==` then `String.equals`. A generic arm's or opened-size call's hit: `RTHelpers.loadClosureClass(BAlongTree, String, RTTI[])` (`:187-191`) with `sameSerialNumbers` (`:208-213`) compares the serial numbers. A mismatch goes on to the next instance under the key (`Instance.next`), and where none is made for the call, to the slower path (`loadClosureClass(long, BAlongTree, String, Object)`, `:147-178`), which makes the instance and keeps it under the same key, at the head of the chain, under the table's lock.
3. **What a hit costs.** A generic method's hit, before: `getstatic table; lload hash; invokevirtual BAlongTree.get(J)` (`CodeGen.java:4066-4068` at the base). After (`javap` of `GenericInstanceCacheCollisions$Holder`'s finder and of `RTHelpers`): `aload sig` and an `invokestatic` of `cachedGenericMethodClosure` in place of the `invokevirtual`, whose body on a hit runs the same `BAlongTree.get(J)` and then `checkcast BAlongTree$Instance`, one `ifnull`, `getfield madeFor`, one `if_acmpeq` (the one comparison), `getfield instance`. No string, no allocation. A generic arm's hit, before: `t.get(hash)` and a null test (`RTHelpers.java:168-170` at the base); after: `checkcast`, a null test, `getfield madeFor`, `instanceof long[]` (the skeptic's fix `29136281e1`), `checkcast long[]`, one comparison of the counts, and one comparison per static argument (`params[i].getSN()` against the kept number), then `getfield instance`. That is more than one comparison where a call has more than one static argument: the reserved point below.
4. **The drift check's places** (section 3, "The drift check, for every skeptic"): the instance that a hit returns is a dispatch choice, decided at (a) `RTHelpers.cachedGenericMethodClosure` (`:130-135`), by the text; (b) the generic arm's hit in `RTHelpers.loadClosureClass(BAlongTree, String, RTTI[])` (`:187-191`) with `sameSerialNumbers` (`:208-213`), by the serial numbers; (c) the locked look in `loadClosureClass(long, BAlongTree, String, Object)` (`:154-158`), by `Objects.deepEquals` of what each entry was made for. (d) The finder written by `CodeGen.generateGenericMethodClosureFinder` (`CodeGen.java:4066-4070`) calls (a) and decides nothing itself. No second cache: a colliding instance is kept in the same table under the same key (`BAlongTree.Instance.next`, `BAlongTree.java:213-229`).
5. **Open rows that cite an edited file, beyond the section's.** `ledger.py find --open --all --cites` for `RTHelpers.java`: R-1490 and R-1496 only; for `BAlongTree.java`: none; for `CodeGen.java`: 39 rows, R-1490 and 38 others (R-1255, R-406, R-320, R-375, R-594, R-1212, R-1257, R-1310, R-1389, R-1420, R-1422, R-352, R-353, R-526, R-304, R-377, R-701, R-964, R-995, R-1001, R-1055, R-1067, R-1070, R-1088, R-1106, R-1203, R-1204, R-1217, R-1218, R-1219, R-1230, R-1245, R-1251, R-1344, R-1345, R-1493, R-1531, R-1475). Each stays: none is at `generateGenericMethodClosureFinder`'s hit, which is all this rung edits in the file. The nearest, R-1389, is the finder's and its table's name, written twice for two generic methods that differ only in `where` bounds (a `ClassFormatError` at load): a defect of the name, which the check does not reach; R-1493 is rung E's and R-1531 rung F's (P-180; fork X3).
6. **The files edited, for STAGE_BLIND**: the five above; none beyond those named. The skeptic's fix `29136281e1` adds one beyond them, the unit test `ProjectFortress/src/com/sun/fortress/runtimeSystem/GenericInstanceTableJUTest.java`, beside `RTHelpers.java`.
7. **Reserved point reached: a hit whose check needs more than a comparison.** The generic arm's hit compares the count and then each static argument's serial number, so a call of n static arguments makes n + 1 comparisons (n is 1 to 6 by the arity entry points, `RTHelpers.java:215-244`, more in the array form). A sum of serial numbers determines no single value that one comparison could test, short of a second map from the arguments to a canonical object, which the drift check names a finding. The generic method's hit makes one comparison where the text is the identical constant, as both callers push it (`ldc`). Reversible; it holds nothing.
8. The other reserved point, a caller of the caches outside the files that the check needs, is not reached: `OverloadSet`'s generic arm, `CodeGen.openedSizeCall` and `MethodInstantiater.visitMethodInsn` call the caches with the signatures that stay, and the forwarding finders (`CodeGen.java:1656-1661`) and the abstract ones (`:10812`) keep `genericMethodClosureFinderSig`.

## Decisions

1. **The entry carries what it was made for in a class of `BAlongTree.java`**, `BAlongTree.Instance`, stored as the table's data. Ways not taken: a field added to `BAlongTreeNode`, which changes every node of every tree and the structure that `BAlongTreeJUTest` tests; a class in `RTHelpers.java`, which the class loader defines a second time (it loads `RTHelpers` itself, "Custom load", `InstantiatingClassloader.java:278-285`, since `mustUseSystemLoader` lists the prefix `com.sun.fortress.runtimeSystem.BAlongTree` but not `RTHelpers`, `:2969-2990`), so two entry classes could meet one table; the instance's class name compared with the class wanted, which builds the name on every hit (X12: "building no string").
2. **Its fields and constructor are public.** The class loader's copy of `RTHelpers` and the system loader's `BAlongTree$Instance` are in two runtime packages, so a package-private member would not be reachable from it. Read in the code (above), no run shows it. Way not taken: package-private members.
3. **A collision's instance is kept in the same table, under the same key, chained.** Ways not taken: a second cache keyed by the whole text, which the drift check names a finding; a mismatch that makes a fresh instance each time and keeps none ("makes or finds" allows it), which asks the class loader and calls `newInstance` on every colliding call and gives the closure no stable identity; new keys, which X12 rules out (the keys stay).
4. **A generic method's hit compares by identity, then `String.equals`.** Both pushes of the text are `ldc` constants (`CodeGen.java:9251` and the class loader's rewrite of a symbolic text, `MethodInstantiater.java:235`), interned, so identity decides every hit today; `equals` runs only where identity fails, a collision or a text that arrives as another object. Ways not taken: `equals` alone, a call on every hit; identity alone, which a non-interned text would turn into a slower path on every call.
5. **A generic arm's entry is made for its serial numbers, a `long[]`.** X12's words, and the numbers that the key sums. Way not taken: the `RTTI` objects themselves, whose identity is the same thing (`RTTI.java:24-50`, one number from an `AtomicLong` for each object) but which the table would then hold.
6. **The finder's hit check is a static method of `RTHelpers`, `cachedGenericMethodClosure`, called from the finder.** Ways not taken: the comparison and the chain's walk written as bytecode in every finder of every compiled class; a method of `BAlongTree` comparing texts, which puts one kind of check in the generic tree and leaves the other, which needs `RTTI`, in `RTHelpers`.
7. **The slower path compares by `Objects.deepEquals`**, one comparison for a text or an array of serial numbers, on the locked path only. Way not taken: two locked paths, one per kind, each with a copy of the class loading's error handling.
8. **`sameSerialNumbers` compares the counts first**: one comparison of integers that keeps the check from reading past an array if a table ever held instances of two arities; today each table belongs to one generic declaration. Way not taken: no count, which rests the check on that.
9. **One family file with both cases and one `.test` file**, the brief's `GenericInstanceCacheCollisions.fss`. Case 1 prints its instance before case 2 runs, and the asserts come after both, so that one red run on the base shows both failures. Ways not taken: two `.test` files over one program, which would run one program twice; asserts in place, where case 1's failure would stop the run before case 2.
10. **No atomic run and no whole suite**, by the skill's rule for the code generator and the run time and the section's "No atomic run asked here"; the test ran at one thread and at four.

## Defects and their homes

- R-1490: home 1, repaired by this change, case 1 of `one_library_tests/GenericInstanceCacheCollisions` (the first and second asserts).
- R-1496: home 1, repaired by this change, case 2 of the same test (the third and fourth asserts).
- The generic arm's hit cast every entry under its key to `long[]`, so in a generic dotted method's table, which its finder shares, an entry made for a text under the arm's key stopped the call with a `ClassCastException`: home 1, repaired by the skeptic's fix `29136281e1`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/GenericInstanceTableJUTest.java`. No Fortress program reaches it at a cost a test can pay: it needs a text whose 64-bit hash equals a sum of serial numbers.
- No other defect measured.

## For FACTS

**The compiled run time's caches of generic instances check each hit against the static arguments that its instance was made for.** Holds on the compiled path, both libraries. A generic method's finder reads its table by a 64-bit hash of the static arguments' text (`CodeGen.emitFindGenericMethodClosure`), and a dispatch method's generic arm and an opened-size call read theirs by a sum of serial numbers (`RTHelpers.loadClosureClass`); under each key a table keeps a chain of `BAlongTree.Instance`, each with the text or the serial numbers that it was made for, and a hit compares them (`RTHelpers.cachedGenericMethodClosure`, `sameSerialNumbers`). The choice a later worker would get wrong: code that writes or reads one of these tables must keep and read `BAlongTree.Instance` entries, not bare closures, or the casts at the hit fail. Test: `ProjectFortress/one_library_tests/GenericInstanceCacheCollisions` (fails if either check stops holding). Detail: this report, "What changed and why".

## Commands worked out

- `java HashCollide PREFIX SUFFIX 11 1048576 7`, with the prefix `⟦<component>$Holder,<component>$` and the suffix `⟧`, finds two names whose generic-method texts collide in a component that declares an object `Holder` with a generic method of one type parameter; it ran in under a second. The text's form is confirmed by `javap -c -p` of the component class (the `ldc` beside each `ldc2_w`).

## Revival change

Revival change: none. The change brings the compiled path to what the specification and walk already give, each call's own instance (`basic/trait-parameters.tex:22-28`; walk prints `RIGHT` on both probes, `loader-runtime-verified.md`); the team's compiler's unchecked hit was a defect that no source states as a rule, and no rule of the language changes.
