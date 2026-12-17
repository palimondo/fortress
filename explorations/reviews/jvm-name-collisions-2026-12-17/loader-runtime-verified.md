<!-- Verification of the class loader and run-time report of the adversarial review of colliding JVM names (step 2 of README.md): each finding rerun on both libraries and under walk, read in the code, checked against the record, with a verdict and a rank. -->
# The class loader and the run time: verdicts (2026-12-17)

Brief: step 2 of `README.md` beside this file, for `loader-runtime.md`. Worktree `/home/user/fortress-vloader`, detached at `2156e00673`, seeded from `/home/user/fortress-vchk` (`f7a2751a93`, the same code; `ant compileAll` kept both caches). Its code is `main`'s, with R-1488's fix; the reviewer's `abc2778730` lacked it, so `CodeGen.java` lines are 4 later here than the report cites. `main` at `84f3077666`, when this was written, has no further change under `ProjectFortress/src`, `src-one`, `Library` or `LibraryBuiltin`. The one library's fourteen jars were compiled into the worktree's `caches-one` by `OneLibraryComponents.test` (`OK (14 tests)`). JDK 25, `FORTRESS_THREADS=1`, `LC_ALL=C.UTF-8`. Each probe was compiled and run on the compiler's prelude, again with `FORTRESS_LIBRARY=one`, and run under walk. Nothing in the original tree was changed, and no instrumented class was put on any class path.

## Verdicts

### Finding 1 (site 1): a generic method's instance cache is keyed by a 64-bit hash of its static arguments' text. Confirmed.

- `LoaderMethodHash`, prelude and one library alike:

      pick[Tvouafossg深] gives Marker[Tvouafossg深]
      pick[Tybrndbggz靯] gives Marker[Tvouafossg深]
      WRONG: the second call ran the first call's instance

  Walk: `Marker[Tybrndbggz靯]`, `RIGHT`.
