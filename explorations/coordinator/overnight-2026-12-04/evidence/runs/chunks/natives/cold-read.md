<!-- Cold read of the natives chunk (clean.txt): what each entry means to a reader who has only CLAUDE.md and the fortress-repo skill (core and references other than revival-changes.md and sources.md). -->

# Cold read: natives chunk

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and in `references/`: `interpreter.md` ("Natives"), `compiler.md` (start to "Traps of the compiled path"), `library.md` (start to "Editing"), `records.md` (start to "Writing to the record"). Nothing else.

Words used across the chunk that the skill does not define (each counted once here, and cited by entry below):

- **"the selection"**, "under the selection", "the one library's selection", "its selection" (F-301, F-293, F-183, F-332, F-336). The skill never uses the word. I read it as `FORTRESS_LIBRARY=one` (SKILL.md, "The phases"; `compiler.md`, "The compiler's prelude"). This is a guess from context, so the wording is unclear.
- **"walk's world"**, "walk-world table" (F-298, F-322, F-332, F-333). Not defined. From `compiler.md`, "Natives", I read it as the checker's mode where it checks against the one library (the count and distance stages), where it reads Java types as the one library's types. Two readings: it covers only the count and distance stages, or also `fortress compile` with `FORTRESS_LIBRARY=one`. The wording is unclear.
- **"rung"**, "climb batch 27", "climb batch 31b's rung O", "the integers rung", "the rung's judge" (F-32, F-306, F-332, unnumbered entry 2). This is project-history jargon that the skill never defines. It does not block the meaning of any present-tense claim.
- **"guard"** (F-311, F-327, F-308, unnumbered entry 2). I read it as "test", and it does not block anything.
- **"bare"** binding or helper (F-310, F-323, F-327). I read it as a declaration whose whole body is `builtinPrimitive("…")`, with no Fortress code around it. This is inferred, and the wording is unclear.
- **"live"** binding (F-32). It is defined only by the count rule given in F-32 itself, so it is usable.
- **Two entries have no number** (lines 29 and 31). They cannot be cited, and F-308 has to point to one of them by description ("the entry of these types' bindings").

Conflicts with the skill (each reported under its entry):

- F-106 says the wrapper generator skips private methods. `compiler.md`, "Natives", says it "wraps every method of a class that it is given, the private methods too" and tells workers to give private methods mappable signatures.
- F-311 and F-323 name the conversion getter `asRR64` (P-165). `library.md`, "The curator's decisions on the library", says `ZZ64` converts into `RR64` "only explicitly, by `asFloat`".
- `interpreter.md`, "Natives", says "F-299 counts both kinds" of binding. In this chunk the count is in F-32, not F-299.

---

## F-24 Under walk, a native can raise a Fortress exception that a Fortress `catch` sees.

- **Established:** Under walk, a native raises a catchable Fortress exception by throwing a `FortressError` that wraps the exception object, as the glue class `ZZ32` does for `IntegerOverflow`. A helper raises by passing a simple name such as `DivisionByZero` to `Utility.makeFortressException`. `LibraryNames` turns that name into a class name, and walk reads the simple name back out of the class name and raises the interpreter library's object of that name. So division by zero on the five integer types raises a catchable `DivisionByZero` under walk. Any other Java exception thrown by a native becomes a `ProgramError`, which no `catch` can catch.
- **Conditions:** Under walk only. The helper case works only for names that the interpreter's library declares (per `interpreter.md`, as objects).
- **Consequence:** To raise a catchable exception from a helper, raise it by simple name. Any other Java exception ends the run.
- **Evidence:** The `overflows(...)` assertions in `tests/IntSemanticsRungI.fss`; `tests/NativeHelperRaiseWalk.fss`; per type, `tests/<type>DivisionByZeroWalk.fss` and `tests/<type>RemainderByZeroWalk.fss`. Detail in `rung-int-semantics-walk/REPORT.md` section 4.1.
- **Could not resolve:** Nothing that blocks. "the class path's `LibraryNames`" only makes sense with `interpreter.md`, "Natives", which explains it.

## F-301 On the compiled path a native helper is called through a generated wrapper over the box classes.

- **Established:** A `builtinPrimitive("pkg.Class.method")` binding and a written `import java` call compile to the same bytecode. Both are an `invokestatic` into a generated wrapper class `native.pkg.Class`, cached in `nativewrapper_cache/`. The wrapper unboxes each argument with `getValue`, calls the helper, and boxes the result with `make`, which builds a new box each time through a method handle to the value object's `make`. Once the code is hot, C2 inlines the whole chain, and escape analysis removes the temporary boxes. One box remains per assignment to a mutable variable per iteration: 16 bytes for a `ZZ32` and 24 for an `RR64`. The one library and the prelude allocate the same.
- **Conditions:** This was observed once, on one small program, on a loaded shared machine, with no timing. It was observed before the number types became value objects, and it has not been observed since. No test checks it.
- **Consequence:** A helper call costs nothing of its own once the code is hot, but each mutable assignment keeps one box. A worker should not rely on this without measuring again under the current value-object library. The entry does not say whether it still holds.
- **Evidence:** `perf-probes/helper-calls/HelperCalls.fss`, with `javap`, C2's inlining log and JFR allocation bytes. Detail in `perf-probes/helper-calls/REPORT.md` sections 2 to 5.
- **Could not resolve:**
  - "under the selection": see the top of this report (unclear wording).
  - "Once the loop is hot": no loop has been named before this point. I read it as the program's hot loop (unclear wording).
  - "an `invokestatic` of `native.pkg.Class.method`, a class that…": the antecedent of "a class" is a method name. I read the class as `native.pkg.Class` (unclear wording).
  - The title states this as a present fact, while the evidence predates the value-object change. Whether the fact still holds is left open.

