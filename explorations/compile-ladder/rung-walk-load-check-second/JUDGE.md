# Rung W3 (climb batch 42c): the judge's ruling

Judged on `fcad9aaadb` (the skeptic's last commit). Contested: the skeptic's fix `b3011d5aaf` and its repair `216bf7f385` (`SKEPTIC.md`, "Contested"), against the worker's decision 4 (`REPORT.md`, section 9, item 4). Nothing else is ruled here. No build and no test was run for this ruling; each point cites the tree or a result that the skeptic quotes with its command.

**Decision: stands.** Both fixes are upheld, so nothing is reverted, and the rung lands as the branch holds it.

## The question

At the worker's head, `Constructor.checkGenericObjectDottedMethods` got the stand-in's own methods by building its members. It returned without checking anything when that build threw (`Constructor.java:812-820` at `5daeb51c94`):

    try {
        t.getMembers();
        own = declaredIn(t.getMethodExecutionEnv());
    }
    catch (FortressException ex) {
        return;
    }

`t.getMembers()` builds the members through `FTypeObject.initializeMembers` (`FTypeObject.java:94-117`). The build runs the team's per-parameter check of each name's overloads at the symbolic static arguments. That check refuses some pairs there, for example `m(x: T)` beside `m(x: Tr)`: 'at least one pair of parameters must have excluding types' (`SKEPTIC.md:26`). The question is whether such a refusal means "walk cannot build the stand-in", so that the object goes unchecked (the worker's position), or whether the stand-in's methods must be made without that check and read by the rung's own rules (the skeptic's fix).

## Ruling on `b3011d5aaf`: upheld

1. **The section and the specification decide it.** Step 2 asks for "a generic object's dotted methods read with the receiver over its type parameter (R-1545)" (`explorations/coordinator/CLIMB-BATCH-42.md:2100`). The specification reads "a declaration with static parameters ... as one declaration whose parameter type ranges over every instance of it" (`Specification/advanced/overloading.tex:536-538`). Its Meet Rule asks that two declarations "exclude each other, or one of them is more specific than the other, or some declaration of the set is more specific than both" (`:550-553`). Take `m(x: T)` and `m(x: Tr)` in `object Q[\T\]` with the receiver `Q[\T\]`. Neither excludes the other, neither is more specific than the other, and no declaration of the set covers their meet. So the set is invalid, as R-1545's row reads its `Box` and pair forms (`explorations/fortress-gap-ledger.md:638`). The compiled checker agrees: 'Invalid overloading of m in object Q: (Q[\T\], T)->String ... and (Q[\T\], Tr)->String', 1 error (`FORTRESS_LIBRARY=one old-fortress.sh ... typecheck DottedMethodMeetGenericObjectTraitWalk.fss`, quoted at `SKEPTIC.md:26-37`).
2. **The skeptic is right that the worker's form leaves R-1545's own case loading.** Under the worker's form, if any one pair is refused at the symbolic arguments, no pair of that object is read. `GenObjStringPlusBox` declares R-1545's `Box` pair beside `k(x: T)` and `k(x: String)`, and it loads and runs on the worker's head, printing `one` and `kone` (`SKEPTIC.md:88`). `GenObjTrait` loads too, printing `one` and `tr` (`:89`). The skeptic's test was seen red on the worker's head and green after the fix, through `harness-one.sh` (`SKEPTIC.md:28-35`):

       1) .../DottedMethodMeetGenericObjectTraitWalk(...)AssertionFailedError: Missing expected refusal at load.
       FAILURES!!!
       Tests run: 2,  Failures: 2,  Errors: 0

3. **The worker is right about something else, which does not decide this.** The per-parameter check gives wrong answers at symbolic arguments. It reads `Box[\T\]` as excluding `T` (R-697, R-788), and it refused the library's `PureList.D1` `nodes3` pair (`REPORT.md`, section 9, item 1; `Library/PureList.fss:470-473`). So that check's refusal cannot simply be passed on, and its answer cannot stand in for the rung's own reading. That is a reason not to trust the check. It is not a reason to check nothing. The worker's own decision 1 already reads the stand-in's pairs by `methodPairValid` and `acrossLengths` alone, through `refuseOverInstances`. The fix gives that reading every pair, including those the per-parameter check refuses.
4. **The worker's "way not taken" rests on a wrong premise.** Decision 4 says that making the stand-in's methods without finishing their overloads "edits `BuildTraitEnvironment`, outside the section". It does not:
   - An object's members are built by `new BuildObjectEnvironment(methodEnv, getWithin(), this, null)` (`FTypeObject.java:103`).
   - That class makes each method with `new MethodClosure(containing, x, definer)` (`BuildObjectEnvironment.java:35-37`).
   - `containing` is the first argument, `methodEnv` (`BuildTraitEnvironment.java:30-31`; `BuildEnvironments.java:119-121`).
   - The fix makes each method with the same call and the same three values, `new MethodClosure(t.getMethodExecutionEnv(), (FnDecl) d, t)` (`Constructor.java:823` at `fcad9aaadb`), where `getMethodExecutionEnv()` answers that `methodEnv` (`FTypeObject.java:87-92`).
   - It then finishes each closure alone. `FunctionClosure.finishInitializing` (`FunctionClosure.java:274-...`) reads the parameter and return types, as the member build does, but leaves out the check of the name's overloads.

   The edit lies in `Constructor.java`, in the function that the rung itself added. It touches neither G2's `checkOverrides` nor `FunctionalMethodMeets` (the section's "Overlaps by file").
