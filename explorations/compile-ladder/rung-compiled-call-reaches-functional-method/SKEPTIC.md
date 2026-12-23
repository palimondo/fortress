<!-- The skeptic's check of climb batch 43's rung D, a compiled call that reaches another component's functional method and its generic declaration: what was checked, the programs run on walk, the base's code and the rung's, two fixes of the code, one new expected failure, the corrections, and the verdict. -->

# Skeptic's check of rung D

Head judged `5664b1adff`, base `a45ec22ded`. **Verdict: approved.** The patch lands as it is on file and does what the section says. My programs found two faults of the change, both fixed here and settled by decisions on record; a defect of the base that the rung leaves in place, now an expected failure with a row; and a wrong claim about the specification, corrected. No fix is contested.

## What was checked

- **The patch.** `git diff a45ec22ded 5664b1adff -- ProjectFortress/src | diff - explorations/perf-probes/dispatch-functional-methods/prototype.patch` prints nothing. The commit `3469c237d3` is of 04:54:14 UTC, before the tests.
- **The tests came first.** In the worker's transcript, call `ExgtiY` (04:55:44) echoes the six `Expected failure:` lines for the prelude's seven tests, then starts the harness on the base's code; it ended with 'Tests run: 16,  Failures: 7' (04:56:24). Call `SDD1d4` (05:20:21) does the same for the one-library test, 'Tests run: 2,  Failures: 1'. `ant compileAll` first ran on the patch at 05:20:42. Each failure is the one that its line states. The passes are 'OK (43 tests)' (05:24) and 'OK (16 tests)' (05:48), after the last change of code.
- **`XXXGenericBoundsMeet` stays**, green as an expected failure, on the worker's head and on mine.
- **The count stage, run by me**, the base build and the worker's head one after the other: `base rc 0 seconds 320`, `change rc 0 seconds 381`, on a machine at load 8 to 18. Both tables are equal, equal to the worker's, `#total 0`; the two `run.txt` files are equal with each tree's path replaced. The worker's times were 256 and 294 s, in the same order. That is no slowdown of several times; the batch's rung Q is the pass for speed. The report's tables are those of the worker's head; my fixes touch the code generator alone.
- **The distance stage** was not run, as the report says: the section asks for the count.
- **Lines cited** by the report and the record were opened; those that my fixes moved are corrected.

## The differential

Programs of mine, in `tmp/`, under walk, on the base's code compiled, and on the rung's build compiled. `SkT` declares plain functions over a trait `S` and over `Any`; `SkM` declares functional methods below them. The patch's build prints walk's line at every one of these, and the base printed the plain body at each:

```
SkCtx, walk and the rung's build; the base prints 'top S', 'note top', 'two top' and 'cnt top' throughout
direct V|V2|Ob|N 3|N 4|Cell c|top S            a trait's body, two objects' own, a trait over a size, a generic object, none
gen V|V2|V|Ob|N 4|Cell c|top S                 the call inside a generic function
method V|Ob|top S|V2|Cell c|top S              inside a trait's method and a generic object's
closure V|N 3|top S                            inside a function expression; a local function's likewise
note V, note V2, note top, note top            a result of type ()
two two V1|two V2|two Ob|two Ob|two top|two top   an abstract functional method, and self second
cnt cnt N 4|cnt Cell d|cnt top|cnt top         a chosen declaration over Any
```

Also as walk: the caller's own functional methods below an imported plain declaration (`SkOwn`); a generic declaration of an api whose name holds a dot (`SkDotted`); one whose static parameter no argument fixes (`SkFr`); 400 parallel calls over three instances at 1 and at 4 threads, no wrong answer (`SkPar`; the change adds static tables that calls write); and, against the one library, a program's `floor(x: Any): Any`, which now runs the library's `floor` of an `RR64` and of a `ZZ32` as walk does, where the base printed `own|own|own`, with `z = r` and `z =/= r` at `true|false` where the base printed `true|true` (`SkLib`).

A call at a tuple held as an `Any` still misses a functional method of two parameters, on the base and after: R-1310.

