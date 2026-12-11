<!-- The probe of R-1436 for plan 41, 2026-12-11, on f3a61e53ab (climb batch 40b's merged and repaired tree): the cause of C5's compiled stop at Blocks' generic functional juxtaposition, a test-first fix that a rung could take (r1436-fix.patch beside this note), and C5's quick check compiled against the one library with no program hack. Nothing of it lands; no record file changed. -->

# R-1436: a functional method's own static argument captured by the checker

## 1. The answer

- **Cause.** The compiled checker, not the code generator, and not the call across components. `STypesUtil.isDynamicallyApplicable` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1184-1215` at f3a61e53ab) instantiates a generic functional method's overloading type in two substitutions by name: first the method's own static parameters at the call's own static arguments (`:1193-1196`), then the type's lifted parameters at the receiver's (`:1198-1204`). Where an own argument is a name of one of the type's parameters, the second substitution replaces it too. C5's `a v` in `Gpt.step` is such a call: `Blocks⟦nat p, nat r, nat c⟧`'s `juxtaposition⟦nat e⟧` at `e := c`, where `c` is `Gpt`'s static parameter and also `Blocks`' third. The instantiated domain then no longer lies above the call's (`:1209-1212`), the call's one overloading is dropped, and the call keeps none. With none, the call keeps its unqualified name and no generic schema, so the code generator names a template of the calling component at the method's own argument only, `MicroGpt⚙$juxtaposition⟦c⟧✉$<instance arrow>`, which no jar holds: 'Unable to read serialized data'. One component shows it too, against both libraries (section 2).
- **Fix.** One substitution for both lists of static arguments: a new `STypesUtil.staticInstantiationLiftedAndUnlifted`, and `staticInstantiation`'s replacement factored out as `replaceStaticParams`. One file of the implementation, `STypesUtil.scala`, +48 −23 lines. The test is one case added to `compiler_tests/GenericObjectFunctionalMethodCompiled`, +7 −1 and +1 −1 (section 3). It is red on the base's code and green with the fix, through `junit.sh`.
- **C5.** With the fix and no hack, C5's quick check (`explorations/run-c5/fable/check/MicroGptQuick.fss`) runs **7 of 7 compiled** against the one library, at `FORTRESS_THREADS=1` and at 4: 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' (section 4). No next wall stands in the quick check.
- **A sibling, not on C5's path.** The other direction of the same capture: a receiver's static argument that names one of the method's own static parameters. There the checker refuses the call outright, '… is not applicable to an argument of type …', where walk runs it. It is recorded by an `XXX` test in the patch, and a draft row (sections 5, 8). The fix does not repair it.

## 2. The cause

### C5 on the base's code

Laid out as `explorations/run-c5/fable/walk.sh` lays it out (C5's `lib/`, `src/`, `check/`, C4's files and `AdamC4`, with `../../apl` and `../../run-c`), in the probe tree's `tmp/c5c/w/src`, after the one library's fourteen jars were compiled there (`OneLibraryComponents.test`, 'OK (14 tests)'). `c5-compiled.sh` beside this note does the rest with `FORTRESS_LIBRARY=one`: it compiles `ArrayAlgebra`, `MicroGptData` and `MicroGpt`, links `MicroGptQuick.fss` and runs `MicroGptQuick`. All exited 0 to the run, which printed:

    loader: max |θ - P0| over 4192: diff 0.0 PASS
    corpus: rows of documents 0..15 that differ from the golden: diff 0.0 PASS
    java.lang.Error: java.lang.Error: Unable to read serialized data for MicroGpt?$juxtaposition???$\=?Arrow?Tuple?ArrayAlgebra\%Blocks?B?H? ,n,n?,ArrayAlgebra\%Blocks?B?H? ,n,c??,ArrayAlgebra\%Blocks?B?H? ,n,c??, recommend you delete the Fortress bytecode cache and relink
    	at MicroGpt?$\=Gpt?step?MicroGpt\%Gpt?16,16,4,4,27?,1,4192,16,16,4,4,27??$\=?Arrow?…the_function(Unknown Source)
    rc=1

`cpool.py` beside this note lists the constant strings of a jar's classes that hold given words, since the names are not ASCII. On `MicroGpt.jar`, the template of `Gpt.step` names the two Blocks products of the step thus (`python3 cpool.py MicroGpt.jar juxtaposition Blocks`):

    ArrayAlgebra⚙$juxtaposition⟦B⎆H⎆ ,n,c,n⟧✉$\=✚Arrow⟦Tuple⟦ArrayAlgebra\%Blocks⟦p,r,c⟧,ArrayAlgebra\%Blocks⟦p,c,e⟧⟧,ArrayAlgebra\%Blocks⟦p,r,e⟧⟧
    MicroGpt⚙$juxtaposition⟦c⟧✉$\=✚Arrow⟦Tuple⟦ArrayAlgebra\%Blocks⟦B⎆H⎆ ,n,n⟧,ArrayAlgebra\%Blocks⟦B⎆H⎆ ,n,c⟧⟧,ArrayAlgebra\%Blocks⟦B⎆H⎆ ,n,c⟧⟧

The first is `q k^T` (`MicroGpt.fss:44`), at `e := n`, named as F-474 says: in `ArrayAlgebra`, at the receiver's `B H, n, c` and then `n`, with the method's schema. The second is `a v` (`:44`), at `e := c`. It is named in `MicroGpt`, at `c` alone, with the call's instance arrow. `n` names none of `Blocks`' parameters `p`, `r`, `c`, and `c` does: that is the whole difference between the two calls. `dS k`, `dS^T q` and `a^T dh` are at `e := c` too.

### The reduction

Under `FORTRESS_LIBRARY=one` on the base's code, calls of `Bx[\nat p, nat r\]`'s `glue[\nat e\](self, b: Bx[\r,e\])` and `juxtaposition[\nat e\]` from another component (`BxAlg.fsi`, `BxAlg.fss` beside this note) all ran as walk does where the own argument named none of `Bx`'s parameters: from `run()` ('glue 3', 'jux 13'); from a generic function `prod[\nat k, nat m\]` ('gen jux 13', 'gen glue 3'); from a generic object's generic method ('obj jux 13'). Against the prelude, the two calls from `run()` ran as well. Then `BxUseCap.fss`, the calls in `glueC[\nat k, nat m, nat r\](a: Bx[\k,m\], b: Bx[\m,r\])`, where `e := r`:

    Unable to read serialized data for BxUseCap?$glue???$?fortress/AnyType$Any, recommend you delete the Fortress bytecode cache and relink
    Caused by: java.io.IOException: Resource not found : BxUseCap?$glue???$?fortress/AnyType$Any.xlation

`BxSameCap.fss`, the same in one component, died alike against both libraries, and walk printed 'same glue 3' and 'same jux 13'. Its jar names, in `glueC` and in `prodC`:

    BxSameCap⚙$glue⟦r⟧✉$✚fortress/AnyType$Any
    BxSameCap⚙$juxtaposition⟦r⟧✉$\=✚Arrow⟦Tuple⟦BxSameCap\%By⟦k,m⟧,BxSameCap\%By⟦m,r⟧⟧,BxSameCap\%By⟦k,r⟧⟧

So the call across components is not the cause. R-1436's claim names it because C5 meets the defect there.

### The mechanism

- The checker's candidate check instantiates a functional method's lifted parameters first (`inferLiftedStaticParams`, `scala_src/typechecker/impls/Functionals.scala:178-182`), then infers its own on the lifted arrow, and prepends the lifted arguments to the candidate's (`:200-204`). In that order `e := r` is not captured, so the checker accepts the call and types it right.
- `STypesUtil.rewriteApplicand` (`STypesUtil.scala:1268-1314`) then keeps of each candidate's overloadings those that `isDynamicallyApplicable` accepts at the best candidate's arguments (`:1288`). A call whose chosen declaration takes static arguments keeps that set alone (`:1295-1297`; F-444).
- `isDynamicallyApplicable` goes the other way round. For `glue(a, b)` in `glueC`, the own step gives `(Bx[p,r], Bx[r,r]) -> Bx[p,r]` from `e := r`. The lifted step, `p := k, r := m`, then gives `(Bx[k,m], Bx[m,m]) -> Bx[k,m]`. That domain is not above the call's `(Bx[k,m], Bx[m,r])`, so `:1209-1212` returns `None`. `staticInstantiation` (`:688-741`) is one substitution by name over the parameters that it applies. The capture lies in calling it twice.
- With no overloading, the overload rewriter gives the reference its original name, without an api, and leaves its schema as it came (`compiler/OverloadRewriteVisitor.java:134-142`, `:199-207`). The code generator's `receiverOfTemplate` (`compiler/codegen/CodeGen.java:5329-5339`) reads no static parameters from that schema, so it prepends no receiver's arguments (`:5333`). `functionalRefToPackageClassAndMethod` (`:5469-5529`) names the calling component. These three steps are read in the code; the jar names above show their result.
- The opposite direction, a lifted argument that names an own parameter, is not captured here, since the own step runs first. It is captured in the candidate check instead (section 5).

## 3. The fix and its test

### The test, failing on the base's code

`compiler_tests/GenericObjectFunctionalMethodCompiled.fss` (R-1402's test, F-474) gains the case, since a case goes into the test that asserts cases of its kind:

    (* Each call's static argument e is r, the name of Bx's second static parameter. *)
    glueAt[\nat k, nat m, nat r\](a: Bx[\k,m\], b: Bx[\m,r\]): Bx[\k,r\] = glue(a, b)
    productAt[\nat k, nat m, nat r\](a: Bx[\k,m\], b: Bx[\m,r\]): Bx[\k,r\] = a b
    …
        assert(glueAt(a, b).v, 3, "glue(a, b) at the static argument e named r")
        assert(productAt(a, b).v, 13, "a b at the static argument e named r")

Its first comment line and its `.test` comment say the new case. On the probe tree's build of f3a61e53ab, before the fix was built:

    Expected failure: junit.sh reports the run of GenericObjectFunctionalMethodCompiled.test failed (FAILURES!!!, 1 failure): the run dies 'Unable to read serialized data for GenericObjectFunctionalMethodCompiled⚙$glue⟦r⟧✉$✚fortress/AnyType$Any' in glueAt, before PASS; the link passes

    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fail ProjectFortress/compiler_tests GenericObjectFunctionalMethodCompiled.test
    . link ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled  OK (time = 23485ms)
    java.lang.Error: java.lang.Error: Unable to read serialized data for GenericObjectFunctionalMethodCompiled?$glue???$?fortress/AnyType$Any, recommend you delete the Fortress bytecode cache and relink
    Failed to satisfy run_out_contains; expected
    FAILURES!!!
    Tests run: 2,  Failures: 1,  Errors: 0

### The fix

`STypesUtil.scala` (the patch, `r1436-fix.patch`):

- `isDynamicallyApplicable` makes one call, `staticInstantiationLiftedAndUnlifted(liftedSargs, unliftedSargs, newOvType)`, where it made two of `staticInstantiation`.
- `staticInstantiationLiftedAndUnlifted` pairs each list with its own parameters, the lifted or the unlifted, as `staticInstantiation` does: by position, the same size check, the same check of kinds, and an empty list applies nothing. It clears both lists' parameters and replaces them in one pass.
- `replaceStaticParams` is the replacement, moved out of `staticInstantiation` without change. `staticInstantiation` calls it.

Where it differs from the old two steps (read in the code): only where an argument of the own list names a lifted parameter. With one list empty, the pairs, the cleared parameters and the replacement are the old ones. With both lists, and no such name, the old second step touched only the lifted parameters' own occurrences. A lifted argument that names an own parameter was safe in the old order and stays so. Where a lifted and an own parameter share a name, the old first step replaced every occurrence at the own argument. The one map does too: its later entry, the own one, wins. `reachedOverloadings` calls `isDynamicallyApplicable` with both lists empty (`STypesUtil.scala:1249` at f3a61e53ab), which changes nothing.

### The test, passing on the fix

After `ant compileAll` ('BUILD SUCCESSFUL', both caches started again) and the library order:

    Expected failure (on the base's code): junit.sh reports the run of GenericObjectFunctionalMethodCompiled.test failed, 'Unable to read serialized data for GenericObjectFunctionalMethodCompiled⚙$glue⟦r⟧✉$✚fortress/AnyType$Any'; with the fix: OK (2 tests)

    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh pass ProjectFortress/compiler_tests GenericObjectFunctionalMethodCompiled.test
    . link ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled  OK (time = 22357ms)
    . run ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled (3081ms) PASS
    OK (2 tests)

The fixed compile of `BxSameCap.fss` names the calls `BxSameCap⚙$glue⟦k,m,r⟧✉$\=✚Arrow⟦Tuple⟦BxSameCap\%By⟦p,r⟧,BxSameCap\%By⟦r,e⟧⟧,BxSameCap\%By⟦p,e⟧⟧` and `BxSameCap⚙$juxtaposition⟦k,m,r⟧✉$…`, and prints 'same glue 3' and 'same jux 13' against both libraries. `BxUseCap` prints 'cap glue 3' and 'cap jux 13'.

### Neighbouring tests on the fix

One `junit.sh` call, one JVM, against the prelude: the changed test, the new `XXX` test (section 5), and fourteen tests of generic and functional methods, static parameters of one name and dispatch at generic declarations. Those are `GenericTraitGenericFunctionalMethodLink`, `GenericTraitGenericFunctionalMethod`, `GenericTraitFunctionalMethodOverride`, `OverloadGenericObjectTwoParams`, `CrossComponentDispatchGeneric`, `CrossComponentDispatchGenericReachLink`, `MethodStaticArgReceiverSameName`, `InheritedFunctionalMethodStaticParamSameName`, `AbstractFunctionalMethodOfGenericTrait`, `FunctionalMethodValueGenericTraitCompiledLink`, `GenericFunctionalMethodSelfSecondLink`, `XXXGenericFunctionalMethodSelfSecond`, `MethodStaticArgsBoundNamesOtherSameName` and `InheritedMethodStaticParamSameName`:

    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh near ProjectFortress/compiler_tests GenericObjectFunctionalMethodCompiled.test XXXGenericFunctionalMethodReceiverArgOwnName.test … InheritedMethodStaticParamSameName.test
    . run ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled (2880ms) PASS
    . run ProjectFortress/compiler_tests/XXXGenericFunctionalMethodSelfSecond (3032ms) REACHED
    Saw expected failure (Exit code != 0)
    OK (30 tests)

Not run: `ant testQuick` and the count stage's base-and-change timing, which a change of the checker owes, and `ant testOneLibrary` (decision 2).

## 4. C5 compiled, with the fix and no hack

After `OneLibraryComponents.test` on the fix ('OK (14 tests)'), `c5-compiled.sh` on the same layout, unhacked C5 files:

    == compile ArrayAlgebra / MicroGptData / MicroGpt, link MicroGptQuick: rc=0 each
    == run MicroGptQuick
    MicroGpt quick checks (the Fable form of C5, two steps) | threads 1 | tolerances: loss 1.0E-12 grad 1.0E-12
    loader: max |θ - P0| over 4192: diff 0.0 PASS
    corpus: rows of documents 0..15 that differ from the golden: diff 0.0 PASS
    batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (11688 ms): diff 0.0 PASS
    step 0 batch 1: max |gradient - golden| over 4192: diff 1.1102230246251565E-16 PASS
    step 0 batch 1: zero gradient entries - 464: diff 0.0 PASS
    step 0 batch 1: max |θ after Adam - golden| over 4192: diff 1.942890293094024E-16 PASS
    batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (438 ms): diff 4.440892098500626E-16 PASS
    VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
    rc=0

Run again from the same folder with `FORTRESS_THREADS=4 FORTRESS_LIBRARY=one bin/fortress run MicroGptQuick`: the same seven lines but the times, '| threads 4 |', 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', rc=0. The losses are those of the speed probe's hacked C5h and of walk (the planner's recheck, section 2). `MicroGpt.jar` now names both products in `ArrayAlgebra`: `ArrayAlgebra⚙$juxtaposition⟦B⎆H⎆ ,n,c,n⟧✉$…` and `ArrayAlgebra⚙$juxtaposition⟦B⎆H⎆ ,n,n,c⟧✉$…`, each at `Blocks`' schema.

Not run: `MicroGptAgainstC4.fss` and the five-step `MicroGpt` training. The times in the output are no measurement. The machine is 4 CPUs, 'Intel(R) Xeon(R) Processor @ 2.10GHz', cpu family 6, model 207, 2100.000 MHz, booted 2026-12-11 04:19:36, OpenJDK 25.0.5.1. Its load stood at 16 to 25 throughout, from other probes and the gate.

## 5. The sibling: a receiver's argument named as the method's own parameter

`XXXGenericFunctionalMethodReceiverArgOwnName.fss` (in the patch, and beside this note) calls the same methods in `glueAt[\nat e, nat m\](a: Bx[\e,m\], b: Bx[\m,4\])`: the receiver's `p := e`, where `e` is the methods' own parameter. On the fix, and on the base's code (`BxSameCap2.fss`, both libraries), the checker refuses both calls:

    XXXGenericFunctionalMethodReceiverArgOwnName.fss:11:65-73:
        Could not check call to function glue
        - [\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\]).
     Saw expected failure

Walk runs it: `bin/fortress compiler_tests/XXXGenericFunctionalMethodReceiverArgOwnName.fss` prints 'PASS', rc=0. Changed for one run, with the callers' `e` renamed `k`, the program compiles and the test is red: 'Saw wrong failure. compile', 'FAILURES!!!', 'Tests run: 1, Failures: 1'. It was then restored, which `git diff --no-index` confirmed.

The place, read in the code and not traced: `inferLiftedStaticParams` (`STypesUtil.scala:1103` at f3a61e53ab) solves the lifted parameters. `inferStaticParamsHelper`'s step 7 (`:1059-1130`) puts the solution, `p := e`, into an arrow that still binds the method's own `e`, which captures it. The repair is a renaming of the own parameters apart, as `instantiateMethodApart` does for R-627's dotted form (`STypesUtil.scala:2076`). It is not in this patch (decision 3).

## 6. Size, files, rows

- **The fix:** `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala`, +48 −23 lines. That is the one file of the implementation. Its behaviour changes only at the capture (section 3).
- **Its test:** `ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled.fss` +7 −1, `.test` +1 −1.
- **The sibling's record:** `ProjectFortress/compiler_tests/XXXGenericFunctionalMethodReceiverArgOwnName.fss` (+22) and `.test` (+4).
- **Rows closed:** R-1436, by the fix and the extended test. Its claim and class are wrong for its cause, which lies in the checker and is not cross-component. A rewrite before the close is drafted in section 8.
- **Rows touched:** R-1402 (FIXED), whose test gains the case. R-627 (FIXED), the dotted form of the same capture, at another site. The new row of section 5. F-474, "A generic functional method of a generic trait or object compiles as a template …", now holds also where the call's own argument names one of the type's parameters. Every row that cites `STypesUtil.scala` by line pins its commit: R-470, R-651, R-853, R-1306, R-1307, R-1308 and R-291. The moved lines repoint none.
- **Walk:** untouched. Walk switches the type check off, and `STypesUtil` is the checker's.
- **The speed probe's `c5-r1436-hack.patch`:** not needed on the fix. Its C5h timings measured the product as a top-level operator, not as `Blocks`' method.

## 7. Decisions

1. **Where the test goes.** I added the case to `GenericObjectFunctionalMethodCompiled`, the test that asserts a generic object's generic functional method at the receiver's instance. The other choice was a new test. The rule that a case joins the test of its kind settled it. The case is within one component: the cause is not cross-component (section 2), and C5's own run covers the call across components.
2. **What the probe ran.** It ran the test, fourteen neighbouring tests in one JVM, and C5. It did not run `ant testQuick`, the count stage (base and change) that a change of the checker owes, or `ant testOneLibrary`. The other choice was to run them on a machine at load 16 to 25, beside the batch's gate. The brief forbids no such run, but the count stage would make `pgrep -f checker-count` print for every other agent. The rung that takes the fix owes these runs. The reading of section 3, that the change differs only at the capture, is from the code, and no suite run backs it.
3. **The sibling.** It is recorded, an `XXX` test and a draft row, and not fixed. The other choice was to fix it in the same patch. It is off C5's path, and its repair lies in inference (`inferStaticParamsHelper`), not in the dispatch set. No decision of the curator covers it. I acted on the brief's scope, R-1436.
4. **The fix's form.** One substitution for both lists. The other choice was a renaming of the own parameters apart, as R-627's `instantiateMethodApart` does. One substitution is the smaller change, and it needs no fresh names. The arguments come already solved, so nothing is left to infer after the substitution.

**Questions for the curator** (decisions not taken):

- **Q1. The next batch's rung for R-1436.** (a) Take `r1436-fix.patch` as it stands. (b) Take it with the sibling's repair (section 5) in the same rung. (c) Take it, and leave the sibling's `XXX` test for a later batch. The probe's evidence: the fix is one file. C5 needs only it. The sibling has its own site and its own test.
- **Q2. R-1436's row before its close.** (a) Rewrite it to its cause (the draft of section 8), then close it. (b) Close it as it stands. Under (b), the closed row would name the code generator and the call across components, which section 2 shows are not the cause.

## 8. For the record

### Defects

- **R-1436:** repaired by the patch (way 1 once landed: the plain test `GenericObjectFunctionalMethodCompiled`). Its rewrite, drafted below, validated against copies of the ledger with `ledger.py rewrite … --ledger <copy> --history <copy>`: 'row 1436: rewritten (1006 characters)'.
- **The sibling:** deferred, and a rule settles it. A static parameter's name is bound in its own declaration (`basic/traits.tex`, "Method Declarations"), and walk runs the program. So it is way 2: the gated `XXX` test in the patch, with the new row below. That row validated with `ledger.py add` on a copy: 'row 1457, in "12. The compiled path: …"'. Its number comes at its real `add`.
- **Read in the code, no separate run shows it:** where a call of a generic functional method has an empty overloading set, the code generator compiles the call to a template name that cannot exist, and the compile succeeds (`CodeGen.java:5329-5339`, `:5410-5428`). The run then dies, in place of a refusal at compile time. No run shows it apart from R-1436, so no row.

Draft rows (the row template's form):

    | 1436 | compiled, a generic type's generic functional method dies at a call whose own static argument names one of the type's static parameters, 'Unable to read serialized data for' a template of the calling component: C5's `a v` in `Gpt.step`, `e := c` beside `Blocks`' own `c`; walk runs it | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/traits.tex`, "Method Declarations" | `explorations/compile-ladder/plan-41/probes/r1436/BxSameCap.fss` | climb batch 40b rung D | siblings: R-1402, R-627. `STypesUtil.isDynamicallyApplicable` (`scala_src/useful/STypesUtil.scala:1193-1204` at f3a61e53ab) instantiates the method's own static params, then the type's lifted ones, so the second substitution captures an own argument named as a lifted param: the overloading is dropped, the call keeps none, and the code generator names `<caller>⚙$<name>⟦<own args>⟧` at the instance arrow. Not cross-component: one component shows it, both libraries. Fix: the probe's `r1436-fix.patch`, one substitution. |

    | ? | the compiled checker refuses a call of a generic type's generic functional method whose receiver's static argument names one of the method's own static parameters: `glue(a, b)` at `a: Bx[\e,m\]` in `glueAt[\nat e, nat m\]`, for `Bx[\nat p, nat r\]`'s `glue[\nat e\]`; walk runs it | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/traits.tex`, "Method Declarations" | `explorations/compile-ladder/plan-41/probes/r1436/XXXGenericFunctionalMethodReceiverArgOwnName.fss` | the R-1436 probe of plan 41 | siblings: R-1436, R-627. '[\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\])', both libraries, at f3a61e53ab. Read in the code, not traced: `inferLiftedStaticParams` (`scala_src/useful/STypesUtil.scala:1103` at f3a61e53ab) puts the receiver's arguments into an arrow that still binds the method's own `e` (`inferStaticParamsHelper`, its step 7), which captures the argument `e`. Workaround: rename the caller's static parameter. |

Once the patch lands, its rung repoints both reproducers to the gated tests: `ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled.test` for the close, and `ProjectFortress/compiler_tests/XXXGenericFunctionalMethodReceiverArgOwnName.test`.

### Sentences of the specification made false

None. The change is in the checker's dispatch set, which no `\revision`, `\note{}` or Appendix I entry describes. `Specification/appendices/changes.tex` names neither R-1436 nor R-1402.

### For FACTS

1. **The compiled checker keeps a call of a generic functional method of a generic trait or object in its dispatch set only where `STypesUtil.isDynamicallyApplicable` instantiates the method's own and its type's static parameters without capture. At f3a61e53ab it substitutes them one after the other, so an own static argument that names one of the type's static parameters is replaced. The call then keeps no overloading, and compiled it dies 'Unable to read serialized data for' a template named in the calling component at the own arguments only.**
   - Path: the compiled path, both libraries.
   - Limits: only calls of functional methods whose type and method both have static parameters, and whose own argument, written or inferred, is or holds a name of the type's parameters. In practice that is a call inside a generic function or method whose own static parameter has that name. Other calls of such methods run (F-474). A dotted method is not affected: R-627 repaired its form. The case where a lifted argument names an own parameter is the sibling (fact 3).
   - The choice that a later worker gets wrong: reading the message as a defect of the code generator or of a call across components, as R-1436's claim does, or passing it by a program hack (the speed probe moved `Blocks`' product to top level). The cause is the checker's substitution.
   - Defect: R-1436. The probe's patch repairs it; nothing has landed.
   - Evidence: `BxSameCap.fss` beside this note, compiled against the prelude and the one library at f3a61e53ab. Once the patch lands, `compiler_tests/GenericObjectFunctionalMethodCompiled` (its `glueAt` and `productAt` case) fails if the fact stops holding. Walk prints 3 and 13.
   - Detail: section 2.
2. **With the probe's patch on f3a61e53ab, C5's quick check, `explorations/run-c5/fable/check/MicroGptQuick.fss`, runs 7 of 7 compiled against the one library with no program hack, at `FORTRESS_THREADS=1` and 4.**
   - Limits: the quick check only, two steps. `MicroGptAgainstC4.fss` and the five-step training were not run, and no timing was taken. C5 laid out as `walk.sh` lays it out, compiled with `c5-compiled.sh`.
   - The choice that a later worker gets wrong: applying `c5-r1436-hack.patch` for a compiled C5 once the fix has landed. It is then not needed, and it changes the vocabulary that the timings measure.
   - Defects: none left on this path. R-1436 is repaired by the patch, unlanded.
   - Evidence: the run of section 4, on the probe tree (the patch applied to f3a61e53ab), machine as there.
   - Detail: section 4.
3. **The compiled checker refuses a call of a generic type's generic functional method whose receiver's static argument names one of the method's own static parameters: '… is not applicable to an argument of type …'. Walk runs it.**
   - Path: the compiled checker, both libraries, at f3a61e53ab, with or without the patch.
   - Limits: seen with a `nat` parameter, at a function by name and at an operator. Other kinds were not tried.
   - The choice that a later worker gets wrong: none named. The workaround is to rename the caller's parameter.
   - Defect: the new draft row, recorded by `XXXGenericFunctionalMethodReceiverArgOwnName` (in the patch).
   - Evidence: that test's harness runs, an expected failure and red with the name changed (section 5). The place is read in the code.
   - Detail: section 5.

### Commands

- `c5-compiled.sh <tree> <src dir>`: with `FORTRESS_LIBRARY=one`, compiles `ArrayAlgebra`, `MicroGptData` and `MicroGpt`, links and runs `MicroGptQuick`, in a folder laid out as `explorations/run-c5/fable/walk.sh` lays one out (the same `cp` and `ln` lines). It needs the one library's fourteen jars in the tree's `caches-one`.
- `python3 cpool.py <jar> <word>...`: prints the constant strings of a compiled jar's classes that hold every word. It shows which template a call names, where `find` and `javap` stumble on the non-ASCII class names.
- The draft rows were validated against copies of the ledger, which the brief forbids changing: `ledger.py rewrite N FILE --ledger <copy> --history <copy>`, and `add FILE --section TITLE` likewise.

### Rules for the skills

- 'Unable to read serialized data for `<C>⚙$<f>⟦<args>⟧`', where `<C>` is the calling component and not the one that declares `f`, and `<args>` lacks the receiver's arguments, means that the call reached the code generator with no overloading. Look at the checker's dispatch set (`STypesUtil.rewriteApplicand`) before the code generator or the class loader. Evidence: sections 2 and 3.
- On this machine the kernel's OOM killer ended this probe's `OneLibraryComponents.test` JVM (exit=137) while four other probes compiled the one library. A rerun with `free -g` at 6 GB available or more went through. The skill's 6 GB rule covers it. Evidence: the probe tree's first `junit.sh onelib` log, 'exit=137' after '. compile …/FortressLibrary'.
