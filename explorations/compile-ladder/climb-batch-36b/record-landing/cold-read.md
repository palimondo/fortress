# Cold read: record-landing/clean.txt

Read with only `CLAUDE.md`, the `fortress-repo` skill's core and its `references/compiler.md` and `references/specification.md` (looked up for "count stage", "distance stage", "transfer helpers", "payload classes", "revision form"). 17 entries: 16 facts, 1 position.

## F-324 (fact)

- **Established:** In the one library, `trait Number` is empty: its `comprises` clause, `asFloat`, `=` and `exactValue` were removed. Each of the eight number types declares, in its api, `getter asRR64(): RR64` (abstract in `QQ`); nobody declares `asFloat`. For each of 21 coercions there is a pair of `=` declarations (42 in all), so mixed-type numbers joined by a coercion compare by value. Otherwise `=` falls back to `a SEQV b`, or the program writes `x.asRR64 = y`. The vector norm is declared once per number type. A program's own number type compares by its own `=` or the `SEQV` fallback.
- **Conditions:** The one library (`Library/FortressLibrary.fss/.fsi`); not stated for the compiler's prelude.
- **Consequence:** Do not call `asFloat` or rely on `Number`'s `=`; to compare numbers of types no coercion joins, convert explicitly with `.asRR64`. Expect a cross-type `=` without a coercion to be identity (`SEQV`), likely `false`, not an error.
- **Evidence:** Eight walk tests, `one_library_tests/OneLibraryAsRR64Getter`, the team's `ReflectiveQuickCheckTest`; reports `rung-number-open/REPORT.md` and `rung-as-rr64-getter/REPORT.md`.
- **Could not resolve:**
  - "P-160's second step": the step is not described here; unclear wording (dependency on an entry not given).
  - "`QQ`'s abstract": reads as "QQ's getter is abstract", but could mean "QQ's abstract declaration (trait)". Unclear wording.
  - "the 21 coercions": which coercions are meant is not listed; I assume every `coerce` between the eight types. Unclear wording.
  - "the reflective generator chooses among the five former listed types": I could not tell what the reflective generator is (the QuickCheck test's value generator?) or which five types (the former `comprises` list of `Number`?). Both a missing concept and unclear wording.
  - "the fallback `a SEQV b`": where the fallback `=` is declared (on `Any`? on `Number`, which now declares nothing?) is not said. Unclear wording.

## F-336 (fact)

- **Established:** On the compiled path, when a native helper raises a Fortress exception (`Utility.makeFortressException(name, msg)`, and `(name, e)`), it finds the exception class by its simple name through the class path's `LibraryNames`, so it gets the prelude's class or, with the one library selected, the one library's. It passes the message as an `FJavaString` to a constructor over that library's `String`. If the exception has no such constructor (an object without parameters, as `IntegerOverflow`, or the one library's `IOFailure` and `FileNotFoundException`), it raises the object itself, the static field `ONLY`, with no message. Under walk, a helper's raise becomes the library object of the same name, also without the message.
- **Conditions:** Raises from compiled native helpers; both libraries; walk only for the last point.
- **Consequence:** A `catch` of these exceptions works on the compiled path under both libraries. Do not assert on a helper's message where the exception is a parameterless object, nor under walk.
- **Evidence:** `compiler_tests/HelperRaiseMessageCompiled`, `HelperRaiseSingletonCompiled.test`, two `one_library_tests`; `Utility.java:40-70`; three report sections.
- **Could not resolve:**
  - "`LibraryNames`" and "`FJavaString`": run-time classes not in the skill. Missing concept, but the sentence is usable without them.
  - "under the selection": I read it as `FORTRESS_LIBRARY=one`, only by matching F-396's use. Unclear wording.
  - The list "`FailCalled`, `FileNotFoundException` and `IOFailure` reach a `catch` against the prelude, and its `IntegerOverflow` and `FileNotFoundException` against the one library": does it mean only these are shown to work (by the tests), or that `FailCalled` and `IOFailure` do not reach a catch under the one library? Unclear wording; it reads two ways.
  - "the object itself, the class's field `ONLY`" against the skill's `compiler.md` (ledger row 1103), which says such an object is "a second instance of the object" and `e SEQV IntegerOverflow` is `false`. Is row 1103 now fixed by this entry, or does "the object itself" mean something else? Unclear; the entry and the skill disagree.

## F-396 (fact)

- **Established:** With `FORTRESS_LIBRARY=one`, the one library's fourteen components compile to jars, and programs compiled against them run on the compiled path with the JVM verifier on (e.g. `Hello`, varargs calls, a reduction over a range, string comparison). The run time has two sets of classes under the same names: `ProjectFortress/build` for the prelude, `ProjectFortress/build-one` (from `src-one`, built by `ant compileAll`) for the one library, which goes first on the class path when the one library is selected. The one library's seven number types, `Boolean`, `Char` and `FlatString` are compiled as objects over payload classes; all are value objects except `FlatString`, a reference object. Known departures from walk under the one library, each a ledger row: `println` of a number or boolean (1098); reduction over a zip of two lists, `=` of two lists (1137); `Vector` `+`/`-` (643) and `copy` (1138); failing `assert` with message gives `AbstractMethodError` (1140); `s[2:]` gives `AbstractMethodError` (1149); an array literal of radix-point numerals at a declared `RR64` array type is refused by the checker (1151).
- **Conditions:** Compiled path, one library; the onelibrary test track compiles the fourteen components first in one `.test` (`OneLibraryJUTest.java:44`).
- **Consequence:** A one-library compiled test may not use the six listed constructs; rebuild `build-one` with `ant compileAll` after editing `src-one`. Tests in that track depend on the components test running first.
- **Evidence:** Nine `one_library_tests/*.test`; two reports.
- **Could not resolve:**
  - "seven number types": the skill and F-324 say eight number types. Which one is missing here (`QQ`, abstract?) is not said. Unclear wording.
  - "which the export check's rule decides as much as the code generator (row 1098)": "export check" is not in the skill. Missing concept, and the clause does not say what the rule decides.
  - "A call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM (F-408)": I could not see why this sentence is in this entry, or what "in every JVM" contrasts with. Unclear wording.
  - "The track compiles the fourteen first since its programs use them" repeats an earlier sentence; harmless.
  - "the onelibrary track": read as the test track of `one_library_tests/`. Unclear wording but likely right.

## F-410 (fact)

- **Established:** In the one library's run-time classes, `FValue.asString` is typed at the library's `String` (through a stub interface in `src-one/fortress/FortressLibrary.java`), so `asString` called in a generic body on a payload class runs the object's own getter. `FValue.toString` reads a string's `asFlatString`. An uncaught exception is reported by its own `asString`, which `FException` computes when the report first needs it, not when the exception is thrown.
- **Conditions:** Compiled path, one library.
- **Consequence:** The skill's `compiler.md` lines for ledger rows 1101 (`u.asString` in a generic body, `NoSuchMethodError`) and 1102 ('Bogus value from FValue.asString()') appear no longer true under the one library; a test may now assert an uncaught exception's report text. A throw does not run `asString`.
- **Evidence:** Five `one_library_tests/*.test`; report items 1-2 and a SKEPTIC finding.
- **Could not resolve:**
  - "beside the others": others what (other stub interfaces)? Unclear wording.
  - "a self-answering string": not defined; I guess a string object whose `asString` returns itself. Missing concept or unclear wording.
  - "in a root task where the report prints outside the pool": does the lazy text apply only in a root task, or is this the reason it must be lazy (the report prints outside the fork/join pool)? Reads two ways. Unclear wording.
  - "F-336 gives a helper's raise of an object without value parameters, the object itself under either library": a cross-reference whose bearing on this entry is not stated. Unclear wording.

## F-411 (fact)

- **Established:** The one library declares top-level `OPLUS` (⊕), `NAND` (⊼), `NOR` (⊽) over two `Boolean`s, and `majority` over three, beside `<->`, `EQV`, `NEQV`. `OPLUS` is `XOR`; `NAND`/`NOR` are `NOT` of `AND`/`OR`; `majority` is true when at least two arguments are. Walk and the compiled path under the one library run them. The specification has them as methods of `Boolean`; the one library keeps top-level form (F-403), a default the curator has not decided. `NOR` follows the trait's property, not the specification entry's prose, which wrongly describes `OR`. The prelude has no `majority`.
- **Conditions:** One library, both paths; `majority` only under the one library.
- **Consequence:** A program calling `majority` compiles only with `FORTRESS_LIBRARY=one`. The top-level form is open to a curator decision; treat it as a default, not settled.
- **Evidence:** `tests/BooleanOplusNandNorMajorityWalk.fss`, `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test`; report sections.
- **Could not resolve:**
  - "the trait's properties" / "the trait's property": which trait (the specification's `Boolean`, or an algebra trait such as a boolean algebra) is not named. Unclear wording.
  - "its entry's typeset sentence": read as the specification entry's prose for `NOR`. Unclear wording but resolvable.
  - "the compiler's prelude the three operators": read as "the prelude declares the three operators as methods of `Boolean`". Elliptical, likely right.

## F-323 (fact)

- **Established:** The float natives that took a `Number` or `AnyIntegral` are now declared at `RR64` or convert in Fortress. `random`, `RR64`'s `atan2`, `printThreadInfo` and `RR64`'s `^` take an `RR64`; a `ZZ32`, `RR32` or numeral reaches them by coercion, other types by `x.asRR64`. `RR64`'s power over `AnyIntegral` converts the exponent with its own `asRR64` and calls a public `^` at `ZZ32` bound to `simpleDoubleArith.doublePowInt`. Six more bindings (`RR64`'s and `RR32`'s mixed powers, `RR64`'s floor and ceiling brackets, `FlatString`'s `=` and `flatConcat` at a `Char`) name new one-line helpers that compute as the glue did; `flatConcat` of a character beyond U+FFFF keeps only the low 16 bits (row 872). `printThreadInfo` at `RR64` goes through `asString`, so a numeral prints as `3.0`.
- **Conditions:** The one library's natives; both paths (walk and compiled tests named).
- **Consequence:** Pass an `RR64` (or a coercible value) to these functions; write `.asRR64` for other number types. Do not assert correct output of `flatConcat` past U+FFFF.
- **Evidence:** `tests/NativeHelperFloatMixedWalk`, `tests/NativeHelperRationalArgumentWalk`, `compiler_tests/NativeHelperFamilyFloatMixedCompiled`; report sections 1, 5, 6.
- **Could not resolve:**
  - "group 3's six": "group 3" is not defined anywhere I may read; I counted six items in the later list and assume those. Unclear wording.
  - "a public bare `^` at `ZZ32`": "bare" is not defined (a `^` with no body but the binding? not overloaded?). Unclear wording.
  - "convert in Fortress": read as "the conversion is written in Fortress source rather than in Java". Likely right.
  - "their glue": read as the glue classes they bound before. Resolvable from the skill's "glue classes".

## F-311 (fact)

- **Established:** The getter `asRR64` of `ZZ32`, `RR32`, `NN32`, `ZZ64` and `ZZ` returns `RR64`, as each api declares, and is bound to `nativeHelpers`' `intToDouble`, `floatToDouble`, `unsignedIntToDouble`, `longToDouble` and `toDouble` respectively. `longToDouble` (`(double) a`) and `toDouble` (`a.doubleValue()`) are new. Walk gives the same values as before. The team's `asFloat` was declared to return `Float`, a type that no longer exists; walk holds an `RR64` in a Java `double`.
- **Conditions:** These five types; `NN64`'s and `QQ`'s getters are not covered here (`NN64`'s is in F-313).
- **Consequence:** A worker can rely on `x.asRR64` for these types on both paths with unchanged walk values.
- **Evidence:** `numbers.tex:61`; `tests/NativeHelperFamilyAsFloatWalk`, `compiler_tests/NativeHelperFamilyAsFloatCompiled`; report.
- **Could not resolve:**
  - "The specification: `numbers.tex:61`": what that line says (that the result is `RR64`?) is not stated. Unclear wording.
  - The tests are named `...AsFloat...` though they test `asRR64`; a reader may wonder whether they test the old name. Unclear naming, not blocking.

## F-151 (fact)

- **Established:** In the interpreter's library, `Vector`, `Matrix`, their factories and operators bound the element type as `T extends { Number, MultiplicativeRing[\T\] }`. The checker accepts the arithmetic only through `MultiplicativeRing[\T\]`, since `Number` declares none; `Number` stays in the bound. The four juxtapositions of vector/matrix with a scalar `T` coexist with the library's `String` juxtapositions without a checker error. The norm is declared per number type and converts by `asRR64` (except at `RR64`). The eight number types satisfy the bound; `Number` and the numeral types do not, so `Vector[\Number,n\]` is ill-formed, and `array1`/`array2` called at `Number` give a plain array, not a vector or matrix. The checker accepts a call like `squaredNorm(me)` whose argument type is built from the caller's own parameter under the same bound. The scalar extension (eight array-scalar operators) has its own bounds, also with `Number`.
- **Conditions:** Interpreter's (one) library; checked by the compiled checker; gated under walk.
- **Consequence:** Do not write `Vector[\Number,n\]`; use a concrete number type. Expect `array1`/`array2` at `Number` to give a plain array. This bound is a recommended default, so a change to it goes back to the judgement it came from.
- **Evidence:** `tests/ArrayElementAlgebra.fss`; `reviews/array-fork2-judgement.md` sections 2.5, 2.9, way 3, 4.
- **Could not resolve:**
  - "no run measures what now keeps a scalar `T` apart from `String`": I read it as "with `Number`'s `comprises` gone, nothing is shown to keep the two juxtapositions from being ambiguous when `T` could be `String`", but it could also mean nobody has tested that a vector times a string dispatches correctly. Reads two ways. Unclear wording.
  - "the default that ... recommended": it does not say whether the curator accepted it or it is an open default. Unclear wording.
  - "save at `RR64`": read as "except the `RR64` norm, which needs no conversion". Likely right.
  - "none is a ring at its own type": a `MultiplicativeRing[\Number\]` concept I understand from the skill's self-typed traits; clear.

## F-168 (fact)

- **Established:** The specification's number chapters describe the flat number library; the advanced chapter on rational quantities is kept verbatim behind a callout marking it superseded. The eight number types are siblings under `Number`; they convert by coercions, all other conversions explicit (`x.asRR64`). Sign-refined types (such as positive ℚ) are gone; a program tests a sign at run time. ℚ includes +∞, −∞ and 0/0 and is neither a field nor totally ordered. `QQ` extends `StandardPartialOrder`, `StandardMinMax`, `AdditiveGroup`, `MultiplicativeRing`, whose laws hold for finite rationals.
- **Conditions:** The specification text (`basic-lib/numbers.tex`, `advanced-lib/numbers-advanced.tex`).
- **Consequence:** Do not cite the advanced rational chapter as current; do not rely on a field or total order on `QQ`, nor on sign-refined types.
- **Evidence:** `decision-record.md` section 3; `numbers.tex:245-250`; `numbers-advanced.tex:14`.
- **Could not resolve:**
  - "the flat library": read as the flat (sibling) number types; resolvable from the skill.
  - Nothing else blocking.

## F-109 (fact)

- **Established:** Two walk tests that the gate runs are refused by the compiler against its prelude, and will be until the switch-over: `tests/CoercionRedispatchRungC.fss` writes `SUM[\ZZ32\]`, but the prelude's `SUM` takes no static argument; `tests/expTest.fss` writes `(1/256).asRR64`, `QQ`'s getter, but the prelude declares `asRR64()` only on `ZZ32` and `NN32`, as a method. Both files are listed for the gate's step 7 under the one library (`compile-ladder/gate/suite-compiled.tsv`).
- **Conditions:** Compiled path with the prelude; until the switch-over.
- **Consequence:** Do not count these two refusals as regressions; do not rewrite the lines to suit the prelude. Under the one library they are in the compiled list.
- **Evidence:** `rung-flat-tower/REPORT.md` section 15; the `.tsv` list.
- **Could not resolve:**
  - "an approved test line": approved by whom (the curator?) and why that matters (it must not be changed?) is not said. Unclear wording.
  - "the gate's step 7": the skill does not number the gate's steps in what I may read (`gate.md` exists but I took the brief's limit as allowing language terms only). Missing concept for me.
  - "Walk's gated runs need both spellings": read as "the walk runs in the gate depend on these lines being as written". Likely right.

## F-299 (fact)

- **Established:** Walk can load a `builtinPrimitive` string that names a static method of `nativeHelpers/`, as well as a glue class. The loader (`StaticNativeApp.java`) calls the overload whose Java parameter types carry the declared Fortress types, `self` first, and turns a helper's raised `fortress.<Api>$<Name>` into the library's `<Name>`. At load it refuses a string naming no helper or no fitting one, and a declared type (including `self`'s) that no Java type carries. For 15 names it loads no helper and runs walk's own operation instead. The library's own `FlatString` carries `self` in a Java `String`; a program's own type named `FlatString` or `JavaString` does not. Of the one library's 401 live bindings, 373 name helpers (itemised by type, summing to 373); the other 28 name glue classes.
- **Conditions:** Walk; the one library's bindings.
- **Consequence:** A binding moved to a helper must have a Java overload whose types carry the declared types, or walk refuses it at load. Do not name a program's type `FlatString` expecting the library's carrier. 28 bindings (the `Reflect` ones) still block the switch-over's requirement that every native have a compiled binding, if those count.
- **Evidence:** Walk tests `NativeHelperBindingWalk` and others, plus refusal tests; reports `rung-number-objects`, `climb-batch-28/RECORD.md`, and three more.
- **Could not resolve:**
  - "373 of the one library's 401 live bindings": "live" is not defined (not commented out? reachable?). Unclear wording.
  - "For 15 names ... eight by the table `OWN_OPERATIONS` ..., `stringOps.typeName` and `equality.sEquiv` (F-328) and `runtime`'s six (F-335), and `arrayOps`' seven by one rule": I could read it as 8 + 2 + 6 + 7 = 23, or, to reach 15, as "eight (namely `typeName`, `sEquiv` and `runtime`'s six) plus seven". Only the second sums to 15; the punctuation suggests the first. Unclear wording.
  - Those same `runtime`'s 6 and array stores' 7 are then counted among the 373 that "name" a helper, though walk "loads no helper" for them. So "name one" means the string names a helper even if walk does not use it? Unclear wording.
  - "The other 28 name glue classes, `Reflect`'s (F-32)": are all 28 `Reflect`'s, or is `Reflect` one example? Reads two ways.
  - "carries": understood as "a Java type that represents the Fortress type"; the skill's `interpreter.md` gives the carriers, so resolvable.
  - The sum by type checks to 373 (I added it); clear.

## F-308 (fact)

- **Established:** On the compiled path, a `builtinPrimitive` binding over `NN32`, `NN64` or `Char` whose helper uses a Java `int` or `long` compiles through the six transfer helpers: the rewrite wraps the argument or the call in the matching transfer, as the prelude does; walk needs none. No transfer is added when the helper is overloaded at that arity (row 885) or for `self` in a generic owner; the declared type is read by simple name (row 886). Transfers are identities, so the checker accepts any helper, even a signed one (`intLT` for `NN32` answers `true` for 2^31 < 1, as walk does). Only the walk and compiled guard tests check that these bindings name the unsigned helper. Under walk the 93 such bindings keep the glue values, except `NN32`/`NN64` `DIV`, `REM`, `MOD` by zero, which now throw `DivisionByZero`. `Char`'s `asExprString` names `simpleChar.charToExprString`.
- **Conditions:** Bindings over `NN32`, `NN64`, `Char`; compiled path for the transfers.
- **Consequence:** When moving such a binding, test at values where signed and unsigned differ, on both paths; avoid overloading a helper at the binding's arity. Division by zero of `NN32`/`NN64` under walk raises `DivisionByZero`.
- **Evidence:** `compiler_tests/NativeHelperTransferCompiled` and guard tests on both paths; `DivisionByZeroWalk` tests; three record/report sections.
- **Could not resolve:**
  - Counts: the title says `NN64`'s 30 "by this entry's count; F-299 counts 31 of the object's 32", and later "All 100 bindings". F-299 gives 30 + 31 + 40 = 101. Which count is right, and what the difference is (the `signed` binding counted with "the small rest"?), is not explained here. Unclear wording, and the two entries disagree on the face of it.
  - "each of them but `Char`'s `asExprString` and F-327's six shifts and powers ... names the unsigned helper": "the unsigned helper" for `Char` bindings is odd; and whether "those 93" are the 100 minus these 7 is my inference. Unclear wording.
  - "nor does `self` in a generic owner": "generic owner" read as a generic trait or object declaring the method; the skill says a transfer for `self` happens only in a method of the three types themselves. Likely right.
  - "`NN64`'s getter `asRR64` among them": conflicts with nothing, but F-311 omitted `NN64`; resolvable via F-313.

## F-310 (fact)

- **Established:** All 51 native bindings of the value object `RR32` name helpers, and their walk values are the glue class `RR32`'s. 50 bindings name 47 helpers of `simpleFloatArith` over Java `float`; walk carries `RR32` in a `float` and the checker reads `float` as `RR32`, so each fits as a bare string, checked by the distance stage. `asString`/`asExprString` share `floatToString`; `DOT`, `TIMES` and juxtaposition share `floatMul`. `^` at an `RR64` exponent names `floatPowDouble`. The 51st, `asRR64`, names `simpleDoubleArith.floatToDouble`. No prelude file imports `simpleFloatArith`.
- **Conditions:** `RR32`, one library; both paths.
- **Consequence:** `RR32` needs no transfer helpers. The prelude cannot be used as a model for these bindings.
- **Evidence:** `tests/NativeHelperFamilyRR32Walk.fss`, `compiler_tests/NativeHelperFamilyRR32Compiled`; report.
- **Could not resolve:**
  - "fits as a bare string": read as "the `builtinPrimitive` string alone, needing no transfer wrapper". Likely right but undefined.
  - "No file of the compiler's prelude imports `simpleFloatArith`": the consequence of this (it is untested by the prelude? no conflict at the switch-over?) is not said. Unclear wording.

## F-313 (fact)

- **Established:** On the compiled path, `NN32` and `NN64` now print unsigned, and `NN64`'s negation wraps. So `NN64`'s `asString`, `asExprString`, getter `asRR64`, prefix `DOTMINUS`, and `NN32`'s `CHOOSE`, name helpers. `FNN32`'s `toString`/`asString`, `FNN64`'s `toString` and `unsignedLongToString` print unsigned; `unsignedLongWrappingNeg` returns 0 minus the operand, wrapped; the new `unsignedLongToDouble` returns the nearest double, ties to even, as walk's glue does. The rewrite passes an argument declared `NN64` through the `NN64` transfer (`BuiltinPrimitiveRewriter.java:189`). Under walk the values are unchanged; on the compiled path the prelude's `NN64` printing and prefix `BOXMINUS` change with the helpers.
- **Conditions:** Compiled path for the new behaviour, both libraries apparently (the prelude is affected too).
- **Consequence:** Expect unsigned output for `NN32`/`NN64` on the compiled path, and wrapped `NN64` negation.
- **Evidence:** Four `compiler_tests`, one walk test; report section 1.
- **Could not resolve:**
  - Prefix `DOTMINUS` in the title, prefix `BOXMINUS` at the end: two operators, or one named two ways? Unclear wording.
  - "a program's own trait `UnsignedLong` takes none (row 886)": why a trait called `UnsignedLong` is relevant (is that the internal name of `NN64`'s class, so the simple-name reading could confuse them?) is not explained. Unclear wording, and a concept I lack.
  - "move with the helpers": read as "now also use these helpers and so change behaviour". Likely right.

## F-345 (fact)

- **Established:** The specification now states, using the revision form (the `\revision` callout and Appendix I entries), the static numerals of P-174/P-176 and the string literals of P-171. The literals chapter (`literals.tex:98-302`): a numeral has a compile-time-only type `NaturalNumeral[\n, r, v\]` or `RadixPointNumeral[\n, m, r, v\]` under a parameterless `Numeral`; the static arguments are naturals of any size; each number type's coercion is generic over them; each numeral is converted where it stands and folded. It also gives: the conversion at a place that fixes a type, and the default elsewhere; a program's type receiving the numeral as written; minus applied to the coercion's result; other static expressions through a coercion from the default's type; a `where` clause over the numbers refusing statically; numeral types written only as parameter types. The constant chapter (`constant.tex:80-126`) gives the fold. The numbers chapter (`numbers.tex:47-71`) gives the coercions, with no `=` pairs and no conversion to `RR64` on a numeral type. Appendix I has three entries whose Effects list each departure of the two implementations by ledger row.
- **Conditions:** The specification text.
- **Consequence:** Cite these chapters for numeral typing; departures of walk and the compiled path are in Appendix I's Effects with rows. The specification builds with no warnings.
- **Evidence:** `ant genSource`, `ant tex`, 0 warnings by the skill's grep; report.
- **Could not resolve:**
  - "the four numbers its static arguments": `NaturalNumeral` has three parameters and `RadixPointNumeral` four; "four numbers" fits only the second. Unclear wording.
  - The meaning of `n`, `m`, `r`, `v` is not given here (digits, radix, value?). Missing concept; P-174 is not available to me.
  - "folded, one value per place": read as "one folded value for each place a numeral appears". Unclear wording.
  - "a `where` clause over the four numbers refusing statically": does the `where` clause refuse a numeral, or is a `where` clause over them refused? Reads two ways.
  - "The binary chapter's numeral declarations are expressible now and left out": which "binary chapter", and does "left out" mean omitted from the specification deliberately though expressible? Unclear wording.
  - "Effects": the field of an Appendix I entry; I assume, not confirmed in what I read.

## F-342 (fact)

- **Established:** The compiled checker gives a numeral its default type where no place's type has a coercion from the numeral's type (an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a join, a result without declared type): `ZZ32`, or `ZZ64`/`ZZ` by value, or `RR64` with a radix point. So `(2.5).asRR64` is `RR64`'s getter and `(1/256).asRR64` is `QQ`'s. A type parameter fixed only by numerals takes the narrowest default holding them all, and the conversion to the default counts as no coercion when ranking. A numeral out of a bounded type's range, or rounding to infinity, is a static error, also inside a tuple at a tuple type and in result positions of `if`, `case`, `do`, `try`. A program's type without a coercion from the numeral's type refuses it. `NaturalNumeral`/`RadixPointNumeral` may appear only as a parameter type, never as a supertype. A `nat`/`int` static parameter used as a value is a `ZZ32`; a numeral coercion's four numbers are `ZZ` where nothing fixes a type and convert where a bounded number type is fixed. A `typecase` selector keeps its numeral type (row 963).
- **Conditions:** The compiled checker. Not built: P-174's four numbers at a call and across components (F-407).
- **Consequence:** Write a typed binding when a non-default type is wanted; expect static errors for out-of-range numerals at bounded types; do not extend the numeral types. Do not rely on the four numbers at a call or across components.
- **Evidence:** Nine `compiler_tests` (including four `XXX` expected failures), `KindEnv.scala` `getType`, `CoercionOracle.buildCoercion`; report section 1.
- **Could not resolve:**
  - "rounding to an infinity, is a static error" against the skill's `compiler.md` (ledger row 980): "A numeral with a radix point at a place that fixes no type, which rounds to an infinity at `RR64`, gives `Infinity`". The entry's rule is for "a bounded number type's range"; whether `RR64` counts as bounded, and so whether row 980 still holds, is not said. Unclear wording.
  - "the conversion into the default ranks as no coercion": read as "in overload choice it counts as an exact match". Likely right.
  - "save at a call and across components (F-407)": read as "built except at a call and across components". Reads clearly enough, but which side F-407 describes is not said.
  - Tests named `XXX...` are expected failures in the harness sense (the compile must fail), resolvable from the skill.

## P-165 (position)

- **Decided:** `asFloat`, and the `=` built on it, are removed from `trait Number`. Each of the eight built-in number types declares a getter `asRR64` converting into `RR64`, named like the integer conversions (`asZZ32`). The numeral types declare none, since numerals do not exist at run time. Numbers of different types compare by `=` only where a coercion joins them; otherwise the program writes the conversion. `RR64`'s `^` at a `Number` exponent, `random`, `atan2` and `printThreadInfo` are declared at `RR64`, with coercion carrying `ZZ32`, `RR32` and numerals. P-74 stands: exact conversions implicit, lossy ones written. The reasons: the team's later prelude has an empty `Number` and a method `asRR64` on `ZZ32`; the specification's sentence naming `asFloat` on `Number` was the revival's own; the curator's rule removes an early interpreter-library idea that the specification does not ground and the later prelude eliminated; and an abstract `asFloat` on an open `Number` would force a program's own numbers (complex) to invent a float and compare by it.
- **Applies:** The one library and the specification (`numbers.tex:58-75`); the eight built-in number types. Not to numeral types or a program's own number types.
- **Requires:** Write `x.asRR64` for a conversion to `RR64`; do not add `asFloat` or a `Number`-level `=`; do not add `asRR64` to a numeral type; write explicit conversions for cross-type comparisons without a coercion.
- **Unfinished:** The form of the vector norm is a default of a fork still on the curator's review list (norm at each of the eight types, F-324); not otherwise stated.
- **Could not resolve:**
  - "a fork on his review list": the curator's; "fork" read as an open choice between designs. Unclear wording but resolvable.
  - "The vector norm takes a bound that promises a float": this contradicts the next clause (the norm is declared at each of the eight types, not by a bound). Is the bound form the decision and the per-type form the current default? Reads two ways. Unclear wording.
  - "`a874948ac:`" prefix on a path: read as a git commit of the team's history. Likely right.
  - "the curator's rule for such a case": the rule is stated, but where it is recorded (another P-entry?) is not. Not blocking.
