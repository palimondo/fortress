# Cold read 2: r2-numbers

Read: `explorations/coordinator/overnight-2026-12-04/runs/round2/r2-numbers/clean.txt` (10 entries, all facts).
Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and look-ups in `references/compiler.md`, `interpreter.md`, `library.md`, `specification.md`, `records.md`, `committing.md`. Nothing else read.

---

## F-79: the numeral types in the interpreter's library

**Established:** The interpreter's library (the one library) declares two numeral types: `NaturalNumeral[\n, r, v\]` for a numeral without a radix point and `RadixPointNumeral[\n, m, r, v\]` for one with a radix point. Their static parameters are numbers that describe the numeral. Both sit under a trait `Numeral`, which is itself under `Number` beside the number types (`ZZ32` and the rest). `NaturalNumeral` is under `AnyNaturalNumeral`, `RadixPointNumeral` under `AnyRadixPointNumeral`, and those two exclude each other. None of these traits has a method, no run-time value ever has one of these types, and no `=` compares a numeral type with a number type. Each number type has a generic `coerce` from them: the five integer types and `QQ` from `NaturalNumeral` exactly; `QQ` from `RadixPointNumeral` exactly; `RR64` and `RR32` from both with one rounding, through the helpers `simpleDoubleArith.numeralToDouble` and `numeralToFloat`.
**Conditions:** Stated for `Library/FortressLibrary.fsi`. Under walk, a numeral goes through these coercions only where its place fixes a type (F-341); the entry does not say what walk does elsewhere. No coercion is listed from `RadixPointNumeral` to an integer type, so I read that as none (an integer type takes no radix-point numeral).
**Consequence:** A worker can rely on these declarations being the numeral types the one library uses, must not expect a numeral-typed value at run time, must not write `=` between a numeral type and a number type, and should expect a radix-point numeral at an `RR32`/`RR64` place to be rounded once. This is the library half of the curator's P-174.
**Evidence:** Walk tests `tests/NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralStaticDesignWalk.fss`; detail in `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why".
**Could not resolve:**
- "the four numbers": `NaturalNumeral` has three static parameters (`n, r, v`), not four. I read "the four numbers" as the set `n, m, r, v` across both types, but it can be read as each type having four. Unclear wording.
- What `n`, `m`, `r` and `v` each stand for. From the example `NaturalNumeral[\1,10,7\]` in `compiler.md` I guess digit count, radix and value, and `m` perhaps the digits after the point, but the entry does not say. Language concept I lack (the place that defines it, `revival-changes.md`, is closed to me).
- "a sibling of the number types under `Number`": I read it as `Numeral` extends `Number`; it could be read as `Numeral` sitting beside `Number`. Unclear wording.
- Where `AnyNaturalNumeral` and `AnyRadixPointNumeral` sit relative to `Numeral` (between it and the numeral types?), and why they exist. Not stated.
- "none declares a method": none of the two numeral types, or none of all six traits including `Numeral` and the `Any...` ones? Unclear wording.
- "Under walk a numeral reaches these declarations where its place fixes a type": "reaches these declarations" could mean the coercion bodies run, or that the numeral types are given to the numeral. And what walk does where no type is fixed is left to F-341. Unclear wording.

---

## F-342: the compiled checker's default for a numeral

**Established:** The compiled checker first gives a numeral its numeral type (`Types.INT_LITERAL` and `FLOAT_LITERAL` name `NaturalNumeral` and `RadixPointNumeral` under both libraries; the compiler's prelude declares them too). Where the place fixes no type, it converts the numeral to a default: an integer numeral to `ZZ32`, or to `ZZ64` or `ZZ` when its value needs it; a radix-point numeral to `RR64`; a folded quotient of integer numerals to `QQ`. Places that fix no type: an untyped binding, a place of type `Any`, `Object` or `Number`, an unbounded type parameter, the receiver of a dot, the branches of a joined expression such as an `if`, and a result with no declared return type. So `(2.5).asRR64` calls `RR64`'s getter and `(1/256).asRR64` calls `QQ`'s. A type parameter fixed only by numerals takes the narrowest default that holds them all, and that conversion counts as no coercion when ranking. At a place that fixes a bounded number type, a numeral out of its range, or one that rounds to an infinity there, is a static error, including as a tuple element at a tuple type and as the result of an `if`, `case`, `do` or `try`. Where no type is fixed, a radix-point numeral that rounds to infinity at `RR64` is that infinity, with no error. A program's type without a coercion from the numeral's type refuses a numeral. The numeral types can be written in a program only as a parameter's type, never as a supertype of an object or trait. Inside a numeral coercion, each of its static numbers read as a value is a `ZZ` where nothing fixes a type, and converts where a bounded number type is fixed. A `typecase` selector that is a numeral keeps its numeral type.
**Conditions:** Compiled checker only, both libraries. Ties among declarations at a numeral are left to F-366. The four-numbers rule is built except "at a call and across components" (F-407). The infinity case is contested (R-980), the curator's to decide. The `typecase` behaviour is a ledger row (R-963), so a defect, though the entry does not say so.
**Consequence:** A worker can predict which type, and so which getter or overload, a bare numeral gets on the compiled path; must expect out-of-range numerals at bounded types to be compile errors; must not assert a value for the infinity case; must not write `NaturalNumeral`/`RadixPointNumeral` except as a parameter type; must bind a numeral to a variable before a `typecase`. It implements P-173's checker and parts of P-174.
**Evidence:** Code: `scala_src/typechecker/staticenv/KindEnv.scala` `getType`, `CoercionOracle.buildCoercion`. Tests: `compiler_tests/LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, `XXXLiteralTypeUnwritable.test`, `XXXNumeralBeyondZZ32Range.test`, `XXXNumeralBeyondRangeInTuple.test`, `XXXNumeralJoinBeyondRange.test`, `XXXNumeralTypeExtendedRefused.test`, `NumeralStaticDesignCompiled`; the team test `tests/expTest.fss` passes compiled against the one library. Detail: `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why".
**Could not resolve:**
- "the branches of a join, as an `if`'s": I read it as the branches of an expression whose type is the join of its branches' types, such as an `if`. The phrase is clumsy and could be read as a call of some `join`. Unclear wording.
- "the conversion into the default ranks as no coercion": I take "ranks" to mean overload selection's ranking of candidates, but the entry does not name what is ranked. Unclear wording.
- "A program's type with no coercion from the numeral's type refuses a numeral": only types a program declares, or also library types with no such coercion (such as `String`)? Unclear wording.
- "written in a program only as a parameter's type": a value parameter only, or also a static parameter's bound? `interpreter.md` suggests the bound is refused, so value parameter, but the entry does not say. Unclear wording.
- "converts where a place fixes a bounded number type" (the four numbers): converts with a range check (a static error if out of range, as for a numeral) or not? Not stated.
- "P-174's four numbers except at a call and across components": a call of what (the coercion, or a function receiving one of the numbers)? What happens there instead is left to F-407. Unclear wording.
- "under both libraries ... (F-79)": F-79 is about the interpreter's library only, so citing it for the prelude's declarations confused me slightly. Unclear wording, minor.
- "four numbers" again for a `NaturalNumeral`, which has three (see F-79).

---

## F-345: the specification's text for static numerals and string literals

**Established:** `Specification/` now states the static-numeral design (P-174, P-176) and the string-literal design (P-171) with the full revision form (Appendix I entry, `\revision` callouts, as `specification.md` defines). The literals chapter (`basic/expressions/literals.tex`, "Literals") says: a numeral has a compile-time-only type `NaturalNumeral[\n, r, v\]` or `RadixPointNumeral[\n, m, r, v\]` under a parameterless `Numeral`; its static arguments are naturals of any size; every number type has a coercion generic over them; each numeral converts where it stands, an expression of numerals alone is folded first, and one value is made per place. It also gives: conversion where a place fixes a type and the default elsewhere; for a program's own type, a numeral as written goes through that type's coercion, and `-3` is the type's own prefix `-` applied to the coercion of `3`; any other numerals-only expression is folded, then coerced from its folded constant's default type (`QQ` for `1/2`); a `where` clause over the numeral's numbers can refuse it statically; the numeral types are written only as parameter types. The constant chapter (`constant.tex`, "Types of Static Expressions") gives the fold, converted from its exact value at a library type. The numbers chapter (`basic-lib/numbers.tex`) gives the coercions, with no `=` between numeral and number types and no `asRR64` on a numeral type. The binary-words chapter (`advanced-lib/binary.tex`) keeps the Working Draft's declarations over `NaturalNumeral`, with a revision box saying they are now expressible but no library declares them. Appendix I has `revival-numerals`, `revival-numeral-numbers` and `revival-string-literals`, whose Effects list each departure of walk and the compiled path with its ledger row.
**Conditions:** Text only. The string-literal content itself is not described, only that P-171's design is written.
**Consequence:** A worker can cite these chapters as the language's rules on numerals, and should look in the three Appendix I entries' Effects for the known departures of each implementation before calling a behaviour a new gap.
**Evidence:** One measurement at the rung, not a gated test: `ant genSource` and `ant tex` succeeded, and `Specification/fortress/fortress.log` had no undefined reference, multiply defined label or undefined control sequence. Detail: `compile-ladder/rung-static-numerals-spec/REPORT.md`, "What changed and why" and "The failing and the passing run". Note that this evidence shows the text builds, not that it says what the entry claims; the content claims rest on the files cited.
**Could not resolve:**
- "the rung" / "one measurement at the rung": "rung" is not defined in the skill; I infer from the folder names (`compile-ladder/rung-*`) that it is a unit of work. Unclear wording (project term).
- "static numerals": not defined; I read it as the design in which a numeral has a compile-time numeral type with static arguments. Unclear wording, inferable.
- "the fold, converted from its exact value at a library type": I read it as, at a place of a library number type, the folded constant converts straight from its exact value (unlike a program's type, which goes through the default type). It can also be read as the fold producing a value of a library type. Unclear wording.
- "one value made for each place": I read it as the coercion running once per place where the numeral is written (as `compiler.md` says the compiled path does). Inferable.
- The "It also gives ..." sentence chains clauses with semicolons and commas in a way that took several reads to split. Unclear wording, but resolved.

---

## F-67: the compiled checker and `nat`/`int` sizes

**Established:** The compiled checker checks `nat` and `int` static parameters (sizes). A size is a size parameter's name, a literal, or an operation on sizes. Two sizes are equal when their written forms match after each operation on numerals is computed: `2 3` equals `6`, but `m n` does not equal `n m`. A size parameter read as a value has type `ZZ32`. The static numbers of a numeral coercion, though declared `nat`, are not sizes; read as values they are `ZZ` where no type is fixed. A call that leaves a size uninferred is refused ("Could not infer static argument ... without context"); F-69 covers overload sets. The checker refuses to infer a `bool`, `dim` or `unit` static argument (a defect, R-307). The rule that no type extends two instantiations of one generic trait ignores `bool` arguments, so two instantiations differing only in a `bool` pass the checker and stop in code generation (F-48, R-406).
**Conditions:** Compiled checker. Equality is syntactic after folding numeral operations only, so no commutativity or other algebra on parameters. R-406's repair is part of P-40.
**Consequence:** A worker writing sizes must write equal sizes in the same form (`m n`, not `n m`), must expect a size read as a value to be `ZZ32`, must not expect `bool`/`dim`/`unit` static arguments to be inferred (write them), and must not rely on the checker to catch two `bool`-differing instantiations of one generic trait. This builds the curator's P-40.
**Evidence:** Code `KindEnv.scala` `getType`; tests `compiler_tests/NatValueZZ32Compiled`, `NatInferredChecker`, `NatWrittenChecker`, `NatMethodChecker`, `NatExportChecker`, `XXXNatMismatchChecker`, `XXXNatBoolChecker`. Detail: `compile-ladder/rung-nat-checker/REPORT.md` section 1; `rung-numeral-checker/REPORT.md`, "1. What changed and why".
**Could not resolve:**
- "A call that leaves a size unknown is refused" versus P-40 as quoted, "a size which inference leaves unknown is an error only when it reaches a type, a name or a value": these read as two different rules. Either every such call is refused (stricter than P-40) or only those where the size reaches a type, name or value. Unclear wording.
- "reaches a type, a name or a value": what it means for a size to "reach a name". Unclear wording.
- "is not a size": whether that also exempts the four numbers from F-140's range check (0 to 4294967295 for `nat`). I assume so, since F-345 says they are naturals of any size, but the entry does not say. Unclear wording, minor.

---

## F-140: out-of-range `nat`/`int` sizes are refused

**Established:** A `nat` size outside 0 to 4294967295, or an `int` size outside `ZZ32`'s range, is refused. The compiled checker refuses it statically when it is a literal or folded from literals; walk refuses it at run time when it binds it to a static parameter. The compiled class loader does not check a size it computes at instantiation (R-675). A size of 2^31 or more read as a value raises a `java.lang.Error` on the compiled path (F-129) and is a `ZZ64` under walk (F-20); which is right is contested and undecided (R-962).
**Conditions:** The checker's check covers literals and folded literals only, not sizes computed from parameters; the compiled class loader checks nothing.
**Consequence:** A worker can rely on literal out-of-range sizes being refused on both paths, must not rely on the compiled path catching computed ones, and must not assert a value when a size of 2^31 or more is read as a value. Implements P-40, which sets the range.
**Evidence:** Tests `compiler_tests/XXXNatRangeChecker`, `XXXNatArithRangeChecker`, `NatRtBigSize` (compiles and dispatches in-range sizes above 2^31-1), and `tests/XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`, `XXXNatArithProductWalk`, `XXXNatArithSumWalk`; each `XXX` test passes because its program is refused. Detail: `compile-ladder/rung-size-range/REPORT.md` sections 6 and 12.
**Could not resolve:** Nothing that blocked me.

---

## F-268: `Any` as a static argument in an `extends` clause

**Established:** The code generator compiles `Any` used as a static argument in an `extends` clause, alone (`Holder[\Any\]`) or as an element of a tuple or arrow static argument (`Holder[\(Any, ZZ32)\]`, `Holder[\Any -> ZZ32\]`), by emitting a `GETSTATIC` of the `ONLY` field of `Any`'s run-time type class. Such programs compile and run.
**Conditions:** `Bottom`, `Self`, or a type with a dimension or unit as such a static argument is refused by the code generator (read in the code, not run); none of those is writable or built anyway (R-26). An array type there reaches the code generator as a trait type such as `Array1`; whether that compiles is untested. A tuple or arrow element that is itself a tuple or arrow crashes the code generator, whether or not `Any` is involved (R-1158).
**Consequence:** A worker can write `extends G[\Any\]` and one level of tuple/arrow with `Any` inside, must not nest tuples or arrows inside such a static argument, and must test an array type there before relying on it.
**Evidence:** Code reading of `CodeGen.generateAnyTypeReference` and `CodeGen.generateTypeReference`; tests `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test`, `XXXExtendsGenericAtNestedTuple.test`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md` and `rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why".
**Could not resolve:** Nothing that blocked me. ("whether it compiles there is not run" is awkward but means untested.)

---

## F-322: a helper's Java `String` parameter, checker versus walk

**Established:** When the compiled checker checks against the one library (count stage, distance stage, and a compile with `FORTRESS_LIBRARY=one`), it reads a helper's Java types as the one library's types, and maps a Java `String` parameter to the library's `String`. Walk refuses a helper parameter declared `String`, because a Java `String` cannot hold a non-flat string (a `CatString`). So the checker accepts a binding that walk refuses at load. No binding in the one library has such a parameter today, so there is no live instance.
**Conditions:** Only where the checker checks the one library; only parameters (walk accepts `String` as `self` and as a result, per `interpreter.md`).
**Consequence:** A worker must not declare a helper's parameter `String` in a one-library binding (bind over `FlatString` instead, as `interpreter.md` says), and must not take the checker's or the stages' acceptance as proof that walk loads the binding.
**Evidence:** Read in the code (`NamingCzar` `oneLibraryForeignJavaTranslations`, `StaticNativeApp.javaForParameter`), no test. Detail: `compile-ladder/rung-string-natives/REPORT.md`, "Decisions", item 2; `reviews/string-natives-2026-11-05.md`, section 2.4, item 15.
**Could not resolve:**
- "So the count and distance stages pass a binding that walk refuses": the first sentence also lists a compile under the one library's selection, so I assume that passes it too, but the conclusion names only the stages. Unclear wording, minor.
- "the one library's selection" = `FORTRESS_LIBRARY=one`, inferred from `compiler.md`. Resolved.

---

## F-332: the one library's I/O streams

**Established:** The one library's I/O objects and types (`stdOut`, `stdErr`, `Writer`, `BufferedWriter`, `stdIn`, `FileReadStream`, `Reader`, `FileWriteStream`) are plain Fortress, built on two Java-backed traits, `JavaBufferedReader` and `JavaBufferedWriter`. The reader's eight methods and two factories (file name, standard input) and the writer's `write`s, `flush`, `close` and three factories (file name, standard output, standard error) are natives in `nativeHelpers/fileOps`. Walk holds each trait's value in a Java `FortressBufferedReader`/`FortressBufferedWriter`, finding the trait through `FortressBuiltin`'s private native objects `JavaBufferedReaderObject`/`JavaBufferedWriterObject`; the checker maps those Java classes back to the two traits. `File` and `Reader` keep the Java-backed value in a field `under`. `uncheckedReadChar` returns -1 at end of input by checking `eof`, because the native `jbrRead` returns 0 there. `BufferedWriter` has no buffer of its own and passes everything through, though its api still takes a size, because the Java side already buffers (a second buffer would double-buffer the same bytes). `FileWriteStream` is a `WriteStream` with a `flush`; writing a non-flat string to it does one write and no flush, whereas `Writer` flushes after such a write. A missing file raises `FileNotFoundException`, and a read after `consume` raises `IOFailure`; a `catch` sees both under walk. On the compiled path against the prelude, a program that binds the `fileOps` helpers itself catches both. Under the one library on the compiled path only `FileNotFoundException` is tested.
**Conditions:** The no-buffer and the no-flush behaviours are a worker's choice and a judge's choice respectively, not curator decisions. Catching `IOFailure` compiled under the one library is untested.
**Consequence:** A worker must not add a buffer to `BufferedWriter` (it would double-buffer), should not expect `FileWriteStream` to flush after a non-flat write, should test for end of input by -1 from `uncheckedReadChar`, and should not assume `IOFailure` is caught on the compiled path under the one library until tested.
**Evidence:** Tests `tests/NativeHelperReaderWalk`, `NativeHelperWriterWalk`, `compiler_tests/NativeHelperFamilyReaderCompiled`, `NativeHelperFamilyWriterCompiled`, `FileOpsRaiseCaughtCompiled`, and F-336's `HelperRaiseMessageCompiled`; code reading of `FortressBufferedWriter.java` and `fileOps.java`. Detail: `compile-ladder/rung-io-reader/REPORT.md` and `rung-io-writer/REPORT.md`, "What changed and why"; `rung-io-reader/JUDGE.md`.
**Could not resolve:**
- "walk's loader takes the trait by its name through `FortressBuiltin`'s private native object ...": I cannot tell what "takes the trait by its name through" an object means (looks it up by name? binds it via that object?). Unclear wording.
- "The checker's walk-world table": not defined in the skill. It may be the table F-322 calls `oneLibraryForeignJavaTranslations`, or another one. Unclear wording.
- "while its api still takes a size, a worker's choice": the choice may be keeping no buffer, or keeping the size in the api. Reads two ways. Unclear wording.
- "a choice of the reader's judge": "judge" is not defined in the skill; I read it as the reviewer of the io-reader rung. Unclear wording (project term).
- "a read after `consume`": `consume` is not explained (closing the stream?). Library concept I lack.
- Why `Writer` flushes only after a non-flat string (or whether it flushes after every write) is not clear from "where `Writer`'s flushes after it". Unclear wording, minor.

---

## F-315: `try` with a `forbid` clause, compiled

**Established:** The code generator compiles a `try` with a `forbid` clause. An exception of a listed type that no `catch` took is rethrown as a `ForbiddenException` chained to it, built by the library's own constructor.
**Conditions:** The `finally` clause does not run in that case (R-890).
**Consequence:** A worker can use `forbid` in compiled code but must not rely on `finally` running when the `ForbiddenException` leaves the `try`.
**Evidence:** Tests `compiler_tests/ForbidClauseCompiled.test`; for R-890 `XXXFinallyOnEscape.test`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md` sections 1 and 2; `reviews/batch-25-review.md`, "Where the text, the brief or the principles split", 4.
**Could not resolve:**
- "the library's own constructor": which library (the prelude, the one library, or whichever is in use)? Unclear wording, minor.