## F-395 Walk registers a native singleton's constructor with its values' class as it binds the singleton, so no line of a library names a native object as a value for walk.

- **Established:** When walk binds each native singleton object, it registers that object's constructor against the Java class of its values. The objects are `FlatString`, `Boolean`, `Char`, `NN32` and `RR32` (from a native component) and `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` (native number objects of `FortressLibrary`). It does this in the first pass over the component, after the run resets native constructors and before any top-level variable is initialised. So a value created before anyone names the object, such as a string answered by a native, already has the right type. The library therefore needs no line such as `ignore(FlatString)` to force registration. `ReflectCollection()` and `ReflectMethod()` are different: they register only when called, so `Library/Reflect.fss` calls them in the top-level variables `emptyCollection` and `placeholderMethod`.
- **Conditions:** Under walk only. The listed objects only. The Reflect constructor objects are the exception.
- **Consequence:** Do not add a line that names a native object as a value to force registration. On the compiled path, such a line would hit the refusal R-1082.
- **Evidence:** `tests/NativeStringsReadyAtLoadWalk.fss`. Detail in `rung-flatstring-name/REPORT.md`, "1. What changed and why".
- **Could not resolve:**
  - "native component" is a language or library concept that the skill does not explain. I cannot tell what makes a component native, or which component holds `FlatString`, `Boolean`, `Char`, `NN32` and `RR32`.
  - "registers … constructor with its values' class": I infer the effect (values get their Fortress type) but not the mechanism (unclear wording).
  - "the compiled path's refusal of a number type named as a value (R-1082) has no site there": `FlatString` is not a number type. Either R-1082 covers more than number types, or the sentence is loose (unclear wording).
  - In the title, "no line … names" reads as a description of the library, but it is meant as "no line needs to name" (two readings).

## F-32 Each live native binding of the one library names either a static helper of `nativeHelpers/`, which both paths call, or a glue class of walk, which the compiled path cannot use.

- **Established:** The one library has 401 live `builtinPrimitive` bindings. 373 name helpers that both paths call. The other 28 name walk's glue classes, all in `Reflect`, which microGPT does not use. `println` goes through `stdOut` and `fileOps` helpers; `nanoTime` and `System`'s `args` name helpers. A historical breakdown follows. At commit `a1f8c4b8b` there were 449 live bindings:
  - 59 had an existing helper, 23 of them under a name that the prelude gives another helper, such as the 12 wrapping operators;
  - 36 were methods of native I/O objects;
  - 42 had no compiled analogue (`NativeArray` 7, `Thread` 4, `abort` and `printTaskTrace`, `getProgramArgsPrim`, and `Reflect` 28);
  - 29 belonged to `IntLiteral`, which has since left the library.
