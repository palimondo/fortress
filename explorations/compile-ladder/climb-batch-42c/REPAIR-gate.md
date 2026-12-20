# Climb batch 42c: the repair of the gate on the merged tree

- role: the repair on the merged tree, carrying out `JUDGE-gate.md` (committed in `05723f86a9`)
- first launch of this role: `git log 47ec9dd496..HEAD` held no commit after `05723f86a9`, the tree had no uncommitted edit, this file did not exist, and no build, test or Java process ran
- head before: `05723f86a9`; the code head that the gate built and measured: `7030dbaf41` (`289a28e91b` and `05723f86a9` change only the record and `Specification/appendices/changes.tex`)
- the code commit: `ff015972e5`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java` alone

## What was done, by the ruling's steps

1. **The failure seen first**, on the tree at `05723f86a9` with the gate's build (`Constructor.class` newer than its source), at 2026-12-20T13:27:50Z:

        Expected failure: walk refuses Trait.Method.e at load, 'Overloading of catalyze(reaction:Reaction):() ... and catalyze(reaction) ... fails the Meet Rule'
        exit=1
        Overloading of catalyze(reaction:Reaction):()/home/user/fortress/SpecData/examples/basic/Trait.Method.e.fss:20:3-21:1 and catalyze(reaction)/home/user/fortress/SpecData/examples/basic/Trait.Method.e.fss:29:3-59 fails the Meet Rule: neither is found to be more specific than the other or to exclude it, ...

   The command: `timeout -k 5 120 bin/fortress SpecData/examples/basic/Trait.Method.e.fss`, set up as the skill's `build-and-caches.md` says. The message is the gate's (`ProjectFortress/TEST-RESULTS/TEST-com.sun.fortress.tests.unit_tests.SpecDataJUTest.txt:151`).
2. **The trait check reads typed methods.** In `Constructor.checkTraitDottedMethods`, after `inheritable` is filled and before `own` is grouped by name, each method of `own` that `typedFromImplemented(own, inheritable)` maps is replaced with the method that it maps to (`Constructor.java:774-779` at `ff015972e5`), the loop of `finishInitializing` (`:268-275`) without its two `signaturesToTraitsContainingMethods` lines. `own` is `declaredIn`'s fresh `ArrayList` (`:966-967`), so it is set in place. The doc comment gains one sentence (`:762-765`): a method of t that leaves out a parameter's type is read at the type of the abstract declaration that it implements (`typedFromImplemented`; traits.tex, "Method Declarations"), not at the `Any` that walk binds it to. No other line changed: `git show --stat ff015972e5` prints `Constructor.java | 11 ++++++++++-`.
3. **The build**: `ant compileAll` in the background, 'BUILD SUCCESSFUL', 'Total time: 56 seconds', 'EXIT=0'; it emptied `default_repository/caches` and `caches-one` (the implementation changed). Neither stage runs: the edit is under `interpreter/evaluator/`, which neither the checker count nor the distance stage reads (the repair's brief, "The checker count and the distance"), so no shadow copy, `STOCK_SHA` or anchor moves.
4. **The programs**, on the tree at `ff015972e5`:
   - `timeout -k 5 120 bin/fortress SpecData/examples/basic/Trait.Method.e.fss` at 2026-12-20T13:29:49Z: `exit=0`, and no line but the JVM's `Picked up _JAVA_OPTIONS` notice.
   - `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/gate-batch-42c/h1` over `ProjectFortress/tests/DottedMethodMeetTraitOwnWiderWalk.fss` and `.test`, `DottedMethodMeetOwnWiderWalk.fss` and `.test`, `MethodTypesFromImplementedWalk.fss` and `XXXTraitMethodTypesFromImplementedWalk.fss`, one JVM, cache empty, at 2026-12-20T13:30:09Z:

            . interpret tmp/gate-batch-42c/h1/tests/DottedMethodMeetOwnWiderWalk
             OK Saw expected refusal at load
            . interpret tmp/gate-batch-42c/h1/tests/DottedMethodMeetTraitOwnWiderWalk
             OK Saw expected refusal at load
            OK (4 tests)

     R-1552's refusal stands. The expected failure still fails as R-405 says: `cd ProjectFortress && timeout -k 5 120 ../bin/fortress tests/XXXTraitMethodTypesFromImplementedWalk.fss` prints 'Object Square does not define an abstract method declared in type Shape:' and exits 1, since walk still binds `Sized`'s `scaled` at `Any` for the object; the repair changes how the load check reads the trait's methods, not how walk binds them.
5. **R-1069's second sighting**, by `python3 explorations/coordinator/tools/ledger.py note 1069 TEXT` after its `--check` (`explorations/fortress-gap-ledger.md:1686`), its earlier line in `explorations/fortress-gap-ledger-history.md`; the row stays `NEGATIVE-BOUNDED`.

## Deviations from the ruling, each with its source

- **Step 5's text, shortened.** The ruling's text, 348 characters, does not fit: 'row 1069: the note (348 characters) does not fit; with it the notes have -172 characters left of 700 ... now the notes have 177 left' (`ledger.py note 1069 TEXT --check`). As `records.md` says ("If TEXT does not fit, shorten it"), the note is: "Seen in climb batch 42c's gate at 7030dbaf41, beside the distance stage, load 1.66 4.91 4.66 after: TimeoutException at ArrayStoreJUTest.java:207; nothing it reaches changed." (174 characters; the check printed 'fits; with it the notes have 2 characters left of 700'). The case's name and the 60.011 s are in the row's claim and its first sighting; the full quotes are in `JUDGE-gate.md`, section 2.
- **The doc comment names no row.** The brief's summary of step 2 ends the sentence with '(R-405)'; the ruling's own step 2 (`JUDGE-gate.md`, section 3, step 2) does not, and walk's source cites no ledger row in a comment (a grep of `interpreter/evaluator/values/*.java` for `R-[0-9]` finds none), as the skill puts provenance in commit messages and reports, not in source comments (`committing.md`, "What to commit"). The commit message names R-405 and R-1552.
- **The build before the code commit.** Step 2 commits and step 3 builds; the build ran first, on the same edit, so that no commit holds code that does not compile. The commit's content is the edit as step 2 gives it.
- **Two commits.** The ruling asks one commit of code, the path alone, and one of the record (`JUDGE-gate.md`, section 3); the repair's brief asks one commit. The ruling's split is kept, since its step 2 asks the code path committed alone: `ff015972e5`, then the record's commit.

## Rows owed

None. The repair fixes no row: the refusal of `Trait.Method.e` is W3's regression inside the batch, which no row holds; R-1552 stays `FIXED` by `ee67d58ee` with its reproducer `tests/DottedMethodMeetTraitOwnWiderWalk.test`, which still passes; R-405 stays open, its expected failure failing as before.

## Sentences that the change makes false

None. The Effect of `revival-implemented-types` (`Specification/appendices/changes.tex:7160-7164`) says that walk keeps a trait's method's left-out parameter at `Any` and refuses an object that inherits it; both stay true (step 4). No sentence of the specification describes walk's trait load check.

## Points to report

- W3's reserved point, "A declaration of either library or a team test that the widened check refuses (fork X29)" (`coordinator/CLIMB-BATCH-42.md`, section W3, "Reserved points"), reached by W3 and settled here: its check refused the team's specification example `SpecData/examples/basic/Trait.Method.e.fss:27-30`, which `Specification/basic/traits.tex:695-706` makes valid; the repair reads the method by that text, and the example loads. No team test changed. Reversible; it holds nothing.

## Why no other run

The ruling runs only step 4's programs (`JUDGE-gate.md`, step 4) and leaves `ant testFast`, `ant testSystem` and `ant testSpecData` to the gate that follows on this code state. The demo driver, which `tests-running.md` asks after an edit of walk, is not run either: the repair can only narrow the trait check's refusals, since each method that it retypes takes the parameter types of an inherited abstract declaration of its name and count, which then matches that declaration by `SingleFcn.signatureEquivalence` and leaves the comparison, and a narrower own method excludes and is more specific wherever the wider one was; the gather's run of the 52 demos on the merged tree with W3's wider check reached their end (`RECORD.md`, "The demos and the specification").

## For FACTS

- F-576's sentence on the trait ("At a trait without static parameters, each name that it declares a dotted method of and inherits one of is checked as an object's is (`Constructor.checkTraitDottedMethods`, from `BuildEnvironments.forTraitDecl3`)") holds, and gains a limit: the trait's own methods are first typed from the abstract declarations that they implement (`typedFromImplemented`, `Constructor.java:774-779`), as an object's are (`:268-275`), so a method that leaves out a parameter type that it takes from one is not compared at `Any`. Evidence: `SpecData/examples/basic/Trait.Method.e.fss` loads (step 4), and `testSpecData` at the gate. The stand-in check of a generic object's own methods (`checkGenericObjectDottedMethods`, `:825-849`) does not type them so, read in the code only, no run (judge-gate.3, on PLAN.md's walk line).

## Items left open

- judge-gate.1, **form** (the coordinator's, the skill): `tests-running.md`, "When to run a whole suite", asks a walk edit for `ant testSystem` alone, and the 130 specification examples, run under walk, are met only at the gate's step 4. Left for the coordinator; no PLAN entry.
- judge-gate.2, **form** (the coordinator's, the gate): no rule of the gate (`gate.md`, step 4) or of the batch workflow (`coordinator/climb-batch-workflow.md`) reads a JUnit case that a ledger row records as flaky. The record already holds R-1069's repair as batch 42's work (`coordinator/PLAN.md:199`, "R-1069, the flaky `ArrayStoreJUTest` case"); whether the gate reruns such a class meanwhile is the process's form. Left for the coordinator; no PLAN entry.
- judge-gate.3, **settled fix**, settled by `Specification/basic/traits.tex:695-706`: the stand-in check's own methods typed from the abstract declarations they implement, a probe first. Put on the list for the batch after, on walk's line of `coordinator/PLAN.md` ("Beside the steps", "- Walk:"), as "Climb batch 42c's gate repair adds".
