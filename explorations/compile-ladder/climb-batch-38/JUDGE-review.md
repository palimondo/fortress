<!-- The judge's ruling on climb batch 38's merged-diff review: its one blocking code finding, rung K's call resolution that reports a tie of a set the overloading check refuses as 'Ambiguous call' (R-1285), ruled a repair, with the repair's steps. -->

# Climb batch 38: the judge's ruling on the merged-diff review

Tree: `main` at `085845e62` (the gather's `da2698c58` and the review's corrections), base `da7e3d7eb`. The judge ran nothing: every result below is the review's or a rung's, quoted with its command where it has one. The review's routed items (review-routed.1, review-routed.2) and its record corrections are not ruled on here.

## The finding

The review's one blocking finding: since rung K's fix of R-1136 (`9dac09d54`), the call's resolution signals 'Ambiguous call' or 'Ambiguous method invocation' for a tie among a unit's own declarations also where the overloading check refuses the set that leaves the tie. That error stops the checker before the overloading check, so the set's refusal is never reported. Recorded as R-1285.

## Ruling: upheld, a repair

**What the merged tree does.** The head of `resolved` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1264-1289`) keeps the first by place only for P-60's tie, a candidate without a declaration and duplicates (`:1279-1281`). Any other tie that no override decides goes to `signalAmbiguity` and `return None` (`:1285-1288`). The base's clause `top.forall(ofThisUnit)` (`git show da7e3d7eb:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, `:1190-1191`, `:1213`) is gone, so the clause no longer depends on what the overloading check says of the set. `StaticChecker.checkComponent` reports the type check's errors and returns before the overloading check runs (`ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java:249`, `:269-272`, `:275`).

**What the record asks.** Fork K1 of this batch, its default on record (`explorations/coordinator/CLIMB-BATCH-38.md:673`), says: "A tie among a unit's own declarations that the overloading check accepts is 'Ambiguous call', as through an api ... The error reported follows the declaration that the rules decide, and where the pair breaks a rule, that rule's refusal in both orders." R-1136's earlier text gave the same repair: "Repair: keep the first only where the check refuses the set, or for duplicates." (`explorations/fortress-gap-ledger-history.md:11625`). P-181 makes the tie a static error. It does not say which of two static errors is reported, and K1 does. So the merged tree departs from K1 for every tie whose set breaks the Meet Rule. The review's evidence, `fortress compile ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.fss` under the prelude: 'Invalid overloading of tb in object Both' on `da7e3d7eb`; 'Ambiguous method invocation Both.tb: ... U->ZZ32; U->ZZ32.' on `da2698c58`; and 'Invalid overloading of tb in object Both' on `da2698c58` with the call removed.

**The review was right** on each of these points:
- The cause is the clause removed at `:1285-1288`.
- The departure is from K1's two clauses ("that the overloading check accepts"; "that rule's refusal in both orders").
- No gated test shows it, because K's decision 2 took the tied call out of the three revival tests that pinned the set's refusal (`explorations/compile-ladder/rung-checker-ties-imports/REPORT.md:117-123`, `:180`). Their changed lines are `ProjectFortress/compiler_tests/DottedMethodMeetBothBodies.fss:15`, `GenericBoundsNoMeet.fss:16` and `XXXGenericPairFreeArgument.fss:15`.
- The repair is a code repair.

One overstatement: the review says "every tie among a unit's own declarations". Ties that P-60, duplicates, an arrow without a declaration or an override decide (`:1279-1288`) still resolve without the error.

