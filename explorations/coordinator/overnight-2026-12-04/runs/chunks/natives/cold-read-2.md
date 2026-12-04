# Cold read 2: the natives chunk

File read: `explorations/coordinator/overnight-2026-12-04/runs/chunks/natives/clean.txt` (31 entries, all facts; two have no number).
Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and in its `references/`: `interpreter.md` "Natives", `compiler.md` (its opening terms, "What the two paths share", "The compiler's prelude, until the switch-over", "What the compiled path cannot compile yet", "The runtime", "Natives"), and a word search of `records.md`, `library.md`, `tests-writing.md`. Nothing else.

Terms used across many entries, settled once here:

- "under the selection", "the one library's selection": I read this as a run with `FORTRESS_LIBRARY=one` (SKILL.md, "The phases"). The skill never calls it "the selection", but nothing else fits.
- "walk's world", "the checker's walk-world table": the checker's mode that reads Java types as the one library's types (`compiler.md`, "Natives": the count and distance stages). **Could not resolve** whether a compile with `FORTRESS_LIBRARY=one` is also "walk's world". `compiler.md` says a compile reads Java `String` as `JavaString` and the stages read it as `String`, and does not say which a one-library compile uses. Unclear wording.
- "bare" binding / "bare helper" / "fits as a bare string" (F-310, F-323, F-327): I read it as a declaration whose whole body is `builtinPrimitive("…")`, with declared types that a helper's Java types carry directly, without Fortress code around the call. The term is never defined. Unclear wording, but I could infer it.
- "keep every value the glue classes gave" / "every value … is the glue classes'": I read it as "gives the same results the old glue classes gave". F-303 and F-310 write it "is the glue classes'", which could also mean the values *are* glue-class objects. Unclear wording.
- "rung", "judge", "worker's choice": these name roles and stages of the project's workflow. The skill uses "rung" only in paths and never defines "judge". From context, a "worker's choice" or a "judge's default" is not a curator decision. **Could not resolve** whether a worker may change one without asking the curator.

---

## F-24: Under walk, a native can raise a Fortress exception that a `catch` sees

**Established:** Under walk, a native can raise a Fortress exception that Fortress code catches, in two ways:
- A glue class throws a `FortressError` that wraps the exception object, as `ZZ32.overflow()` does for `IntegerOverflow`.
- A helper raises an exception by its simple name, such as `DivisionByZero`. Walk then raises the library's own exception of that name. It gets the name back from the class name that `LibraryNames` makes from the simple name.

So `DIV`, `REM` and `MOD` by zero on the five integer types raise a catchable `DivisionByZero` under walk. Any other Java exception thrown by a native becomes a `ProgramError`, which no `catch` takes, so the run ends.

**Conditions:** Walk only; F-336 is the compiled side. A helper's exception is caught only if it is raised by a simple name that the library declares.

**Consequence:** To raise a catchable exception from a glue class, throw `FortressError(obj)`. From a helper, raise by simple name (`Utility.makeFortressException`). Any other Java exception ends the run.

**Evidence:** The `overflows(...)` assertions of `tests/IntSemanticsRungI.fss`; `tests/NativeHelperRaiseWalk.fss`; for each type, `tests/<type>DivisionByZeroWalk.fss` and `<type>RemainderByZeroWalk.fss`. Detail: `compile-ladder/rung-int-semantics-walk/REPORT.md` §4.1.

**Could not resolve:**
- "walk reads that name back from the class name that the class path's `LibraryNames` gives the simple name". `interpreter.md` says no compiled library's class loads under walk. So does walk parse the name out of a class-name string without loading the class, or does it load something? I could not tell. Unclear wording; the outcome is clear.
- "the five integer types" are not named in this entry. I took them from F-312 and `interpreter.md`: `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`. Minor.
- `ProgramError` is not defined. I took it to be the error that ends a run (`interpreter.md`). Minor.

## F-301: On the compiled path a native helper is called through a generated wrapper over the box classes

**Established:** A `builtinPrimitive("pkg.Class.method")` binding and a hand-written `import java` alias call compile to the same bytecode: an `invokestatic` of a generated wrapper `native.pkg.Class.method`, kept in `nativewrapper_cache/`. The wrapper:
- unboxes each argument with `getValue`;
- calls the helper;
- boxes the result with `make`, a new box each time. `make` goes through a method handle to the `make` of the number's value object (`FZZ32.make`).

Once the code is hot, C2 inlines the whole chain, so the call itself costs nothing. Escape analysis removes the temporary boxes, a helper result passed straight into another helper included. One box per assignment to a mutable variable per iteration survives: 16 bytes for a `ZZ32`, 24 for an `RR64`.

**Conditions:** The performance claims were observed once, on one small program, on a loaded shared machine, with no timing. They were observed while the prelude declared the number types as traits, and have not been observed since the types became value objects. No test checks any of it.

**Consequence:** Calling a helper should not be a cost in itself. Allocation comes from mutable variables. This is not verified on the current tree, so a worker who depends on it should measure again.

**Evidence:** `perf-probes/helper-calls/HelperCalls.fss`, through `javap`, C2's inlining log and JFR's allocated bytes. Detail: `perf-probes/helper-calls/REPORT.md` §2–5.

**Could not resolve:**
- The entry mixes the current design with an old observation. The `make` through a method handle on a value object (F-388) must be newer than the trait-era observation, yet the closing sentence says the `javap` reading was also made in the trait era. Which sentences describe today's bytes, and which describe the old ones? Unclear wording.
- "The library's form and the prelude's allocate the same": this could mean the one library's `builtinPrimitive` form against the prelude's written `import java` form, or the one library's number classes against the prelude's. Two readings. Unclear wording.

