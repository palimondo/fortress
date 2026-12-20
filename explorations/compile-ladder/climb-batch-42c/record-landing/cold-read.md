# Cold read of the rewritten entries (climb batch 42c, record landing)

File read: `explorations/compile-ladder/climb-batch-42c/record-landing/clean.txt` (48 entries: 42 facts, including two not yet numbered, `F-?1` and `F-?2`, and 6 positions).

Context used, and nothing else: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and term look-ups in the skill's `references/` (`compiler.md`, `interpreter.md`, `gate.md`, `records.md`, `library.md`, `tests-writing.md`, `tests-running.md`, `build-and-caches.md`, `specification.md`). I read no other part of the record, no history, no git and no report.

Each item under "Could not resolve" ends with its kind: **[concept]** is a term or language concept that I lack and could not find in the skill; **[wording]** is wording that I could not understand or could read two ways. "Points away" means that the entry gives part of its content only by a reference (an `R-` row, another `F-`/`P-` entry or a report) and does not say it itself. Those references are fine as pointers. I list one only where the entry's own sentence needs it to make sense.

Words that the skill defines and that I did not need to flag: walk, compiled path, one library, the compiler's prelude, switch-over, helper, glue class, `builtinPrimitive`, count stage, distance stage, step 7 (gate), byte oracle (`compiler.md`), stand-in (`interpreter.md`), payload class, `LibraryNames` and its two sets, transfer helpers, `XXX` expected failure and promotion, the onelibrary track, `hidden` field (`library.md`), `asif` (type assumption), Appendix I.

Words used throughout that the skill does not define, inferred once here:
- **rung**: a unit of work given to one worker inside a batch (from the `compile-ladder/rung-*` paths and "climb batch"). Not defined in the skill. P-205 and P-202 depend on it.
- **SKEPTIC / JUDGE / "the skeptic"**: a reviewer's report on a rung, and a ruling on it. Not defined. Only the evidence and detail pointers use them.
- **"It builds P-nn"**: "it implements the curator's decision P-nn". Inferred from use.
- **"a worker's choice / default, the curator's to decide"**: built and running, but not yet ruled on by the curator, so it may change.

---

## F-24: under walk, a native raises a Fortress exception that `catch` sees

**Established:** Under walk, a native can raise a Fortress exception that a Fortress `catch` catches. There are two mechanisms. (1) A glue-class native throws a `FortressError` that wraps the exception object, as `ZZ32.overflow()` does for `IntegerOverflow`. (2) A native bound to a helper under `nativeHelpers/` raises an exception by its simple name, such as `DivisionByZero`. `LibraryNames` on the class path maps that name to a class name, and walk maps it back to the simple name and raises the interpreter library's own exception of that name. As a result, under walk, `DIV`, `REM` and `MOD` by zero raise a catchable `DivisionByZero` on `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64`, and should do so on `ZZ8`, `ZZ16`, `NN8` and `NN16`. Any other Java exception from a native becomes a `ProgramError`, which no `catch` can catch, so it ends the run.

**Conditions:** Walk only. The five 32-bit, 64-bit and unbounded types are observed in tests. The four 8- and 16-bit types are read in the code only. A helper's exception reaches `catch` only if it is raised by a simple name that `LibraryNames` maps, which (by `interpreter.md`) means an exception that both libraries declare.

**Consequence:** For a helper to raise a catchable exception, raise it by its simple name, and use one that both libraries declare. Any other Java exception escaping a native ends the program, so a test cannot `catch` it. Do not count on catching division by zero on the 8- and 16-bit types until a test shows it.

**Evidence:** The `overflows(...)` assertions of `tests/IntSemanticsRungI.fss` (overflow); `tests/NativeHelperRaiseWalk.fss` (a helper raising); `tests/<type>DivisionByZeroWalk.fss` and `tests/<type>RemainderByZeroWalk.fss` for each of the five types. Detail: `compile-ladder/rung-int-semantics-walk/REPORT.md` 4.1.

**Could not resolve:**
- "walk reads that name back from the class name that the class path's `LibraryNames` gives the simple name": I take it to mean helper → simple name → `LibraryNames` class name → walk recovers the simple name → walk raises its own library's object. The sentence is dense, and it does not say what walk does when the name has no object in the interpreter's library. [wording]
- "It throws a `FortressError`" has "a native" as its subject, but in the next sentence a helper-bound native raises differently. Read literally, every native would throw `FortressError` directly. [wording]
- `MOD` by zero is called "observed in the tests below", but the named tests cover division and remainder only. I cannot tell whether any of them exercises `MOD`. [wording]

---

## F-27: walk's load check, three kinds of overload pair beyond its parameter-by-parameter check

**Established:** At load, walk checks three kinds of overload pair beyond its ordinary parameter-by-parameter check:
- **(a) A generic declaration beside a non-generic ("plain") one, read on declared domains.** The pair passes if one domain lies strictly inside the other and the inner declaration's return type lies below the outer one's. If neither lies inside the other, the pair needs a cover (see (b)), or domains that exclude each other read as whole tuples (F-258). A generic's own `where` clause narrows its declared domain. So `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, with `A` and `B` unrelated, is refused with "fails the Meet Rule", and the compiled checker refuses it too. Equal declared domains are refused.
- **(b) Two plain top-level functions (not methods) whose overlap other declarations cover.** Walk cuts the overlap into parts, position by position, using the `comprises` clauses. Each combination of parts must lie inside the domain of one declaration that lies below both. That declaration may have no static parameters, or be "an own generic" without a `where` clause, whose domain is the intersection of its bounds. Several declarations may share the cover: `v(x: Aa)`, `v(x: Bb)` and `v[\T extends {Aa, Bb}\](x: T)` load. If the search does not settle, the pair is refused.
- **(c) Two plain top-level functions, one with one parameter and one with more.** They are compared as a call would compare them: the single parameter takes all the arguments as one tuple. So `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32` is refused with "fails the Return Type Rule".

Two generic declarations are also compared on their declared domains (F-252).

**Conditions:** Walk's load check only. Known gaps: walk refuses the valid three-generic example of the POPL 2019 paper (R-539); a generic with a `where` clause does not count as a cover (R-1580); beside a declaration that is generic in an `opr` parameter, the Return Type Rule is not checked, so `pick(x: Shape): Shape` beside `pick[\opr ODOT\](x: OpBox[\ODOT\]): String` loads (R-1573). This implements P-46 (a conversion never changes which declaration runs when one already fits) and P-60 (several declarations below both may cover a meet).

**Consequence:** A worker can predict which overload sets walk loads or refuses. Several declarations may together cover a meet. A covering generic must not have a `where` clause. Do not treat walk's acceptance of a pair that involves an `opr`-generic declaration as proof that the pair is valid.

**Evidence:** Tests `tests/ComprisesMeetWalk.fss`, `ComprisesMeetViaExclusion.fss`, `ComprisesCoverReturn.fss`, `GenericBesidePlainTwoBounds.fss` (cover); `GenericBesidePlainReturnParam.fss` and the expected failure `XXXGenericBesidePlainReturnRule.fss` (generic beside plain); `ReturnRuleAnyBesideTwoParamsRefused.fss` (two lengths). The `where` case was observed in runs only, and no test gates it. Detail in three named reports.

**Could not resolve:**
- "an own generic without a `where` clause": "own" can mean a declaration with static parameters of its own (as `interpreter.md` uses the phrase), or a generic declared in the program's own unit. [wording]
- "A search that does not settle refuses": I take it to mean that walk refuses the pair when the cover search reaches no answer. I cannot tell whether that means a bound on the search, an undecidable case or a timeout. [wording]
- "the Subtype Rule": not in the skill. I infer specificity by subtyping of domains. [concept]
- The title says "three kinds", but the body also covers a fourth reading, two generic declarations (F-252). [wording]
- Conflict with the skill's context: `interpreter.md` says "Walk checks no other pair of lists of different lengths but the generic pair above", while kind (c) says walk now checks two plain functions of different lengths. A worker cannot tell which is current. [wording]

---

## F-357: the flat program's weight parser `FlatData.parseFloat` is not correctly rounded

**Established:** The flat microGPT program (C4) reads its weight files with its own parser, `FlatData.parseFloat` in `explorations/run-c4/src/FlatData.fss`. The parser builds the mantissa digit by digit in a `double` and scales it once. So it misrounds: 699 of the 4,192 initial parameters are off by up to 2 ulp from the nearest double. This is the model program's code, not the library's.

**Conditions:** Holds for this parser and these 4,192 weights. Walk and the compiled path on the one library both reproduce the Java port's values bit for bit.

**Consequence:** A port of the model (such as the Java baseline, F-355) must port this parser with its arithmetic, not use `Double.parseDouble`, or it starts from different parameters. No check catches a change here: "the loader check" reads its reference values through the same parser. So "fixing" the parser would silently change the starting parameters without any check failing.

**Evidence:** `java-baseline/run.sh parse` on a Java port that keeps the arithmetic: "4192 numbers, 699 differ from Double.parseDouble, the worst by 2.0 ulp". `tests/FlatWeightsImmutableArray.fss` reads the 4,192 weights of `explorations/apl/reference/dzaima/w/` with a Fortress copy of the parser into `immutableArray[\RR64\](4192)`. It asserts the count, spot values, the misrounding at indices 6 and 717, and two checksums equal to what `explorations/java-baseline/FlatData.java` gives. It passes under walk and under step 7's driver. Detail: `java-baseline/REPORT.md` section 3; `compile-ladder/rung-tests-pinning-programs/REPORT.md` sections 1 and 2.

**Could not resolve:**
- "the loader check": which check is meant (a microGPT check, a test, a script) is not said, and the skill does not name one. [concept]
- "the Java baseline": not in the skill. I infer a Java port of microGPT used for speed and correctness comparison. [concept]
- The test reads weights from the APL program's reference folder (`apl/reference/dzaima/w/`), but the title speaks of "the flat program's ... weight files". I cannot tell whether these are the same files. [wording]
- The entry does not say whether the misrounding should ever be fixed, or must be kept. [wording]

---

## F-505: walk's task pedigree, and `drandom` / `drandomZZ32` drawing from it on both paths

**Established:** Under walk, every task now has a pedigree: its place in walk's tree of tasks, as tasks on the compiled runtime already have. The one library's `drandom` and `drandomZZ32` draw from the pedigree on both paths. So on each path the draws are the same at every schedule (thread count, timing). The two paths build different trees:
- Walk counts a child at each block of `do … also do`, at each tuple element, and at the operands of an operator and the arguments of a call when there are two or more, whether forked or run in sequence. Each spawned task is a child too.
- The compiled path keeps a group's first arm in the parent, and forks arguments only where `ParallelismAnalyzer` marks them.

So the paths draw different numbers. Whether they should agree is the curator's to decide (R-1469).

The generator is the same on both paths: pedigree DotMix (Leiserson, Schardl and Sukha, PPoPP 2012) with some SplitMix changes. Each task keeps its depth, the coefficient for that depth, and two running sums. A draw advances one sum and a child's place advances the other, each by one add modulo 2^64. So a draw costs O(1) in depth. The coefficients are SplitMix's table of 1,024 longs, each made odd. The output keeps LSS's four-round RC6-style mix.

**Conditions:**
- The coefficient table is indexed by depth modulo 1024. A pedigree deeper than 1,023 reuses coefficients, outside DotMix's collision bound. This is read in the code, and no run shows it.
- No statistical test of this generator exists.
- A draw inside an `atomic` block that a conflict re-runs draws again, on both paths. On the compiled path the task's later draws shift with it (R-1471, at four threads).
- A top-level variable's initializer draws in the place of whichever task first reads it (read in the code).
- Draws over a parallel range depend on the grain. Bodies run in sequence in one task take different pedigree places from forked bodies, so changing the grain changes the draws. Measured under the prelude: 521.77…/21 before the grain knob versus 463.25…/15 at the default of 16. On the one library this is by reading only.
- A tabulate at the default grain gives each path its own fixed draws, the same at one and four threads. No other grain is pinned.

**Consequence:**
- Any change that runs a walk group in sequence (for example as an optimisation) must run each element in the child's place its task would have taken (`BaseTask.enterChildPlace`). Otherwise draws depend on the schedule.
- Do not expect walk and compiled draws to match.
- A change to the grain changes the draws, and `tests/DrandomTabulateSplits.fss` will catch it.

**Evidence:**
- `tests/DrandomTabulateSplits.fss` asserts each path's 4,192 `drandom` and 1,000 `drandomZZ32` draws (sums 2131.686904704348 walk, 2090.7165679717327 compiled), pinned at one thread and asserted at four.
- `tests/XXXDrandomTabulatePathsAgree.fss` fails under walk and passes compiled.
- Tests `tests/DrandomScheduleFreeWalk`, `DrandomRangeWalk`, `DrandomSpawnWalk`, `one_library_tests/OneLibraryRunDrandomScheduleFree`.
- The generator was read in the code (`runtimeSystem/BaseTask.java:63-111`, `useful/MagicNumbers.java`, `nativeHelpers/DeterministicRandom.java`).
- Several detail reports are named.

**Could not resolve:**
- "a group" / "a walk group": not defined. I infer the set of parallel parts of one construct (the blocks of `do … also do`, a tuple's elements, a call's arguments). [concept]
- "the grain knob" and "whose `parloop` ran at most two elements in sequence, as the knob at 1 gives": I cannot tell what number the knob counts, since a knob of 1 giving two elements in sequence is not explained. [concept]
- `XXXDrandomTabulatePathsAgree` "fails under walk and passes compiled": I read it as asserting one shared set of draws (the compiled one). An expected failure that passes on one path is still confusing: is it an `XXX` on walk only? [wording]
- The entry has two separate "Limits" passages ("Its limits:" and "Limits:"). It reads as two lists, and I cannot tell whether the second also covers the generator. [wording]

---

## F-574: one set per scope and one function decide "the pawn"

**Established:** In the code generator, one function decides whether a declaration's own method or class gets `Naming.NON_OVERLOADED_TAG`. That function is `NamingCzar.OverloadNames.takes`, run on the scope's single set. Only `NamingCzar.ownName` appends the tag. The set is keyed by the name at the instance that a dispatch takes: a method's name plus JVM descriptor, a generic function's class name, or a generic method's name. Every overload set of a scope (a component's top level, one trait, object or object expression) and its subsets share the one set. `CodeGen.generateTopLevelOverloads` hands it back to `CodeGen`, which reads the same set.

**Conditions:** Compiled path. Four definition sites name the own method by construction, not by lookup: an object's body, a trait's second abstract method, and the two forwarders whose caller writes both names.

**Consequence:** A new code-generator site that names a declaration's own method or a dispatch arm must call `ownName` with the scope's `takes` set. It must never build a set of its own.

**Evidence:**
- Byte oracle between the base build of `47ec9dd496` and the rung's `bbb522dad1`: 243 jars, 25,608 classes, 0 differing (F-570). Repeated on the skeptic's `f7abe665e4`.
- Code: `NamingCzar.java:966-1000`.
- Detail: `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`.

**Could not resolve:**
- "The pawn": never defined in the entry or the skill. From the body I infer it is the `NON_OVERLOADED_TAG` (perhaps a pawn character) that marks a declaration's own method apart from the overload's dispatch method. The title cannot be understood without this guess. [concept]
- "keyed by the name at the instance that a dispatch takes": I cannot tell what "the instance that a dispatch takes" is: the arm that a dispatch calls, or a generic's instantiation. [wording]
- "a trait's second abstract method": I cannot tell what makes an abstract method "second". [wording]

