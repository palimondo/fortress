<!-- Where the compiler, the run time, walk and the library favour the library's own types, for the question how open the library's ways are to a program's own types: an inventory of 47 places in three classes, the test of a program's own `ZZ128` written as the library writes `ZZ64` and run on both paths, and what to open, in the order of what each place blocks. Written on 2026-12-22 by an Opus worker at the coordinator's brief, on the code of `e95e207f4e` (the built tree /home/user/fortress-base42d; `main` holds the same code). Its first section, of 2026-12-23, says what the curator decided on it and what in it was wrong. Nothing in the original tree was changed. Programs: `perf-probes/user-zz128/`, all by `run.sh`. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. -->

# Special cases for the library's types

## Where it stands, 2026-12-23

- **Its yardstick is no decision.** The review sorts by "P-208", an entry that the coordinator had drawn from the curator's words. The curator declined it on 12-22 ("I cannot sign off on the P208 as you wrote it") and it was removed. What is right in it stands in P-160, P-174, P-190, P-192, P-198 and P-204, each with its limits. So read class (b) as "a rule open to any type could stand here", not as "this must go".
- **`ZZ128` is a type of the specification** (`Specification/basic/types-vals-vars.tex:600-604`), not only a program's example. In the library it would join `AnyIntegral`'s list, as the small types did, so the closed list does not stand in its way.
- **The clause `comprises Integral[\I\] where [\I\]` is the revival's**, of 2026-09-23 (`c2b4e2c959`), in the form of the team's comments on other traits. The review had called it the team's.
- **Question 1, does `AnyIntegral` open:** no, P-44 keeps it closed. That the library's lists get a last case for any other whole number instead (R-1625) left climb batch 44 for a later planning (`../coordinator/PLAN.md`): the checker refuses the case as it was written.
- **Question 2, a computed constant at a program's own type:** open, review-queue item 711. It would change P-174, and it is due before the table of representations (rung C1).
- **`=`** left the inventory: climb batch 43 took the library's 82 declarations between two number types out, and one generic `=` stands in their place (P-165). The counts of names below are from before that.
- **`SUM` and `PROD`** over a program's number type (R-436) wait for a probe of a sum that starts from its first term.
- The corrections' ground: `../coordinator/evidence/anyintegral-closed-context-2026-12-22.md`.

## In short

**47 places** name a type, an operator or a function of the library.

- **(a) 20 are necessary.** The JVM or the language's definition needs them: a number's machine value, the type of a literal, of a condition, of a loop.
- **(b) 15 are special cases in the flexible core.** They serve the library's types where a rule open to any type could stand: 8 in the compiler and walk, 7 in the library.
- **(c) 12 are leftovers or copies.**

**Most of (b) is the revival's.** The team's checker, desugarers and walk named one number type, `ZZ32`, once. Today they hold 143 such names. Five of the checker's special cases came with the numerals, in November and December.

**A program's `ZZ128` compiles and runs on both paths**, as an `Integral` with operators, order, coercions and written numerals. Of 76 things that I tried, 45 work. The worst that fail:

1. `SUM` and `PROD` raise `CastError`, at any number of terms.
2. A vector's `+`, scaling and dot product raise it too.
3. A computed constant is refused, or answers wrong with no error: `seven = 3 + 4` is `false` when compiled.
4. As an exponent or a shift count it raises `MatchFailure`.
5. It is an `Integral` only through a hole in a check, since `AnyIntegral` is closed to nine types.

**1, 2 and 4 are library text.** Eleven new lines make all fifteen failing cases run under walk. The checker refuses seven: four need one more declaration, and three show two rules that the core lacks.

**Before the table of representations:** the checker's rules for numerals. The plan would move them into the table, by the library's names.

## 1. The three classes

The line is the coordinator's reading of that day, which the curator did not take as a decision (the first section). A place stays if Fortress cannot run on the JVM without it, or if the language itself is defined by it. Everything else in the flexible core goes, also where it blocks nobody today. What a place blocks and what it costs set only the order (section 4).