## F-395: Walk registers a native singleton's constructor as it binds the singleton

**Established:** In its first pass over a component, walk applies (registers) the constructor of each native singleton, before any top-level variable is initialised and after the run resets native constructors:
- `BuildNativeEnvironment.forObjectDecl1` covers the singletons of a native component: `FlatString`, `Boolean`, `Char`, `NN32`, `RR32`.
- `BuildEnvironments.forObjectDecl1` covers `FortressLibrary`'s native number objects (`isNativeNumberObject`): `ZZ32`, `ZZ64`, `ZZ`, `NN64`, `RR64`.

So a value of such a type that exists before any code names the type (for example, a string returned by a native) already has its type. No library line has to mention the object as a value to make this happen, and `FlatString.fss` has no `ignore(FlatString)`. The compiled path refuses a type's name used as a value (R-1082), so this matters: there is no such line in the library for it to refuse.

The constructor objects `ReflectCollection()` and `ReflectMethod()` register only when called. `Reflect.fss` calls them at top level, in `emptyCollection` and `placeholderMethod`.

**Conditions:** Walk only. Covers exactly the ten singletons listed. The two Reflect constructors depend on those top-level calls.

**Consequence:** Do not add a line like `ignore(X)` to make walk register a native object; walk already does it. Keep `Reflect.fss`'s two top-level calls.

**Evidence:** `ProjectFortress/tests/NativeStringsReadyAtLoadWalk.fss`. Detail: `explorations/compile-ladder/rung-flatstring-name/REPORT.md` §1.

**Could not resolve:**
- "a native component" is not defined. It covers `FlatString`, which lives in `Library/FlatString.fss`, as well as `NN32` and `Char`, which live in `FortressBuiltin.fss`. What makes a component native? Unclear wording or a concept I lack.
- The title says "registers … with its values' class"; the body says "applies the constructor". I assume applying it is what registers it. Minor.
- The entry implies, without saying so, that a `ReflectCollection` or `ReflectMethod` value made before the first call would lack its type. Minor.

## F-32: Each live native binding names either a static helper or a glue class of walk

**Established:**
- A native binding is a library body `builtinPrimitive("…")`. It names either a static helper of `nativeHelpers/` (both paths run it) or a walk glue class (the compiled path cannot use it).
- At commit `a2fdc0b4b`, 373 of the one library's 401 live bindings named helpers. The other 28 are `Reflect`'s glue bindings, which are off microGPT's path.
- `println` (through `stdOut` and `JavaBufferedWriter` → `fileOps`), `nanoTime` and `System`'s `args` (over `programArgs`) all reach helpers.
- A historical breakdown at `a1f8c4b8b` gives 449 bindings: 154 matched a prelude helper, 59 had a helper under another name or signature, 158 needed a new helper, 36 were native I/O methods, and 42 had no compiled analogue. It also says where the 42 and the 29 `IntLiteral` bindings went.

**Conditions:** The count is taken on `a2fdc0b4b`, with the counting rules the entry gives (it leaves out the compiler's files, `AnyType` and one string inside a comment, and counts `natLineSeparator`'s string on its next line). Later commits may change the numbers.

**Consequence:** Apart from `Reflect`'s 28, every native binding is runnable on the compiled path, and microGPT needs none of `Reflect`'s.

**Evidence:** A count of `builtinPrimitive` strings in `Library/` and `ProjectFortress/LibraryBuiltin/`. Detail: `rung-number-objects/REPORT.md`; `climb-batch-28/RECORD.md`; `perf-probes/prelude/natives-shape.md` §2; `CLIMB-BATCH-23.md` §4.

**Could not resolve:**
- "live" binding is not defined. It could mean "not inside a comment" or "in a component that is loaded". Unclear wording.
- "59 whose helper exists under another name or signature, 23 of them under a name that the prelude gives another helper, such as the 12 wrapping operators": I cannot tell whose name is meant. Is it the operation's name, which the prelude gives to a different helper, or the helper's name, which the prelude binds to a different operation? F-306's "the prelude binds them under its `BOX` spellings" suggests the first. Two readings.
- The `a1f8c4b8b` breakdown is history inside a present-tense fact. I cannot tell what a worker is meant to do with it. Unclear purpose.
- Why is `AnyType` left out of the count? Not explained. Minor.

## F-293: `CompilerSystem` is a fourth file of the compiler's library, outside its prelude

**Established:** `Library/CompilerSystem.fsi` and `.fss` are the compiled path's own `System` api (`args`, `getProperty`). They import `systemOps`' `getArgs` and `getProperty`. No program imports `CompilerSystem` by default: the defaults are the prelude's three files plus `AnyType`, or under the one-library selection the one library's. 27 programs of `compiler_tests/` and one of `other_compiler_tests/` import it by name. P-37 covers only the three prelude files, so whether `CompilerSystem` is deleted at the switch-over is open, waiting on the curator (review-queue item 319).

**Conditions:** Until the curator decides.

**Consequence:** Do not delete `CompilerSystem`. Do not assume it goes at the switch-over.

**Evidence:** Read in the tree. Detail: `reviews/phase3-exit/zero-audit.md` "A.2 Scope".

**Could not resolve:** "a fourth file" counts the `.fsi`/`.fss` pair as one file. Minor wording. Otherwise clear.

## F-298: A `builtinPrimitive` body that names a static helper compiles as a call of that helper