- Control: the same program with the last letter of the second name changed, `靯` to `靰`, prints `RIGHT` compiled on both libraries. So the collision, not the names' shape, makes the wrong answer.
- The hash, by the tree's own `MagicNumbers.hashStringLong` (`probes/HashCollide.java check`): both texts `8097432090069901467`; the control's `5118301836119004628`. `javap -c -p` of the program's jar shows `ldc2_w ... long 8097432090069901467l` before both calls.
- The code is as cited: the constant at `compiler/codegen/CodeGen.java:9246` (the report's `:9242`); the finder's `get` at `:4068` (the report's `:4064`) returns any entry for the number; `runtimeSystem/RTHelpers.java:136` returns the table's entry after loading the class wanted, and the class name is never compared.
- One correction of the mechanism's wording: the step is `runningHash * somePrime ^ nextItem + ah` (`useful/MagicNumbers.java:472`), which Java reads as `(runningHash * somePrime) ^ (nextItem + ah)`: an exclusive or, not an addition, of a sign-extended `int`. A negative product flips all 64 bits' high half alike, which leaves the reviewer's construction intact: the high 32 bits still depend only on the state before the step.
- The record: no ledger row and no FACTS entry hold it (`ledger-find:` hashStringLong, loadClosureClass, BAlongTree, MagicNumbers, findGenericMethodClosure: none). R-1389 is a neighbour (the finder and its table named by the erased header), not this.
- The language: each call names its own instance (`Specification/basic/trait-parameters.tex`, static arguments), and walk runs each. P-180 makes the difference a defect.
- Reach, as reported: every compiled call of a generic method, written or inferred static arguments; an accidental collision has probability about K²/2^65. P-191 and P-192 leave the key alone: it is the text of Fortress types, not a JVM descriptor.

### Finding 2 (site 2): a dispatch method's generic arm keeps its instances by a sum of serial numbers. Confirmed.

- `LoaderSumKey`, prelude and one library alike: `first call done`, then `ClassCastException: class LoaderSumKey$\=Box⟦LoaderSumKey\%O0⟧ cannot be cast to class LoaderSumKey$\=Box⟦LoaderSumKey\%O2⟧`. Walk: `first call done`, `RIGHT`.
- Control: the second call's fifth argument changed from `p3` to `p4` (and its expected `typecase` arm to match) prints `RIGHT` compiled on both libraries. One step of one serial number takes the key off the relation, so the sum is the cause. I did not rerun the reviewer's instrumented copy of `RTHelpers`; the control stands in for it.
- The code is as cited: the sum at `runtimeSystem/RTHelpers.java:164`, the unchecked hit at `:168-169`; the opened-size caller at `compiler/codegen/CodeGen.java:10179` region (the `loadClosureClass` call after the descriptors).
- The record: R-415 (FIXED) made the serial counter atomic; no row holds the key's collisions.
- I found no form where a collision gives a wrong value before a cast fails; I tried none beyond reading the opened-size caller, whose static arguments are carried by arguments of distinct classes too. So "crash" stands as the kind, with "in every form tried" as its limit.
- Reach, not verified by a run: whether microGPT's programs call `loadClosureClass(BAlongTree, String, RTTI...)` at all I did not measure. As reported, a collision at three static arguments needs serial numbers about 31,000 apart.

### Finding 3 (site 3): stamping an instance at a tuple writes a duplicate method. Confirmed, narrowed: the first fault is the checker's, which accepts an invalid set; the loader's missing check is the second.

- `LoaderTupleDuplicate`, prelude and one library alike: `Q[String] made: generic`, then `ClassFormatError: Duplicate method name "m" with signature "(L...FZZ32;L...FZZ32;)L...String;"`. Walk: `Q[String] made: generic`, then '... fails because their parameter lists have the same types' at `Q[\(ZZ32, ZZ32)\]`.
- The code is as cited: `runtimeSystem/Instantiater.java:189` writes the element method in a class without consulting `written` (`:146` records each method, `:83` consults it only for an interface's element methods).
- Three more programs of one shape, `object Q[\T\]` with `m(x: T): String = "generic"` beside a second `m`, `Q[\String\]` made and called first:

  | second `m` | instance made | compiled, both libraries | walk |
  |---|---|---|---|
  | `m(x: String)` | `Q[\ZZ32\]` | refused: 'Invalid overloading of m in object Q' | refused at `Q[\String\]`: 'same types' |
  | `m(x: ZZ32)` | `Q[\ZZ32\]` | refused (prelude): 'Invalid overloading of m in object Q' | refused at `Q[\ZZ32\]`: 'same types' |
  | `m(p: (ZZ32, ZZ32))` | `Q[\(ZZ32, ZZ32)\]` | accepted; `ClassFormatError`, the same duplicate | refused at the tuple instance |

  So the checker refuses a type parameter of the object beside a declaration at one of its possible instances, by the rule it applies to `String` and `ZZ32`, and misses that rule only where the other declaration's domain is a tuple, of one tuple parameter or of two parameters.
- What the specification and the record say: refuse, statically. A declaration with static parameters is read over every instance whose static arguments satisfy their bounds (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"). `T` is unbounded, so bounded by `Any`, which holds tuples (`revival-changes.md`, "Static parameters", from the tree). At the instance `(ZZ32, ZZ32)` the two `m` are each applicable to every call to which the other is: a tuple parameter and two parameters of the same types are one domain, which both paths refuse for plain declarations (`probes/CgTupleParamSameDomain.fss`, `codegen-dispatch.md`, section 2). Read with the receiver as the declarations' own parameter, neither `m` is more specific, they do not exclude, and no declaration covers their meet: the Meet Rule refuses the set. Either reading refuses it, and the checker's own refusal of the `String` and `ZZ32` forms shows it reads the rule so. Walk refusing only when the instance is made is its known departure (`interpreter.md`, "What walk checks": "it checks a generic type's methods of one name against each other only where an object of the type is made"), not a ruling that the program is valid. So the program should be refused by the checker at the declarations; the `ClassFormatError` is the late form of that refusal.
- The record: no row holds the checker's miss (`ledger-find:` "Invalid overloading tuple", "tuple excludes", "trait parameter overloading"). R-1056 is a sibling on the same element-method stamp (`Instantiater`, a static method left without its twin), not this.
- The forward claim for P-191 and P-192 stays a suspicion, as the report says: the stamp writes methods from descriptor text with no check that a template's declarations stay distinct. Note that its example, `m(x: T)` beside `m(r: RR64)` in `Q[\T extends V\]` with `V` a value object, is a valid set (V and RR64 are distinct objects and exclude), so a collision there after flattening would refuse a valid program. No run shows it.

### Finding 4 (site 4): stamping by an `opr` argument can name two operator methods alike. Not reached; stays a suspicion, and the specification refuses its instance.

- `LoaderOprMethod`, prelude and one library alike: the compile dies, 'ClassCastException: class com.sun.fortress.nodes.NamedOp cannot be cast to class com.sun.fortress.nodes.Id' (R-1366). Walk refuses `Q[\+\]` when made: 'Overloading of +(self:Q[\+\],o:Q[\+\]) ... fails because their parameter lists have the same types'.
- A form without overloading at the declarations, `opr ODOT(self, o: ZZ32)` beside `opr +(self, o: ZZ32)`, made at `Q[\+\]`, also dies in the checker with the same `ClassCastException`, so no form reaches the stamp today.
- The code is as cited: `runtimeSystem/Instantiater.java:140` renames by `oprs.getMethodName` with no check.
- The language: the program is invalid. `Specification/basic/trait-parameters.tex:259-267`, restriction 2: where a trait or object declares an operator method for its operator parameter `OP` and one of the same fixity for an actual operator `@`, "the actual operator passed for the OP parameter must not be @". So `Q[\+\]` is a static error, and the stamp's duplicate would be reached only through a checker that misses that restriction. No ledger row holds restriction 2 (grep of the ledger, FACTS and POSITIONS for "actual operator" finds only R-1243 and F-267, another subject). Once R-1366 is fixed, a run of this probe shows whether the checker applies it.
- Not ranked.

### Finding 5 (site 6): component classes are initialised in constant-pool order. Refuted as a defect; no run.

- The code is as cited (`runtimeSystem/InstantiatingClassloader.java:185-219`, breadth-first over each jar's `CONSTANT_Class` entries; `runtimeSystem/FortressExecutable.java:117-118`).
- The specification leaves the order free: imported declarations are collected "in any order", and constituents of a compound component "are initialized nondeterministically, but before first use" (`Specification/basic/components/initialization.tex:22-30`). An order is observable only through an effect in a top-level initializer, and "Evaluation of top-level initializer expressions cannot call functionals with the modifier io" (`Specification/basic/variables.tex:125-126`). Given one jar the order is fixed, so it does not break reproducible runs either. The record's R-152 (declaration order within a component) and R-1344 (an unread top-level variable never initialised) are within a component, not this.
- Not ranked.

### Finding 6 (site 5): union forwarders name the last interface seen in a hash set. Confirmed, bytes only, in memory; no run can show it.

- The code is as cited: `HashSet<Class>` at `runtimeSystem/InstantiatingClassloader.java:1999`, iterated with identity hashes, and `forwarded.put` at `:2036` keeps the last `Method` for each name and descriptor; the keys are ordered (`BATree`), only the interface named varies.
- `invokeinterface` selects by the receiver's class, name and descriptor, so the same method runs whichever interface is named. The class is made at load and is written out only where `fortress.bytecodes.expanded.directory` or the expanded jar is set. No ledger row holds it (`ledger-find:instantiateUnion`: none).

## Ranking of the confirmed findings

Wrong result first, then crash, then bytes only; within each, nearest to microGPT and to the representation work (P-191, P-192) first.

1. **Wrong result: finding 1.** A generic method's instance cache, keyed by `hashStringLong` of the static arguments' text, returns a colliding entry unchecked (`CodeGen.java:9246`, `:4068`; `RTHelpers.java:136`). Every compiled generic method call goes through it, microGPT's among them; probe `LoaderMethodHash.fss`, both libraries.
2. **Crash: finding 2.** A dispatch method's generic arm and an opened-size call key instances by a sum of serial numbers, unchecked (`RTHelpers.java:164-169`); a valid program dies with `ClassCastException`. On the machinery of generic dispatch and opened sizes that microGPT's sized vocabulary uses, though no run shows microGPT reaching it; probe `LoaderSumKey.fss`, both libraries.
3. **Crash: finding 3, narrowed.** The checker accepts `m(x: T)` beside a declaration over a tuple domain in a generic object, which the Meet Rule refuses and which it refuses at `String` and `ZZ32`; the loader then writes a duplicate method without a check (`Instantiater.java:189`), a `ClassFormatError`. Ranked below finding 2 because the program is invalid (the crash is a late refusal) and its link to P-191 and P-192 is a forecast that no run shows; probe `LoaderTupleDuplicate.fss`, both libraries.
4. **Bytes only: finding 6.** Union forwarders name an interface chosen by identity hashes, in memory only (`InstantiatingClassloader.java:1999-2036`).

Not ranked: finding 4 (a suspicion behind R-1366, whose instance restriction 2 of `trait-parameters.tex` refuses) and finding 5 (refuted: the specification leaves the order free).

## Defects

- Finding 1, finding 2, finding 3's loader half: as above, with their probes; no ledger row yet (README step 3).
- New, by run: the compiled checker accepts, in `object Q[\T\]`, `m(x: T)` beside `m(a: ZZ32, b: ZZ32)` or `m(p: (ZZ32, ZZ32))`, where it refuses `m(x: T)` beside `m(x: String)` or `m(x: ZZ32)`, 'Invalid overloading of m in object Q'; both libraries. No row. The three programs are the table's rows above, each `component X export Executable object Q[\T\] m(x: T): String = "generic" <second m> end run(): () = do r = Q[\String\]; println("made: " || r.m("x")); <instance made> end end`.
- Read, no run shows it: no check of restriction 2 of operator parameters (`Specification/basic/trait-parameters.tex:259-267`) is reachable while R-1366 crashes the checker.

## Decisions

- Controls in place of instrumentation: for findings 1 and 2 I changed one character of one name, or one argument, and saw the right answer, rather than rerun the reviewer's printing copy of `RTHelpers`. No decision of the curator covers instrumented runs; the controls need none.
- Ranking finding 2 above finding 3 within crashes: finding 2 crashes a valid program on dispatch machinery microGPT's vocabulary uses; finding 3 crashes an invalid one, and its representation link is unshown. The brief's criterion names both microGPT and the representation work without an order between them; I read a valid program's crash as nearer.

## For FACTS

- The compiled checker accepts, in a generic object `Q[\T\]`, a method `m(x: T)` beside a method of the same name whose domain is a tuple type, of one tuple parameter or several parameters, though it refuses `m(x: T)` beside `m(x: String)` or `m(x: ZZ32)` ('Invalid overloading of m in object Q'). Limits: prelude and one library; an unbounded `T`; other bounds and generic traits not tried. Consequence: instantiating `Q` at the tuple dies in the class loader with `ClassFormatError` ('Duplicate method name "m"'), where walk refuses the instance with 'fails because their parameter lists have the same types'. A later worker would get wrong that the loader is the place to refuse it: the checker is. Evidence: the table in finding 3 above, runs at `2156e00673`. No row yet.

## Questions for the curator

None.