---

## F-298: a `builtinPrimitive` naming a static helper compiles as a call of that helper

**Established:** In every run except walk's (including the checker's count and distance stages), the parser rewrites a `builtinPrimitive("…")` body whose string names a public static method under `com.sun.fortress.nativeHelpers` into a call of that method through a synthetic `import java`, with `self` first. Then the checker checks the declaration against the helper's Java signature. This applies to the body of a component's declaration and of a trait's or object's member. When checking the one library ("walk's world"), Java types are read as the one library's types (`int` as `ZZ32`), as walk reads a written `import java`. A string under that package that names no public static method is a static error. Only that package gets this error, because P-58 keeps `Reflect`'s bindings to glue classes outside it.

Every other body stays a `builtinPrimitive` call. In walk's world the checker types it at its declared return type, with no Java signature. A compile refuses it. These are: strings outside the package (glue classes among them); local functions and object-expression methods, which the rewrite does not reach (R-865); and components that import a grammar (R-884).

**Conditions:** Gaps:
- A varargs declaration is passed over silently and refused (R-849). It should be rewritten, or refused with a message. No library binding has varargs.
- `fortress parse` and `fortress api` rewrite only after a compile in the same JVM (R-882).
- A component that names a helper is parsed four times per compile (R-883).
- Transfers for the unsigned, `Char` and small types are in F-308, and the bytes in F-301.

**Consequence:** To bind a native that runs on the compiled path, name a public static helper under `nativeHelpers/`, at a component's top level or in a trait or object member, with no varargs and not in a component that imports a grammar. A misspelt helper string in that package is caught statically. A glue-class string is not caught by the checker, but a compile refuses it.

**Evidence:** `compiler_tests/NativeHelperBindingCompiled`, with `XXXNativeHelperMisfitCompiled`, `XXXNativeHelperMisspeltCompiled`, `XXXNativeHelperOutsidePackageCompiled`, `XXXNativeHelperLocalFunctionCompiled`. The walk's-world reading is covered by `NamingCzarJUTest.testForeignOneLibrary`. The api's comment is at `FortressBuiltin.fsi:15-20`. Detail: `compile-ladder/rung-natives-compiled/REPORT.md`.

**Could not resolve:**
- "walk's world": not defined. The rewrite runs "in every run but walk's", so it cannot mean a walk run. I read it as "when the checker reads the interpreter's (one) library", as in the count and distance stages (`compiler.md`). It could also mean any compile with `FORTRESS_LIBRARY=one`. [wording]
- "it is to be rewritten, or refused with a message where no Java signature can take it (R-849)": I cannot tell whether this is a curator's decision, the row's planned repair, or a worker's proposal. [wording]

---

## F-312: `DIV`, `REM` and `MOD` throw `DivisionByZero` at a zero divisor

**Established:** On the integer types, `DIV`, `REM` and `MOD` raise `DivisionByZero` when the divisor is zero. This is observed on `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64`, and read in the code only on `ZZ8`, `ZZ16`, `NN8` and `NN16`.