**Established:** This is the compiled half of P-58. In every run except walk (a compile, and the checker's count and distance stages), the parse rewrites a `builtinPrimitive` body that names a public static method in `nativeHelpers/` into a call through a synthetic `import java`, with `self` first. The checker then checks the declaration against the Java signature. In "walk's world" Java types are read as the one library's types (`int` → `ZZ32`).

- A string inside that package that names no public static method is a static error.
- Every other body stays a `builtinPrimitive` call. The stages type it at its declared return type without a signature check; a compile refuses it. "Every other body" means: strings outside the package (glue classes), local functions and object-expression methods (R-865), and components that import a grammar (R-884).
- A declaration with a varargs parameter is refused too. Whether it should be rewritten instead is open (R-849).
- `fortress parse` and `fortress api` rewrite only after a compile in the same JVM (R-882).
- A component that names a helper is parsed four times per compile (R-883).

**Conditions:** Only for declarations of a component and for trait or object members. Not under walk. Not in components that import a grammar.

**Consequence:** To make a binding run on the compiled path, name a public static helper in `nativeHelpers/` from a top-level or member declaration with no varargs, in a component with no grammar import. Test it with `compile`, not with `parse` or `api`.

**Evidence:** `compiler_tests/NativeHelperBindingCompiled`, plus the four `XXX` tests named; `NamingCzarJUTest.testForeignOneLibrary`. Detail: `rung-natives-compiled/REPORT.md`.

**Could not resolve:** "walk's world" is undefined (see the top of this report). Whether it covers a `FORTRESS_LIBRARY=one` compile is unclear. Unclear wording.

## F-303: The object `RR64`'s native bindings and the top-level `fromRawBits` name helpers of `simpleDoubleArith`

**Established:** The object `RR64` has 61 bindings to `simpleDoubleArith` helpers, and the top-level `fromRawBits` adds one more. Walk carries `RR64` in a Java `double`, so these bindings load. The team's type name `Float` no longer exists, so any binding declared over `Float` is refused at load. Under walk, the results match what the old glue classes gave.

**Conditions:** Under walk for the values.

**Consequence:** Bind `RR64` operations at `RR64`, never at `Float`.

**Evidence:** `tests/NativeHelperFloatCarriedWalk.fss`, `NativeHelperFamilyFloatWalk.fss`, `NativeHelperFamilyFloatBitsWalk.fss`, and the two compiled family tests. Detail: three rung reports.

**Could not resolve:** "Every value that the bindings give under walk is the glue classes'": I read it as "the same values the glue gave", but it could mean the values are glue objects. Unclear wording.

## F-306: The arithmetic, comparison and bit bindings of `ZZ64` and `ZZ` name helpers

**Established:** 48 bindings (26 of `ZZ64`, 22 of `ZZ`) name 40 helpers:
- 29 existing helpers in four classes, which the prelude already binds for the same operations;
- 11 new ones: 4 for `REM` and `MOD`, and 7 for the divisors (`GCD` and `LCM`), `ZZ`'s `CHOOSE` and `cmp`.

`ZZ64`'s four wrapping operators use the wrapping helpers that the prelude binds under its `BOX` spellings. A `ZZ` helper takes only a `ZZ` value (walk's `FBigNum`, unboxed with `getBigInteger`), so walk coerces any other integer operand to `ZZ` first. Under walk, the values match the glue classes'.

**Conditions:** The values are checked under walk; there is also a compiled guard.

**Consequence:** A `ZZ` helper needs `ZZ` operands. Mixed calls depend on walk's coercions.

**Evidence:** `tests/NativeHelperFamilyIntegersWalk.fss`, `compiler_tests/NativeHelperFamilyIntegersCompiled`. Detail: `rung-natives-integers/REPORT.md`.

**Could not resolve:**
- "seven of the divisors, `ZZ`'s `CHOOSE` and `cmp`": the list can be grouped two ways. The arithmetic 4 + 7 = 11 settles it as seven covering all three. Minor.
- "the divisors" is not glossed here. I took it to mean `GCD` and `LCM` from F-314. Minor.
- The title says "Under walk", but the claim that the bindings name helpers holds for the library on both paths. Minor.

## F-307: `asString`, `asExprString`, `signed`, `codePoint` and `char` name helpers

**Established:** These bindings name helpers, and walk's values are unchanged:
- `ZZ64`'s and `ZZ`'s `asString` and `asExprString`;
- `NN32`'s and `NN64`'s `signed`;
- `Char`'s `codePoint`;
- the top-level `char`.

The ones over `NN32`, `NN64` and `Char` name the transfer helpers themselves (identity functions that the checker reads at those types). `signed` of a value in the upper half wraps to negative. `char` accepts a code point outside 0..1114111 without error, as the glue did (R-857).

**Conditions:** Located in `FortressLibrary.fss` (`ZZ64`, `ZZ`, `NN64`, `char`) and `FortressBuiltin.fss` (`NN32`, `Char`).

**Consequence:** These conversions now run on both paths. `char`'s missing range check is the glue's behaviour, kept on purpose.

**Evidence:** `tests/NativeHelperFamilySmallWalk.fss`, `compiler_tests/NativeHelperFamilySmallCompiled`. Detail: `rung-natives-small/REPORT.md`.

**Could not resolve:** "The four over `NN32`, `NN64` and `Char`" does not name the four. I inferred two `signed`s, `codePoint` and `char`. Minor wording.

## F-309: `ForeignJava` reads every public method of a helper class once per JVM

**Established:** `ForeignJava` builds the Fortress api of a Java class from all of its public methods, once per JVM, at the first `import java` that reaches the class, and keeps that reading. Each compile that builds the foreign api writes the class's wrapper in `nativewrapper_cache/` again, from its own reading. So a helper's Fortress type must not depend on which binding names it. If it did, whichever component imported the class first would fix the type, and compiled code sharing the wrapper would break.

**Conditions:** The tree as it stands has no such dependence; every reader reads a helper the same way.

**Consequence:** Never design a reading of a helper's type that depends on the binding's declared types.