- **(a) necessary.** The specification says the same of a small part of the library: the "Core Library cannot be written in real Fortress" (`Specification/appendices/FAQ.tex`, "The Fortress Core Library and the Fortress Standard Library").
- **(b) a special case in the core.** The team's own aim is against these: "By defining as much of the language as possible in libraries, our aim is to allow the language to evolve gracefully" (`Specification/preliminaries/overview.tex`, "Features for Library Development").
- **(c) a leftover or a copy.**

A place here is one decision, however many files hold it. I found them by a scan of every string in the Java and Scala that names a trait or an object of the library, and by reading each reader of `WellKnownNames`, `Types` and `NamingCzar`'s tables.

| part | (a) | (b) | (c) | all |
|---|---|---|---|---|
| front end and desugarers | 11 | 0 | 1 | 12 |
| checker | 5 | 6 | 4 | 15 |
| code generator | 2 | 1 | 4 | 7 |
| class loader and run time | 1 | 1 | 2 | 4 |
| walk alone | 1 | 0 | 1 | 2 |
| the library's own text | 0 | 7 | 0 | 7 |
| **all** | **20** | **15** | **12** | **47** |

**Who wrote them.** I counted the quoted names of number types, tests and generated code aside: 37 in the team's last tree, `a874948ac`, all but one of them in the tables and classes of machine values; 305 today. In the checker and its desugarers: 0 then, 51 now. In walk: 0 then, 92 now. The rest is the tables of machine values, grown with the one library and the 8- and 16-bit types.

**The library was more open too.** In the team's last tree `array1` made a vector for any `Number`, `SUM` ran over any `Number`, `AnyIntegral` had no `comprises` clause, and a range took any `AnyIntegral`. The revival closed the four between 2026-09-27 and 2026-10-14, when it made the number types siblings (P-43) and the library pass the compiled checker.

## 2. The inventory

"Team" means that the team's last tree has it. A date is that of the revival's first commit of it.

### (a) Necessary: 20

**Front end and desugarers**

1. **The core library is imported without being named.** `WellKnownNames.java:47-160`, `disambiguator/TopLevelEnv.java:967-982`, `OverloadingChecker.scala:361`. Team. The specification says so of every component.
2. **`Any` and `Object` are the roots**, and a trait without an `extends` clause gets `Object`. `PreDisambiguationDesugaringVisitor.java:58-141`, `Types.java:45-53`. Team.
3. **A literal's type**: `String`, `Char`, `Boolean`, and the two numeral types. `Types.java:62-68`, `Misc.scala:490-513`. Team; the numeral types 2026-11-09. A literal must have some type. A program's number type takes a numeral by its own coercion.
4. **A loop, a comprehension, a big operator, `if x <- e`** become calls of named library functions and methods. `DesugarerUtil.java:31-89`, `Functionals.scala:840`, walk's `Evaluator.java:792` and `EvaluatorBase.java:359-400`, `ParallelismAnalyzer.java:251-259`. Team; the last three the revival's. The language defines these forms so, and any type may extend `Generator`, `Condition` or `BigOperator`.
5. **`case` asks `=`, or `IN` where the clause is a `Contains`.** `Types.java:177-185`, `Functionals.scala:2712-2718`, walk's `Evaluator.java:447`. Team. `Contains` is open.
6. **The exceptions that the language raises**, `MatchFailure`, `IntegerOverflow` and six more. `WellKnownNames.java:82-89`, `CaseExprDesugarer.java:73`, `CodeGen.java:3415-3440`, `Utility.java:26-100`. Team.
7. **The array forms**: `T[n]`, `T^(m BY n)`, an array literal, a varargs parameter. `TypeNormalizer.java:62-152`, `Misc.scala:897-1049`, `CodeGen.java:9338`, walk's `LHSEvaluator.java:185-214`. Team. Their element type is open.
8. **A tuple of `Index` types is an `Index`** (P-156). `TypeAnalyzer.scala:876-888`, `FTypeTuple.java:66-78`. 2026-10-23. No declaration can say it of tuples. A program's type may extend `Index`.
9. **The operators that fold over numerals alone** (P-173). `IntegerLiteralFoldingVisitor.java:82-87`. Team, widened 2026-11-09. What happens to the result is place 21.
10. **No type may declare `===`** (P-168). `SyntaxChecker.java:263`. Team.
11. **`List` and `Maybe` as the types of a grammar's pattern variables**, which are Java lists and options. `FortressTypeToJavaType.java:47-57`. Team.