## The fixes

### 1. The caller's own lone generic declaration had no table: `5c60b3517b`

*Finding.* `CodeGen.java:3198-3209` wrote a table of instances for each generic declaration of a name that the component overloads itself, and `OverloadSet.callersTables` only for an api's. Where the caller declares one generic `gc[\X extends Object\](x: X)` and imports a plain `gc(x: Any)`, the call's set holds both, its arm reads a table that nobody wrote, and the run dies. The base ran the plain body, R-1635's wrong answer; the change made it a crash.

*Test*, through `junit.sh` on the worker's head, `CrossComponentDispatchOwnGenericBelow`, before the edit:

```
Expected failure: CrossComponentDispatchOwnGenericBelow: link passes, run red: NoSuchFieldError, no table for the unit's own generic gc.
Caused by: java.lang.NoSuchFieldError: Class CrossComponentDispatchOwnGenericBelow does not have member field '...BAlongTree \=CrossComponentDispatchOwnGenericBelow\,fss\!5\!1-52?table'
```

*Fix.* `callersTables` names the table of every generic arm but the principal's, and the component writes each name once. *Settled by* P-181, "A compiled call dispatches over every visible declaration of the name that its arguments can reach, whichever component declares it, as walk does" (`explorations/coordinator/POSITIONS.md:88`), and the section's "The same with a more specific generic declaration (R-1635)". The ways: a table for every generic function of a component, which changes the class of each component that has one; a table where a set needs it, taken.

### 2. An arm did not ask the bound of a `where` clause: `79a1693d06`

*Finding.* `generateCall` and the patch's `boundsHold` read a static parameter's `extends` clause in the header alone. So `gw[\X\](x: X): String where { X extends Object }` ran at any value. Within one component the base did so too (`SkOneWh`: compiled 'wh G | wh G', walk 'wh G|wh own'), which is R-1663's fault in the clause's form. With the patch the same body also ran at a call from another component, where the base had run the right one: `SkWh`, walk 'wh G|wh own|wh own', the base 'wh own' three times, the worker's head 'wh G' three times, no error.

*Tests*, on the worker's head: cases of `gw` in `CrossComponentDispatchGenericBelow`, of `kind` in `OverloadGenericArmBoundUnmet`:

```
Expected failure: OverloadGenericArmBoundUnmet: link passes, run red: "FAIL:  round =/= shape; a Square held as a Shape gets the declaration bounded by Shape in its header".
FAIL:  round =/= shape; a Square held as a Shape gets the declaration bounded by Shape in its header
Expected failure: CrossComponentDispatchGenericBelow: link passes, run red: a ClassCastException at gw(t: Any = (1, 2)): the arm asks no where condition, so it runs gw at X = (ZZ32, ZZ32), whose closure takes the two elements, not the one value.
Caused by: java.lang.ClassCastException: class CrossDispGenBelow?$\=gw?Tuple?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32,...
```

The first run of the second test expected 'generic =/= plain'; it died of the same cause one step earlier, and the line above was echoed before it ran again.

*Fix.* `OverloadSet.staticParametersOf` reads a function's and a functional method's static parameters from `OverloadingChecker.boundedStaticParameters`, the one place where the overloading check adds a `where` clause's bounds, so every reader of an arm's bounds sees them; the method is four lines shorter. *Settled by* P-151, "A `where` condition on a function's or a method's own static parameters bounds them" (`POSITIONS.md:74`), and the section's R-1663. The way not taken, leaving a declaration with a `where` clause out of a caller's set, keeps the base's wrong answer where the condition holds.