**Evidence:** A probe prototype that read helpers at their binding's types: the reading changed with import order, and `javap` showed the wrapper rewritten. No test. Detail: `plan-24/probes/hard-set.md` §4.2 "2a".

**Could not resolve:** Clear. (It says "public method", while F-106 says the generator wraps public, protected and package methods. I note this under F-106.)

## F-310: Every native binding of value object `RR32` names a helper

**Established:** `RR32` has 51 bindings, all to helpers:
- 50 name 47 `simpleFloatArith` helpers over `float`. Walk carries `RR32` in a `float` and the checker reads `float` as `RR32`, so each binding fits directly.
- `asRR64` names `simpleDoubleArith.floatToDouble`.

Values match the glue `RR32`'s. No prelude file imports `simpleFloatArith`.

**Conditions:** The distance stage checks these bindings; the count stage does not, since `RR32` is in `FortressBuiltin`.

**Consequence:** Prelude-based compiled tests do not exercise `simpleFloatArith`; only the family tests do.

**Evidence:** `tests/NativeHelperFamilyRR32Walk.fss`, `compiler_tests/NativeHelperFamilyRR32Compiled`. Detail: `rung-natives-rr32/REPORT.md`.

**Could not resolve:** "fits as a bare string" ("bare" is undefined; I could infer it). "the glue class `RR32`'s" has the same two readings as F-303. Unclear wording, minor.

## F-311: The getters `asRR64` of six types name helpers that answer `RR64`

**Established:**

| Type | Its `asRR64` names |
|---|---|
| `ZZ32` | `intToDouble` |
| `RR32` | `floatToDouble` |
| `NN32` | `unsignedIntToDouble` |
| `ZZ64` | `longToDouble` |
| `ZZ` | `toDouble` |
| `NN64` | `simpleUnsignedLongArith.unsignedLongToDouble` |

Walk's values are unchanged. Each type's api declares the getter, and the revised specification writes conversion as `x.asRR64` (P-165).

**Conditions:** None stated.

**Consequence:** To convert a number to `RR64`, write `x.asRR64`.

**Evidence:** `tests/NativeHelperFamilyAsFloatWalk`, `compiler_tests/NativeHelperFamilyAsFloatCompiled`; for `NN64`, the Unsigned family tests. Detail: `rung-natives-asfloat/REPORT.md`.

**Could not resolve:** The helper classes are given only for `NN64` (and for `RR32` in F-310). Minor. Clear.

## F-312: `DIV`, `REM` and `MOD` on the five integer types throw `DivisionByZero` at a zero divisor

**Established:**
- `REM` and `MOD` name these helpers on both paths: `intRem`/`intMod`, `longRem`/`longMod`, `unsignedIntRem`/`unsignedIntMod`, `unsignedLongRem`/`unsignedLongMod` (through the transfers), and `simpleArbitraryPrecisionArith.rem`/`mod`. They keep the glue's values, checked on 626 operand pairs under walk.
- `REM` is the remainder of truncating division. `MOD` is the remainder of floor division and takes the divisor's sign. On the natural numbers the two are equal.
- Under walk, every type's `DIV` also raises `DivisionByZero`: `ZZ64`'s through `longOverflowingDiv`, `ZZ`'s through `div`.
- On the compiled path, a helper raises by simple name, which maps to the library in use (F-336). Walk raises the library's `DivisionByZero` (F-24).

**Conditions:** A zero divisor.

**Consequence:** Division by zero on these types is catchable. It does not end the run.

**Evidence:** Eleven walk tests: `<type>RemainderByZeroWalk` and `<type>DivisionByZeroWalk` for each of the five types, plus `NativeHelperFamilyRemainderWalk`. One compiled test, `NativeHelperFamilyRemainderCompiled`. Detail: three rung reports.

**Could not resolve:**
- The title says `DIV` throws at zero with no path qualifier, but the body says it for `DIV` only "under walk", and names no compiled `DIV` test. Does `DIV` by zero raise `DivisionByZero` on the compiled path, against the prelude and against the one library? Two readings: everywhere, or confirmed only under walk. Unclear wording.
- The `DIV` helpers of `ZZ32`, `NN32` and `NN64` are not named. Minor.

## F-314: `GCD`, `LCM`, `partitionL`, `CHOOSE`, `cmp` and `nanoTime` name 18 new helpers

**Established:** 18 new helpers, none with static state, sit at the ends of the five arithmetic classes:
- `GCD` and `LCM` on the five integer types;
- `partitionL` on the four fixed-width types;
- `CHOOSE` on `NN64` and `ZZ`;
- `ZZ`'s `cmp`;
- `nanoTime`.

The fixed-width types share one unsigned Euclid, `simpleUnsignedLongArith.unsignedLongGcd`. The helpers keep the glue's values, except `ZZ`'s `CHOOSE` out of range, which follows F-316. They carry out P-58, P-70 (`GCD`/`LCM` nonnegative) and P-73 (fixed-width overflow under walk, unsigned too). `nanoTime` answers `ZZ64` in the one library but `RR64` in the prelude, so its type differs between the paths (R-75).

**Conditions:** None stated beyond the `CHOOSE` exception.

**Consequence:** Expect `nanoTime`'s type to differ between the paths until the switch-over. These helpers hold no state (compare F-337).

**Evidence:** `tests/NativeHelperFamilyDivisorsWalk.fss`, `compiler_tests/NativeHelperFamilyDivisorsCompiled`. Detail: `rung-natives-divisors/REPORT.md` §1 and §5.

**Could not resolve:**
- `partitionL` is not explained, and the skill does not name it. A library concept I lack.
- What `ZZ`'s `CHOOSE` answers out of range depends on F-316, which the entry does not gloss. The entry does not stand alone on this point.