**Checker**

12. **`Boolean`, `Exception`, `Region`, `Thread`** as the types of a condition, a thrown value, a place and a `spawn`. `Misc.scala:75-110`, `:187-199`, `:453-474`, `:821-854`. Team.
13. **In a juxtaposition that holds a `String`, each neighbour pair must hold one.** `Operators.scala:149-169`. Team. It is the specification's rule (`Specification/basic/operators/juxtameaning.tex:103-105`).
14. **A numeral's default type where nothing fixes one**: `ZZ32`, `ZZ64`, `ZZ`, `RR64` (P-173). `CoercionOracle.scala:577-587`, `Functionals.scala:661-674` and `:1690-1697`, `CodeGen.java:5881-5899`, walk's `Numerals.java`. 2026-09-29. One rule, written four times.
15. **A size read as a value is a `ZZ32`**, and a numeral's four numbers are `ZZ` (P-40, P-174). `KindEnv.scala:127-147`, `CodeGen.java:8343-8366`, `MethodInstantiater.java:226`. 2026-09-26.
16. **A numeral type is written only as the parameter type of a coercion or an operator** (P-174). `TypeWellFormedChecker.scala:79-91`, walk's `BuildEnvironments.java:1291`, `:1366`. 2026-11-09.

**Code generator, run time, walk**

17. **A built-in number, a `Boolean`, a `Char` or a string is one JVM value.** `NamingCzar.java:654-676`, with the calls that must name its class: `CodeGen.java:682-704`, `:6181`, `:9115-9128`, `OverloadSet.java:1250`. Team; the classes 2026-11-18. The JVM has these values and no others. The specification's own ground for them is the binary words, "upon which all others are built" (P-201).
18. **The name of a number type is no value**, although `value object ZZ32` is written without parameters. `Misc.scala:680-684`, `CodeGen.java:8370-8375`, walk's `BuildEnvironments.java:594-607`. 2026-12-10. It follows from 17. Built on binary words, `ZZ32` could have a parameter like any other type.
19. **`SEQV` compares those values by their bits.** `nativeHelpers/equalityRule.java:40-62`. 2026-11. It compares any other value object by its fields.
20. **Walk's native operations and objects**, and the Java type that carries each. `StaticNativeApp.java:60-140`, `BuildEnvironments.java:455-476`. 2026-10-30.

**One place that I leave to the other analysis:** how a numeral beside a typed value chooses the declaration (`Functionals.scala:1340-1480`; `reviews/numerals-beside-typed-values-2026-12-22.md`). It is a rule over coercions and names no type but the default's. `seven() = 7` is right for `ZZ128` on both paths.

### (b) Special cases in the flexible core: 15

**Checker, and the same rule in walk**

21. **A computed constant converts from its exact value at a library type only.** At a program's type it must first become a `ZZ32`, a `ZZ64` or a `QQ`. `CoercionOracle.scala:553` (`libraryTarget`) and `:221`, `STypeChecker.scala:625-638`, `CoercionDesugarer.scala:48-66`, walk's `Coercions.java:70`, `:302` and `Numerals.java:760-766`. 2026-11-09. *Open rule:* a constant is a numeral at its value, whatever wrote it, so it goes by the type's own numeral coercion.
22. **A negative constant is one signed value at eleven library types.** At a program's type it is the type's minus on the positive numeral. So a program's type cannot write its least value. `CoercionOracle.scala:612`, `:222-230`. 2026-12-09. *Open rule:* one way for every type; section 5, question 2.
23. **The range of each library integer is a table in the compiler**, in three copies. A program's type states its range in the `where` clause of its coercion. The library's coercions have no such clause. `CoercionOracle.scala:677-751`, `CoercionDesugarer.scala:39-46`, `Numerals.java:244-255`, `:621-640`. 2026-11-09. *Open rule:* the library writes `where { v < 2^31 }`, and the tables go.
24. **Inside a numeral coercion, a number converts into ten library types only.** `value object Price(p: Cents)`, where `Cents` takes numerals, cannot take one: `Price(v)` is refused on both paths. `CoercionOracle.scala:606`, `:636-668`, `:213-216`, `CodeGen.java:9825-9863`. 2026-11-24. *Open rule:* `v` is a known number there, so `Cents`'s own coercion applies.
25. **A quotient of numerals rounds once at `RR64` and `RR32`.** `CoercionOracle.scala:622-633`, `STypeChecker.scala:579-590`, `:694-733`, walk's `Numerals.java:850-862`. 2026-12-09. A program's float gets the exact `QQ` by a coercion from `QQ`, so it loses nothing. *Open rule:* the constant of place 21, whose value may be a fraction.
26. **An array type is told by the first letters of its name, `FortressLibrary.Array`.** A program's own array type gives a literal no element type. `STypeChecker.scala:657`, `Misc.scala:948`, `:1097`. Team, copied 2026-12-11. *Open rule:* a subtype of `Array`, or of the trait that a literal is specified to build.