---

## (no number): the code generator and `test` declarations

**Established:** The code generator compiles a top-level function or a method declared with the `test` modifier: its modifier guard `CodeGen.fnDeclCompilableModifiers`, shared by functions and methods, admits `test` and `override`. A top-level `test` function is gated by a test; a `test` method compiled and ran once in a probe and has no gating test. The library's `test stringifyChars`, which takes varargs, is emitted in F-34's measure, by which the code generator refuses no declaration of the one library; varargs compile under the one library (F-390). F-400 covers `override`.
**Conditions:** Only the top-level function case is gated; the method case rests on one probe run and code reading.
**Consequence:** A worker can declare `test` functions and methods in compiled code; a change that needs the method case should add a test for it.
**Evidence:** Code reading of `CodeGen.fnDeclCompilableModifiers`; test `compiler_tests/TestModifierCompiled.test`; one probe run. Detail: `compile-ladder/rung-codegen-walls/REPORT.md` sections 1, 2 and 5; `reviews/batch-25-review.md`, "Where the text, the brief or the principles split", 3.
**Could not resolve:**
- The entry has no `F-` number, unlike every other entry, so it cannot be cited (`records.md` says each entry starts with its permanent number). Form defect.
- "F-34's measure": what measurement F-34 is (a count of declarations the code generator refuses?) and what "is emitted in" it means. Unclear wording.
- What "compiles" means for a `test` declaration at run time: whether `fortress run` runs it as a test, or it is just compiled as an ordinary function. Not stated.