## F-321: Against the one library, the checker reads a helper's whole class, so a `systemOps` binding fails

**Established:** Where the checker checks the one library, it builds the api of every public method of the helper's class (`ForeignJava.recurOnClass`, the team's code). `systemOps.getArgs` answers `FStringVector`, which maps to `StringVector`, a type the one library does not declare. So any binding that names any `systemOps` method stops its component with 'FortressBuiltin.StringVector is undefined.' A binding passes only if every method of its class maps to one-library types. That is why `natLineSeparator` names `stringOps.lineSeparator`. No one-library binding names `systemOps`: `getEnvironment` and `getProperty` use `stringOps`, and `args` uses `programArgs`. Checked alone, `System` passes the checker (rc=0 on `ee14222d`). Neither gate stage reads `System`.

**Conditions:** Only where the checker checks against the one library. The compiled tests check against the prelude, which declares `StringVector`.

**Consequence:** Bind only a helper whose whole class maps to one-library types. Never bind `systemOps` from the one library.

**Evidence:** No test. The distance stage, with `natLineSeparator` pointed at `systemOps`, printed the message and "File FlatString.fss has 1 error." Detail: `rung-string-natives/REPORT.md`; `rung-system-natives/REPORT.md`.

**Could not resolve:** "Where it checks the one library" could include a `FORTRESS_LIBRARY=one` compile, or only the stages. The entry says no test checks it "since compiled tests check against the prelude", but `one_library_tests/` compile against the one library. Two readings. Unclear wording.

## F-322: The checker reads a helper's Java `String` parameter as the one library's `String`, which walk refuses

**Established:** Against the one library, the checker maps a helper's Java `String` parameter to the one library's `String`. Walk refuses a helper parameter declared `String`, because a Java `String` cannot hold a non-flat string. So the stages pass a binding that walk refuses. No current binding does this, so the gap has no site today. After the switch-over, compiled code will need to get a Java string from one-library values, so the compiled path must flatten; that is neither designed nor probed.

**Conditions:** The count and distance stages, against the one library.

**Consequence:** Do not declare a helper parameter `String`. The stages will not catch it; walk will. Flattening on the compiled path is still to build.

**Evidence:** Read in the code (`NamingCzar` `oneLibraryForeignJavaTranslations`; `StaticNativeApp.javaForParameter`). Detail: `rung-string-natives/REPORT.md` "Decisions" item 2; `reviews/string-natives-2026-11-05.md`.

**Could not resolve:** "the compiled path must flatten as walk does". Walk refuses such a parameter, and `interpreter.md` says the library flattens in Fortress with `asFlatString`. So "as walk does" could mean walk's loader, or the library's Fortress overloads. Two readings. Unclear wording.

## F-323: The natives that no bare helper reaches take an `RR64`, convert in Fortress, or name one-line helpers

**Established:**
- `random`, `RR64`'s `atan2`, `printThreadInfo` and `RR64`'s `^` take an `RR64`. Coercion reaches it from a `ZZ32`, an `RR32` or a numeral; any other number type converts with `x.asRR64`.
- `RR64`'s power over `AnyIntegral` converts its exponent with `asRR64`. Beside it, a public bare `^` at `ZZ32` names `doublePowInt`.
- Six natives get new one-line helpers that compute as their glue did:
  - the mixed powers of `RR64` and of `RR32`;
  - `RR64`'s floor and ceiling brackets;
  - `FlatString`'s `=`;
  - `flatConcat` at a `Char`, except past U+FFFF, where it now adds one code point on both paths.
- `printThreadInfo` at `RR64` is Fortress code through `asString`, so a numeral prints as `3.0`.

**Conditions:** Only these natives, whose types are not carried in a Java type or for which no existing helper fits.

**Consequence:** To pass another number type to these, write `x.asRR64`. Expect `printThreadInfo(3)` to print `3.0`.

**Evidence:** `tests/NativeHelperFloatMixedWalk`, `tests/NativeHelperRationalArgumentWalk`, `compiler_tests/NativeHelperFamilyFloatMixedCompiled`. Detail: `rung-natives-float-number/REPORT.md` §1, §5, §6.

**Could not resolve:**
- "the floats' over `Number` and `AnyIntegral`": `random` and `printThreadInfo` are top-level functions, not methods of a float type, yet they seem to belong to this group. Unclear wording.
- "mixed powers" is undefined. I guess base and exponent of different types. Unclear wording.
- `printThreadInfo` is listed among the natives that "take an `RR64`", then called Fortress code, not a native. Is it a native at `RR64` or not? The unnumbered string-natives entry below makes it a native over `FlatString` too. Two readings; I settled on "a Fortress overload at `RR64` that calls the `FlatString` native".

## F-327: The integers' shifts and powers over `AnyIntegral` convert their count in Fortress and call public bare bindings