5. **The worker's analogy holds only where it applies.** "As `symbolicInstance` makes no stand-in where its static parameters raise an error" (decision 4) covers the case where the stand-in type cannot be made at all (`BuildEnvironments.java:1003-1007`), and the fix leaves that case alone. Once the stand-in exists, a refusal by the team's check is a reading of its pairs, not a failure to make it.
6. **Fork X29's reserved point is not reached.** The skeptic ran these on `216bf7f385`:
   - `ant testSystem`: 'Tests run: 268 / 275 / 280 / 272, Failures: 0', 'BUILD SUCCESSFUL', 1,095 tests (`SKEPTIC.md:54-61`);
   - the library probe `L1.fss`: 'loaded';
   - the team demos under walk: 'demos: 52 run, 52 reached their end'.

   The probe leaves out four apis. Two of them, `Generator2` and `Generator22D`, are loaded by suite programs (`ProjectFortress/tests/Generator2Test.fss`, `ProjectFortress/tests/Generator22DRects.fss`). `GeneratorLibrary` imports the compiler's `CompilerAlgebra`, and `PrefixMap` is refused at load on the base too (`explorations/compile-ladder/rung-walk-load-check-overloads/REPORT.md:100`). So the widened reading refuses no declaration of the library and no team test that walk loads.

## Ruling on `216bf7f385`: upheld

`b3011d5aaf` called `new MethodClosure` outside its try. A `builtinPrimitive` method whose `self` no Java type carries therefore stopped the load ('no Java type carries Box, the type of self'), and `ant testSystem` at `ad0ce93ee9` failed `tests/NativeHelperUncarriedSelfGenericObjectWalk` (`SKEPTIC.md:44-49`). The repair makes the closure inside the try. When walk cannot make or read one of a name's methods at the stand-in, the repair leaves that whole name unread, as `checkTraitDottedMethods` does with its `unread` set (`Constructor.java:776`, `:784-786`), because the method left out could be the one that covers a pair's meet. The name in the `unread` set, `NodeUtil.nameString(NodeUtil.getName(d))` (`Constructor.java:828`), is the same key that `byName` uses for a dotted method, `asMethodName()` (`MethodClosure.java:214-217`, `NodeUtil.java:652-658`, which adds the `rm$` prefix only for a functional method). The repair is right on its own terms, and it stands or falls with `b3011d5aaf`.

## Which claims were right

- **The worker.** Right that the team's per-parameter check is wrong at symbolic arguments and must not decide the stand-in's pairs (decision 1). Right that an unbuildable stand-in type is left unchecked (`BuildEnvironments.java:1003-1007`). Wrong that a refusal by that check means the members cannot be built, and wrong that building them otherwise needs an edit of `BuildTraitEnvironment` (point 4).
- **The skeptic.** Right on the defect, the scope (`CLIMB-BATCH-42.md:2100`), the file and the constructor (`BuildObjectEnvironment.java:35-37`), and the repair. Its claim that fix 2 (`4aa687c466`) does not rest on `b3011d5aaf` was "not run", and since nothing is reverted it does not need deciding.

## Test lines

The two contested commits add `tests/DottedMethodMeetGenericObjectTraitWalk.fss` and its `.test`, with no existing line changed. The rung's changes to existing tests add cases and widen a one-line comment in `tests/CoercionTupleOverload.fss` and `tests/GenericBesidePlainTwoBounds.fss` (`git diff 47ec9dd496 fcad9aaadb -- ProjectFortress/tests`). They respell no test line, move no call and change no message that a key pins. So this ruling neither restores nor keeps any respelled line.

## For the landing

Two places in `REPORT.md` still describe the worker's head (`5daeb51c94`), and this ruling replaces them:
- section 1's sentence "Where walk cannot build the stand-in's members, as the team's check refusing them at the symbolic arguments ..., nothing is checked: each instance made is checked, as before." (`REPORT.md:15`);
- section 9, item 4 (`REPORT.md:97`).

`record.md:5` already describes the upheld code: "Each method is made alone at the stand-in's symbolic static arguments ..., without the team's parameter-by-parameter check ...; a name one of whose methods walk cannot make or read there ... is not read". The landing quotes `record.md`.