**Code generator**

27. **Only the table's types have an unboxed form.** `ZZ128`'s two halves are fields of the classes `FZZ64` and `FNN64`, two boxes in a third (`javap` on its class). `NamingCzar.java:654`, `CodeGen.java:6257`, `NumeralCoercionFold.java:88`. The team left it so. *Open rule:* P-192, by the type's fields.

**Run time and walk**

28. **Five library objects are read as the trait that they stand for**: `Ratio` as `QQ`, four string objects as `String`. So walk gives `Cell[\QQ\]` for a rational. For a program's `trait Mark comprises { Dot }` it gives `Cell[\Dot\]`, and the call that wants a `Cell[\Mark\]` fails. `LanguageTypes.java:28-35`, and for a type's printed name `stringOps.java:100-115`. 2026-11-09. *Open rule:* the static type decides. The compiled path has it. Walk can have it once it runs the checker (P-12; inferred).

**The library's own text**

29. **`SUM` and `PROD` find their zero and one in a list of twelve number types.** For any other type the list ends in `cast[\T\](0)`, which fails. `Library/FortressLibrary.fss:3876-3932`. 2026-09-27. The team's `SUM` ran over any `Number`. *Open rule:* the specification's `HasIdentity` (P-78).
30. **`array1` and `array2` build a vector or a matrix for eight number types only**, and a vector's `+`, `-`, scaling and `pmul` cast what those build. `FortressLibrary.fss:3005-3016`, `:3434-3445`, `:2952-2962`. 2026-10-14. The team wrote `() -> Number => vector[\T,s0\]()`, open to any `Number`. *Open rule:* section 4, item 2.
31. **`AnyIntegral` is closed to the nine library integers.** `FortressLibrary.fss:760`. 2026-09-27. Open in the team's library. P-44 decided it. *Open rule:* the clause that the revival left in a comment, `comprises Integral[\I\] where [\I\]`, which lists every integer.
32. **A shift count, and an exponent, is read by a list of the nine library integers.** `FortressLibrary.fss:829-879` and `QQ`'s `^`, `:710-721`. 2026-11-07. *Open rule:* a getter `asZZ` on `AnyIntegral`, which each integer has already.
33. **The norm of a vector is declared at eight element types.** `FortressLibrary.fss:3053-3060`. 2026-11-07, the default of a fork that waits for him (P-165). *Open rule:* one norm, over a bound that promises `asRR64`.
34. **`BIG BITXOR` is declared at `ZZ32` alone.** `FortressLibrary.fss:4146-4171`. Team: a generic one stands beside it in a comment. `ZZ64` has none either.
35. **A range is over `ZZ32` alone.** `FortressLibrary.fss:4677-4775`. 2026-09-28. The team's took any `AnyIntegral`. P-77 decided it. `ZZ64` and a program's integer are refused alike. So it stands until he says otherwise.

### (c) Leftovers and copies: 12