**Established:** For `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ`, `LSHIFT`, `RSHIFT` and `^` over `AnyIntegral` (and `ZZ`'s `shift`) are Fortress code around a public bare binding, declared in the api:
- the shift count is `ZZ32` for `ZZ32`, `NN32` and `ZZ`, and `ZZ64` for `ZZ64` and `NN64`;
- the exponent is always `ZZ32`.

The private helpers `shiftCount32`, `shiftCount64`, `powerCount32`, `countNN32` and `exponentNN32` copy the glue's behaviour: a shift count saturates, and an exponent keeps its sign and parity. A `ZZ` count is clamped in `ZZ` and then read with `.asZZ32`; a `ZZ32` count goes straight to the binding. P-69 and P-153 hold on both paths. The walk guard's expected values are the glue's.

**Conditions:** At these declarations.

**Consequence:** A big count or exponent is clamped before it reaches the helper, with the glue's semantics.

**Evidence:** `tests/NativeHelperShiftPowerWalk`, `compiler_tests/NativeHelperFamilyShiftPowerCompiled`. Detail: `rung-natives-shift-power/REPORT.md`.

**Could not resolve:**
- "narrow headers" (I read it as specific parameter types).
- "P-153 (the integer power by its base)": I cannot tell what rule that names. Is the power chosen by its base's type, or computed by repeated multiplication of the base? Unclear wording or a concept I lack.
- "a ZZ64 count (ZZ64, NN64) and a ZZ32 exponent" could be read as a `ZZ32` exponent only for `ZZ64` and `NN64`. I read it as all five. Minor.

## F-328: Walk answers `stringOps.typeName` and `equality.sEquiv` with its own operations

**Established:** The one library binds `Object.ilkName` to `stringOps.typeName`, and `SEQV` over `Any` to `equality.sEquiv`. Before looking for a helper, walk's loader maps these two names to its own `ObjectPrims$ClassName` and `AnyPrim$SEquiv`, through the table `OWN_OPERATIONS` (which also holds `runtime`'s six names), so the two helpers never load under walk. `Object.asString` is `self.ilkName`. Walk names each type by its own name, also inside static arguments, tuples and arrows: the number objects carry their own names, and a string object keeps its own name.

**Conditions:** Walk only.

**Consequence:** A change to those two helpers does not affect walk. Test it on the compiled path.

**Evidence:** `tests/AnyNativesIntrinsicWalk`, `compiler_tests/AnyNativesIntrinsicCompiled`. Detail: `rung-any-carrier/REPORT.md`.

**Could not resolve:**
- "ilk" / `ilkName` is not in the skill. I read it as "the name of a value's run-time type". A language concept I lack.
- "though walk instantiates a generic at its trait (F-344)": which generic, and which trait? I could not tell what this qualifies. Unclear wording.

## F-332: The one library's I/O streams are plain Fortress objects over `JavaBufferedReader` and `JavaBufferedWriter`

**Established:**
- `stdOut`, `stdErr`, `Writer`, `BufferedWriter`, `stdIn`, `FileReadStream`, `Reader` and `FileWriteStream` are Fortress objects. Each holds a Java-backed value in its field `under`.
- The two traits' methods and factories are natives on `fileOps`: 8 methods and 2 factories for the reader, and `write`s, `flush`, `close` and 3 factories for the writer.
- Walk carries the traits in `FortressBufferedReader` and `FortressBufferedWriter`, through `FortressBuiltin`'s private native objects, and the checker reads those classes back as the traits.
- `uncheckedReadChar` gives -1 at end of input by checking `eof`, because `jbrRead` gives 0 there.
- `BufferedWriter` has no buffer of its own, though its api takes a size (a worker's choice).
- `FileWriteStream`'s write of a non-flat string does one write and no flush, while `Writer` flushes (a judge's choice).
- A missing file raises `FileNotFoundException`; a read after `consume` raises `IOFailure`. Walk catches both. The compiled path against the prelude catches both. Against the one library, only `FileNotFoundException` is tested.

**Conditions:** As stated per path and library.

**Consequence:** I/O on both paths goes through `fileOps`. `IOFailure` under the one library on the compiled path is untested.

**Evidence:** `tests/NativeHelperReaderWalk`, `NativeHelperWriterWalk`, and three compiled tests. Detail: `rung-io-reader/REPORT.md`, `rung-io-writer/REPORT.md`.

**Could not resolve:**
- "its loader takes the trait by its name through `FortressBuiltin`'s private native object": I cannot tell how the trait is taken through the object. Unclear wording.
- "walk-world table" (see the top of this report).
- "a choice of the reader's judge" and "a worker's choice": the roles are undefined, and I cannot tell whether a worker may revisit these choices.

## F-333: The one library's arrays keep their elements in a Java-backed store, which walk answers with `AtomicArray`