**Rung K was right** on three points:
- Taking out `top.forall(ofThisUnit)` is what K1 asks for a set that the check accepts. `XXXGenericTieInUnitAmbiguous` and `XXXTieNoValueAmbiguous` (F-434's tests) show it.
- Each of the three tests checks the set's refusal, as their comments say (`DottedMethodMeetBothBodies.fss:4`, `GenericBoundsNoMeet.fss:4`, `XXXGenericPairFreeArgument.fss:4`).
- Keeping each test's key was right.

**Rung K was wrong** to drop the call to keep that key. That fitted the tests to the code, where K1 asks for the rule's refusal at the call. The cost line of P-181's way 1a (`explorations/reviews/tie-rule-2026-11-24.md:77`, "pinned team messages that report the overloading check's refusal first need the call's error beside them") asked for the call's error beside the refusal, not in its place, and K1 then narrowed 'Ambiguous call' to sets that the check accepts.

**The skeptic** read the diff "as fork K1 asks" (`explorations/compile-ladder/rung-checker-ties-imports/SKEPTIC.md:18`) and missed K1's condition "that the overloading check accepts".

**Not dropped.** Rung K's other fixes stand: R-1145's `decide`/`callType`, R-1144, R-1142, R-1150, `tieType`'s exclusion (`c397e67ba`) and the override clause. The repair changes only what the last clause of the head does with a tie among the unit's own declarations. So the decision is a repair, not a drop.

## How the repair decides "a set the overloading check accepts"

The call's resolution cannot compute the check's verdict, for three reasons:
- The check judges two methods only in a trait or object that provides both (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:706-710`, `functionalMethodsAtOnePosition`).
- It reads the Meet Rule over the whole set (`meetRule`, `:712-736`).
- It runs on the index rebuilt after the type check (`StaticChecker.java:248`, `:275`).

A predicate at the call that copies these rules would misjudge a dotted or functional-method tie at a receiver that no type of the unit provides both to. There the check accepts, and K1 asks for 'Ambiguous call', but the predicate would bring R-1136's first by place back. So the repair holds the error and lets the check decide:
- The call still signals the ambiguity and returns `None`, as now, so the type check's attempts and try checkers behave as now.
- The error is marked as held in the main error log.
- `StaticChecker` sets the held errors aside when they are the only errors so far, then runs the overloading check.
- If the check refuses anything, its refusal is reported and the held errors are not.
- If the check refuses nothing, the held errors are reported.

This gives K1's two answers in both orders of the declarations. It is the reported error that changes: no program that the merged tree refuses compiles, and none that it compiles is refused.

## The repair's steps

1. **The restored tests, first.** Put back each tied call that K's decision 2 removed, word for word as at `da7e3d7eb` (`git show da7e3d7eb:<path>`):
   - `ProjectFortress/compiler_tests/DottedMethodMeetBothBodies.fss:15`: `println(C.m(0))` in place of `println("ran")`.
   - `ProjectFortress/compiler_tests/GenericBoundsNoMeet.fss:16`: `println(sort(ListI[\C\]))` before `println("ran")`.
   - `ProjectFortress/compiler_tests/XXXGenericPairFreeArgument.fss:15`: `println(o(Mixed, Box[\ZZ32\]))` in place of `println("ran")`.

   Each `.test` keeps its key (`XXXDottedMethodMeetBothBodies.test`, `XXXGenericBoundsNoMeet.test`, `XXXGenericPairFreeArgument.test`, all `compile_err_contains=Invalid overloading of ...`). Run the three through `junit.sh` on the merged tree and see each red, with the messages that `REPORT.md:119-121` quotes ('Ambiguous method invocation C.m', 'Ambiguous call to function sort', 'Ambiguous call to function o').
2. **A new test of R-1285, in both orders.** Write two compiled programs, each with its `.test`, each red on the merged tree:
   - `ProjectFortress/compiler_tests/GenericMethodBoundsInheritedNoMeetCompiled.fss`: the program of `ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.fss:6-21` under its own component name, with one comment line.
   - `GenericMethodBoundsInheritedNoMeetCompiledB.fss`: the same program with `trait Tb` declared before `trait Ta` and `object Both extends { Tb, Ta }`.
   - `ProjectFortress/compiler_tests/XXXGenericMethodBoundsInheritedNoMeetCompiled.test` and `XXXGenericMethodBoundsInheritedNoMeetCompiledB.test`, each `tests=<program>`, `compile`, `compile_err_contains=Invalid overloading of tb in object Both`.

   The `.test` files are `XXX`-named, as section 4 of `explorations/coordinator/CLIMB-BATCH-38.md` asks of a compiled refusal test (F-383).
3. **Held errors in the log.** In `ProjectFortress/src/com/sun/fortress/scala_src/useful/ErrorLog.scala:18-30`, give `ErrorLog` a list of held errors and a method `hold(error: StaticError)` that signals the error as `signal` does and marks it held. Keep `TryErrorLog` (`:49-54`) and `DummyErrorLog` (`:57-59`) as they are: there, `hold` is their `signal`. A try checker still fails on the error, and the singleton `DummyErrorLog` stores nothing. Add a `hold(hasAt, msg)` beside the checker's `signal` helpers (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/STypeChecker.scala:276-283`).
4. **The call holds a tie of the unit's own declarations.** In `Functionals.scala`, put back the base's `unitFile` and `ofThisUnit` (`da7e3d7eb`'s `Functionals.scala:1190-1191`) beside `duplicates` (`:1259`). In the head's last clause (`:1285-1288`), when `top.forall(ofThisUnit)`, signal the ambiguity through `hold`, not `signal`: `signalAmbiguity` (`:1391-1412`) gains a parameter for it. Everything else stays as it is:
   - `return None` and the `quiet` test;
   - the order of the clauses, `decideByOverride` first;
   - the coercion tie's clause (`:1267-1274`);
   - a tie with any imported declaration, which signals as now.

   The comment at `:1282-1284` should say that such a tie's error waits for the overloading check, whose refusal of the set is reported in its place (fork K1).
5. **The stage order.** In `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java`:
   - At `:249`, when the type checker's errors are all held errors of its log (`log`, `:232`) and `errors` was empty before them, keep them aside, out of `errors`. Do this before the `TypeCheckerResult` of `:250` is made, since it takes `errors`. Otherwise add them to `errors` as now.
   - Skip the assertion at `:264` while any are kept aside: the tied call stays unresolved, and the assertion would fire (R-291's assertion).
   - If the well-formedness check (`:268-272`) finds errors, report the kept errors with them.
   - After the overloading check (`:275`), if it finds errors, report them and drop the kept ones. If it finds none and some are kept aside, add them to `errors` and return as at `:276-279`.
6. **Run.**
   - The five tests of steps 1 and 2 must each show 'Saw expected failure'.
   - F-434's tests: `compiler_tests/XXXGenericTieInUnitAmbiguous`, `XXXTieErrorOrderA`, `XXXTieErrorOrderB`, `XXXTieNoValueAmbiguous`, `XXXCoercionTieAmbiguous`, `CoercionTieCovered`, `XXXOnDemandImportsDuplicate`, `XXXOnDemandImportsMeet`, `XXXOwnOperatorAtLibraryTypes` and `XXXOverrideOverStaticParameterCompiled`. `XXXGenericTieInUnitAmbiguous` and `XXXTieNoValueAmbiguous` must still show 'Ambiguous call', since the check accepts their sets.
   - Every compiled `.test` that keys 'Invalid overloading', 'Ambiguous', 'multiple declarations', 'should be a subtype of the' or 'Overload violation', as rung K ran them (`REPORT.md:117`, `:123`).
   - The whole suites that the skill's `tests-running.md`, "When to run a whole suite", asks for after a checker edit.
   - A key that changes is reported, and is not respelled to fit.
7. **The record.**
   - R-1285: rewrite its reproducer to `ProjectFortress/compiler_tests/XXXGenericMethodBoundsInheritedNoMeetCompiled.test` (`ledger.py rewrite`), then close it with the fix's commit and that test.
   - F-434 (`record.py set`): drop its R-1285 limit. State that a tie among the unit's own declarations is 'Ambiguous call' where the overloading check refuses nothing, and that otherwise the check's refusal is reported. Add the two new tests to its tests.
   - In `explorations/compile-ladder/climb-batch-38/RECORD.md`, note at `:301` that the repair's commit closes R-1285 and lifts the hold of K's first point, and that the three tests' calls are back. At `:312`, note that `GenericMethodBoundsInheritedNoMeetWalk` is still refused at compile, now as 'Invalid overloading of tb in object Both', which does not meet walk's key: no row, as `GenericMethodObjectWiderBoundNoMeetWalk`.
   - The open rows that cite `StaticChecker.java` (`ledger.py find --cites`: R-69, R-291, R-371, R-833, R-1063) stay, each with its reason. No row cites `ErrorLog.scala`.
   - Sentences of the specification made false: none is expected; check with the grep of `REPORT.md:164`.

## Rulings on fixes

`9dac09d54` (rung K): upheld. It is repaired by the steps above, not reverted: its R-1136 fix stands for sets that the overloading check accepts. The review's `085845e62` is not contested.

## For the curator

The repair's mechanism is a decision taken where the record settles only the behaviour (K1). There were three ways:
- **(a) Hold the call's error until the overloading check has run.** Taken. It decides by the check itself, in both orders. Its cost: `StaticChecker` and `ErrorLog`, team files, change in a few lines, and a tie of an accepted set loses its report for a compile in which the check refuses another set.
- **(b) A predicate at the call that copies the check's pair rules.** One file, but it misjudges ties of methods that the check judges only in a type that provides both, and there it brings R-1136's first by place back.
- **(c) Report both the check's refusal and the call's error.** Way 1a's cost line reads so, but K1 gives 'Ambiguous call' only to an accepted set.