36. **Fourteen helpers with a type in their name** carry the unsigned, the small and the character types through a Java `int` or `long`. `BuiltinPrimitiveRewriter.java:174-207`, `NamingCzar.java:390-410`, `:507-521`. Team, copied 2026-10-31. RANKED item 7 deletes them.
37. **A type is looked up by its bare name in four apis of the old prelude**, the team's "terrible search hack". `TraitTable.scala:83-101`. Goes with the prelude.
38. **The list of the library's apis is written four times.** `CoercionOracle.scala:670`, `TypeWellFormedChecker.scala:83`, `CoercionDesugarer.scala:47`, `NumeralCoercionFold.java:58`. Places 21 to 24 are their readers.
39. **A file counts as the library's by its folder**, `/Library/` or `/LibraryBuiltin/`, so a copy of the library elsewhere is refused what the original may write. `TypeWellFormedChecker.scala:45-49`.
40. **`Object` and `Any` compared as text**, where the types are at hand. `Functionals.scala:546`.
41. **The machine values of place 17 are written in eleven more places** (F-519). Rung C1.
42. **Each table row counts under the type's bare name too**, so a program's type named `Character` or `FlatString` runs as the library's (R-1495). `NamingCzar.java:590-598`. Team.
43. **The prelude's `ZZ32Vector`, `StringVector` and `GeneratorZZ32`.** `CodeGen.java:7155-7178`, `Types.java:177`. Go with the prelude.
44. **The team's bytecode optimizer** and its own table. It cannot run on today's classes (F-502).
45. **Two sets of the run time's value classes**, one for each library. `src-one/`, `LibraryNames.java`. The switch-over ends it.
46. **A second array store, for `RR64` alone.** `FortressRR64ArrayStore.java`, `PrimImmutableRR64Array`. Rung L4a removes it.
47. **Walk's classes for numeral values.** No numeral value exists (P-174), and no declaration of the library binds them. `FIntLiteral.java`, `FFloatLiteral.java`, `glue/prim/IntLiteral.java`, `FloatLiteral.java`.

## 3. The test: a program's own `ZZ128`

`UserZZ128.fss` is a component of its own, with an api. Its `ZZ128` is `value object ZZ128(hi: ZZ64, lo: NN64) extends { Integral[\ZZ128\] }`. It has the operators and getters that `Integral` asks for, the order, eight coercions from the narrower integers, and a numeral coercion with `where { v < 2^127 }`: 87 lines.

`Checks128.fss` states 76 things, one in each function. Its twin is the same text at `ZZ64`. I compared the four runs.

### What works, on both paths

Written numerals, and the refusal of one out of range before the program runs. Every operator, checked, wrapping and saturating. A numeral on either side of `+`, `<`, `=`, `MAX`. A narrower integer on either side of an operator. `case` and `typecase`. `BIG MAX`. Generic code over `Integral`, and the promotion of a `ZZ64` beside a `ZZ128`. Lists, and their order. Compound assignment. `/` into a `QQ`. The matrix product, which at `ZZ64` dies when compiled (R-1602): there the library's type has less than the program's.

### What does not

| what `ZZ64` has | what `ZZ128` gets | stopped by | what opens it |
|---|---|---|---|
| **`SUM`, `PROD`**, and so the dot product | `CastError` on both paths, also with terms to add | library, 29 | an identity by the type |
| **a vector's `+`, `-`, scaling** | `CastError` on both paths | library, 30 | build with `vector()`, not with the factory |
| an array literal is a vector | under walk a plain array, so `a + a` finds no `+` | library, 30 | the same, and a factory open to any number |
| **`= 3 + 4`**, `2^40` as a place's value | compiled: refused at a place, and `false` beside an equal value. Walk: right up to 63 bits; `2^100` refused | checker, 21 | a constant is a numeral |
| `= 14/2` is `true` | `false` on both paths | checker and walk, 21 | the same |
| **as an exponent or a shift count** | `MatchFailure` on both paths | library, 32 | `asZZ` on `AnyIntegral` |
| the least value as a numeral | refused | checker, 22 | question 2 |
| `extends { AnyIntegral, ... }` in its header | the checker refuses `AnyIntegral` and accepts `Integral[\ZZ128\]` alone, only since it does not look below it (R-487) | library, 31 | question 1 |
| a vector's norm | refused | library, 33 | one norm |
| a value of `ZZ` or `QQ` made from it without a word | refused; `y.asZZ` works | the language: only the target type declares a coercion | nothing; it is so for any two types whose authors differ |
| `n = y` with another integer type | `false`, until `ZZ128` declares `=` at that type, with `self` on each side. Then right (`OwnEquals.fss`) | nothing: the library writes the same pairs, two for each coercion (F-324) | 16 declarations |
| a number of its own in a coercion of another type | refused on both paths (`Nested.fss`) | checker, 24 | the type's own coercion |
| an unboxed value | three objects | code generator, 27 | the representation work |
| **not a difference:** ranges, `BIG BITXOR` | refused, and at `ZZ64` too | 34, 35 | |