*What follows from it.* No function or operator of either library has a `where` clause on static parameters of its own (`grep -n 'where' Library/*.fss ProjectFortress/LibraryBuiltin/*.fss`: comments, types, and methods whose clause names the trait's parameter, which the reading leaves out), so no library class changes by it. A bound on a parameter declared later, `where { A extends B }` for `[\A, B\]`, now stops the compile, 'Bad Scoping of static parameters', as `[\A extends B, B\]` in the header does on the base (R-854); the base ran the generic body at every value there (`SkWv`: compiled 'u2 G | u2 G | u2 G', walk 'u2 G|u2 own|u2 own'). `tests/GenericWhereBesideUnboundedWalk.fss` now passes compiled and is on step 7's list.

### 3. An expected failure for what the rung leaves: `82581b6b5d`

`reachedOverloadings` leaves a functional method to the receiver's dispatch where the chosen declaration is a functional method with `self` at the same place. The receiver's class does not run it where a generic trait declares it at its own static parameter: `m(self, x: T)` of `Bx[\T\]` below another component's `m(self, x: Object)`, at `Bx[\String\]` and a string, gives 'm P' on the base and after the patch, walk 'm Bx'. The cause is the receiver's dispatch, not the set: a dotted `m(x: T)` in one component does the same on the base (`SkDot`: compiled 'm P' six times, walk 'm Bx|m Bx|m Bd|m P|m P|m P'). It is no fault of the change, and its repair is in code that the section does not give the rung. Home 2: `compiler_tests/XXXMethodNarrowedAtTraitParameter` with its link test, seen green ('Saw expected failure') and, with the failing assertion taken out for one run, red ('Did not see expected failure'); the row NEW-D-1 in `record.md`.

### 4. Corrections

- **The specification, `cf90b393c1`.** The report said that the compiled path now runs the pair that `Specification/advanced/overloading.tex`, "Declarations with Static Parameters", allows. It does not: the pair names both static parameters `T`, and its compile stops, 'duplicate entry' (R-1212; run as `SkIdTT`), where the same pair with a `U` runs (`SkIdTU`: round, round, shape, shape). Both sentences, there and in Appendix I, now name R-1212 for the pair and R-537 for a set with no least specific declaration, and the example of 2019 is no longer among the compiled path's failures. The specification builds: 'BUILD SUCCESSFUL' twice, 0 undefined references.
- **`REPORT.md`**: section 5 as above, the deviation line, the moved lines, the added tests, the new row.
- **`record.md`**: F-444 and F-603 with the two fixes and the limit of fix 3; F-50, F-174, F-250 and F-547, which the worker had not listed; new lines for R-1212, whose note said that the `U` form dies, R-1587 and R-854; NEW-D-1.

## The runs on the final code

One build, `ant compileAll` and the library order, 06:26 to 06:28 UTC. Then `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh` over 72 `.test` files of `compiler_tests/`: the rung's own, mine, and those named for a cross-component call, a cover, a caller's overload, an overload or a `where` clause:

```
OK (118 tests)
```

`EqualityNegationTwoNumberTypes.test` with `FORTRESS_LIBRARY=one`, against the library's jars of the worker's head, which my fixes do not change: 'OK (2 tests)'. The four programs that I wrote or widened print PASS under walk.

## The other checks

- **What stays wrong and quiet.** A size condition is asked by no arm (R-1587, parked with its design's Step 4). The patch carries that across components: `ws(b)` at an `Nn[\7\]`, with an api's `ws[\nat n\](x: Nn[\n\]) where { n <= 4 }`, ran the caller's plain body, the right one, on the base and runs the api's now; at an `Nn[\3\]` the reverse, now right. One component already did the same. The row's new line says so.
- **Loud failures made quiet.** R-537's 'NoClassDefFoundError' and R-1664's 'NoSuchMethodError' become walk's values.
- **The three criteria.** *Speed:* no library call gets a generic arm; the comparisons in the checker are memoised for each call and skipped where the owner's or the receiver's own method runs the rest; the one library's set of `=` tests up to 37 first arguments, which rung N empties. *Size:* the smallest that does the job, one function for the set and the arms of a component's own dispatch reused. *Right:* yes, with the two fixes, inside the limits that `record.md` lists.
- **Names.** `gb`, `gc`, `gw`, `cv`, `kind`, `pair` and `rap` are declared by no api of either library, nor by another helper of the compiled tests.

## Where I differ from the worker

Decision 1 calls the patch settled as it is on file. It is right as a design and was applied as asked; the two fixes above change no part of the design, the set of a call.