**Established:**
- `NativeArray` is a plain component. `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` in the field `mem` and read through `cast[\T\]`. `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`; it is in the api, but no factory chooses it (P-84, P-85).
- The stores' 7 bindings name `arrayOps` over the compiled `FortressArrayStore` (an `Object[]`) and `FortressRR64ArrayStore` (a `double[]`). The compiled transaction keys an element by array and index.
- Walk answers each `arrayOps` name with its own `ArrayOps$<name>`, over an `AtomicArray` or a `double[]`, and refuses an unknown name at load.
- A second initialisation of an element is ignored, by walk's store and by `FortressArrayStore` (R-466). The two `RR64` stores write it and answer `true`, as the glue did.
- The old glue array classes stay in the tree, unreferenced (a worker's choice), and so do the reader's and writer's glue classes.

**Conditions:** One library.

**Consequence:** Test an edit of `FortressArrayStore` with `ArrayStoreJUTest`, since walk does not run it.

**Evidence:** `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `rung-array-store/REPORT.md`.

**Could not resolve:**
- "ignored in both arrays, by walk's store and by `FortressArrayStore`": "both arrays" could mean the two object arrays, or walk's and the compiled store. Is the `RR64` stores' different behaviour intended or a defect? The entry does not say. Two readings.
- `cast[\T\]` is not explained. Minor.

## F-336: A compiled helper's raise builds the exception of the library in use

**Established:** `Utility.makeFortressException(name, msg)` looks up the exception class through `LibraryNames` (the prelude's, or the one library's under the selection). It passes the message as an `FJavaString` to the constructor over that library's `String`. An exception object with no value parameters and no such constructor (`IntegerOverflow`; the one library's `IOFailure` and `FileNotFoundException`) is used as the singleton `ONLY`, without the message. Tested: against the prelude, `FailCalled`, `FileNotFoundException` and `IOFailure` reach a `catch`; against the one library, `IntegerOverflow` and `FileNotFoundException` do. Under walk, a helper's raise becomes the library's object of the same name, without the message.

**Conditions:** The compiled path, per library.

**Consequence:** A message is kept only where that library's exception has a constructor over its `String`.

**Evidence:** `HelperRaiseMessageCompiled`, `HelperRaiseSingletonCompiled.test`, `one_library_tests/OneLibraryCatchHelperRaises.test`, `OneLibraryRunHelperRaiseSingleton.test`. Detail: three rung reports.

**Could not resolve:** "as the tests show" lists only some exceptions. It does not say whether `DivisionByZero`, the case that F-312 relies on, reaches a `catch` on the compiled path. I assume the mechanism is general, but the entry does not confirm it. Unclear scope.

## F-337: The compiled class loader loads each helper class itself

**Established:** `InstantiatingClassloader.mustUseSystemLoader` lists `MainWrapper` but no helper class. So each helper class is loaded by the instantiating loader, and a static that the compiled main sets on a helper class is a different copy from the one the helper reads. `systemOps.getArgs` and `programArgs.count` and `at` read `MainWrapper.cachedArgs`, which both the compiled main and walk's driver set.

**Conditions:** The compiled path.

**Consequence:** Keep run-time state on a class that the loader delegates to the system loader (as `MainWrapper`), never on a helper class's own static.

**Evidence:** A demonstration: with arguments `a b`, a static on `programArgs` gave count 0, and `MainWrapper.cachedArgs` gave 2. Tests: `compiler_tests/NativeHelperProgramArgsPassedCompiled` (count 2) and `NativeHelperProgramArgsCompiled` (count 0). Detail: `rung-system-natives/REPORT.md`.

**Could not resolve:** Clear.

## F-106: The native-wrapper generator wraps public, protected and package methods, and skips private ones

**Established:** For a class that `import java` names, the generator wraps every public, protected and package method, static or instance. It skips private methods, constructors, static initializers, and any method with `byte`, `short` or an array type in its signature. A wrapped method whose type has no Fortress counterpart makes it refuse the whole import (R-368). So every non-private, non-skipped method of such a `nativeHelpers` class must map to Fortress. A class that no `import java` names is exempt (as `systemHelper.setFinalStatic(Field, Object)`).

**Conditions:** Classes named by `import java`.

**Consequence:** Give every non-private method of a helper class a mappable signature.

**Evidence:** A rebuild showed the whole import refused (`rung-default-rendering/REPORT.md`). The skips were read in `FortressMethodAdapter.visitMethod` and `SignatureParser.unsayable`. `compiler_tests/NativeHelperPrivateUnmappedCompiled` gates the private skip.

**Could not resolve:**
- **This entry contradicts the skill.** `references/compiler.md`, "Natives", says: "The wrapper generator wraps every method of a class that it is given, the private methods too … So give every method of a helper class a signature that maps to Fortress, also a private method." The entry says private methods are skipped, and names a test that gates the skip. A worker who has both cannot tell which rule to follow. Contradiction, not unclear wording.
- Does the rule also cover a class reached only through `builtinPrimitive`'s synthetic `import java` (F-298)? I assume so, but the entry says "names in `import java`". Minor.
- F-309 says `ForeignJava` reads public methods; this entry says the generator wraps public, protected and package methods; F-321 says the checker needs "every method" of the class to map. Which set has to map for the checker, and which for the generator? Unclear across entries.

## F-421: `Integral` in the one library defines `DIVREM` and `DIVMOD` with their bodies

**Established:** `Integral` defines `DIVREM` and `DIVMOD`. `DIVMOD` takes the truncating quotient and steps it down by one where `MOD` and `REM` differ, so it overflows only where the pair does not fit (for example, `ZZ32`'s minimum `DIVMOD -1`). Both raise `DivisionByZero` at zero. The prelude declares neither. The entry also says:
- the one library's `CMP` agrees with `<`;
- `LEXICO` at `Unordered` follows the specification's table;
- `Maybe` has the getter `isNothing`.

**Conditions:** One library only.

**Consequence:** `DIVREM` and `DIVMOD` are not available on a prelude-based compiled path.

**Evidence:** Sources in `FortressLibrary.fss` and two specification sections. Tests: `tests/ExclusionRemainderRungH.fss`, `DivRemDivModWalk.fss`, `LexicoUnorderedWalk.fss`, `MaybeIsNothingWalk.fss`. Detail: `rung-library-numbers-comparisons/REPORT.md` and `SKEPTIC.md`.

**Could not resolve:**
- The entry holds four subjects (`DIVREM`/`DIVMOD`, `CMP`, `LEXICO`, `Maybe.isNothing`). Its title names only the first, and none of it is about natives. Unclear structure.
- "`LEXICO` at `Unordered` … a total comparison gives itself, and `EqualTo` gives `Unordered`": the order of the operands is not given (`Unordered LEXICO x`, or `x LEXICO Unordered`?), and "total comparison" is not defined. A language concept I lack, and unclear wording.

## F-180: `import java` is wired on walk, but gaps stop it and no test uses it

**Established:** A hand-written `import java` under walk goes through `ForeignComponentWrapper` and `ClosureMaker`, but four gaps stop it. A probe closed the original five with six patches. Gap 1, the type table, is now closed, so a component with one import stops at gap 3 ('Non-top-level reference to imported …', R-845). P-58 chose `builtinPrimitive` instead, and both halves of it are built. Through a hand-written `import java`, a helper's raise ends walk's run with a `FortressImplementationError` unless the gap-5 patch is applied. A helper over compiled-path classes (such as `FZZ32Vector`) cannot take walk's values. The gap-5 patch is recoverable with `git show`.

**Conditions:** Walk, hand-written `import java` only.

**Consequence:** Do not use hand-written `import java` on walk; use `builtinPrimitive`.

**Evidence:** The probe. Detail: `natives-shape.md` §1, `natives-binding-probe.md` §1, `rung-natives-compiled/SKEPTIC.md`.

**Could not resolve:**
- Gaps 2 and 4 are never described, so the reader cannot know what they are.
- Why a one-import component stops at gap 3 rather than gap 2 is unexplained.
- Is closing the four remaining gaps wanted work, or abandoned now that P-58 chose another way? The entry does not say. Unclear wording.

## F-183: Against the prelude, the only array-like types are `ZZ32Vector` and `StringVector`

**Established:** Two hand-written Java classes, declared only in the prelude and absent from the specification, are the prelude's only array-like types. Element access is boxed. No gated test makes or indexes a `ZZ32Vector` at run time. Gated tests make and render a `StringVector`, and read `args`, which is a `StringVector`. Either type passed to a generic object's constructor fails at load (descriptor class `RTTIv` where `RTTIc` is expected; R-408). Under the one library, arrays use `FortressArrayStore`. A helper cannot take a Java array (F-106).

**Conditions:** Against the prelude.

**Consequence:** Do not build on these vectors; do not pass them to generic constructors.

**Evidence:** `compiler_tests/DefaultRenderRungS`, `Compiled2`, `XXXVecCtorLoad`. Detail: `vectors.md` §1, §3, §6, §7.

**Could not resolve:** `RTTIv`, `RTTIc` and "stamped code" are undefined runtime terms. A concept I lack; not needed for the conclusion.

## F-299: Walk loads a `builtinPrimitive` string that names a static helper

**Established:** Walk's half of P-58. `StaticNativeApp` calls the helper overload whose Java types carry the declared types, with `self` first, and raises a helper's `fortress.<Api>$<Name>` as the library's `<Name>`. It refuses at load a string that names no helper, or fits none, or a declared type (`self`'s included) that no Java type carries. For 15 names, walk runs its own operations instead and loads no helper: 8 through `OWN_OPERATIONS`, plus `arrayOps`' 7. Only the library's own `FlatString` carries `self` in a Java `String`; a program's own type of that name does not.

**Conditions:** Walk.

**Consequence:** Follow `interpreter.md`, "Natives", for the carriers and the refusals.

**Evidence:** `tests/NativeHelperBindingWalk.fss` and the other walk tests listed, the refusal tests included. Detail: `rung-natives-walk/REPORT.md`, `rung-natives-self/REPORT.md`.

**Could not resolve:** Clear.

## (unnumbered) The one library's top-level string natives are each a native over `FlatString` beside an overload over `String`

**Established:** `printThreadInfo`, `printWithThread`, `printlnWithThread`, `getEnvironment` and `getProperty` are each a native over `FlatString`, beside an overload over `String`. The overload is a `typecase` on `asFlatString`, with a `fail` in its `String` arm. These five, `FlatString`'s 13 methods, `natLineSeparator` and `match` make the 20 string bindings that name helpers. The `fail` arm is the rung judge's default, which can be undone.

**Conditions:** One library.

**Consequence:** A non-flat string is flattened in Fortress before the native is called.

**Evidence:** `tests/NativeHelperStringRopeWalk`, `compiler_tests/NativeHelperFamilyStringCompiled`. Detail: `rung-string-natives/REPORT.md`.

**Could not resolve:**
- **The entry has no number**, so it cannot be cited as `F-…`. `records.md` requires one.
- "a default of the rung's judge that can be undone": by whom, and under what condition? Unclear.
- `match` is not identified. Minor.

## F-308: A binding over `NN32`, `NN64` or `Char` compiles through the six transfer helpers

**Established:** Where a declaration says `NN32`, `NN64` or `Char` and the helper uses `int` or `long`, the F-298 rewrite wraps that argument, or the call, in the matching transfer helper. Walk needs none. There are exceptions:
- no transfer for a helper overloaded at the same arity (R-885);
- no transfer for `self` in a generic owner, which no binding meets;
- the declared type is read by its simple name (R-886).

The transfers are identities, so the checker accepts any helper, a signed one included: `NN32`'s `<` bound to `intLT` answers `true` for 2^31 < 1, as walk does.

**Conditions:** The compiled path, at those three types.

**Consequence:** Test such bindings on both paths, at values where signed and unsigned readings differ.

**Evidence:** `compiler_tests/NativeHelperTransferCompiled` and four family guards. Detail: `rung-natives-hard/REPORT.md`, `SKEPTIC.md`.

**Could not resolve:** Whether R-886 (read by simple name) is a known defect, and what it breaks (perhaps a program's own type named `NN32`?), is not said. Minor.

## (unnumbered) Every native binding of the objects `NN32`, `NN64` and `Char` names a helper

**Established:** Read in the objects, `NN32` has 31 strings, `NN64` 32 and `Char` 41, and all name helpers. Leaving out F-307's three and `NN64`'s `asNN32` leaves 100. The guards check that 93 of them read their operands unsigned or as characters. `Char`'s `asExprString` (`simpleChar.charToExprString`) and the six shifts and powers have their own tests. Under walk, the 93 keep the glue's values.

**Conditions:** None stated.

**Consequence:** Signed and unsigned readings of these types are guarded on both paths.

**Evidence:** Four compiled and four walk family tests. Detail: `climb-batch-27/RECORD.md`, `rung-natives-hard/REPORT.md`.

**Could not resolve:** **The entry has no number.** Otherwise clear (the arithmetic checks: 104 − 4 = 100 = 93 + 1 + 6).