Of the 76: 45 are right, 10 are refused, 11 raise `CastError`, 4 raise `MatchFailure`, and 6 answer `false` where `ZZ64` answers `true`. Five of those 6 are the missing `=` declarations.

The two results that no message announces are the ones to fear:

    seven() = 3 + 4      false        (Consts128, compiled)
    seven() = 3 + 4      true         (Consts64, compiled; both under walk)

### The library opened

`openings.patch` puts eleven new lines into `FortressLibrary.fss`, three of them in place of old ones. An `else` clause goes into the four integer lists. The identities take the numeral at `T`. The array factory gets the team's `Number` clause back. Under walk the fifteen `CastError` and `MatchFailure` lines then run, each with the right value (`run.sh opened`). One way of the patch reaches no further than numbers: a program's group that takes no numeral, `M7` of `GroupSum.fss`, still has no zero.

The compiled checker refuses the patched library at seven lines (`fortress typecheck` with `FORTRESS_LIBRARY=one`):

- **Four times** 'Could not check call to function numerator': `AnyIntegral` promises no way to a `ZZ`. One declaration mends that.
- **Once** 'The static argument T does not satisfy the corresponding bound Number': the clause `() -> Number` does not teach the checker that `T` is a `Number`.
- **Twice** 'Right-hand side has type NaturalNumeral[\1,10,0\], but declared type is T': nothing can say that `T` takes a numeral.

So the core lacks two rules. **A type test does not narrow a type parameter**, and **no bound says "this type takes a numeral" or "has an identity"**. The specification has the second, as `T coerces ...` (`Specification-1.0-frozen/advanced-lib/algebraic-constraints.tex:772-797`). The team did not build it.

## 4. What to do, in the order of what it blocks

Sizes are in rungs, and judged.

| | place | what it blocks | size | decision or plan that it touches |
|---|---|---|---|---|
| 1 | 32, counts and exponents | every program integer in a power or a shift | 0.25 | none. `getter asZZ(): ZZ` in `AnyIntegral`, and an `else` in four lists |
| 2 | 30, vectors | all vector arithmetic at a program's number | 0.75 | R-1356 names its repair: build by `vector()` and `tabulate`, eighteen sites. The anonymous factory stays plain until the checker can narrow `T`: a probe |
| 3 | 29, `SUM` and `PROD` | every sum | 0.5, then about 2 | first, a sum that has a term starts from it and asks for no zero. Then `HasIdentity`, by P-78 and P-151; it is on PLAN's list for the design of the algebra |
| 4 | 21, 25, computed constants | wrong answers with no error | 0.5 more | P-173 and P-174: question 2. RANKED item 13 gives a constant one node and one conversion, 3 rungs. This is that rung's rule, not a new rung |
| 5 | 23, the ranges | nobody; it is the reason that a new number type edits the compiler | 0.5 | P-174's `where` clause, written by the library too. Tests that pin 'is out of range for' change |
| 6 | 22, the sign | a type's least value | with 4 | P-174: question 2 |
| 7 | 24, numbers in a coercion | a number type built on a program's number type | 0.5 | P-174 already asks for it |
| 8 | 31, `AnyIntegral` | a program's `Integral` is accepted by accident | 1 | P-44: question 1. R-831's front-end repair, 12 lines in the probe |
| 9 | 27, unboxed values | speed | planned | C2b, C4, C6, L4b |
| 10 | 26, array types by letters | a literal at a program's array type | 0.25 | none |
| 11 | 33, 34, norm and `BIG BITXOR` | small operations | 0.5 | P-165's fork |
| 12 | 28, objects read as traits | walk's inference below a program's trait | none now | P-12: walk runs the checker after the switch-over. A rule of walk's own would be thrown away then |
| 13 | 35, ranges | nothing that `ZZ64` has | none | P-77 stands |

About 6 rungs are new, 2 of them `HasIdentity`. The class (c) places need no rung of their own: RANKED items 7 and 22, C1, L4a and the switch-over take all but 38, 39 and 40, which go with items 4 and 5.

**What must come before the table of representations (rung C1).**