`REM` and `MOD` are bound to named helpers on both paths: `simpleIntArith.intRem`/`intMod`, `simpleLongArith.longRem`/`longMod`, the unsigned int and long pairs (through F-308's transfers), and `simpleArbitraryPrecisionArith.rem`/`mod`. The small types bind their own class's helpers, built on `SmallIntegers.div` and `simpleIntArith.intRem`/`intMod`. These helpers return what the old glue classes returned: under walk, at 626 operand pairs, they printed the same results.

`REM` is the remainder of truncating division. `MOD` is the remainder of floor division and takes the divisor's sign. On the natural-number types, `MOD` equals `REM`. Under walk, `DIV` by zero on the five larger types also raises `DivisionByZero` (`ZZ64`'s via `longOverflowingDiv`, `ZZ`'s via `div`). A compiled helper raises it by its simple name through `LibraryNames` (F-336). Walk raises the library's own `DivisionByZero` (F-24).

**Conditions:** The small types are read in the code only. `DIV` is stated "under walk".

**Consequence:** Programs can `catch` `DivisionByZero` from these operations. `REM` and `MOD` keep their old results exactly, so a worker can rely on the truncating and floor semantics above.

**Evidence:**
- Walk tests: `ZZ32RemainderByZeroWalk`, `ZZ64RemainderByZeroWalk`, `NN32RemainderByZeroWalk`, `NN64RemainderByZeroWalk`, `ZZRemainderByZeroWalk`, `NativeHelperFamilyRemainderWalk`, and the five `…DivisionByZeroWalk`.
- Compiled test: `compiler_tests/NativeHelperFamilyRemainderCompiled`.
- Three detail reports.

**Could not resolve:**
- The title names no path. `REM`/`MOD` are "on both paths", but `DIV` raising `DivisionByZero` is stated "under walk" only, and the one compiled test is about remainders. I cannot tell whether compiled `DIV` by zero is established. `interpreter.md` says "on both paths". [wording]
- "keep every value the glue classes gave": I read it as "return what the replaced glue-class natives returned". I cannot tell whether those glue classes still exist. [wording]

---

## F-314: under walk, `GCD`, `LCM`, `partitionL`, `CHOOSE`, `ZZ`'s `cmp` and `nanoTime` name helpers

**Established:** Under walk, the following are bound to helpers under `nativeHelpers/`, 18 helpers in all, none of which holds static state:
- `GCD` and `LCM` on the 32-bit, 64-bit and unbounded integer types;
- `partitionL` on the four 32- and 64-bit types;
- `CHOOSE` on `NN64` and `ZZ`;
- `ZZ`'s `cmp`;
- `nanoTime`.

They return what the glue classes returned, except `ZZ`'s `CHOOSE` out of range, which now answers as F-316 says (0). The 8- and 16-bit types bind `GCD`, `LCM` and `CHOOSE` to helpers of their own classes, built on `SmallIntegers.gcd`/`lcm`/`choose`. The fixed widths share one unsigned Euclid, `simpleUnsignedLongArith.unsignedLongGcd`. The new helpers are appended at the ends of the five arithmetic classes. `nanoTime` returns `ZZ64` in the one library but `RR64` in the compiler's prelude, so its type differs between paths (R-75). Implements P-58, P-70 and P-73.

**Conditions:** Stated under walk. A compiled test also exists.

**Consequence:** These operations are in the native-helper family, so compiled bindings can use the same helpers. Code that uses `nanoTime` gets a different type on each path until the switch-over.

**Evidence:** `tests/NativeHelperFamilyDivisorsWalk.fss`, `compiler_tests/NativeHelperFamilyDivisorsCompiled`. Detail: `compile-ladder/rung-natives-divisors/REPORT.md` (a table maps each string to its line and helper).

**Could not resolve:**
- `partitionL`: not in the skill, and the entry does not say what it computes. [concept]
- `CHOOSE` is named on `NN64` and `ZZ` only, yet F-316 says `CHOOSE` is observed on all the 32-bit, 64-bit and unbounded types. I cannot tell how `ZZ32`'s, `ZZ64`'s and `NN32`'s `CHOOSE` are bound. [wording]
- The title says "under walk", but a compiled test is named and the helpers serve both paths. I cannot tell whether the claim is meant to hold compiled under the one library too. [wording]

---

## F-376: a compiled dispatcher casts an arm's result to its range

**Established:** The dispatch method that `OverloadSet` writes casts an arm's result to the dispatcher's declared return type (its "range") in two cases:
- where the range is one of the dispatcher's static parameters, which the class loader fills in, and the arm's declared return type differs from it;
- where the arm's declared return type names the arm's own static parameters or its trait's. The result is then cast to the range, not to the arm's return type, because the dispatcher's class has no class for that static parameter.

So a generic declaration beside one on an object type verifies at every instance, and `CovariantCollection`'s `APPCOV` and the generic arms of F-136 run.

**Conditions:** Limits:
- A dispatcher "without a principal member" casts nothing.
- R-699's arm, whose parameter no argument fixes, dies at the call.
- At R-538's call, the instance stays the one that the value's run-time type gives.
- Read in the code: `namesStaticParameter` sees only type and size references, so an arm's own `bool` or `opr` parameter in its return type is missed. No run reaches this: the checker refuses `bool` arms' inference (R-307), and an `opr` arm's dispatcher runs the plain declaration even when the `opr`-generic one is more specific (R-1568, as walk does, R-1367).

**Consequence:** A `VerifyError` or `ClassCastException` around a generic arm's result points at this cast logic. An arm whose return type names a `bool` or `opr` parameter is not cast, and nothing tests that case.

**Evidence:**
- Tests: the `run` step of `compiler_tests/OverloadReturnObjectDomain`; `one_library_tests/OneLibraryRunCovariantAppend`; `compiler_tests/GenericBesidePlainStatic`; `DispatchMethodArmRungG`; `one_library_tests/OneLibraryRunSeqOverStrings`.
- Walk runs the `bool` arm (`tests/GenericArmBoolWalk.fss`).
- By F-408's rules, read and not run, the checker picks `Box`'s `keep(self)` for `OverloadReturnObjectDomain`'s call.

**Could not resolve:**
- "a dispatcher without a principal member": "principal member" is not defined. I guess an overload member whose return type is the set's range, but I cannot tell. [concept]
- "at R-538's call the instance stays the one that the value's run-time type gives": without the row I cannot tell what goes wrong, or why it is a limit of the cast. Points away. [wording]
- "verifies": I take it to mean that the JVM's bytecode verifier accepts the class. [wording, minor]

---

## F-408: how the compiled checker decides a call among overloads, and when it says "Ambiguous call"

**Established:** The compiled checker chooses among a call's candidates by their declared signatures, with or without coercion. It refuses the call as "Ambiguous call" when no rule decides it, both among a unit's own declarations and among imported ones. A declaration met twice counts once. The order of decision is:
1. The candidate whose declared signature lies above (is more specific than) every other wins.
2. Otherwise, for functions and functional methods only, one of three ties is accepted:
   - P-60's tie: several most specific declarations under a closed trait, with `self` placed as F-225 says;
   - a tie among duplicates, which the overloading check then reports;
   - a tie among "arrows without a declaration".

   Each of these keeps its first candidate by source place as the call's head, which the code generator calls. Where the visible declarations below it span components, the call dispatches over them instead (F-444).
3. Otherwise a tie decided by override: a declaration that another in the tie overrides gives way. Override is recognised by the `override` modifier, a declaring type below, or `self` at one position.
4. Otherwise "Ambiguous call".

Dotted candidates (`Method` index entries) take none of the three ties in step 2. Only an override decides them. Otherwise they are refused as "Ambiguous method invocation", "Ambiguous setter assignment" or "Ambiguous getter read", on both libraries. This is exact because the overloading check never accepts a dotted set by coverage, and the specification's coverage case is for functions and functional methods only. A dotted tie in which one candidate needs a numeral's conversion goes first to the numeral rule (`numeralTie`).

Further rules:
- P-60's tie is typed by the intersection of the tied return types, only where the tied declarations (and every more specific one the call may run) have no static parameters and no two tied parameter types exclude each other. Otherwise it is "Ambiguous call".
- A coerced declaration ranks below an uncoerced one. A tie among coerced declarations is "Ambiguous coercion", except in three narrow cases.
- Among a value's coercions into one type, the most specific is named, or the first by place of a covered tie. Otherwise "Ambiguous coercion in coercion to K".
- Candidates are ordered by place (file, line, column), so the results are deterministic.
- A tie among the unit's own declarations is "Ambiguous call" only where the overloading check refuses nothing. Otherwise the overloading check's refusal is reported instead, in either declaration order (`StaticChecker` holds the error back, F-42).

Measured once: the dotted rule changed 8 of 10,513 dotted call sites (7 overrides now name the overriding declaration, 1 in a program whose set is refused), none in the library or microGPT. Implements P-45, P-60 and P-181.

**Conditions:** Compiled checker. Limits and defects:
- The override clause does not check that the overridden parameter type is strictly narrower (no accepted program differs).
- A numeral at a generic trait's `self` (R-579).
- Next to another type error, a unit-own tie is reported as ambiguous instead of the set's refusal (R-1286).
- P-60's clause can give an empty intersection (`String & ZZ32`), which makes a later library call ambiguous and stops the checker before the set's refusal (R-1292).
- A functional method called through a type parameter with two unrelated bounds is accepted (R-1582).
- The static choice at a functional method's override names the overridden declaration (R-1583).
- The place order decides the body run across components only where dispatch keeps the checker's set (F-444).

**Consequence:**
- To understand or change which declaration a compiled call takes, follow this order.
- A change that lets the overloading check accept a dotted set by coverage must also let `tieType` admit a covered dotted tie, with the receivers in the coverage test.
- No rule here may name library code.
- An "Ambiguous …" error on a dotted call means no override decides it.

**Evidence:**
- Tests: about a dozen `compiler_tests/…` (named), including the `XXX` refusals; the coercion tests; `XXXTwoBoundsMemberAmbiguousChecker.test` with eight refusals.
- R-1535's audit runs on `09528d13be`, and the rung's suites on `850ad7ce2a`.
- Code: `Functionals.scala:1223`, `:1308`; `OverloadingChecker.scala`; `overloading.tex:310-322`, `:505-510`.
- Many detail reports.

**Could not resolve:**
- "a tie among arrows without a declaration": I cannot tell what an arrow without a declaration is: a function-typed variable, a closure, or a candidate that came from a type rather than a declaration. [concept]
- "keeps its first candidate by place as the call's head": "the call's head" is not defined. I read it as the declaration that the generated call instruction names, with dispatch at run time choosing the body. [wording]
- "self at one position", as one way an override is recognised: I cannot tell what is meant. [wording]
- "outside three narrow cases": the cases are only in the cited report. A worker cannot tell from the entry when a coerced tie is accepted. Points away. [wording]
- "a numeral at a generic trait's `self` (R-579)": a limit named with no description of what fails. [wording]
- "on its declared arrow" in rule 1: I read it as redundant ("by its declared signature"). [wording, minor]

---

## F-483: a dotted method's signature in the compiled overloading check

**Established:** The compiled overloading check reads a dotted method as one signature: its receiver followed by its parameters (`OverloadingChecker.toMethodArrows`, `:211`).
- The receiver comes after the type's static arguments are filled in. A self-typed trait's receiver is read at its plain trait type, and its self type is kept only for the exclusion test (P-157). A trait with a `comprises` clause keeps its self type (R-1438).
- A single parameter of tuple type with two or more elements, and no varargs or keywords, is spread into its elements.
- A single parameter of type `()` is read as the receiver alone (`tupleParamSpread`; `withDeclaredReceiver` makes `m(x: ())` read like `m()` with the declaring type as receiver).
- So `m(x: I)` with `I = (ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)` is refused by the Meet Rule for dotted methods: "Invalid overloading of m in object Both".

A method whose one parameter has a type variable's type is grouped against a method of two or more parameters (their parameters taken as one tuple) and against a method of no parameters (as `()`). This applies to specificity, the Meet Rule, exclusion and coverage (`atOneParameter`). The reason is that a dotted call's argument is one tuple, and a generic declaration counts at every instance. So `m(x: T)` in `object Q[\T\]` beside `m()`, `m(a: ZZ32, b: ZZ32)` or `m(p: (ZZ32, ZZ32))` is refused where `T`'s bound admits the pair, and accepted where it excludes it. A method's own type parameter there makes the other declaration the more specific one.

The Return Type Rule reads such a pair as written, not grouped. Read grouped, it would refuse the dotted form of R-1048's valid pair. So it does not refuse at a tuple instance or at `()` (R-1544).

**Conditions:** Compiled checker. Within the grouping, varargs declarations are read at their expansions, and the Meet Rule's third declarations as written. Outside the grouping, each varargs expansion at a pair's count is a third (F-572). A lone parameter of type `Any` is not grouped (R-1567). The code generator's "bridge tie" of place order is unreachable by valid programs (F-455).

**Consequence:** Do not assume that a different parameter count makes two dotted methods exclude each other. A type-parameter method can take the other method's arguments as one tuple.

**Evidence:**
- Refusals observed in tests, and members read in `OverloadingChecker.scala`.
- Tests: `tests/NullaryBesideLoneParameterRefused` (step 7's driver); `compiler_tests/NullaryBelowUnitParameterCompiled.test`; `XXXMeetRuleDottedTupleParamRefused.test`; `XXXSelfTypedDottedReceiverRefused.test`; `XXXTypeParameterBesideTupleDomain.test`.
- Four detail sources.

**Could not resolve:**
- "no valid program reaches a bridge tie of the code generator's place order (F-455)": "bridge tie" is not defined. Points away. [concept]
- "so it does not refuse such a pair at a tuple instance or at the instance `()` (R-1544)": two readings. Either this is the intended behaviour, or it is a gap recorded in R-1544 (pairs that should be refused are not). The citation suggests a gap, but the sentence reads as a choice. [wording]
- "in the grouping, varargs declarations are read at their expansions, and the Meet Rule's third declarations are read as written; outside it, …": I could not tell what "outside it" covers: pairs not grouped, or checks other than the grouped four. [wording]

---

## F-553: the compiled checker judges getter reads and setter assignments as dotted calls

**Established:** In the compiled checker, a field read `x.v` is a dotted call of the receiver's getters `v` with argument `()`. An assignment `x.v := e` is a dotted call of its setters with `e`. Both go through `checkDottedCall`, the one entry for every dotted call. So:
- candidates are compared as at any dotted call;
- a tie is refused unless an override decides it ("Ambiguous getter read T.v" or "…setter assignment T.v", F-408);
- a type assumption on the receiver that selects an abstract declaration is refused, for a setter too;
- the chosen arrow is recorded on the `FieldRef` (`overloadingType`). `DesugaringVisitor` copies it into the method call it makes, and the code generator reads it, also to pick the owner among an intersection's conjuncts.

The code generator passes a setter's value at the arrow's domain. This holds also when the receiver is typed by a type variable whose bounds hold the setter, cast below self's trait where it has self's type (F-377). So `c.t := High` and `s.r := self` compile and run.

The overloading check treats getters and setters as dotted methods, one set per kind. So two getters (or two setters) of one name inherited from sibling traits with none at their meet are refused ("Invalid overloading of side in object BothShape"). The one library therefore declares `holds` at `Maybe` and `UniqueItem`, and `isEmpty` at `FullRange`, `FullRange2D`, `FullRange3D` and eight 2D/3D range objects, each with walk's body.

**Conditions:**
- R-1071: a getter or method of the listed type on `self` in a trait with `comprises` is refused.
- Walk loads two inherited getters with no meet and runs the first in the extends clause (R-735).
- A call with no arrow is typed by its argument's static type (`CodeGen.forMethodInvocation`). By reading, no getter or setter call reaches that branch, because compound assignments are rewritten before the checker. No run shows another call that reaches it.

**Consequence:** Fix a getter or setter defect in the dotted-call machinery. There is no separate getter picker, and no second owner pick in the code generator.

**Evidence:**
- Compiled tests: `VarFieldAssignedSubtypeRun`, `XXXTwoBoundsMemberAmbiguousChecker`, `SetterTwoBoundsOneApplies`, `XXXGetterSetterMeetRuleInherited`, `GetterReadMostSpecific`, `CompoundAssignFieldIntersection`, `XXXAsIfAbstractDeclarationRefused`.
- Walk tests: `SetterTwoBoundsOneAppliesWalk`, `GetterReadMostSpecificWalk`, `CompoundAssignFieldIntersectionWalk`.
- The probe's runs (`plan-42/probes/getter-method-checking/PROTOTYPE.md`). Detail reports named.

**Could not resolve:**
- "cast below self's trait where it has self's type": I cannot tell what is cast (the setter's value or the receiver), or to what. [wording]
- "also for the owner among an intersection's conjuncts": I read it as "the code generator also uses the recorded arrow to choose which conjunct of an intersection-typed receiver owns the member". [wording, minor]
- "…the eight 2D and 3D open, extent, left and right range objects for it": "for it" seems to mean "to satisfy the Meet Rule". [wording, minor]

---

## F-572: the compiled overloading check reads varargs declarations at every argument count a call can meet

**Established:** In `OverloadingChecker.checkOverloading` (`:916`), each pair that includes a varargs declaration is checked at each argument count both can take, beyond the single reading at one varargs argument:
- beside a plain declaration, at that declaration's count;
- for two varargs declarations, from the larger one's count of fixed parameters up to one more than the largest count in the set. That last count stands for every higher count (`readAt`, `varargsArity`, `expandedAt`).

`meetRule` and `coverageRule` also offer each varargs declaration's expansion at the pair's count as a possible third declaration (`declarationsAt`). A dotted method's `()` parameter counts as no parameter, and a no-parameter method is grouped beside a lone type-parameter method (F-483). So `f(x: ZZ32...)` beside `f(y: String...)` is refused ("…same parameter type: ()", both match zero arguments), while `f(a: ZZ32, b: Any)` and `f(a: Any, b: ZZ32)` beside `f(x: ZZ32...)` are valid, since the varargs expansion at two covers the meet. An expansion equivalent to another is not a duplicate where one is declared lower (`lowerByReceiver`).

**Conditions:** Compiled checker. Walk refuses the valid varargs-meet set (R-1514).

**Consequence:** Do not treat a varargs signature as meeting calls at one length only. A varargs declaration can be the third declaration that satisfies the Meet Rule.

**Evidence:**
- Tests: `tests/VarargsExpansionsMeetEmptyRefused`, `VarargsExpansionsMeetEmptyNestedRefused`, `VarargsExpansionsMeetFunctionalMethodRefused`, `compiler_tests/XXXVarargsExpansionMeet`, `VarargsExpansionMeetThird`, `VarargsMethodLowerTraitAtNoArgument`.
- Detail: `rung-checker-varargs-lone-parameter-refusals/REPORT.md` sections 1 and 4, and its SKEPTIC.

**Could not resolve:**
- "two varargs declarations from the larger's plain ones to one past the set's most elements": I reconstructed it as "from the larger number of fixed parameters, to one more than the most parameters of any declaration in the set", but the wording is very compressed. [wording]
- "where one is declared lower (`lowerByReceiver`)": I read "lower" as "in a subtype of the other's declaring type". The rule for which expansion then wins is not stated. [wording]
- "the valid varargs-meet set" (R-1514): presumably the `f(a: ZZ32, b: Any)` example, but this is not said. [wording, minor]

---

## F-573: the compiled checker reads `opr` static parameters as operator names and enforces the specification's restrictions

**Established:** On the compiled path, under both libraries, the checker can compare an `opr`-generic declaration with others without crashing:
- `SNodeUtil.alphaRenameTypeSchema` renames an `opr` parameter to a fresh operator name;
- `TypeSchemaAnalyzer`'s inference-variable sites read only `Id`-named parameters;
- `boundsSubstitution` keeps an `opr` parameter as it keeps a size.

So the Return Type Rule accepts `pick(x: Shape): Shape` beside `pick[\opr ODOT\](x: OpBox[\ODOT\]): OpBox[\ODOT\]`.

An operator method named by an `opr` parameter is checked against the unit's own declarations of each operator that some instance in the unit passes, with that instance's static arguments in place (`checkOprParameterMethods`). It is checked over its type's parameters at every operator of the unit only where no instance fixes the operator. This is narrower than the specification's letter (`trait-parameters.tex:278-284`), which would refuse the team's `other_compiler_tests/OprPa3.fss`. It is a worker's choice that the curator has not decided.

Each instance (an extends entry, or a generic object's constructor with static arguments) is refused if it gives two parameters with methods of one fixity the same operator, or gives a parameter the name of another operator method of the same fixity (`checkOprInstances`).

**Conditions:** Not checked:
- imports and the library's operators;
- an instantiation written as a type, such as a parameter type `Q[\OTIMES, OTIMES\]`, which compiles and then stops the run when its class loads (R-1571);
- methods inherited through an `opr` parameter in the "provider check", which keys them by parameter name (R-1569).

A method's own `opr` parameter named like its type's crashes the checker (R-1570). Dispatch over an `opr`-generic arm is F-376's, and walk's load check is F-27's.

**Consequence:** Expect the compiled checker to refuse an instance that maps two `opr` parameters to one operator, or to the name of an existing operator method of the same fixity. It does not catch these in a written type or across imports. The broader check over all operators is narrower than the specification, pending the curator.

**Evidence:** `ProjectFortress/tests/OprParamOverloadRefused.fss` (three refusals compiled, walk refuses the first); `ProjectFortress/compiler_tests/OprArmDispatchLink.test`. Detail: `rung-checker-operator-parameter-refusals/REPORT.md` sections 1 and 9, and its SKEPTIC.

**Could not resolve:**
- "over its type's parameters at every operator of the unit only where no instance fixes the operator": I could not tell exactly which check this is, or what the narrower reading leaves out compared with the specification's letter. [wording]
- "its provider check": not defined in the skill or the entry. [concept]
- "A method's own `opr` parameter named as its type's": I read it as "a method whose own `opr` static parameter has the same name as an `opr` parameter of its enclosing type". [wording]
- `opr` static parameters as a language feature are only touched on in the skill ("kinds ... `opr`"). I lack how an instance "passes" an operator and what "fixity" covers (prefix, infix, postfix?). [concept]

---

## F-577: the compiled checker compares two dotted declarations by receiver and parameter types together

**Established:** When the compiled checker orders a call's candidates, and in `decide`, it compares two dotted declarations by the tuple (receiver, parameter types), not by their parameters alone. Code: `STypesUtil.moreSpecificCandidate` with `getDomainAndSelfType`, `CoercionOracle.moreSpecificDeclared`, `OverloadingOracle.lteq`, `TypeSchemaAnalyzer.makeDomainWithSelfFromArrow`. The specification states the same relation (`overloading.tex:365-369`, box `revival-dotted-specificity`). Walk compares the same way (`Overload.MethodOverload.withReceiver`; `OverloadedFunction.moreSpecificDeclaration` via `atCall`; `coercedMoreSpecific`). So a trait `T` with `m(x: ZZ32)` and `m(x: Object)` runs `O.m(n)` as "ZZ32" and `O.m("s")` as "Object" on both paths.

**Conditions:** Compiled and walk. No gated test asserts the comparison alone.

**Consequence:** If a dotted call takes the wrong declaration because neither candidate is more specific than the other, look for the fault in the tie handling (F-408), not in this comparison.

**Evidence:** The audit's instrumented run, "ms(Dog->(),Animal->())=false", read in an instrumented copy. Detail: `plan-42/probes/r1535-audit/REPORT.md` section 1; `rung-checker-dotted-tie-refused/REPORT.md` section 6.

**Could not resolve:**
- The evidence line "ms(Dog->(),Animal->())=false": I cannot see how it supports the claim. If `Dog` is below `Animal`, I would expect "more specific" to be true. Unless the arrows show only parameters, or the receivers are swapped, the quoted result seems to show something else. [wording]
- `O` in the example is not introduced. I assume an object that extends `T`. [wording, minor]
- "in the order of a call's candidates and in `decide`": I read it as two places that use the comparison: sorting candidates, and the final decision. [wording, minor]

---

## F-580: name binding refuses a functional and a dotted method of one name from different bodies

**Established:** On both paths, name binding (`ExprDisambiguator.checkDottedBesideFunctional`, `:1096`, called for traits, objects and object expressions) refuses a type that has a functional method and a dotted method of the same name, where those members come from two or more declaring bodies. Each provided member carries the trait or object that declared it (`STypesUtil.ProvidedMember.in`). The refusal uses the specification's words ("Principles of Overloading"). Exception: the type declares none of them itself, and one supertrait alone provides them all. Getters, setters and fields count as dotted methods; a field does not count if it is `hidden` and has no setter.

A pair declared in one body loads on both paths, in the declaring type and in a type that inherits it from that type alone. This narrower reading keeps the team's `compiler_tests/XXX9c` (`Compiled9.c.fss:77-87`) valid. The specification's letter would refuse it. It is a worker's choice, the curator's to decide (R-1516). A one-body pair next to the type's own redeclaration of an inherited member of that name is refused. Walk's load check has no copy of this rule (`OverloadedFunction.FunctionalMethodMeets` keeps only the Meet Rule for Functional Methods). In the type's body, its dotted methods shadow other declarations of their name (F-?2).

**Conditions:** Both paths, at name binding. The one-body exception is provisional (R-1516).

**Consequence:** A type may hold a functional and a dotted method of one name only if one body declares both, or one supertrait alone provides them and the type adds none. Since name binding enforces this on both paths, do not add the rule to walk's load check.

**Evidence:** `tests/DottedAndFunctionalOneNameRefused`, `tests/HiddenFieldBesideFunctionalMethod`, compiled by step 7 under the one library. Detail: `rung-checker-names-dotted-functional/REPORT.md` sections 1 and 6, and its SKEPTIC.

**Could not resolve:**
- Conflict with the skill's context: `interpreter.md` says walk refuses at load "a type with a functional and a dotted method of one name, declared or inherited", with the message "must not have a functional method and a dotted method with the same name". This entry says a one-body pair loads on both paths, and that walk's load check holds no copy of the rule. A worker cannot tell which statement is current. [wording]
- "the team's `compiler_tests/XXX9c` valid": an `XXX` file is an expected failure, so "valid" is confusing. I read it as "the program is a valid Fortress program, and the `XXX` test expects it to fail for another reason, or to pass a refusal". [wording]
- `F-?2`: a placeholder, not a permanent number, so a worker cannot look it up. It is the last entry of this file. [wording]

---

## F-97: the gate's step 7 runs the interpreter's suite on the compiled path

**Established:** Step 7 of the gate runs the programs of `compile-ladder/gate/suite-compiled.tsv` on the compiled path, each under its listed library. Each program is judged by its own verdict, never by comparison with an earlier run (P-103). Step 7 also tries, under both libraries, each `ProjectFortress/tests/` program the batch added or changed.
- A listed program that fails is red, unless a rung declared that it leaves the list (`expectedMoves`).
- A tried program that passes joins the list.

Step 7 does not compile microGPT's eighteen components: at climb batch 35b's gate, the last that measured them, all 18 stopped at the disambiguate phase under the prelude, at undeclared types such as "Array is undefined.". Under the one library, step 7 builds only the fourteen components of `OneLibraryComponents.test`. It links a program only where the program imports a `test_library/` helper. So a `tests/` program that imports another library component (`System`, `File`) dies at run time with "NoClassDefFoundError: System" (R-1594).

The list runs 439 of its 442 programs under the one library and 3 under the prelude only. Each of the 3 is a real gap under the one library (R-1277, R-747, R-1482), and step 7 does not try them under the one library. The onelibrary track holds R-1277's and R-747's programs as expected failures (F-566). R-1482's has a ledger note.

**Conditions:** Counts as of `09528d13be`. Read in the tool and the list.

**Consequence:** A program in `tests/` meant to pass step 7 must not import `System` or `File`, or any library component outside the fourteen. To read a file, use `FortressLibrary`'s `makeJavaBufferedReader`, as `tests/FlatWeightsImmutableArray.fss` does. Do not compare step 7 output with an earlier run.

**Evidence:** The tool and the list. Detail: `coordinator/tools/suite-compiled/README.md`; `reviews/batch-42b-review.md` section 5; the link was observed in `rung-tests-pinning-programs/REPORT.md` section 1.

**Could not resolve:**
- "So a program of `tests/` meant for step 7 imports neither": "neither" has no clear pair. I read it as "neither `System` nor `File`", but the rule the preceding sentence implies is broader: no library component outside the fourteen. [wording]
- "MicroGPT's eighteen components": microGPT has three programs (`SKILL.md`). I cannot tell which program's components these are, or whether all three together make eighteen. It is also not said whether they would compile under the one library. [wording]
- "a rung declared it leaving the list": `gate.md` says "your brief declares that it leaves". I take "rung" as the worker's task, but the term is not defined. [concept]

---

## F-354: cold compiles are reproducible, and the class loader's stamped classes are reproducible

**Established:** Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits. Two runs of one compiled program stamp (have the class loader instantiate) the same classes. The causes of nondeterminism that were fixed:
- The checker lists the arrows of a reference to an overloaded name in declaration order (file name without folder, line, column, printed arrow), not identity-hash order.
- Task classes are numbered per component from 0, in the order met (R-1488).
- Desugarer temporaries (`unit✎N` and the like), which closures keep as field names, use a per-compilation-unit counter.
- DSL template binders (`k-gN`) are numbered within the unit's expansion.
- No generated name contains a folder: SourceFile is the base name, and place-based names go through `Naming.withoutFolders`.
- Dispatch tests, forwarders and closure-table fields are written in a fixed order (name, then line and column).
- Narrowing bridges, generic finders and dispatch inference are ordered by place or parameter order.
- Where two members of an overload set share a JVM signature, dispatch uses the less specific member's set (R-1484's fix).

**Conditions and limits:**
- "Wherever the source sits" holds for a program, not for a library component compiled from a tree other than `FORTRESS_HOME` (F-570).
- "Cold" matters: a warm compile that reads the prelude's apis from `analyzed_cache` writes a numeral at a built-in number type as a constant, where a cold compile writes "a numeral coercion place". So 5 of one program's 8 classes differ, though both run alike (R-1576, R-1540).
- `PLACE_ORDER` compares absolute file names. Where a program's declaration ties with the library's, the order of bridges and finders, and the override that a hidden declaration's bridge goes to, follow where the program sits on disk. This is read in the code, and no run shows it (110 compiled tests from three folder positions gave the same jars).
- Closure-table entries with equal name, line and column keep set order. Only an orphaned functional method cloned for an `opr` parameter could cause that (read in the code).
- `ARM_ORDER` fixes the order of incomparable arms, so a checker-accepted invalid pair (R-918) runs the same body across builds (read in the code).
- Some identity orders remain (the reference's own overloadings, `STypeEnv`'s binding). They are read in the code, and no run shows bytes that depend on them.
- Measured on single trials. The stamped-class runs were at `FORTRESS_THREADS=1` only, and no run used more than one thread.

**Consequence:**
- A new generated-class counter must be per component, shared by the component's `CodeGen`s as `genericNumeralPlaces` is, never static.
- A desugarer or template counter belongs to the unit, never the JVM.
- A name built from a declaration's place goes through `Naming.withoutFolders`.
- Sort any loop over a set of `Functional`s, of triples holding them, or of `TypeStructure`s before it writes bytes.
- Compare jars by entry, never by file bytes: `ByteCodeWriter.java:33` timestamps each entry. Use `jarcmp.py`.

**Evidence:**
- Two cold compiles by build `5b42143876`, one per hash mode, of `CompilerBuiltin` (241 classes) and the one library's fourteen (2,194 classes): no class differed.
- Two runs of `CC64MandelbrotStored` at one thread wrote equal `expanded.jar`s: 894 stamped at class-file version 50, with fall-back verification of 7 number classes (F-536). At version 69 the landed code stamps 887, with no fall-back.
- After R-1484's fix (build of `6445e57a9b`), `RangeInternals`, `FortressLibrary`, `CompilerBuiltin` and 53 `compiler_tests` jars were the same in each hash mode, except `XXXOverloadedFnValueCaptured`.
- The trial at `6c7b36080f` on base `b8fccfd90d` copied the one library's jars rather than compiling them, so it proves nothing there. The frames probe then compiled them cold.
- Many detail sources.

**Could not resolve:**
- "a numeral coercion place": I cannot tell what is written into the class (a call site of a numeral coercion, or a table entry). [concept]
- "stamp" / "stamped classes": `compiler.md` mentions classes "that the class loader stamps" without defining the word. I infer the instances that the class loader generates from templates. [concept]
- "the override a hidden declaration's bridge goes to": "hidden declaration" is not defined here (not the `hidden` field modifier, I think). [wording]
- "the method of a reference that admits several overloads": I cannot tell which generated method this names. [wording]
- The title's "two runs of one compiled program stamp the same classes" has no thread condition, but the evidence is at one thread only. A reader could take it as holding at four threads. [wording]
- The entry holds several subjects (compile determinism, loader determinism, jar comparison method, and a trial's limits) and is very long. I could follow it, but finding the rule for a given change takes effort. [wording]

---

## F-130: the specification's wrapping operators are declared in the interpreter's library

**Established:** The interpreter's (one) library declares the specification's wrapping operators ∔, ∸ and ⨰. Library bodies and team tests that meant wrapping arithmetic use them. This implements P-73 (walk's overflow rule). The compiler's prelude declares them with the same meaning (⨰ as `DOTTIMES`), beside the saturating operators (F-569). One library body, `Random`'s `LinearCongruential`, uses them where wrapping gives wrong numbers for some moduli (R-700, `tests/XXXLinearCongruentialWrapStep`). With `NN64`'s wrapping operators, the one library computes the JDK's SplitMix64 and `L64X128MixRandom` outputs exactly, under walk and compiled.

**Conditions:** A test program asserts the JDK outputs, and the compiler's prelude refuses it. The generators' reseed of an all-zero state is not written. The `L64X128MixRandom` reference values come from JDK 21, because the installed JDK 25 has no `jdk.random` module.

**Consequence:** Use ∔/∸/⨰ for intended wrapping arithmetic. Ordinary `+`/`-`/`·` raise `IntegerOverflow`. `LinearCongruential` is wrong for some moduli until R-700 is fixed.

**Evidence:** `tests/SplitMixLxmJdkOutputs.fss` asserts four outputs of each generator from seeds 0 and `DEADBEEFCAFEBABE_16`, and passes under walk and step 7's driver. The rule is gated by `tests/WrapOperatorsRungD.fss`. Detail: `rung-wrap-operators/REPORT.md` section 2; `reviews/wrap-dependent-code.md`; `rung-tests-pinning-programs/REPORT.md`.

**Could not resolve:**
- "the one library computes the JDK's SplitMix64 and `L64X128MixRandom` outputs exactly": I cannot tell whether the library contains these generators, or only the test program does (using the library's operators). "the generators' reseed ... is not written" has the same ambiguity: written where? [wording]
- "the compiler's prelude refuses it": "it" most likely means the test program, not the computation. [wording, minor]

---

## F-131: the one library's number tower is flat

**Established:** In the one library, the following are siblings under `Number`, none a subtype of another: `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR64`, `RR32`, the small `ZZ8`, `ZZ16`, `NN8`, `NN16`, and the numerals' trait `Numeral`.

Conversions:
- `NaturalNumeral` and `RadixPointNumeral` lie below `Numeral`. All twelve number types convert from `NaturalNumeral`. `QQ`, `RR64` and `RR32` also convert from `RadixPointNumeral` (F-79).
- Each wider integer type converts from each narrower one.
- `RR64` converts from `ZZ32`. `ZZ64` goes into `RR64` only explicitly (P-74).
- `QQ` converts from the nine integer types, and `RR64` from `RR32` (F-139).
- `NN32` does not convert into `RR64`, although P-75 asks that it does. That conflict with P-74 is R-575. The small types' missing edges into `RR32`/`RR64` are R-1565. Both repairs are the curator's to decide.

`Number` declares no `=`. Each number type declares one at each type it converts from or into (F-324). A numeral's type follows the checker's rule (F-342) and walk's (F-341). Implements P-43.

**Conditions:** One library. The gating covers most types. `RR32`, the small four and the numeral types are gated by other entries.

**Consequence:** Do not rely on subtyping between number types: mixed arithmetic works only through the listed coercions. `ZZ64→RR64`, `NN32→RR64` and the small types into floats need explicit conversion (`asRR64`).

**Evidence:** `tests/FlatTowerRungF.fss` (no subtyping, coercions and `=`) for every type but `RR32`, the small four and the numeral types; those are gated with F-139, F-571 and F-79. Detail: `rung-flat-tower/REPORT.md` sections 5 and 17; `rung-library-small-integer-types/REPORT.md`.

**Could not resolve:**
- "Each wider integer type converts from each narrower one": the order across signedness is not stated. Does `NN16` convert from `ZZ8`, whose negative values it cannot hold? Does `ZZ32` convert from `NN32`? F-571's example (`ZZ8 + NN8` at `ZZ16`) suggests a signed type is wider than an unsigned one of half its width, but the full relation is not given. [wording]

---

## F-316: under walk, `GCD`/`LCM` are nonnegative and `CHOOSE` answers 0 outside its range

**Established:** Under walk, on the integer types:
- `GCD` and `LCM` are never negative, and `0 LCM 0` is 0.
- `n CHOOSE k` is 0 for `k < 0`, and for `k > n` when `n` is natural.
- A `GCD`, `LCM` or `CHOOSE` result that the type cannot hold raises `IntegerOverflow` (F-132). An example is a fixed width's `MIN GCD 0`.
- `LCM` has no sign, so code that needs a direction must compute the sign itself. The team's `tests/RangePrototype.fss` uses `(a DIV (a GCD b)) DOT b`, where `DOT` is multiplication. The library's ranges do not depend on that sign.

**Conditions:** Walk. Observed on the 32-bit, 64-bit and unbounded types. On `ZZ8`, `ZZ16`, `NN8` and `NN16` it holds by `SmallIntegers.gcd`/`lcm`/`choose`, read in the code. No run shows the out-of-range case on those types.

**Consequence:** Code that takes a sign from `LCM` must compute it itself. Out-of-range `CHOOSE` gives 0, not an error, and overflow is an exception.

**Evidence:** `tests/IntSemanticsRungI.fss` (`GCD`, `LCM`), `tests/PowChooseLcmRungE.fss` (`CHOOSE`), `tests/ChooseZZOutOfRangeWalk.fss` (`ZZ`'s case). Detail: `rung-int-semantics-walk/REPORT.md` sections 4.2 and 7.

**Could not resolve:**
- "or for `k > n` at a natural `n`": the result for a negative `n` (possible on `ZZ32`, `ZZ64` and `ZZ`) with `k > n` is not stated. [wording]
- The title is "Under walk". It is not said whether the compiled path (on either library) has the same rules. F-314 suggests the helpers are shared. [wording]

---

## F-324: the one library's `Number` declares no member

**Established:** In the one library, `Number` has no members. Its `comprises` clause, `asFloat`, `=` and `exactValue` are removed. Each number type declares `getter asRR64(): RR64` in its api (abstract in `QQ`). No type declares `asFloat`.

`=` is declared in pairs:
- 28 declarations give a pair for each of the 14 coercions among the eight larger number types.
- The small four declare a pair for each of their 23 coercions (F-571).
- So two numbers of different types compare by value wherever a coercion joins them.
- Otherwise the comparison falls back to `a SEQV b`, or the programmer writes `x.asRR64 = y`. A program's own number type compares by its own `=` or by the fallback.

The vector norm is declared at each number type except the small four. The reflective generator's `genType` (`ReflectiveQuickCheck.fss`) makes a `Number` by a fixed choice among `RR64`, `RR32`, `QQ`, `AnyIntegral` and `ZZ32`. Implements P-160's second step (open `Number`) and P-165 (`asRR64` getter).

**Conditions:** One library. Comparing values of number types that no coercion joins uses the `SEQV` fallback, which compares as `SEQV` does, not numerically.

**Consequence:** To convert any number to a float, use `x.asRR64`. Do not use `asFloat`. Do not expect `Number` to carry operations. To compare numbers of types not joined by a coercion, convert explicitly.

**Evidence:** Gated by `tests/AsRR64GetterWalk`, `one_library_tests/OneLibraryAsRR64Getter`, `tests/NumberOwnTypeNoAsFloatWalk`, `NumberEqualityOwnTypeWalk`, `NumberMixedEqualityWalk`, `VectorNormElementTypesWalk`, `NumberOwnTypeArrayWalk`, `NumberOpenTraitPlusBesideArrayWalk`, and the team's `ReflectiveQuickCheckTest`. Detail reports named.

**Could not resolve:**
- `SEQV`: the skill mentions it (`compiler.md`, `tests-writing.md`) but does not define it. I infer an identity or structural equality, so a mixed comparison without a coercion may be false for equal values. [concept]
- "makes a `Number` by a fixed choice among `RR64`, `RR32`, `QQ`, `AnyIntegral` and `ZZ32`": `QQ` and `AnyIntegral` are traits, so I cannot tell what value the generator makes at `AnyIntegral`. [wording]

---

## F-366: a numeral at a call goes to a more specific declaration that its own coercion reaches

**Established:** On both paths, a numeral argument normally goes to the declaration that fits it at its default type. It goes instead to a declaration that its own coercion reaches, but only if that declaration's parameter types lie strictly below (by subtyping) those of the default-fitting one.

Examples:
- `u = 0` and `0 = u` are true, and `u =/= 0` is false, for a zero `u` of `NN32`, `NN64` or `RR32`;
- `h = 0.5` is true for `h: QQ = 1/2`;
- `k(5)` runs `k(x: NN32)` beside `k(x: Any)`;
- a `case 0` matches a zero `NN32`;
- a program's own number type with a numeral coercion compares with a numeral by its own `=`;
- under walk, the coercion reaches a declaration with one tuple parameter element by element (F-564).

The order is subtyping on declared parameter types, not the coercion chapter's relation. So `f(1.5)` beside `f(x: RR32)` and `f(x: RR64)` runs the `RR64` one, and `x^2` on an `RR64` keeps the integer power. A value's coercion is not ranked this way. Where each of two unordered declarations needs some coercion, the one where the numeral's default needs none runs. So `1.0 s` for `s: ZZ32` checks against the one library at `RR64`'s juxtaposition (P-173: the default is the last resort).

The checker compares only where the numeral is at a parameter whose type is not the numeral's default type, so `i + 1` costs nothing more. Walk's dispatch cache key reads a numeral's fit to the small types (`Numerals.smallRangeKey`). Implements P-46's rule for a numeral at a call.

The order (subtyping) was the worker's choice. The curator reviewed it as landed and let it stand, without wording a decision.

**Conditions:** Five departures:
1. Under walk, a numeral beside an `Any`-typed value is converted by the value's run-time type (R-1016).
2. On both paths, a numeral at a bare type parameter's declaration does not go to a more specific one (R-1017).
3. Compiled under the one library, a numeral at an `AnyIntegral` parameter beside a coercion-reached declaration is "Ambiguous coercion", as in `widen(1) LSHIFT 40` (R-1277).
4. Under walk, two numerals do not reach a pair parameter or two parameters beside a single `Any` parameter: `g(1, 2)` runs `g(p: Any)` (R-1558).
5. Compiled against the one library, an integer numeral left of an integer operator is converted into the right operand's type even when it does not fit: `5000000000 + u` (`u: NN32`) gives 705032904, and `300 + c` (`c: NN8`) raises `IntegerOverflow`, where walk gives the `ZZ64` 5000000200 and the `ZZ32` 500 (R-1566).

Under the compiler's prelude, `u =/= 0` at `RR32`/`RR64` (R-1059) and `u = 0` at `RR32` (R-528) are refused.

**Consequence:** Model code may compare a number of any type with a numeral, and write a float numeral beside an integer value, on both paths. Beware the departures, especially R-1566: a large numeral on the left of an operator with a narrow right operand gives a wrong result when compiled.

**Evidence:**
- Code: `numeralAttempt`, `numeralTie`, `resolved` in `Functionals.scala`; `bestMatchForNumerals`, `belowByNumerals` in `OverloadedFunction.java`.
- Tests: `compiler_tests/NumeralMostSpecificCompiled`, `NumeralEqualsNumberCompiled`, `NumeralTieDefaultCompiled`, `InferNumeralTie`; `tests/NumeralMostSpecificWalk`, `NumeralEqualsNumberWalk`, `NotEqualNumeral`, `NumeralDispatchCacheWalk`.
- R-1566 observed at `47ec9dd496`.

**Could not resolve:**
- "the report says which choices walk keeps in its dispatch cache": the choices are not given in the entry. Points away. [wording]
- The status of the order: "the curator reviewed it as landed and let it stand, without wording a decision of his own". Two readings: it binds like a decision, or a worker may still change it with evidence. [wording]
- "the coercion chapter's relation": the alternative ordering is not described. [concept, minor]

---

## F-388: the compiler's prelude declares its seven number types as value objects over payload classes

**Established:** In the compiler's prelude (`CompilerBuiltin`), `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` and `RR64` are `value object`s. Each object's class extends the abstract payload class `compiler/runtimeValues/F<T>`, which holds the JVM value. Descriptors, stamped instances and the RTTI's `className()` name the type by the payload class, while the RTTI's own class stays the object's, so the type lies below its traits at run time. A dotted call casts its receiver to the object's class. `F<T>.make` reaches the object class's `make` by the name that `LibraryNames` gives:
- its first set names the prelude's seven;
- with `FORTRESS_LIBRARY=one`, the code generator writes the one library's same seven over the same payload classes, and `ZZ8`, `ZZ16`, `NN8`, `NN16` over their own payload classes `FZZ8`, `FZZ16`, `FNN8`, `FNN16` (`NamingCzar.payloadObjects`), named by its second set (F-396).

Consequences in the language:
- A program's object below a number type is refused at compile.
- An overload at `ZZ32` beside one at a program's trait is valid.
- A `typecase` clause at such a trait over a number is refused as unreachable. That is a static error the specification's `typecase` section does not name (R-1081).

The team first wrote these types as objects and later made them traits, to nest them and to hold literal objects. Both reasons are gone, and P-178 decides the object form. A number type's name used as a value is F-472.

**Conditions:** Compiled path, both libraries.

**Consequence:** Do not try to extend a number type. Number types exclude a program's traits for overloading.

**Evidence:** `compiler_tests/NumberObjectsCompiled.test`, `XXXNumberTypeExtendRefusedCompiled.test`, `ComprisesMeetGenericTrait.test`. Detail: `rung-number-payload-objects/REPORT.md`, `rung-first-run-one-library/REPORT.md`, `reviews/carriers-ways-2026-11-13.md`.

**Could not resolve:**
- "RTTI", its `className()`, and "the RTTI's class": the skill does not describe the runtime's type-information objects. I can read the sentence, but not what a worker would see. [concept]
- "named by its second set": I cannot tell whether this applies only to the four small types' payload classes, or to all eleven one-library objects. [wording]
- The title is about the prelude, but half the body is about the one library. The entry's subject reads as "both compiled libraries". [wording, minor]

---

## F-435: walk's load check of dotted methods

**Established:** At load, walk checks the dotted methods of an object, of a trait without static parameters, and of a generic object over every instance, with their receivers. It checks two of them, both generic or both non-generic, on their declared domains by the No Duplicates, Return Type and Meet Rules.

How each case is checked:
- `Constructor` (`:400`) builds a check set per name of `Overload.MethodOverload`s, with the receiver first among the parameter types, as the specification's Meet Rule for Dotted Methods reads them.
- `methodPairValid` (with `genericMeetCovered`, `methodMeetCovered`, `methodOverlapCovered`) reads a pair that the position-by-position check rejects. If one domain lies inside the other, the No Duplicates and Return Type Rules apply. If neither lies inside, the pair is valid only if a method whose receiver is below both covers their overlap. Otherwise it is refused with "fails the Meet Rule".
- In a trait without static parameters, each name that the trait both declares and inherits is checked as an object's is (`checkTraitDottedMethods`). The trait's own methods are first typed from the abstract declarations they implement (`typedFromImplemented`), so a method that omits an inherited parameter type is not compared at `Any`.
- On a generic object's stand-in, each pair of its own non-generic dotted methods of one name that mention a static parameter and "exclude at no position at every instance" is read with the receiver. Pairs of different lengths are read as a call reads them (`acrossLengths`), and refused with the rule's words. Each method is made alone at the stand-in's symbolic arguments. A name with a method that walk cannot make there (such as a `builtinPrimitive` whose `self` no Java type carries) is skipped. Two instances of one generic type at a position (`Box[\T\]`, `Box[\ZZ32\]`) are read as meeting where their arguments may be equal.
- Walk's inference reads a generic functional method held by an object with its parameter list without `self` (`GenericMethod.getParams`), and the load check reads pairs of such methods the same way. For an extending object, it reads "a nested pair" of a generic trait's generic functional methods on their declared domains (F-26).
- An object's generic method that widens an inherited generic method's bound without `override` is refused.

**Conditions:** Walk. Limits:
- A generic dotted method beside a plain one is read position by position, receiver included (R-1289).
- Two methods with the same key (F-405) and domain share one instance, and the second is dropped (R-1268).
- The rest of a generic object is read at the first instance a run makes. A generic trait that no object extends is not read at all (R-1269).
- Two methods of one key whose overlap a third covers are refused (R-1270).
- Two inherited declarations of one signature never meet (R-735).
- Different-length dotted methods are read only on a generic object's stand-in (R-1577). Reading them at each object or instance would refuse the library's `Map` (R-1578). This narrower reading is a worker's choice, not decided by the curator.
- A trait compares only names it both declares and inherits. A name only inherited is compared in the extending object (R-1579).
- On the stand-in, methods are not typed from what they implement, so an omitted parameter type is read at `Any`. This is read in the code only.

**Consequence:** A worker can predict which dotted overloads walk refuses at load, and knows that several known gaps remain (listed). Do not expect walk to check a generic trait that no object extends.

**Evidence:**
- Tests: `tests/DottedMethodMeetOwnWiderWalk.fss`, `DottedMethodMeetTraitOwnWiderWalk.fss`, `DottedMethodMeetGenericObjectBoxWalk.fss`, `…PairWalk`, `…TraitWalk`, `…InstancesWalk`, `SpecData/examples/basic/Trait.Method.e.fss` (under `ant testSpecData`), `DottedVarargsMethodDispatch.fss`, `GenericMethodObjectWiderBoundNoMeetWalk.fss`, `GenericMethodBoundsInheritedNoMeetWalk.fss`, `GenericMethodBoundsMeetWalk.fss`, `GenericTraitFunctionalMethodsNestedWalk.fss`.
- Many detail sources.

**Could not resolve:**
- "that mentions a static parameter and excludes at no position at every instance": I could not settle whether "at every instance" goes with "excludes" (no position excludes, at any instance) or with "is read" (the pair is read at every instance). [wording]
- "a nested pair of a generic trait's generic functional methods": "nested" is not explained. [wording]
- "two of one key ... and one domain share one instance, the second dropped (R-1268)": I cannot tell what "share one instance" means here. [wording]
- "whose sentence on a stand-in whose members walk cannot build the judge's ruling replaces": hard to parse. I read it as "the judge's ruling replaces that report's sentence about stand-ins walk cannot build". [wording]

---

## F-547: `where`-clause size conditions are computed by one shared evaluator, and the class loader refuses a failing instance

**Established:** Each size condition and size equation of a `where` clause is computed exactly wherever its sizes are numerals. The compiled checker and walk share one evaluator for this (`nodes_util/SizeConditions.java`). The class loader refuses an instance whose type's condition fails.

When the compiled checker decides:
- It decides at a call whose static arguments it infers or that writes them (a constructor's written call counts as its type's use), at a type's use, and at every coercion.
- A condition left open (with unresolved static parameters) at a call or coercion is met only where an enclosing clause states the same condition. This is a worker's default, the curator's to decide. At a type's use, an open condition is left to the instance.
- At a written call, the checker decides a function's, functional method's or dotted method's condition on the instantiated arrow. `g[\1\]()` for `g[\nat n\](): ZZ32 where { n > 1 }` is refused with "…requires 1 > 1.".
- A written constructor call leaves its object's condition to the use of its type.
- The open-condition default also refuses `h2[\nat m\]() = g[\m\]()`, `g[\m\]()` under `where { m > 2 }`, and `g[\m + 2\]()`, with "m > 1, which nothing here states". Walk runs these.

Walk decides at each instance. It does not form a member whose condition fails there, and does not count it among its name's overloads.

How the class loader reads conditions:
- It reads a type's conditions from their postfix spelling in the template's translation data, by one reader, `Naming.readPostfix` (`Naming.java:1431-1453`).
- That reader's operators and comparisons are `Naming.sizeOp` and `Naming.sizeCompare`, the same functions the shared evaluator calls.
- `NamingCzar` writes entries holding each size's value, spelling and shown form (`PostfixSize`).
- It also refuses an instance whose size is outside its kind (F-140).
- One display (`Naming.showSizeCondition`/`showSizeOp`) shows conditions everywhere.

Worker's defaults, each the curator's to decide and possibly changed by the curator's answer:
- the loader's refusal is a `java.lang.Error`;
- ASCII `<=`/`>=` parse in a `where` clause;
- a size's exponent may be any bracketed size.

Implements P-151.

**Conditions:** Limits:
- A constraint on a `bool` parameter is decided by neither path (R-1538).
- The overloading check reads no condition. Whether it waits is the curator's to decide.
- Under walk, a call of an inherited functional method that was not formed at its instance fails as "no overload matching".
- A written reference passed as a value is not decided (R-1586).
- Compiled dispatch runs a declaration whose condition is false at the call (R-1587).
- Walk stops at a written call whose most specific declaration's condition is false, even though another applies (R-1588).
- The checker holds an object's condition as stated in its methods, not in its coercions (R-1584).
- The checker decides an object's condition at an inferred constructor call, not at a written one (R-1585).

**Consequence:**
- Traverse a size's postfix spelling only in `Naming`.
- Do not keep the `where` clause in every `clearStaticParams`: that decides a written constructor call's object condition at the call, and refuses `compiler_tests/SizeConditionsCompiled`.
- Expect compiled code to refuse open conditions that walk runs.

**Evidence:**
- Tests: `tests/SizeConditionsWalk`, `SizeConditionComparisonsWalk`, `SizeConditionTypeLoadsWalk`, `SizeConditionMemberUnformedWalk`, `SizeConditionFunctionalMethodUnformedWalk` and the walk refusals; `compiler_tests/SizeConditionsCompiled`, `SizeLoaderConditionCompiled`, `NatArithBeyondRun`, `XXXSizeCondition*RefusedCompiled`.
- Detail in five reports.

**Could not resolve:**
- Written constructor calls: the entry seems to say two different things. (a) "A written constructor call leaves its object's condition to the use of its type", and the consequence says deciding it at the call is wrong. (b) "decides it at an inferred constructor call, not at a written one (R-1585)" is listed as a limit (a defect). So is not deciding at a written constructor call intended or a defect? The opening clause ("a constructor's written call as its type's use") adds to the confusion. [wording]
- "whose `where` clause keeps its comparisons of sizes only where the written call asks it": I cannot tell what it means for a written call to "ask" for the comparisons. [wording]
- "the overloading check reads no condition (whether it waits, the curator's to decide)": "whether it waits" could mean whether reading conditions in the overloading check waits until later, or whether the check waits for something. [wording]

---

## F-549: type aliases expand once, in the pre-type-checking desugaring

**Established:** On both paths, `compiler/TypeAliasExpander.java`, run from `PreTypeCheckDesugarer` for apis and components, expands every top-level alias at every use. This covers aliases with or without static parameters (type, `nat`, `int`, `opr`). So no later phase meets an alias in a component. A component's alias declarations are dropped there. An api's are kept as written: importers bind and expand them, and the checker's well-formedness check reads them through the expander (`TypeAliasExpander.expanded`).

The expander refuses:
- a recursive alias ("Recursive type alias: R");
- two overloads that differ only by an alias (as one declaration twice);
- an alias that is not a trait type where only a trait type may stand (an extends, excludes or comprises clause, a bound, a catch clause): "Type alias InExtends stands for (ZZ32, ZZ32), which is not a trait type.";
- an alias that shares its name with another type declaration of its component or api ("Type Twice is already declared.").

The disambiguator runs earlier, and reads an alias in an extends clause through `TypeAliasExpander.instance` to gather inherited methods. The checker's trait table skips an api's alias (`TraitTable.findDeclared`). A `where`-clause alias is handled earlier by the disambiguator (F-?1).

**Conditions:** An alias with a `bool` parameter expands, and the compiled path then stops at the `bool` parameter, as it does without the alias (R-763, R-764).

**Consequence:** Look for alias handling only in `TypeAliasExpander` (and the disambiguator for `where` aliases). The checker and the code generator have none. The checker's normalisation would wrongly read an alias-named trait type as a trait (`TypeAnalyzer.scala:713`), but nothing reaches that.

**Evidence:** Tests `tests/TypeAliasExpansion`, `TypeAliasImported`, `TypeAliasRecursiveRefused`, `TypeAliasOverloadRefused`, `TypeAliasNotTraitRefused`, `TypeAliasDeclaredTwiceRefused`, `TypeAliasApiDeclaredTwiceRefused`. An instrumented copy over the alias programs and the library met no alias in the checker (no test). Detail in four sources.

**Could not resolve:**
- `F-?1`: a placeholder reference that cannot be looked up by number. It is entry 47 of this file. [wording]
- "so no later phase meets an alias in a component", against "an api's [alias declarations are] kept as written, which ... the checker's well-formedness check reads through the expander": I read the claim as limited to components. A reader could take "no later phase meets an alias" as total. [wording, minor]

---

## F-551: the one library spells each number type also as a double-struck alias

**Established:** `FortressLibrary`'s api and component declare double-struck aliases for every number type: `ℤ8`, `ℤ16`, `ℤ32`, `ℤ64`, `ℤ`, `ℕ8`, `ℕ16`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32`, `ℝ64`. The compiler's prelude declares none. Implements P-197.

**Conditions:** One library (walk, and compiled with `FORTRESS_LIBRARY=one`).

**Consequence:** A compiled program that writes a double-struck type needs `FORTRESS_LIBRARY=one`.

**Evidence:** `tests/DoubleStruckNumberAliases`. Detail: `rung-front-type-aliases/REPORT.md`; `rung-library-small-integer-types/REPORT.md`.

**Could not resolve:** Nothing.

---

## F-564: walk's choice at a call reads varargs at their expansion, a tuple parameter as its elements, and plain dotted methods with their receivers

**Established:** Among the declarations that apply to a call without coercion, walk's `OverloadedFunction.moreSpecificDeclaration` compares domains as `atCall` reads them at that call (`:3744-3800`):
- a varargs parameter at its expansion to the call's arguments;
- a single tuple parameter as its elements;
- two non-generic dotted methods as their receiver (the declaring type) beside their parameter type taken as one tuple (`plainDottedMethod`; `MethodOverload.withReceiver`).

Among declarations that apply only by coercion, `coercedMoreSpecific` reads such dotted methods' receivers first. `atCall` is the one reading of a declaration's domain at a call, also used by `coercedMoreSpecific` and `Coercions.moreSpecific`. So `pick(p: (ZZ64, ZZ64))` beside `pick(a: ZZ64, b: Any)` runs the first, as compiled does. `MethodOverload.receiver` and `MethodOverload.dotted` are the single places that read a receiver and test dottedness, for both the choice and the load check (F-435).

A numeral's own coercion reaches a one-pair-parameter declaration element by element, as it reaches a two-parameter one (`belowByNumerals`). That holds only where every element that the pair type does not take as it is is a numeral, or such a tuple (`numeralsAlone`). So a value beside numerals does not convert to reach it.

Examples:
- `f(n)` runs `f(x: ZZ32)` beside `f(xs: Object...)`.
- `f(1, 2)` runs `f(p: (NN32, NN32))` beside `f(a: Any, b: Any)`.
- `wideFirst(z, 1)` for `z: ZZ32` runs `(Any, Any)` beside `(ZZ64, NN32)`.
- `x.m(n, n)` at `x: U` runs `U`'s `m(xs: ZZ32...)` beside the inherited `T.m(x: ZZ32, y: ZZ32)`, whether walk analyses the program or loads it from cache.

Implements P-46's exception for a numeral's own conversion, and P-181 (declaration order decides no call).

**Conditions:** Walk. Limits:
- Generic dotted methods are compared without receivers (R-1271).
- Numerals do not reach a varargs expansion at two or more arguments (R-1509).
- A one-parameter generic beside a varargs declaration still runs at the varargs' calls (R-1505).
- Two numerals do not reach a pair, or two parameters, beside one `Any` parameter (R-1558).
- The compiled checker refuses `x.m(n, n)` above as ambiguous, so the paths disagree there (R-1553).

**Consequence:** Compare a dotted method by (receiver, parameter tuple), not receiver followed by each parameter. Otherwise it cannot be compared with a method of another arity that takes the call's arguments as one tuple, such as `Map.member(x: Key)` at `member(k, 0)` beside `member(x: Key, v: Val)` (`tests/QuickCheckTest.fss`, `QuickCheck.fss:1082`). `methodPairValid` already does this.

**Evidence:** `tests/VarargsExpansionDispatch.fss` (promoted from `XXXVarargsBesidePlainWalk`), `NumeralMostSpecificWalk.fss` (`onePair`, `wideFirst`), `DottedVarargsMethodChoiceWalk.fss`, `QuickCheckTest.fss`, `CoercionTupleOverload.fss`. Detail in three reports.

**Could not resolve:**
- "where each element that the pair type does not take as it is is a numeral or such a tuple": I reconstructed it as "every argument that would need a conversion is a numeral, or a tuple of numerals", but the sentence is hard. [wording]
- `x.m(n, n)` running `U`'s varargs `m` over the inherited two-parameter `T.m`: I infer the receiver comparison (`U` below `T`) decides it before parameter specificity, but the entry does not say so. [wording, minor]

---

## F-569: the specification's saturating operators are declared in the one library, and the prelude spells wrapping and saturating as the specification does

**Established:** The one library declares the saturating operators ⊞, ⊟, ⊡, ⊠ (`BOXPLUS`, `BOXMINUS`, `BOXDOT`, `BOXTIMES`, plus prefix `BOXMINUS`):
- On `ZZ32`, `ZZ64`, `NN32` and `NN64` they saturate at the type's bounds. Each is abstract on `Integral` and bound beside its wrapping sibling by `builtinPrimitive` to its type's saturating helper, the same helper the prelude binds (line references given).
- On the small four they saturate through helpers of their own classes (F-571).
- On `ZZ` each is the plain operation.

The prelude's box spellings saturate and its dot spellings wrap. `BOXTIMES` and `DOTTIMES` replace `BOXCROSS` and `DOTCROSS`, over helpers it already named. The compiled tests of these operators (89 lines in nine programs) were respelled to the meaning each asserts, so each means the same under either library.

The unsigned saturating products decide saturation the way their overflowing siblings decide overflow. `NN64`'s product by 0 is 0 (`simpleUnsignedLongArith.java:150`). `NN32`'s saturates wherever the product leaves 32 bits, including where it reaches 2^63 (`simpleUnsignedIntArith.java:138`, read in the code). This holds on walk, compiled on the one library, and under the prelude. Implements P-73 and P-38. F-32 counts the helper bindings.

**Conditions:** No unary ⊞ or ∔ (R-429). Under walk, an operator that the one library declares at top level, such as `BOXTIMES`, passed as an `opr` argument, finds no matching overload (R-1519).

**Consequence:** Use the box spellings for saturation and the dot spellings for wrapping, on either library. Fix a wrong saturating helper in the helper's Java, which fixes both libraries. Do not pass `BOXTIMES` as an `opr` argument under walk.

**Evidence:** `tests/SaturatingOperatorsWalk.fss` (walk, and step 7 under the one library), `compiler_tests/BoxDotSpellingsRungW`, `library_tests/Integer.test` (prelude). Detail: `rung-library-saturating-operators/REPORT.md` sections 1, 2, 7; its SKEPTIC and JUDGE.

**Could not resolve:**
- "`NN64`'s by 0 is 0": stated as a notable fact, but I cannot tell why it matters. My guess is that the helper would otherwise divide by the operand to detect overflow. [wording, minor]

---

## F-571: the 8- and 16-bit integer types are value objects of `FortressBuiltin`

**Established:** `ZZ8`, `ZZ16`, `NN8` and `NN16` are value objects in `FortressBuiltin`, declared as `NN32` is. Each extends `AnyIntegral` and `Integral` at itself. They exist on walk, and on the compiled path under the one library.

Representation: each value is an `int` within the type's range, sign-extended for `ZZ8`/`ZZ16` and zero-extended for `NN8`/`NN16`. Walk holds it in its `FSmallInteger` classes; the compiled path in payload classes `FZZ8`, `FZZ16`, `FNN8`, `FNN16`.

Operations:
- Each operation is a `builtinPrimitive` binding of a helper in `simpleByteArith`, `simpleShortArith`, `simpleUnsignedByteArith` or `simpleUnsignedShortArith` (over `SmallIntegers`). `=`, `<`, `BITAND`, `BITOR` and `BITXOR` use `ZZ32`'s `simpleIntArith`.
- Results past the range raise `IntegerOverflow`, and wrapping and saturating forms exist beside them.
- Checked getters run among the nine integer types, with `bitsAs…` at each width.
- An out-of-range numeral is refused.

Coercions: each wider integer type, `ZZ` and `QQ` coerces from each narrower small type, 23 coercions. So a call over two of them runs at the narrowest type both coerce into (`ZZ8 + NN8` at `ZZ16`). No coercion goes into `RR32` or `RR64`. `x.asRR64` does that conversion (R-1565, its repair the curator's to decide).

**Conditions:** Not available on them:
- no `narrow`, `widen`, `signed`, `unsigned`, `big` or `partitionL`. Whether to add them is the curator's to decide (P-202);
- no `Vector` from `array1`, `array2` or the vector norm: these give a plain array;
- the prelude declares none of the four.

A numeral left of an integer operator on them, compiled: see F-366 (R-1566).

**Consequence:** Programs can use the small types on walk and compiled under the one library, but not under the prelude. Convert to floats explicitly. Do not expect vectors over them.

**Evidence:** `tests/SmallIntegerTypes.fss` on both paths; the families `IntegerConversionsWalk`, `SaturatingOperatorsWalk`, `WrapOperatorsRungD`, `NumeralDispatchCacheWalk`, `NumberTypeAsValueSmallRefusedWalk`, `NumeralOutOfRangeSmallIntegers`, `NumeralCoercionBodyWalk`. Detail: `rung-library-small-integer-types/REPORT.md` and its SKEPTIC.

**Could not resolve:**
- "each wider integer type ... coerces from each narrower new type, 23 coercions": the width order across signedness is not stated (see F-131), so I cannot list the 23 coercions. [wording]
- "`bitsAs…` at each width": not in the skill. I infer the bit-keeping (low-bits) conversions of P-161. [concept]
- "the vector norm give no `Vector` at them, but a plain array": a norm returns a scalar, so I cannot tell what "the vector norm gives a plain array" means. Perhaps the norm is not declared at them (F-324). [wording]

---

## F-151: `Vector` and `Matrix` bound their element type by `T extends { Number, MultiplicativeRing[\T\] }`

**Established:** In the interpreter's library, `Vector`, `Matrix`, their factories and their operators bound the element type by `T extends { Number, MultiplicativeRing[\T\] }`. `Number` has no arithmetic, so the compiled checker accepts the bodies' arithmetic only through `MultiplicativeRing[\T\]`. `Number` stays in the bound even though it no longer has a `comprises` clause (F-324).

The four juxtapositions of a vector or matrix with a scalar `T` (either order) sit beside the library's juxtapositions with `String`, and the checker finds no error (F-53). No run measures what keeps a scalar `T` apart from `String`.

The vector norm is declared at every number type except the small four, and converts by the element type's own `asRR64` (except at `RR64`). Every number type meets the bound (for the small four, read in the api only: each extends `Integral` at itself, which extends `MultiplicativeRing`). `Number` itself and the numeral types do not. So `Vector[\Number,n\]` is not well-formed, and `array1`/`array2` give a plain array at `Number` (F-229). The checker accepts a call whose argument type is built from the caller's own type parameter under the same bound, such as `squaredNorm(me)` (F-227). The scalar extension has bounds of its own, also with `Number` (F-119).

**Conditions:** Interpreter's (one) library.

**Consequence:** A vector or matrix element type must be a number type that is a ring at itself. `Number` and abstract number traits get plain arrays. A program's own element type must extend both conjuncts (F-510).

**Evidence:** Gated under walk by `tests/ArrayElementAlgebra.fss`. The bound is the default recommended by `reviews/array-fork2-judgement.md` (sections 2.5, 2.9, 3, 4).

**Could not resolve:**
- "The bound is the default that `reviews/array-fork2-judgement.md` recommended": I cannot tell whether this is a curator's decision, a worker's default awaiting the curator, or settled design. [wording]
- "no run measures what now keeps a scalar `T` apart from `String`": I read it as "nothing tested shows why a scalar-`T` juxtaposition and a `String` juxtaposition never both apply". Whether that is a known risk or a harmless gap is not said. [wording]
- "the scalar extension": not defined in the skill. I infer a part of the library that adds scalar–matrix operations (F-119). [concept]

---

## F-229: `array1` and `array2` choose a vector or matrix by a `typecase` over a witness, at eight number types only

**Established:** The library's `array1` and `array2` decide whether to build a `Vector`/`Matrix` by a `typecase` over a witness of their result type. The witness is `__thrower[\X\]`, a never-called function of type `() -> X`, so the `typecase` branches on the type `X`. The branches are `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64`. Each builds the array at that type and returns it through `cast`, "in `additiveIdentity`'s shape". Any other element type, including the small four, `Number` and `AnyIntegral`, gets a plain array. `Array1`/`Array2` are invariant, so a branch matches only its exact type. The specification's "Array Expressions" makes an array of `Number` a vector; that case is contested (R-729). Under walk, a type parameter inferred from a `ZZ32`, `ZZ64` or `RR64` value is that type, so it gets a vector.

The witness is of the result type, not the element type, because a witness of the element type failed when walk's `ZZ32` values were of the native object `Int` (now gone, F-379): `() -> Int` matched the `ZZ32` branch, and the `cast` threw `CastError`.

Earlier probes, outside the library, on both paths (compiled under the prelude), with their own array trait and two stores (one `RR64`-only, one generic):
- Walk ran an uncast `typecase`. The compiled checker refused it (typed as the union of the two stores) and accepted it with the `RR64` branch's result cast.
- Both paths then chose the `RR64` store for `mk[\RR64\](r)` and the generic store for `mk[\ZZ32\](z)`, with static arguments written.
- A plain `RR64` factory beside the generic one, called from generic code, was accepted and dispatched to the plain one by the compiled checker, and refused at load by walk.
- Walk's present load check (F-27) was not run on that pair. By reading, it still refuses it by the Return Type Rule.

This bears on array decision A (P-84; P-85 after the switch-over).

**Conditions:** Interpreter's library. The probes are not gated. They are in history before `84aef6a4f`.

**Consequence:** Only the eight listed types get vectors and matrices. A new number type needs its own branch to get one. Do not use an element-type witness. A plain `RR64` factory beside a generic one is refused by walk.

**Evidence:** Gated under walk by `tests/ArrayFactoryNumberTypes`, `ArrayFactoryAbstractNumber`, `ArrayInferredElementVectorWalk`. Detail: `rung-library-factories/REPORT.md` sections 1, 3, 4; `reviews/array-design-ways.md` sections 0 and 3.

**Could not resolve:**
- "in `additiveIdentity`'s shape": a pattern named by another function. I cannot tell what shape is meant. [wording]
- "a store is the object that holds an array's elements": defined in the entry. "Array decision A" is not described, only cited (P-84). Points away. [concept]
- "a type parameter inferred from a `ZZ32`, `ZZ64` or `RR64` value is that type": why only these three are named, and what happens for `NN32`, `QQ` and the rest, is not said. [wording]

---

## F-264: eighteen `Vector`/`Matrix` operators, three factory branches, and the column/row sub-arrays get their declared type through `cast`

**Established:** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` otherwise. In the interpreter's library it gives the declared type to:
- 18 operators: `Vector`'s `+`, binary and unary `-`, `scale`, `pmul`; the same five of `Matrix`; and the scalar extension's eight `+`, `-`, `MIN`, `MAX` between a `Matrix` and a scalar (F-119). Each builds its result with the inherited `map` or `ivmap` (typed `Array1`/`Array2`), so through `replica`;
- the branches of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for arrays based at 0;
- the sub-arrays of `a[:, j]` and `a[i, :]`. A range subscript gives an unsized `Array`, and the cast gives it the sized `Array2` that `Col`/`Row`'s field takes.

Seven bodies need no cast, because `Vector` and `Matrix` redeclare `fill` and `tabulate` at their own type (F-158): `vector(v)`, `tabulatedVector`, `matrix(v)`, `Matrix`'s `rmul` and `lmul`, and `Vector`'s `+`/`-` with a number (`FortressLibrary.fss:2958-2959`). So the compiled checker accepts all these bodies (distance stage).

**Conditions:** Under walk, the first ten operators' casts hold at the eight number types at which `array1`/`array2` build a vector (F-229). A `Vector` whose `replica` gives a non-`Vector`, or a `Matrix` whose `replica` gives a non-`Matrix`, raises `CastError` at those ten operators. This was observed in the rung's review, and no test asserts it. A `Matrix` at a program's own number type raises `CastError` at each operator that casts to `Matrix` (R-1356).

**Consequence:** These casts can fail at run time for element types outside the eight. A new array kind must make `replica` return its own kind.

**Evidence:** `tests/VectorMatrixCastsWalk.fss`, `tests/VectorOwnNumberScalarWalk.fss`, `one_library_tests/OneLibraryVectorOwnNumberScalar`; the distance stage. Detail: `rung-array-sites/REPORT.md` sections 1 and 5; its SKEPTIC section 3.

**Could not resolve:**
- Whether the scalar extension's eight casts hold at the eight number types under walk is not said. Only "the first ten" are claimed. [wording, minor]
- "`replica`, the method that makes an array of the same layout": defined in the entry. No other gap.

---

## F-379: the one library and walk declare `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` each as one value object

**Established:** The one library declares `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` each as one value object, and walk uses them. Walk builds their native values from the glue classes of the same names (such as `interpreter/glue/prim/ZZ32.java`), found through `NATIVE_NUMBER_OBJECTS` in `BuildEnvironments.java`. No `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong` is declared in the library or used by walk's Java. A `typecase` arm naming one of them is refused on both paths ("Int is undefined.", F-382). So `asif` at one of the five is the identity, and `object Mine extends ZZ32` is refused ("Attempt to extend object type ZZ32").

With `NN32`, `RR32` and the small four also value objects (F-571), eleven of the twelve number types are objects; `QQ` is the trait. The prelude's seven are value objects too (F-388). Implements P-178's one-library half.

**Conditions:** One library and walk.

**Consequence:** Do not extend a number type, and do not use the old native names (`Int` and the rest).

**Evidence:** `tests/NumberTypesAreObjectsWalk.fss`, `tests/NumberTypeExtendRefusedWalk.fss`. Detail: `rung-number-objects/REPORT.md`; `plan-31/probes/number-object-merge.md`.

**Could not resolve:**
- The title names five types, while the body says eleven are objects. I cannot tell why these five are singled out. My guess is that they are the ones walk builds from glue classes through `NATIVE_NUMBER_OBJECTS`, but the entry does not say so. [wording]
- "a program's object below one is refused at load": the example error "Attempt to extend object type ZZ32" does not say which phase gives it. "At load" suggests walk, but the refusal is stated "on both paths" only for the `typecase` arm. [wording, minor]

---

## F-510: array factories and a program's own value object as element type

**Established:** The plain array factories `array`, `array1` and `array2` accept a program's own value object, with no trait declared, as element type. `array1` and `array2` then give a plain array (F-229). The sized `vector` and `matrix` accept it on the compiled path only if it extends both `Number` and `MultiplicativeRing[\T\]`.

The compiled checker's messages:
- At a `vector`/`matrix` call, it names only the first conjunct that the type fails, `Number` first: "The static argument CC64 does not satisfy the corresponding bound Number.".
- At a written type such as `Vector[\CC64,4\]` it names each failing conjunct.

With both extended, the type must declare `getter one()`, `opr TIMES(self, other: T)`, `opr ^(self, other: AnyIntegral)` and `opr +` (`FortressLibrary.fsi:284-288`, `:272`); `zero` and both `-` have defaults. A missing `^` is refused on both paths (walk: "Object CC64 does not define an abstract method declared in type MultiplicativeRing"; compiled: "The inherited abstract method ^(...) from the trait MultiplicativeRing[\CC64\]").

`AnyIntegral` declares no `<=` and no `-` (`:476-478`). So the compiled checker refuses a `^` whose body compares or subtracts on the exponent ("Could not check call to operator <="), which walk runs. A `typecase` on the exponent passes, as `QQ`'s `^` does (`FortressLibrary.fss:710-713`).

**Conditions:** Walk checks neither conjunct at these factories (R-1467, R-53). Once built, a `Vector` and a `Matrix` at such a type can be constructed, written and read on both paths, but `Vector`'s `+` raises `CastError` on both (R-1356).

**Consequence:** To use a program's own type in `vector`/`matrix` compiled, extend both traits, declare the four members, and write `^` with a `typecase` on the exponent. Expect `Vector`'s `+` to fail until R-1356 is fixed.

**Evidence:** Runs at `13e683a145` of `explorations/cc64-stress/probes/*.fss`: each short-of-bound type's compile exits 255 with the quoted messages, and `VectorNumberRing.fss` compiles with exit 0. Detail: `cc64-stress/REPORT.md` section 2.

**Could not resolve:**
- `CC64`: the example type is not introduced. I infer a program's own complex-number value object from the probes. [wording, minor]
- No gated test is named. The evidence is probe runs only. That is clear, but a worker may wonder whether anything guards it. [wording, minor]

---

## F-168: the specification's number chapters describe the flat library

**Established:** The specification's number chapters (`Specification/basic-lib/numbers.tex`, `basic-integers.tex`) describe the flat library:
- They name eight number types, siblings under `Number`, and not `ZZ8`, `ZZ16`, `NN8` or `NN16` ("each of the eight number types"; "The five integer types").
- Types convert by the library's coercions (P-74). Every other conversion is explicit, such as `x.asRR64`.
- The sign-refined types (such as positive ℚ) are gone. A program tests a value's sign at run time (P-80).
- ℚ holds +∞, −∞ and 0/0, and claims neither a field nor a total order. `QQ` extends `StandardPartialOrder`, `StandardMinMax`, `AdditiveGroup` and `MultiplicativeRing`, whose laws hold for the finite rationals.
- The advanced chapter on rational quantities stays word for word under a callout marking it superseded.
- F-172 gives the integer rules.

**Conditions:** Specification text as it stands.

**Consequence:** Cite the basic number chapters for the number design, not the superseded advanced chapter. The specification does not yet describe the small four, so they are a gap between text and library.

**Evidence:** Read in the specification files named. Detail: `rung-spec-numbers/decision-record.md` section 3; the "Rational Numbers" section; the callout at the head of `numbers-advanced.tex`; `rung-library-small-integer-types/REPORT.md` section 11.

**Could not resolve:**
- The entry records that the specification omits the small four ("sentences ... made false"), but does not say whether a worker should add them to the specification, or whether that is the curator's call. [wording]
- "The sign-refined types ... are gone": gone from the specification, the library, or both? I read both. [wording, minor]

---

## F-172: the specification's integer chapter states the library's integer rules for the 32-bit, 64-bit and unbounded types

**Established:** `Specification/basic-lib/basic-integers.tex` states these rules for the 32-bit, 64-bit and unbounded integer types, and the library follows them:
- **Getters:** `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ` keep the value or throw `IntegerOverflow`.
- **Bit conversions:** `narrow`, `widen`, `signed`, `unsigned` and `big` keep the bits and throw nothing. `narrow` takes a `ZZ64` to `ZZ32`, or an `NN64` to `NN32`, by keeping the low 32 bits, so a value that does not fit wraps. `ZZ` has neither `narrow` nor `widen`.
- **Shifts:** `LSHIFT` and `RSHIFT` work on the five types. On `ZZ` they are `shift`, exact at any count. On fixed sizes, `LSHIFT` drops the shifted-out bits silently.
- **`GCD`/`LCM`:** nonnegative, and `IntegerOverflow` if a fixed size cannot hold the result.
- **Negative powers:** base 1 and −1 give their exact power, base 0 throws `DivisionByZero`, and any other base throws `IntegerOverflow`.

**Conditions:** The library follows the power rule under walk. The compiled path's own library (the prelude) does not (F-263). The chapter does not name the small four ("The five integer types are these", `:19-20`).

**Consequence:** These are the integer semantics to implement and test against. Do not rely on the power rule when compiling under the prelude.

**Evidence:** Read in the specification: `:39-98` (conversions and shifts), `:562-574` (power), `opr-overview.tex:262-268` (`GCD`, `LCM`). Detail: `rung-spec-integer-rules/decision-record.md` section 2; `rung-library-small-integer-types/REPORT.md` section 11.

**Could not resolve:**
- "`big` keep[s] the bits": `big` presumably converts to `ZZ`. "Keeps the bits" could mean two's-complement reinterpretation (a negative `ZZ32` becomes a negative `ZZ`), or an unsigned reading. [wording]
- "the library follows the same power rule under walk": I cannot tell whether the one library compiled with `FORTRESS_LIBRARY=one` follows it too. Only "the compiled path's own library" is said not to. [wording]

---

## P-205: a complex rung is briefed from a concrete design, prototyped by probes, never from a vague aim

**Decided:** Complex work must not be handed to a worker as an open aim. Before a complex rung enters a batch, probes have prototyped its design, its data is decided, and both are written in a design document (like those in `representation-design/`). The rung's brief carries that design. No brief leaves a worker to invent the design while pursuing an aim such as "make the program faster". "Complex" means work that cannot be delegated as it stands because it needs probes. Other work does not need probes, so not every rung waits on one.

**Applies:** To the planning of each batch and to each rung's brief, so mainly to whoever plans batches and writes briefs. Simple work is exempt.

**Requires:** The planner must prototype by probes, and decide the data, before a complex rung is scheduled, and must put the design in its brief. A brief must not be written as a vague aim.

**Unfinished:** Nothing to build. It is a process rule.

**Could not resolve:**
- "rung" and "batch": not defined in the skill. I infer a worker's unit of work and a run of workers. [concept]
- "its data is decided": two readings. The data representation (layouts, types), or the measurement or input data of the work. [wording]
- The test for "complex" is circular: complex work "needs probes, and other work does not". I cannot tell who judges that a rung needs probes, or by what sign. [wording]
- What a worker should do if its brief is a vague aim (report it, switch to exploring, refuse?) is not said. [wording]

---

## P-206: measurements are made robust by design, not by a quiet machine or long runs

**Decided:** A speed measurement must get its robustness from how the measuring is designed: separating signal from noise. That works even on a contested machine, such as this container, where other agents run alongside. Requiring an idle machine, or running long so that noise averages out, is folklore and wrong.

**Applies:** Every timing of speed that the work makes or designs: rung timings, the microGPT check under walk (P-30), the checker's timing (P-148), and the benchmark suite.

**Requires:** No measurement method may ask for an idle machine, or rely on long runs to average noise away. Its design must make it robust.

**Unfinished:** The entry names no method of design. Whatever design meets this (for any of the four timings listed) is still to be chosen or built.

**Could not resolve:**
- "as his benchmarking of Swift showed": "his" has no antecedent in the entry. Presumably the curator, but the entry never names him. [wording]
- "A design that separates the signal from the noise": what design is meant (interleaved A/B runs, minimum-of-many, relative measurement against a reference in the same run…) is not said. A worker must design it without guidance. [wording]
- Whether an existing timing (P-30's check, P-148's) already meets this, or must be redesigned, is not said. [wording]

---

## P-44: `AnyIntegral` stays closed by its `comprises` clause, read as the team's 2012 texts read it

**Decided:** The library's `AnyIntegral` stays closed. Its `comprises` clause lists the nine integer types (`ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `ZZ8`, `ZZ16`, `NN8`, `NN16`). `Integral[\I\]` extends `AnyIntegral` but is not listed. The compiled checker accepts such a generic trait below a closed trait when every type it knows below that trait is listed. A comment in the team's `NOT YET` form stays beside the clause: `comprises Integral[\I\] where [\I\]`, recording a clause the team could not write yet. The clause's text and walk stay as they are. Why: the team's 2012 texts (Luchangco's Types chapter, Welterweight) are its later word (P-25), and by them the clause is right as written.

**Applies:** To `AnyIntegral`'s `comprises` clause and to how the compiled checker reads it. The `where` form is built (P-151), but neither path takes the commented clause yet, because the front end of both paths refuses it on a trait that declares a coercion (R-831).

**Requires:** Do not change the clause's text or walk's handling. Keep the `NOT YET` comment. The checker reads the clause the 2012 way.

**Unfinished:**
- R-831: the front end refusing the `where`-form `comprises` on a trait with a coercion.
- The hole R-487: a program's own subtype of `Integral` declared in another component is accepted although no listed type is above it. Every way of closing `AnyIntegral` shares this hole, except the team's 2008 way (a `comprises` on `Integral[\I\]` itself). This decision does not close it.

**Could not resolve:**
- "Welterweight": not in the skill. I take it to be one of the team's 2012 papers or calculi. [concept]
- "this decision does not close it": two readings. The hole stays open by decision (do not close it), or it is merely not addressed here (a worker may propose a fix). [wording]
- "every type that the checker knows below it is listed": "it" is the generic trait `Integral[\I\]`, I think, not `AnyIntegral`. [wording, minor]

---

## P-47: each integer type declares its own `MIN`, `MAX` and `MINMAX`

**Decided:** Each of the nine integer types declares its own `MIN`, `MAX` and `MINMAX` (`a MINMAX b` is the pair `(a MIN b, a MAX b)`). It does not rely on those it inherits through `Integral` from `StandardTotalOrder`, `StandardMin`, `StandardMax` and `StandardMinMax`. The inherited `MAX` that a `ZZ64` gets types `self` as the order trait, so neither it nor `QQ`'s `MAX` is more specific. Under walk, `b MAX 1` for a `ZZ64` `b` would then stop with "Ambiguous coercion". With their own declarations, these operators answer at the type their arguments promote to (P-74), as `b + 1` does. Why: it is the library's own device. `QQ`, `RR64` and the prelude declare all three, and the specification's `ZZ` declares its own `MIN` and `MAX`.

**Applies:** The nine integer types listed in `AnyIntegral`.

**Requires:** Each integer type, including any new one, must declare `MIN`, `MAX` and `MINMAX` itself.

**Unfinished:** Not stated. Whether the small four already declare them is not said here.

**Could not resolve:**
- "types `self` as the order trait": I read it as "the inherited `MAX`'s `self` parameter has the order trait's type (such as `StandardMax[\ZZ64\]`) rather than `ZZ64`", so the overload ordering against `QQ`'s fails. Reasonable, but not stated plainly. [wording, minor]
- Whether the decision is fully built is not stated. [wording]

---

## P-76: an integer numeral has the Working Draft's type `NaturalNumeral`

**Decided:** An integer numeral has type `NaturalNumeral` (from the Working Draft of February 2011). Each of the twelve number types converts from it: exactly into the nine integer types and `QQ`, and with one rounding into `RR64` and `RR32`. Where nothing fixes a type, the numeral becomes a `ZZ32`, or a `ZZ64` or `ZZ` if its value does not fit (P-173). `NaturalNumeral` (P-174) replaces `IntLiteral`, the name that both the prelude and the interpreter's library used. `IntLiteral`'s own arithmetic goes, because an expression of numerals alone folds before the checker (P-173). Walk, until it runs the checker (P-12), converts an integer numeral from its exact value at each place that fixes a type, and elsewhere evaluates it at its default, which walk already gives by its value (F-341).

**Applies:** Every integer numeral, on both paths and in both libraries (the prelude included, by the `IntLiteral` replacement).

**Requires:** Use `NaturalNumeral`, not `IntLiteral`. A conversion into the integer types and `QQ` is exact, and into the floats rounds once. Give `NaturalNumeral` no arithmetic.

**Unfinished:** Walk running the checker (P-12). Whether `IntLiteral` and its arithmetic are already removed everywhere is not stated.

**Could not resolve:**
- "Walk, before it runs the checker (P-12)": two readings. "Until the time when walk runs the checker" (the period before the switch-over), or "in a phase before the checker phase". The `SKILL.md` phase list says walk switches the checker off until the switch-over, so I take the first reading, but the wording allows both. [wording]
- Whether the replacement of `IntLiteral` is done or still to do. [wording]

---

## P-173: a numeral converts where it stands

**Decided:** A numeral converts where it stands.
- **At a place that fixes a type:** it converts at compile time from its exact value into that type. A place fixes a type when its declared type has a coercion from the numeral type, as the number types and possibly a program's own type have. The conversion is exact or rounds once. A numeral outside the type's range is refused statically.
- **Where nothing fixes a type** (`Any`, `Object`, `Number`, an unbounded type parameter, no declared type): it takes the machine default. An integer becomes `ZZ32`, or `ZZ64`/`ZZ` if it does not fit. A numeral with a radix point becomes `RR64`.

Specific rules:
- An array literal at a place with a declared array type stands at that type's element type: `g: RR64[3] = [0 1 3]` holds 0.0, 1.0 and 3.0.
- The default applies to a numeral, which is a literal after the fold, never to an expression of a numeral type.
- A `nat` parameter used as a value is a `ZZ32` where it is a size (P-40). Where it is one of a numeral type's four numbers, it converts where it stands, and is a `ZZ` where nothing fixes a type (P-174).
- A type parameter fixed by several numerals, and by nothing else, takes the narrowest default that holds every value, or `RR64` if any has a radix point. A float numeral whose conversions into `QQ` and `RR64` tie reads `RR64`.
- An expression of numerals alone folds exactly before the checker into a signed constant, defaulting as an integer, a `QQ` for a quotient, or an `RR64` with a radix point. So `x = 7/2` is a `QQ`, `1/2 = 0.5` is true, and `-2147483648` is a `ZZ32`.
- The parameter types of the declaration a call runs are places that fix a type. A numeral argument goes to the most specific declaration that takes it, by its own conversion if need be, with its default as the last resort. Examples: `u = 0` is true for `u: NN32 = 0`; `gg(5, w)` runs the `(ZZ32, T)` declaration (P-49). P-46 gives the rule.
- Walk converts at the same places, from the exact value, before it runs the checker (P-12).

Why: it completes the Working Draft's design, where numerals have their own types so that a library decides by coercions how they meet other types (P-174). It bends P-26 in two places: the numeral types' names and static parameters, which are the Draft's (P-174), and the places that fix no type, where the prelude kept the numeral's own type. The curator takes the bend by his right to finish the specification. He declined exact defaults (`ZZ` and `QQ`; the 2012 restart gives `NN` and `QQ`), because microGPT's untyped hyperparameters would then be rationals and every untyped index would need `asZZ32`.

**Applies:** Every numeral on both paths, at every place. Appendix I must record the Draft's text this contradicts: numerals "not directly converted" and "polymorphic" (`literals.tex:132-141`), and a `nat` parameter usable wherever an `NN32` variable is (`trait-parameters.tex:84-86`).

**Requires:**
- Implement conversion at typed places from the exact value, the fold of numeral-only expressions, the default rules above, and static refusal out of range.
- Do not make the defaults exact (`ZZ`/`QQ`).
- Record the contradicted Draft text in Appendix I.

**Unfinished:** Where walk departs (R-1016), and where both paths do (R-1017). Walk running the checker (P-12).

**Could not resolve:**
- "where it is one of a numeral type's four numbers": I cannot tell which four numbers. `library.md` shows `NaturalNumeral[\n, r, v\]` (three parameters) and a radix-point form with four. I guess the static parameters of a numeral type, but cannot settle which. [concept]
- "It bends P-26": P-26's content is not given. Points away. [wording, minor]
- "the 2012 restart" and `literals.tick:25`: not in the skill. [concept, minor]
- "What it keeps and changes in form: the judgement's section 3, but for the numeral types' form, which P-174 holds": I could not parse what is kept and what is changed. [wording]
- "and the places that fix no type, where the compiler's prelude, the team's later word, keeps the numeral's own type": I read it as "at untyped places the prelude kept the numeral's own type, and this decision instead gives the machine default". The sentence order makes that hard to see. [wording]

---

## P-202: the goal for integer conversions: each at every width with one meaning, all through the binary words

**Decided:** The goal is that each integer conversion either exists at every width of the integer family with the same meaning, or exists at none, and that every integer type converts through "the binary words". It is a goal that the design aims at, not a rule that today's state must meet. Until the binary words are built in full and every integer type converts through them (P-201), the state is transitory. A width that lacks a conversion another width has holds back no rung and is not raised as a breach. Why: the integer types should behave consistently across widths now that the family reaches down to 8 and 16 bits. Before the number types were made flat (P-43), the narrowing and widening forms ran through the whole numeric family.

**Applies:** Each conversion between integer types, from the 8- and 16-bit types (P-196) to `ZZ`: the checked getters, the low-bits forms (P-161) and the coercions between widths (P-74).

**Requires:**
- Any design of a conversion, or of the binary words' link to the integers, gives the conversion the same meaning at every width, and leads toward conversion through the binary words.
- A missing conversion at some width is not treated as a defect to raise.

**Unfinished:** The binary words in full (P-201); conversions through them for every integer type; the conversions missing on the small types (F-571: `narrow`, `widen`, `signed`, `unsigned`, `big`, `partitionL`).

**Could not resolve:**
- "the binary words": not defined in the skill or the entry. I infer fixed-width bit-vector types (a layering "from the bits up", P-201), but I cannot tell what they are, whether any exist yet, or what "converts through" them means: an implementation path, or a type-level route. [concept]
- "holds back no rung": "rung" is not defined (see the header). [concept, minor]

---

## P-203: tests of one kind live as a family of cases in one file

**Decided:** Tests of one kind live together as a family of cases in one file. A new case goes into the file where similar tests already live. Each case is written once. A file with a poor name is renamed to name its family.

**Applies:** To each test that the work adds to the suites.

**Requires:**
- Before writing a test, find where tests of the same kind live and add the new cases to that file.
- Make a new file only for a kind that no file holds.
- Do not duplicate a case a file already holds.
- Rename a file whose name does not say its family.

**Unfinished:** Nothing stated. Whether existing scattered tests are to be merged is not said.

**Could not resolve:**
- "of one kind" / "family": what makes two tests the same kind (same feature, same path, same defect row, same type family?) is left to judgement. Many entries in this file name one test file per type, such as `tests/<type>DivisionByZeroWalk.fss` for each of five types. I cannot tell whether that pattern breaks the rule, and whether it is to be merged. [wording]
- The rule meets harness mechanics that the entry does not address. (a) An `XXX` expected failure is a whole file (`tests-writing.md`), so a failing case cannot join a passing family file without turning it red. Does a known defect's case get its own `XXX` file? (b) A `load_exception_contains` refusal is per file, so one file can hold one refusal at load. (c) Renaming a file of `ProjectFortress/tests/` changes step 7's list (`suite-compiled.tsv`), and ledger rows that name the file. [wording]

---

## F-?1: an alias declared in a `where` clause

**Established:** An alias declared in the `where` clause of a trait, object, function or method is bound by the disambiguator as a type name (`compiler/disambiguator/LocalTypeAliasEnv.java`; `TypeDisambiguator.extendWhereAliases`), with the scope of a trait's where-clause type variables. It is expanded throughout its declaration, except in a trait's or object's static parameters, extends clause and excludes clause, and dropped from the clause. So `same[\T\](x: U): U where { type U = T }` runs on both paths. Named in its own trait's extends clause, the alias is undefined ("H is undefined."), so no where-clause variable enters an extends clause through an alias (`Specification/basic/traits.tex:182`).

**Conditions:**
- A function's where-clause type variable (as distinct from an alias) is not bound at all (R-1238).
- A `where` alias hides a type of its name, as a static parameter does, where the specification refuses the second declaration (R-1592).
- Top-level aliases are in F-549.

**Consequence:** A `where` alias can be used in the declaration's signature and body, but not in its own extends or excludes clause, nor in its static parameters. Its handling is in the disambiguator, not in `TypeAliasExpander`.

**Evidence:** `tests/TypeAliasExpansion`, on both paths. Detail: `rung-front-alias-text-and-where/REPORT.md`.

**Could not resolve:**
- The number `F-?1` is a placeholder, not a permanent number. F-549 cites it, and a worker cannot query it. [wording]
- "A function's where-clause type variable is not bound at all (R-1238)" sits right after the claim that a function's `where` alias works, which reads like a contradiction at first. I take it to mean a declared type variable in a function's `where` clause (`where [\U\]`), not an alias, but the entry does not draw the line. [wording]

---

## F-?2: in a type's body, its dotted methods shadow every other declaration of their name

**Established:** Inside the body of a trait, object or object expression, an unqualified name that the body's dotted methods declare refers to those dotted methods alone. This holds on both paths (name binding's `extendWithMethods`, `ExprDisambiguator.scala:721`; `Specification/basic/declarations.tex`, "Reach and Scope of Declarations"). So the compiled checker refuses a call there that only a top-level function, or another type's functional method, takes, and runs the dotted method where both take it. Walk calls the dotted method alone.

**Conditions:** Not for operator names or qualified references. A functional and a dotted method of one name in one type is F-580.

**Consequence:** Inside a type's body, to call a top-level function that shares a name with one of the type's dotted methods, qualify the reference. An unqualified call reaches only the dotted method.

**Evidence:** `tests/DottedMethodShadowsRefused`, `tests/DottedMethodScopeInheritance`, compiled by step 7 under the one library. Detail: `rung-checker-names-dotted-functional/REPORT.md` sections 1 and 6.

**Could not resolve:**
- The number `F-?2` is a placeholder. F-580 cites it, and a worker cannot query it. [wording]
- "walk calls the dotted method alone": where the compiled checker refuses the call (only the top-level function fits), I cannot tell what walk does: fail at run time with no matching overload, or refuse earlier. [wording]
- "the body's dotted methods": I cannot tell whether inherited dotted methods count. The test name `DottedMethodScopeInheritance` suggests they do, but the title says "the type's dotted methods" and the body says "the body's". [wording]

---

## Summary, one line per entry

| Entry | Verdict |
|---|---|
| F-24 | Clear in substance; the helper-name round trip through `LibraryNames` is dense; `MOD` by zero is called observed, but only division and remainder tests are named. |
| F-27 | Mostly clear; "an own generic" and "a search that does not settle" are unclear; conflicts with `interpreter.md` ("Walk checks no other pair of lists of different lengths"). |
| F-357 | Clear; "the loader check" and "the Java baseline" are undefined. |
| F-505 | Mostly clear; "group" and "the grain knob" (and "the knob at 1 gives at most two") are undefined; the `XXX…PathsAgree` test's pass/fail is confusing. |
| F-574 | Blocked on the title: "the pawn" is never defined (inferred to be `NON_OVERLOADED_TAG`); "the instance that a dispatch takes" is unclear. |
| F-298 | Clear except "walk's world" (undefined; two readings) and the status of R-849's "is to be rewritten, or refused". |
| F-312 | Clear; whether compiled `DIV` by zero is established is not said. |
| F-314 | Clear; `partitionL` is unexplained; `CHOOSE` is bound only on `NN64`/`ZZ` while F-316 implies more; path scope unclear. |
| F-376 | Mostly clear; "principal member" is undefined; R-538's limit is not stated in words. |
| F-408 | Order of decision clear; "arrows without a declaration", "the call's head", "self at one position" and the "three narrow cases" of coerced ties do not stand alone. |
| F-483 | Mostly clear; "bridge tie" is undefined; R-1544 reads either as intended behaviour or as a gap. |
| F-553 | Clear; "cast below self's trait where it has self's type" is unclear. |
| F-572 | Clear in effect; the count range for two varargs declarations is very compressed. |
| F-573 | Partly blocked: the narrower-than-specification check is hard to parse; "provider check" is undefined; `opr` parameters and fixity are concepts I lack. |
| F-577 | Clear claim; the evidence line "ms(Dog->(),Animal->())=false" seems not to support it as written. |
| F-580 | Clear on its own, but conflicts with `interpreter.md`'s walk load-check refusal of a functional and a dotted method of one name; `F-?2` is a placeholder; "XXX9c valid" is confusing. |
| F-97 | Clear; "imports neither" has no pair; "MicroGPT's eighteen components" is unclear across the three programs. |
| F-354 | Rules for workers clear; "numeral coercion place", "stamp" and "hidden declaration's bridge" are undefined; the title's run claim was measured at one thread only. |
| F-130 | Clear; it is unclear whether the library or only the test holds the SplitMix/LXM generators. |
| F-131 | Clear; the "wider/narrower" order across signedness is not stated. |
| F-316 | Clear; `CHOOSE` at negative `n` and the compiled path are not stated. |
| F-324 | Clear; `SEQV` is not defined in the skill; `genType` making an `AnyIntegral` is unclear. |
| F-366 | Clear; the walk dispatch-cache choices point away; the binding status of the subtyping order (accepted, not worded as a decision) reads two ways. |
| F-388 | Mostly clear; RTTI is undefined; the scope of "named by its second set" is unclear. |
| F-435 | Mostly clear; "excludes at no position at every instance", "a nested pair" and "share one instance" are unclear. |
| F-547 | Partly blocked: written constructor calls are both intended behaviour and a listed defect (R-1585); "keeps its comparisons ... only where the written call asks it" and "whether it waits" are unclear. |
| F-549 | Clear; cites the placeholder `F-?1`. |
| F-551 | Clear. |
| F-564 | Clear; one compressed clause on numerals-alone. |
| F-569 | Clear. |
| F-571 | Clear; "narrower" across signedness, `bitsAs…`, and "the vector norm gives ... a plain array" are unclear. |
| F-151 | Clear; the status of "the default that ... recommended" and "the scalar extension" are unclear. |
| F-229 | Clear; "in `additiveIdentity`'s shape" and "array decision A" point away. |
| F-264 | Clear. |
| F-379 | Clear; why the title names five of the eleven object types is not said. |
| F-510 | Clear. |
| F-168 | Clear; whether the specification's omission of the small four is to be fixed is not said. |
| F-172 | Clear; what "`big` keeps the bits" means is unclear. |
| P-205 | Decision clear; "rung", "batch" and "its data is decided" are undefined or ambiguous; the test for "complex" is circular; no step is given for a worker handed a vague brief. |
| P-206 | Decision clear; "his" has no antecedent; no measuring design is named. |
| P-44 | Clear; "Welterweight" is undefined; whether R-487's hole may be closed reads two ways. |
| P-47 | Clear; whether it is fully built is not stated. |
| P-76 | Clear; "before it runs the checker" reads two ways; whether `IntLiteral` is already gone is not said. |
| P-173 | Mostly clear; "a numeral type's four numbers" and "what it keeps and changes in form" are unclear. |
| P-202 | Blocked on "the binary words": undefined, so "converts through the binary words" cannot be read. |
| P-203 | Decision clear; "of one kind" is left to judgement; conflicts with per-file `XXX` and refusal mechanics are not addressed. |
| F-?1 | Clear; the placeholder number; the line between a function's `where` alias and its type variable is unclear. |
| F-?2 | Clear; the placeholder number; walk's behaviour where compiled refuses, and whether inherited methods count, are unclear. |