- **Conditions:** The count method: strings in `Library/` and `ProjectFortress/LibraryBuiltin/`, without the compiler's files, without `AnyType`, without one string inside a comment, and with `natLineSeparator`'s string read from its next line. This is the count at climb batch 31b's rung O.
- **Consequence:** Only `Reflect`'s 28 glue bindings stand between the one library and a library whose every native the compiled path can call, and they are off microGPT's path. The entry does not say whether moving them is still to do.
- **Evidence:** Detail in `rung-number-objects/REPORT.md` for 373 of 401, `climb-batch-28/RECORD.md`, `perf-probes/prelude/natives-shape.md` section 2, and `CLIMB-BATCH-23.md` section 4. No test is named, so this is a count read in the tree.
- **Could not resolve:**
  - "59 had an existing helper that no binding named under that name and signature, 23 of them under a name that the compiler's prelude gives another helper" can be read two ways: the prelude binds the same helper under a different Fortress name (as R-348's wrapping operators suggest), or the name is taken by a different helper (unclear wording).
  - The historical breakdown does not add up to 449 (59 + 36 + 42 + 29 = 166), and 449 minus `IntLiteral`'s 29 and `getProgramArgsPrim` is 419, not 401. The entry does not account for the rest. The historical half has no stated consequence for present work.
  - "climb batch 31b's rung O": project jargon.
  - "`System`'s `args`, which `System` builds as it loads (F-337)": F-337 in this chunk is about `programArgs` reading `MainWrapper.cachedArgs`, not about `System` building `args`. The pointer seems off.

## F-293 `CompilerSystem` is a fourth file of the compiler's library, outside its prelude, and compiled tests import it by name.

- **Established:** `Library/CompilerSystem.fsi` and `.fss` are the compiled path's own `System` api (`args`, `getProperty`), built on `systemOps` helpers. No program imports it by default; the defaults are the prelude's three files and `AnyType`, or the one library's files under the selection. 27 programs in `compiler_tests/` and one in `other_compiler_tests/` import it explicitly. P-37 names only the prelude's three files.
- **Conditions:** Until the switch-over.
- **Consequence:** None is stated. The implication seems to be that P-37's deletion of the prelude at the switch-over does not cover `CompilerSystem`, and that 28 tests depend on it.
- **Evidence:** Read in the tree. Detail in `reviews/phase3-exit/zero-audit.md`, "A.2 Scope".
- **Could not resolve:**
  - What a worker must conclude: is `CompilerSystem` deleted at the switch-over, kept, or undecided? The last sentence ("P-37 … names only the prelude's three files") hints at a gap but does not state it (unclear wording, missing consequence).
  - "its selection": see the top of this report.

## F-298 A `builtinPrimitive` body whose string names a static helper of `nativeHelpers/` compiles on the compiled path as a call of that helper.

- **Established:** This implements P-58.
  - In every run except walk's, the count and distance stages included, the parser rewrites a `builtinPrimitive` body that names a public static helper. The rewritten body is a call through a synthetic `import java`, with `self` first, so the checker checks the declaration against the helper's Java signature.
  - In walk's world, the checker reads the Java types as the one library's types (`int` as `ZZ32`).
  - A string under `nativeHelpers` that names no public static method is a static error.
  - Every other body stays a `builtinPrimitive` call. In walk's world it is typed at the declared result type, and a compile refuses it. The cases are a string outside the package (the glue classes), a local function or an object expression's method (R-865), and a component that imports a grammar (R-884).
  - A varargs declaration is refused too; whether it should be rewritten is open (R-849).
  - Rewriting happens only after a compile in the same JVM (R-882). A component that names a helper is parsed four times for one compile (R-883).
- **Conditions:** The listed exceptions.
- **Consequence:** To bind a native that the compiled path runs, name a public static helper from a top-level declaration or a trait or object member. Do not use a local function, an object expression, a component that imports a grammar, or a varargs parameter. Test with `compile`.
- **Evidence:** `compiler_tests/NativeHelperBindingCompiled` and the four `XXX` tests; `NamingCzarJUTest.testForeignOneLibrary`. Detail in `rung-natives-compiled/REPORT.md`.
- **Could not resolve:**
  - "walk's world": see the top of this report.
  - "The rewrite runs only after a compile in the same JVM (R-882)" contradicts, read literally, "At the parse, in every run but walk's". It suggests that the first compile does not rewrite. `compiler.md`, "Natives", explains that a JVM which has made the compiled path's repository rewrites, and that only `parse` and `api` depend on an earlier compile. The entry alone reads two ways (unclear wording).
  - "It builds P-58": I read "builds" as "implements". This is a project idiom, used again in F-299 and F-314.

## F-303 The object `RR64`'s native bindings and the top-level `fromRawBits` name helpers of `simpleDoubleArith`.

- **Established:** `RR64`'s 61 bindings and top-level `fromRawBits` name `simpleDoubleArith` helpers. Walk carries `RR64` in a Java `double`, so these bindings load under walk. Under walk they give the same values as the old glue classes.
- **Conditions:** The one library.
- **Consequence:** `RR64` natives are callable on both paths.
- **Evidence:** `tests/NativeHelperFloatCarriedWalk.fss` and four family tests (walk and compiled). Detail in three rung reports.
- **Could not resolve:**
  - "a type named `Float` is undefined": I cannot tell why this matters. It could mean that a helper binding must not declare `Float`, that `Float` was an old name, or something else (unclear wording).
  - Does "the object's 61 bindings" mean all of `RR64`'s bindings? F-323 says some `RR64` bindings (mixed power, floor and ceiling brackets) name "new helpers" without naming their class, so I cannot confirm that all 61 are in `simpleDoubleArith` (unclear wording).

## F-306 Under walk, native bindings of the objects `ZZ64` and `ZZ` name helpers of `nativeHelpers/` and keep every value the glue classes gave.

- **Established:** 48 bindings (26 of `ZZ64`, 22 of `ZZ`) name helpers in four classes. The helpers are the ones the compiler's prelude binds for the same operations, plus 11 new ones: four for `REM` and `MOD`, and seven for the divisors, `ZZ`'s `CHOOSE` and `cmp`. `ZZ64`'s four wrapping bindings use the prelude's wrapping helpers (the prelude's names for the wrapping operators). A `ZZ` helper takes only a `ZZ` (walk's `FBigNum`, unboxed by `getBigInteger`), so walk coerces any other integer operand first. Values under walk match the glue classes'.
- **Conditions:** The 48 bindings of the integers rung.
- **Consequence:** These bindings run on both paths with unchanged values.
- **Evidence:** `tests/NativeHelperFamilyIntegersWalk.fss` and `compiler_tests/NativeHelperFamilyIntegersCompiled`.
- **Could not resolve:**
  - "The 48 name 29 helpers …, those that the compiler's prelude binds …, and 11 new ones" can be read as 29 helpers in total (11 of them new) or as 29 + 11 = 40 helpers (unclear wording).
  - The title says "native bindings of the objects `ZZ64` and `ZZ`", which reads as all of them. The body says "the integers rung's 26 … and 22", a subset, and F-307, F-311, F-312 and F-314 add more `ZZ64` and `ZZ` bindings. All or some (two readings)?
  - "Under walk" in the title: the name a binding names is the same on both paths. Is the restriction about the values only? (unclear wording)
  - "the integers rung": project jargon.

## F-307 `ZZ64`'s and `ZZ`'s `asString` and `asExprString`, `NN32`'s and `NN64`'s `signed`, `Char`'s `codePoint` and the top-level `char` name helpers of `nativeHelpers/`.

- **Established:** These bindings name helpers, and walk's values are unchanged. They sit in `ZZ64`, `ZZ`, `NN64` and top-level `char` in `Library/FortressLibrary.fss`, and in `NN32` and `Char` in `LibraryBuiltin/FortressBuiltin.fss`. The four over `NN32`, `NN64` and `Char` name the special helper names that the checker reads at those types. `signed` above the signed half wraps. `char` keeps an out-of-range code point (outside 0 to 1114111), as the glue did (R-857).
- **Conditions:** As listed.
- **Consequence:** `signed` of a value at or above 2^31 (or 2^63) gives a negative number, and `char` does not validate its input.
- **Evidence:** `tests/NativeHelperFamilySmallWalk.fss` and `compiler_tests/NativeHelperFamilySmallCompiled`.
- **Could not resolve:**
  - "the special names that the checker reads at those types": I take these to be the six transfer helpers of `compiler.md`, "Natives" (and F-308), but the entry does not say so (unclear wording).
  - "as a low-bits name does (F-331)": "low-bits name" is undefined here, and F-331 is not in this chunk (unclear wording).

## F-309 `ForeignJava` reads every public method of a helper class once per JVM, at the first import of any of them, and keeps that reading.

- **Established:** `ForeignJava` builds the Fortress api of an `import java` class from all of that class's public methods. It does this once per JVM, at the first import, and caches the result. Each compile rewrites the class's wrapper in `nativewrapper_cache/` from that reading.
- **Conditions:** Per JVM. No defect exists in the tree, because every reader of a helper reads it the same way.
- **Consequence:** A helper's Fortress type must not depend on which binding names it. Otherwise import order decides the type, and compiled code that shares the wrapper breaks.
- **Evidence:** A prototype in the hard-set probe showed the reading changing with import order, and `javap` showed the wrapper rewritten. No test checks it. Detail in `plan-24/probes/hard-set.md` section 4.2, "2a".
- **Could not resolve:** Nothing that blocks. F-321 cites this entry as "every method of a class", while this entry says "every public method". The difference is small but should be made consistent.

## F-310 Every native binding of value object `RR32` names a helper of `nativeHelpers/`.

- **Established:** `RR32` has 51 bindings, and all name helpers. 50 name 47 `simpleFloatArith` helpers over a Java `float`. Walk carries `RR32` in a `float`, and the checker reads `float` as `RR32`, so each binding fits as a bare string, and the distance stage checks it. The 51st, `asRR64`, names `simpleDoubleArith.floatToDouble`. Values under walk match the glue class `RR32`. No prelude file imports `simpleFloatArith`.
- **Conditions:** The one library.
- **Consequence:** `RR32` natives run on both paths. On the compiled path, only the one library exercises `simpleFloatArith`.
- **Evidence:** `tests/NativeHelperFamilyRR32Walk.fss` and `compiler_tests/NativeHelperFamilyRR32Compiled`.
- **Could not resolve:** "fits as a bare string": I infer that no transfer or Fortress wrapping is needed (unclear wording, inferable).

## F-311 Each number type's getter `asRR64` names a helper of `nativeHelpers/` that answers `RR64`.

- **Established:** Each number type's `asRR64` getter names a helper that returns `RR64`, as follows, and walk's values are unchanged.

  | Type | Helper |
  |---|---|
  | `ZZ32` | `intToDouble` |
  | `RR32` | `floatToDouble` |
  | `NN32` | `unsignedIntToDouble` |
  | `ZZ64` | `longToDouble` |
  | `ZZ` | `toDouble` |
  | `NN64` | `simpleUnsignedLongArith.unsignedLongToDouble` |

  Each type's api declares the getter. The revised specification writes the conversion `x.asRR64` (P-165).
- **Conditions:** The six types. `RR64` itself is not listed.
- **Consequence:** Write a conversion to `RR64` as `x.asRR64`.
- **Evidence:** `tests/NativeHelperFamilyAsFloatWalk` and `compiler_tests/NativeHelperFamilyAsFloatCompiled`, plus the `NN64` guards.
- **Could not resolve:** A conflict with the skill. `library.md` says "`ZZ64` converts into `RR64` only explicitly, by `asFloat`". This entry and P-165 name `asRR64`, and the tests are still named `…AsFloat…`. A reader cannot tell whether `asFloat` still exists (conflicting sources, not a missing concept).

## F-312 `DIV`, `REM` and `MOD` on `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` throw `DivisionByZero` at a zero divisor.

- **Established:** All three operators raise `DivisionByZero` at a zero divisor on all five types. `REM` and `MOD` name helpers (listed per type) on both paths, with values unchanged from the glue. `REM` is the truncating remainder. `MOD` is the floor remainder, which takes the divisor's sign. On the natural numbers they coincide. `ZZ64`'s `longOverflowingDiv`, `ZZ`'s `div`, and `NN32`'s and `NN64`'s `DIV` also raise `DivisionByZero`. On the compiled path, `LibraryNames` maps the name to the library in use (F-336). Under walk, the library's `DivisionByZero` is raised (F-24).
- **Conditions:** Both paths.
- **Consequence:** A division, remainder or modulus by zero is catchable and does not end the run.
- **Evidence:** Ten walk tests and `compiler_tests/NativeHelperFamilyRemainderCompiled`. Detail in three rung reports.
- **Could not resolve:**
  - "626 printed pairs are the old code's": I read it as 626 printed input/output pairs matching the old glue output, but "printed pairs" is unclear wording.
  - `ZZ32`'s and `ZZ64`'s plain `DIV` sites are not named here (only `longOverflowingDiv`). I assume that `longOverflowingDiv` is `ZZ64`'s `DIV` (unclear wording, minor).

## F-314 Under walk, `GCD` and `LCM` on the five integer types, `partitionL` on the four fixed widths, `CHOOSE` on `NN64` and `ZZ`, `ZZ`'s `cmp` and `nanoTime` name new helpers of `nativeHelpers/` that share no state.

- **Established:** 18 new stateless helpers, placed at the ends of five arithmetic classes, back these bindings. The fixed widths' helpers share one unsigned Euclid's algorithm, `simpleUnsignedLongArith.unsignedLongGcd`. Values are unchanged from the glue, except `ZZ`'s `CHOOSE` out of range, which now follows F-316. The bindings implement P-58, P-70 (`GCD` and `LCM` nonnegative) and P-73. `nanoTime` returns `ZZ64` here, but `RR64` in the compiler's prelude (R-75).
- **Conditions:** As listed.
- **Consequence:** `nanoTime`'s type differs between the paths until the switch-over.
- **Evidence:** `tests/NativeHelperFamilyDivisorsWalk.fss` and `compiler_tests/NativeHelperFamilyDivisorsCompiled`. Detail in `rung-natives-divisors/REPORT.md`, whose table maps each string to its helper.
- **Could not resolve:**
  - `partitionL` is a library concept that the skill does not explain.
  - "share no state" can mean that the helpers are pure (no static state) or that they share no state with each other (two readings).
  - "as F-316 states": the behaviour of `CHOOSE` out of range is not given here. F-316 is needed and is not in this chunk.
  - "Under walk" in the title: same question as F-306 (unclear wording).

## F-321 Where it checks the one library, the compiled checker reads the whole helper class that a binding names, so a binding of a helper of `nativeHelpers/systemOps` fails it.

- **Established:** When checking against the one library, the checker builds the api of every method of a named helper class (`ForeignJava.recurOnClass`, unchanged from the team's code). `systemOps.getArgs` answers `FStringVector`, which maps to `StringVector`, a type that `FortressBuiltin` does not declare. So any binding that names a `systemOps` helper stops its component with 'FortressBuiltin.StringVector is undefined.' A binding passes only if every method of its helper class maps to the one library's types. This is why `FlatString`'s line separator names `stringOps.lineSeparator`. No binding of the one library names `systemOps`; `System`'s natives use `stringOps` and `programArgs`. The checker over `System` against the one library reports no error, and neither gate stage reads `System`.
- **Conditions:** Only where the checker checks the one library. Against the prelude, `StringVector` is declared.
- **Consequence:** Do not bind a helper from a class that has any method with a type that only the prelude declares.
- **Evidence:** No test. The distance stage, with `natLineSeparator` pointed at `systemOps.lineSeparator`, printed 'FortressBuiltin.StringVector is undefined.' and 'File FlatString.fss has 1 error.' Checked alone on `ee14222d` with result '### rc=0'. Detail in two rung reports.
- **Could not resolve:** Nothing that blocks.

## F-322 The compiled checker reads a helper's Java `String` parameter as the one library's `String`, a parameter that walk refuses at load.

- **Established:** In the count and distance stages, a Java `String` maps to the one library's `String`. Walk refuses a helper parameter declared `String`, because a Java `String` cannot carry a string that is not flat. So the stages pass a binding that walk would refuse. No such binding exists today.
- **Conditions:** The count and distance stages against the one library.
- **Consequence:** Do not declare a helper parameter `String`; use `FlatString` (per `interpreter.md`).
- **Unfinished:** After the switch-over, compiled code will need to flatten a one-library string into a Java string as walk does. That is neither designed nor probed.
- **Evidence:** Read in the code. Detail in the `rung-string-natives` report, "Decisions", item 2, and in the string-natives review.
- **Could not resolve:** Nothing that blocks.

## F-323 The one library's natives with mixed operand types, the floats' natives over `Number` and `AnyIntegral` and six others, take an `RR64`, convert in Fortress or name one-line helpers.

- **Established:**
  - `random`, `RR64`'s `atan2`, `printThreadInfo` and `RR64`'s `^` now take an `RR64`. Coercion reaches `RR64` from `ZZ32`, `RR32` or a numeral; other number types convert with `x.asRR64`.
  - `RR64`'s power over `AnyIntegral` converts its exponent with `asRR64` around a public bare `^` at `ZZ32` that names `simpleDoubleArith.doublePowInt` (P-162).
  - Six others name new helpers that compute as the glue did: `RR64`'s and `RR32`'s mixed powers, `RR64`'s floor and ceiling brackets, and `FlatString`'s `=` and `flatConcat` at a `Char`. The exception is `flatConcat` of a `Char` past U+FFFF, which now gives one code point on both paths (F-420).
  - `printThreadInfo` at `RR64` is written in Fortress through `asString`, so a numeral argument prints as `3.0`.
- **Conditions:** The one library.
- **Consequence:** Pass a non-`ZZ32` integer to these natives through `.asRR64`.
- **Evidence:** `tests/NativeHelperFloatMixedWalk`, `tests/NativeHelperRationalArgumentWalk` and `compiler_tests/NativeHelperFamilyFloatMixedCompiled`.
- **Could not resolve:**
  - "converts its exponent by each type's getter `asRR64` around a public bare `^` at `ZZ32` on `simpleDoubleArith.doublePowInt`" can be read two ways. Converting the exponent to `RR64` and then calling a `^` at a `ZZ32` exponent do not fit together. Is a `ZZ32` exponent sent to `doublePowInt` while others are converted to `RR64`? (unclear wording)
  - "mixed powers": which operand types are mixed is not stated (unclear wording).
  - "FlatString's `=` and `flatConcat` at a `Char`": does "at a `Char`" apply to both, or only to `flatConcat`? (two readings)
  - "P-162, the bindings that no bare helper reaches": I cannot understand this gloss (unclear wording).
  - This conflicts with `compiler.md` "Traps", which says that until the switch-over `RR64` does not coerce from `ZZ32`. That is about the prelude, so it is consistent, but the entry does not say "one library only".

## F-327 The integers' shifts and powers over `AnyIntegral` convert their count or exponent in Fortress and call public bare bindings at narrow headers.

- **Established:** `LSHIFT`, `RSHIFT`, `^` over `AnyIntegral` and `ZZ`'s `shift` are plain Fortress on all five integer types. Each converts its argument through a private function (`shiftCount32`, `shiftCount64` and `powerCount32` in `FortressLibrary.fss`; `countNN32` and `exponentNN32` in `FortressBuiltin.fss`). It then calls a public bare `builtinPrimitive` binding, declared in the api, at a `ZZ32` count (`ZZ32`, `NN32`, `ZZ`), at a `ZZ64` count (`ZZ64`, `NN64`), or at a `ZZ32` exponent. A `ZZ` count or exponent is clamped in `ZZ`, then read with `.asZZ32`. This keeps the old saturation of the shift count and the old sign and parity of the power exponent. A `ZZ32` argument goes to the binding directly. P-69 and P-153 hold on both paths. Walk values are unchanged.
- **Conditions:** The five integer types.
- **Consequence:** A huge shift count saturates, and a huge exponent keeps its sign and parity.
- **Evidence:** `tests/NativeHelperShiftPowerWalk` and `compiler_tests/NativeHelperFamilyShiftPowerCompiled`.
- **Could not resolve:** "`ZZ32.shiftCount`'s saturation and `ZZ32.powCount`'s sign and parity": I assume these are methods of the old glue class `ZZ32.java`, but the entry does not say where they are or what exactly they compute (unclear wording, inferable).

## F-328 Walk answers the compiled helpers `stringOps.typeName` and `equality.sEquiv` with its own operations.

- **Established:** The one library binds `Object.ilkName` to `stringOps.typeName` and `SEQV` over `Any` to `equality.sEquiv`. Walk's loader maps these two names, through `OWN_OPERATIONS` (which also holds `runtime`'s six names), to its own `ObjectPrims$ClassName` and `AnyPrim$SEquiv`, and never loads the helpers. `Object.asString` is `self.ilkName`. Walk's ilk gives each type its own name, inside static arguments, tuples and arrows too. The number types are objects of their own names, and a string object keeps its own name, although walk instantiates a generic at its trait (F-344).
- **Conditions:** Under walk.
- **Consequence:** Under walk, a change to these two helpers has no effect.
- **Evidence:** `tests/AnyNativesIntrinsicWalk` and `compiler_tests/AnyNativesIntrinsicCompiled`.
- **Could not resolve:**
  - "ilk" is a language or run-time concept that the skill does not define. I read it as the run-time type name.
  - "a string object keeps its own name, though walk instantiates a generic at its trait (F-344)": I cannot work out which generic, which trait, or what the "though" contrasts. F-344 is not in this chunk (unclear wording).

## F-332 The one library's I/O streams are plain Fortress objects over the Java-backed traits `JavaBufferedReader` and `JavaBufferedWriter`.

- **Established:** `stdOut`, `stdErr`, `Writer`, `BufferedWriter`, `stdIn`, `FileReadStream`, `Reader` and `FileWriteStream` are plain Fortress objects. Each holds a Java-backed value in its field `under`. The two traits' methods and factories are natives on `fileOps`. Walk carries the traits as `FortressBufferedReader` and `FortressBufferedWriter`, through private native objects of `FortressBuiltin`, and the checker's walk-world table maps them back.
  - `uncheckedReadChar` gives -1 at end of input.
  - `BufferedWriter` has no buffer of its own, although its api takes a size (a worker's choice).
  - Writing a string that is not flat to `FileWriteStream` makes one write and no flush, while `Writer` flushes (the judge's choice).
  - A missing file raises `FileNotFoundException`, and a read after `consume` raises `IOFailure`. Both are catchable under walk and on the compiled path against the prelude. Under the selection, only `FileNotFoundException` is tested.
- **Conditions:** The one library.
- **Consequence:** I/O has no glue left on the stream path. Whether `IOFailure` is catchable on the compiled path against the one library is untested.
- **Evidence:** Reader and writer tests on both paths, and `FileOpsRaiseCaughtCompiled`. Detail in the two rung reports.
- **Could not resolve:**
  - "its loader takes the trait by its name through `FortressBuiltin`'s private native object …": the mechanism is unclear wording.
  - "on the compiled path against the prelude": these streams are the one library's objects, so it is unclear what the compiled path runs against the prelude. Are the `fileOps` helpers bound directly in a compiled test? (two readings)
  - "the rung's judge": project jargon.
  - "plain component" against "native component": the distinction is not in the skill (see F-395).

## F-333 The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.

- **Established:** `NativeArray` is a plain component.
  - `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` in their field `mem` and read through `cast[\T\]`. `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. That array is in the api, but no factory chooses it (P-84, P-85).
  - The stores' seven bindings name `arrayOps` helpers over the compiled `FortressArrayStore` (an `Object[]`) and `FortressRR64ArrayStore` (a `double[]`).
  - The compiled transaction tracks elements of `FortressArrayStore` by array and index.
  - Walk answers each `arrayOps` name with its own `ArrayOps$<name>`, over an `AtomicArray` or a `double[]`, and refuses an unknown name at load.
  - A second initialisation is ignored by both object stores (R-466). The two `RR64` stores write it and return `true`, as the old glue did.
  - The old glue classes of the three arrays, and of the reader and writer, are left in the tree unused (a worker's choice).
- **Conditions:** The one library.
- **Consequence:** A fix to array storage must be made on both sides: walk's `ArrayOps` and the compiled `arrayOps`/`FortressArrayStore`. The dead glue classes are not wired to anything.
- **Evidence:** `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`; `ArrayStoreJUTest`.
- **Could not resolve:**
  - "A second initialisation": of an element, presumably (unclear wording).
  - "in both arrays": I read it as `PrimitiveArray` and `PrimImmutableArray` (unclear wording).
  - "The base's glue classes": the skill defines "base" as the commit that your work starts from, which does not fit a present-tense entry. I read it as "the original tree's" (unclear wording).
  - `cast[\T\]`: a library function that the skill does not explain (language concept, minor).

## F-336 A compiled helper's raise builds the exception of the library in use, with its message where the exception has a constructor over that library's `String`.

- **Established:** `Utility.makeFortressException(name, msg)`, and `(name, e)` through it, look up the exception class through `LibraryNames`. That is the prelude's class, or the one library's under the selection. The message is passed as an `FJavaString` to a constructor over that library's `String`. An exception object with no value parameters and no such constructor, such as `IntegerOverflow` or the one library's `IOFailure` and `FileNotFoundException`, is raised as its singleton (the field `ONLY`) without the message. Under walk, a helper's raise becomes the library's object of the same name, without the message.
- **Conditions:** Compiled path; the library in use.
- **Consequence:** On the compiled path a helper raise is catchable, and the message survives only where a `String` constructor exists.
- **Evidence:** `compiler_tests/HelperRaiseMessageCompiled`, `HelperRaiseSingletonCompiled.test`, `one_library_tests/OneLibraryCatchHelperRaises.test` and `OneLibraryRunHelperRaiseSingleton.test`. Detail in three rung reports.
- **Could not resolve:** "So on the compiled path a helper's `FailCalled`, `FileNotFoundException` and `IOFailure` reach a `catch` against the prelude, and its `IntegerOverflow` and `FileNotFoundException` against the one library." Is this list exhaustive, or is it the tested subset? It leaves out `IOFailure` and `FailCalled` under the one library, and `IntegerOverflow` and `DivisionByZero` under the prelude, although the mechanism stated just before would seem to cover them (two readings).

## F-337 The compiled path's class loader loads each helper class of `nativeHelpers/` itself, so a helper reads state that the compiled main sets only through a class that the loader leaves to the system loader.

- **Established:** `InstantiatingClassloader` loads helper classes itself; only classes such as `MainWrapper` go to the system loader. So a static field on a helper class, set by the compiled main, belongs to a different copy of the class than the one the helper reads. `systemOps.getArgs` and `programArgs.count`/`at` therefore read `MainWrapper.cachedArgs`, which both the compiled main and walk's driver set.
- **Conditions:** The compiled path.
- **Consequence:** Keep any run-time state that a helper reads on a class that the loader delegates to the system loader.
- **Evidence:** `bin/fortress run` with arguments `a b` printed `count =  0` over a `programArgs` static and `count =  2` over `MainWrapper.cachedArgs`. Tests: `NativeHelperProgramArgsPassedCompiled` and `NativeHelperProgramArgsCompiled`.
- **Could not resolve:** Nothing that blocks.

## F-106 The native-wrapper generator wraps every public, protected and package method, static or instance, of a class that `import java` names, but skips private methods, constructors, static initializers and every method with a Java `byte`, `short` or array type in its parameters or result.

- **Established:** The generator writes compiled-path wrappers for all non-private methods except constructors, static initializers, and methods with `byte`, `short` or array types. If one wrapped method has a type with no Fortress counterpart, the whole import is refused (R-368). A class that no `import java` names is unaffected.
- **Conditions:** Classes named in `import java`, presumably including the synthetic import of F-298.
- **Consequence:** Every non-private, non-skipped method of a `nativeHelpers` class that the library imports needs a signature that maps to Fortress.
- **Evidence:** A rebuild observed the whole-import refusal. The skips were read in `FortressMethodAdapter.visitMethod` and `SignatureParser.unsayable`. `compiler_tests/NativeHelperPrivateUnmappedCompiled` gates the private skip.
- **Could not resolve:**
  - A conflict with the skill. `compiler.md`, "Natives", says the generator wraps "the private methods too" and tells workers to give private methods mappable signatures. This entry says private methods are skipped, and it names a gating test. A worker cannot tell which to follow (conflicting sources).
  - Whether a `builtinPrimitive` binding's synthetic import counts as "a class that `import java` names" is not stated (unclear wording, minor).

## F-421 `Integral` in the one library defines `DIVREM` and `DIVMOD` with their bodies, as the specification gives.

- **Established:** The one library's `Integral` defines `DIVREM` and `DIVMOD` with bodies.
  - `DIVMOD` takes the truncating quotient and steps it down by one where `MOD` and `REM` differ, so it overflows only where the pair does not fit (`ZZ32` minimum `DIVMOD -1`).
  - Both pairs raise `DivisionByZero` at zero. The prelude declares neither.
  - Separately: `CMP` agrees with `<`; `LEXICO` with `Unordered` follows the specification's table; `Maybe` has a getter `isNothing`.
- **Conditions:** The one library.
- **Consequence:** These operations are available under walk, and on the compiled path only under the one library.
- **Evidence:** The specification sections named, and four walk tests.
- **Could not resolve:**
  - "`LEXICO` at `Unordered` …: a total comparison gives itself, and `EqualTo` gives `Unordered`": `EqualTo` is itself a total comparison, and it is unclear whether `Unordered` is the left or the right operand. I read it as `x LEXICO Unordered`, which gives `x` for `LessThan` or `GreaterThan` and `Unordered` for `EqualTo`, but that is a guess (two readings).
  - The entry holds several subjects (division pairs, `CMP`, `LEXICO`, `Maybe`), and only the first is about natives.

## F-180 `import java` is wired on walk through `ForeignComponentWrapper` and `ClosureMaker`, but gaps stop it and no test uses it.

- **Established:** A written `import java` under walk is partly wired. Four gaps remain. Gap 1 (the type table) is closed, so a component with such an import now stops at gap 3, 'Non-top-level reference to imported …' (R-845). A probe closed all five gaps with six patches and printed the same output as the compiled path. P-58 chose `builtinPrimitive` instead, and both halves of that route are built (F-298, F-299). Through a written `import java`, walk ends a helper's raise with `FortressImplementationError` unless the gap-5 patch is applied. A helper over compiled-path classes such as `FZZ32Vector` cannot take walk's values.
- **Conditions:** Under walk.
- **Consequence:** Do not use a written `import java` under walk; bind natives with `builtinPrimitive` per P-58. The gap-5 patch can be recovered with the `git show` command given.
- **Evidence:** The probe, and three notes cited as Detail.
- **Could not resolve:**
  - Gaps 2 and 4 are not described.
  - Why a component skips past gap 2 and stops at gap 3 is not explained (unclear wording).
  - "two of them for gap 4" is clear, but the count (five gaps then, four now, gap 1 closed) leaves unsaid which other gap closed (unclear wording, minor).

## F-183 Against the compiler's prelude, the compiled path's only array-like types are `ZZ32Vector` and `StringVector`, two hand-written Java classes declared only in the prelude and absent from the specification.

- **Established:** Against the prelude, the only array-like types are `ZZ32Vector` and `StringVector`. Under the selection, the one library's arrays compile over `FortressArrayStore`. No gated test makes or indexes a `ZZ32Vector` at run time. Gated tests make a `StringVector` and read `args`. Either type fails at load when passed to a generic object's constructor (R-408 for `ZZ32Vector`; probed for `StringVector`). A native helper cannot take a Java array, because the wrapper generator skips such methods.
- **Conditions:** Prelude, until the switch-over.
- **Consequence:** Do not pass these vectors to generic constructors, and do not write helpers with array parameters.
- **Evidence:** `compiler_tests/DefaultRenderRungS`, `Compiled2` and `XXXVecCtorLoad`. Detail in `compiler-probes/vectors/vectors.md`.
- **Could not resolve:**
  - "Each element access is boxed": it is unclear whether this applies to the prelude's vectors or to the one library's arrays (two readings).
  - "descriptor class", `RTTIv`, `RTTIc` and "stamped code" are compiled-runtime concepts that the skill does not explain (concepts I lack). I understand the outcome but not the cause.

## F-299 Walk loads a `builtinPrimitive` string that names a static helper of `nativeHelpers/` beside its glue classes.

- **Established:** Walk's `StaticNativeApp` loads helper bindings alongside the glue classes (P-58).
  - It calls the overload whose Java types carry the declared types, with `self` first.
  - It translates a helper's raise of `fortress.<Api>$<Name>` into the library's `<Name>`.
  - It refuses at load a string that names no helper or fits none, and any declared type, `self`'s included, that no Java type carries.
  - For 15 names it runs walk's own operations instead: 8 in `OWN_OPERATIONS` and `arrayOps`' 7.
  - The library's own `FlatString`, identified by its declaring component, carries `self` in a Java `String`. A program's own type named `FlatString` or `JavaString` carries none.
- **Conditions:** Under walk.
- **Consequence:** Write a helper's Java types to match the carriers in `interpreter.md`, "Natives". Expect refusals at load for misfits.
- **Evidence:** `tests/NativeHelperBindingWalk.fss` and others, plus the refusal tests. Detail in two rung reports.
- **Could not resolve:** Nothing that blocks. `interpreter.md` points to this entry for the count of bindings of both kinds, but the count is in F-32.

## (unnumbered, line 29) Each of the one library's top-level string natives `printThreadInfo`, `printWithThread`, `printlnWithThread`, `getEnvironment` and `getProperty` is a native over `FlatString` beside an overload over `String` that flattens its argument in a `typecase`.

- **Established:** Each of these five functions has a native overload over `FlatString` and a Fortress overload over `String` that flattens with `asFlatString` and dispatches in a `typecase`. With `FlatString`'s 13 methods, `natLineSeparator` and `match`, they make the string family's 20 helper bindings, which F-32 counts. The `String` arm of that `typecase` fails (a worker's choice).
- **Conditions:** The one library.
- **Consequence:** A string that is not flat reaches the native flattened.
- **Evidence:** `tests/NativeHelperStringRopeWalk`, `NativeHelperNonFlatStringWalk` and `compiler_tests/NativeHelperFamilyStringCompiled`.
- **Could not resolve:**
  - "The overload's `typecase` on `asFlatString` fails in its `String` arm": does the arm call `fail` (an explicit error if `asFlatString` gave something other than a `FlatString`), or does the `typecase` fail to match? (two readings) I lean to the first.
  - Which `match` (a function or a method, and of what) is not stated (unclear wording, minor).
  - The entry has no number, so it cannot be cited.

## F-308 A `builtinPrimitive` binding over `NN32`, `NN64` or `Char` whose helper takes or answers a Java `int` or `long` compiles on the compiled path through the six transfer helpers.

- **Established:** Where a binding's declared type is `NN32`, `NN64` or `Char` and the helper has `int` or `long` there, the rewrite wraps that argument or the result in the matching transfer helper, as the prelude does. Walk needs none.
- **Conditions:** There are three limits:
  - A helper overloaded at the same arity gets no transfer (R-885).
  - The declared type is matched by its simple name (R-886).
  - `self` in a generic owner gets none; no such binding exists today.
- **Consequence:** The transfers are identities, so the checker accepts a signed helper for an unsigned type. For example, `intLT` on `NN32` answers `true` for 2^31 < 1, as walk does. Test such bindings at values where signed and unsigned readings differ.
- **Evidence:** `compiler_tests/NativeHelperTransferCompiled` and the family guards. Detail in `rung-natives-hard` REPORT and SKEPTIC.
- **Could not resolve:** "the family guards that the entry of these types' bindings names" points to an unnumbered entry (line 31). It is findable here, but the reference is fragile.

## (unnumbered, line 31) Every native binding of the objects `NN32`, `NN64` and `Char` names a helper of `nativeHelpers/`.

- **Established:** Read in the source, `NN32` has 31 `builtinPrimitive` strings, `NN64` 32 and `Char` 41, 104 in all. All name helpers, and walk's values match the glue. `signed` and `codePoint` are F-307's, `NN64`'s `asNN32` is F-331's, and `Char`'s `asExprString` names `simpleChar.charToExprString` (F-329). The family guards are the only check that each binding names the unsigned helper, except `Char`'s `asExprString` and F-327's six shifts and powers, which have their own tests. Climb batch 27 counted 100 bindings over the three types and checked 93 of them this way.
- **Conditions:** The one library.
- **Consequence:** A binding over these types that names a signed helper is caught only by the family guards (see F-308 for why the checker cannot catch it).
- **Evidence:** Four compiled and four walk family tests. Detail in `climb-batch-27/RECORD.md` and `rung-natives-hard/REPORT.md`.
- **Could not resolve:**
  - The current count is 104, but the guard coverage is stated against climb batch 27's 100. It is unclear whether the 4 newer bindings are checked by the guards (unclear wording, stale count).
  - "names the unsigned helper" for `Char`: it is unclear what the unsigned helper of a `Char` operation is (unclear wording).
  - The entry has no number.
  - "climb batch 27": project jargon.