- **Items 4 to 7, the numerals.** RANKED item 12 and the text of C1 move the checker's list of number types into the table: "the kind, the bits, the range, whether a constant is written with its sign" (`reviews/architecture-debt-2026-12-22/evidence/checker.md`, finding 8). That would give the library's privilege a permanent home. If a constant goes by the type's own coercion, and the coercion states its range, the checker needs none of these. Then the table holds what P-192 meant it to hold: layouts. So RANKED's item 13, now "better before than after", becomes a condition.
- **Place 42**, the bare names. PLAN has it there already (R-1495).
- **Not the library's places.** They do not touch the table. They are the cheapest and the most visible, so they can go first, or beside anything.

**A test that keeps the path open.** `UserZZ128` and its 76 checks can become a gated test on both paths, where each line that fails today is an `XXX` program. A new special case for a library type would then show as a line where the twins differ.

## 5. Questions for the curator, as decisions not taken

1. **Does `AnyIntegral` open?** P-44 keeps it closed to the nine library integers. Today it is accepted only because the check does not look below `Integral` (R-487): a repair of that check would refuse it.
   - *The clause left in a comment* (the revival's), `comprises Integral[\I\] where [\I\]`, lists every integer, a program's too. It needs R-831's repair. When it was tried on 2026-10-24, it needed the bound written in, and the checker ran out of memory at 4 GB and passed at 11 GB (`perf-probes/anyintegral-comprises-where/REPORT.md`). It has not been measured since.
   - *No clause at all*, as `Number` lost its own (P-160).
   - *Kept closed*: today's behaviour.
   - With either of the first two, nine cases no longer count as all integers, so a list of nine needs an `else`. That is the point: `ZZ128` falls through such a list today.
2. **Is a computed constant a numeral for every type?** P-174 says that `3 + 4` reaches a program's type only through the type's coercion from `ZZ32`, while at a library type it converts from its exact value.
   - *One rule for all*: a whole constant is a numeral of its value. `2^100` then reaches `ZZ128`. A fraction is a numerator and a denominator, for a coercion that takes both.
   - *Today's rule*, with the compiled path repaired to follow it (the new row in section 6). `2^100` stays refused.
   - The sign goes with it: P-174 gives a numeral no sign, so `-(2^127)` cannot be written at `ZZ128`, where `ZZ64` takes its own least value. A type could be allowed a coercion whose `v` is an `int`.

## 6. Defects

- **R-1624**: a computed constant and the compiled path.
- **R-1625**: a program's integer as a shift count or an exponent.
- **R-1626**: walk's inference below a program's trait.
- **R-1627**: a number of a numeral coercion at a program's number type.
- **R-436**, rewritten: a sum with terms fails too, and on both paths. The row said that only an empty or a filtered sum did.
- Read in the code, no run of its own: place 39, the library told by its folder. The refusal 'NaturalNumeral cannot be written in a program except as a parameter's type' at the patched copy's line 758 shows it by the way.

## 7. What this rests on

- **Run:** every program of `perf-probes/user-zz128/` under walk, and all but `Folded128` and `ArrayLiteral128` compiled against the one library, on the base build; no suite, no build, no timing. The compiled runs used a copy of a one-library cache that another worker had compiled from the same build.
- **Read:** the places of section 2, at the lines given. The authorship is by `git grep` in `a874948ac` and `git log -S`.
- **Judged:** the sizes, and the class of each place. The nearest calls are 13, the string rule of juxtaposition, and 26.
- **Not covered:** the library's other components, such as `Random`, `Format` and `ReflectiveQuickCheck`, whose generator picks a `Number` from a fixed list (F-324); a program's own `RR128` or complex type; the prelude.
- **A choice of mine:** the library's own closed lists are counted here, although the brief names only the compiler, the run time and walk. They block the most.

**Commands that worked.** To see what a changed library does without touching the tree: put a copy of `FortressLibrary.fss` in the folder that you run from, which the source path searches first. Walk then runs it, and `fortress typecheck FortressLibrary.fss` with `FORTRESS_LIBRARY=one` checks it, in about three minutes on a loaded machine.

**Facts added:** F-597, a program's integer on both paths; F-598, whose the special cases are, with the counts. **POSITIONS:** none stands (the first section).
