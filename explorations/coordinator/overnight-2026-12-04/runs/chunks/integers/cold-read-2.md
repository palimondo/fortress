<!-- Cold read 2 of the integers chunk (clean.txt): what each of its 22 FACTS entries means to a reader who has only CLAUDE.md and the fortress-repo skill. -->

# Cold read 2: the integers chunk

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and, to look up terms, `references/library.md`, `records.md`, `interpreter.md`, `compiler.md` and the head of `tests-writing.md`. Nothing else.

All 22 entries are facts. Terms that recur and that I resolved from the skill, so they are not repeated below: *walk*, *compiled path*, *one library*, *the compiler's prelude*, *the switch-over* (SKILL.md, compiler.md); *glue class*, *helper*, *natives*, `builtinPrimitive` (interpreter.md, "Natives"); *payload class* (compiler.md); *gated*, *`XXX` test* (tests-writing.md); `F-n`, `P-n`, `R-n` (records.md).

Terms that recur and that the skill does not define, but that I could read one way only:

- *rung*: never defined. From folder names (`compile-ladder/rung-…`) and "the rung left as the team wrote them" (F-124), it is a unit of work with its own report. Readable; no entry depends on knowing more.
- *It builds P-n*: read as "this fact is the implementation of the curator's decision P-n". Not defined, but one reading only.
- Bare `P-n` with no gloss (P-47 in F-138, P-59 in F-128, P-37 in F-403): the entry does not say what the decision is, so the reader must print it.

---

## F-313 "The compiled path prints an `NN32` or `NN64` unsigned and negates an `NN64` by wrapping."

**Established:** On the compiled path, the payload classes print unsigned: `FNN32`'s `toString` and `asString`, and `FNN64`'s `toString`. In the one library, `NN64`'s `asString`, `asExprString`, getter `asRR64` and prefix `DOTMINUS` (the wrapping negation ∸) are bound to helpers of `simpleUnsignedLongArith`: `unsignedLongToString` (unsigned text), `unsignedLongWrappingNeg` (0 minus x, wrapped) and `unsignedLongToDouble` (nearest double, ties to even, as walk's glue did). Against the prelude, the prelude's `NN64` `asString` and its prefix `BOXMINUS` (the prelude's spelling of wrapping negation) call the same helpers. Walk runs the same helpers, with the values that the old glue classes gave.

**Conditions:** The compiled path, both libraries. Under walk the values are unchanged from before. Side fact: the natives' rewrite (`BuiltinPrimitiveRewriter.transfer`) picks the `NN64` transfer helper by the declared type's simple name, so a program's own type named `NN64` also gets it (R-886, a defect).

**Consequence:** A compiled program can print an `NN64` at or above 2^63 and get the unsigned text, and wrapping negation of an `NN64` gives 2^64 - x. Do not name a program's own type after a library number type: it takes that type's transfer.

**Evidence:** `compiler_tests/UnsignedPrintingCompiled`, `UnsignedLongToStringHelperCompiled`, `NN64WrappingNegationHelperCompiled`, `NativeHelperFamilyUnsignedCompiled`; `tests/NativeHelperFamilyUnsignedWalk`. Detail: `compile-ladder/rung-natives-unsigned/REPORT.md`, "1. What changed and why".

**Could not resolve:**
- Title "negates an `NN64` by wrapping": reads two ways. Either plain prefix `-` on an `NN64` wraps (which would contradict F-132's overflow rule), or only the wrapping negation operator (`DOTMINUS`/`BOXMINUS`) wraps. The body supports the second; the title invites the first. Unclear wording.
- "`FNN64`'s `toString`" but not its `asString`, while `FNN32` has both: I cannot tell whether `FNN64` has no `asString`, or has one that still prints signed. Unclear wording.
- "the `NN64` argument transfer": compiler.md says "transfer helper". Same thing, I assume, but the term differs.
- What R-886's consequence is for a program (a wrong value, a refusal, or nothing, since compiler.md says the transfer helpers return their argument unchanged). Unclear wording; the sentence is also off this entry's subject.

## F-124 "`LSHIFT` gives 0 and `RSHIFT` the sign at or beyond a fixed-width integer type's width, and both reverse direction on a negative count."

**Established:** On a fixed-width type, a shift count at or above the width gives 0 for `LSHIFT`, and for `RSHIFT` 0 (nonnegative value) or -1 (negative value). A negative count shifts the other way. `ZZ`'s `shift(x, k)` is ⌊x·2^k⌋ under walk.

**Conditions:** Under walk: `ZZ32`, `ZZ64`, `NN32`, `NN64`. Compiled against the prelude: `ZZ32` and `ZZ64` only; the prelude has no `LSHIFT`/`RSHIFT` on `NN32`/`NN64` (R-442) and no `shift` (R-383). Walk's `ZZ` `shift` limits: a nonzero value shifted by a count above 2^31 - 1 raises a catchable `IntegerOverflow`, as does any result `BigInteger` cannot hold; zero stays zero. The prelude's `<<`, `>>` and `<<<` are the team's and keep their own rules, except that `ZZ`'s `<<<` raises a catchable `IntegerOverflow` when it cannot represent the shift.

**Consequence:** A worker can rely on these shift results under walk on all four widths and compiled on the two signed ones; a compiled test against the prelude cannot use `LSHIFT`/`RSHIFT` on `NN32`/`NN64`, nor `shift`.

**Evidence:** `tests/IntSemanticsRungI.fss` (walk), `compiler_tests/IntSemanticsRungB.fss` (compiled). Detail: `rung-int-semantics-walk/REPORT.md` 4.3, 4.4; `rung-int-semantics-compiled/REPORT.md` 1. Builds P-69.

**Could not resolve:**
- "keep their own rules" (the prelude's `<<`, `>>`, `<<<`): the rules are not stated, so a worker cannot tell what they give at or beyond the width. Unclear wording (missing content).
- "`ZZ`'s `<<<`": I read it as the prelude's `ZZ`, but the sentence could also mean the one library has a `<<<`. Unclear wording.
- The compiled path under `FORTRESS_LIBRARY=one` is not covered: does it follow walk's rule (it uses the one library's declarations) or not? Unclear wording (gap in scope).
- R-442 is cited here for missing shifts on `NN32`/`NN64`, in F-138 for a missing `NN32`→`ZZ64` conversion, and in compiler.md for `RR64` not converting a `ZZ32`. I cannot tell whether it is one broad row ("the prelude lacks …") or a misplaced citation. Unclear wording.

## F-126 "`ZZ`'s functional method `shift` reserves the name `shift` in every program under walk."

**Established:** Because the interpreter's library declares `shift` as a functional method of `ZZ`, walk's name binding refuses any program that names a variable or parameter `shift`. The prelude declares no `shift`, so a compile against the prelude allows the name until the switch-over. The library's own parameters that would have been named `shift` are named `amount`.

**Conditions:** Walk always; compiled against the prelude, the name is free until the switch-over, and then it will be reserved there too.

**Consequence:** Never name a variable or parameter `shift` in a test or library edit (tests-writing.md says the same, with the message "Variable … is already declared."). In the library, use `amount`.

**Evidence:** No test is named. Detail: `rung-int-semantics-walk/JUDGE.md` section 3; renames in its `REPORT.md` section 5; the general rule in `references/library.md`.

**Could not resolve:**
- Whether a compile with `FORTRESS_LIBRARY=one` reserves the name now. I assume yes (it reads the one library), but the entry speaks only of the prelude. Unclear wording.
- No test or command is given that fails if the fact stops holding (records.md asks for one). Not a wording problem, but the evidence is only a report.

## F-128 "Under walk, the interpreter converts a value by coercion at a parameter, at an overloaded call that no declaration fits without coercion, and at a typed binding or assignment."

**Established:** Walk applies a `coerce` conversion at: a parameter (varargs included); an overloaded call where nothing fits without coercion, after which it dispatches again; a typed binding; an assignment. It chooses the coercion by the run-time value (P-59).

**Conditions:** Measured not to convert: a non-numeral value at a declared return (R-387; a numeral does convert there, F-341); a coercion that has its own static parameter, unless it is a numeral coercion (R-513); an overloaded function's tuple parameter, and a tuple-typed field (R-395); a function argument that needs the arrow coercion (R-1083). The compiled path does apply the arrow coercion, except to a function type of no parameters (R-1084). Not measured, from the code: a varargs or keyword element of the specification's tuple coercion (`Coercions.coerceTuple` returns no conversion at a varargs element and has no keyword case); keyword parameters exist on neither path (R-652).

**Consequence:** Under walk, write the value at the declared type in each listed place; do not rely on coercion there.

**Evidence:** Gated by `tests/Coercion*RungC.fss`. Detail: `rung-interp-coercion/REPORT.md` 1, 5, 9; arrow coercion: `rung-closure-name-once/SKEPTIC.md`, "3. My programs".

**Could not resolve:**
- "a varargs or keyword element of the specification's tuple coercion": a tuple type with varargs or keyword elements is a Fortress concept the skill does not describe. Language concept I lack; I understand only that these cases are not converted.
- "which the compiled path converts, but not to a function type of no parameters": the "but not" could attach to walk. compiler.md (R-1084, a `() -> ZZ32` at `() -> ZZ64` dies) resolves it as the compiled path's limit. Slightly unclear wording.
- "the arrow coercion": not defined in the skill; compiler.md's R-1084 trap shows it is the conversion of a function to an arrow type its own type coerces to. Resolved.

## F-130 "The specification's wrapping operators ∔, ∸ and ⨰ are declared in the interpreter's library."

**Established:** The interpreter's library declares the specification's wrapping add, subtract and multiply. Library bodies and team tests that intend wrapping use them. The prelude uses the opposite spellings: its ∔ and ∸ saturate, its box operators (such as `BOXMINUS`) wrap, and it has no ⨰ (R-348). `Random`'s `LinearCongruential` uses the wrapping operators where wrapping gives wrong numbers for some moduli (R-700), found by reading the code, not by running it.

**Conditions:** The interpreter's library (walk, and the one library). The prelude differs as stated.

**Consequence:** For wrapping arithmetic in library or walk code, use ∔/∸/⨰ (library.md adds: parenthesise fully). In a program compiled against the prelude, ∔ and ∸ saturate rather than wrap, and wrapping needs the box operators.

**Evidence:** Gated by `tests/WrapOperatorsRungD.fss`. Detail: `rung-wrap-operators/REPORT.md` 2; users in `reviews/wrap-dependent-code.md`. Builds P-73.

**Could not resolve:**
- "One library body, `Random`'s `LinearCongruential`": "one library" is a defined term in this project, so this reads two ways: "a single body of the library" or "a body of the one library". Both lead to the same file here, but the phrase collides with the term. Unclear wording.
- "by reading, not run": I read "established by reading the code, not by running it". Awkward, one reading.
- Whether compiled code under `FORTRESS_LIBRARY=one` runs these operators. Not stated.

## F-131 "The one library's number tower is flat."

**Established:** `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR64`, `RR32` and `Numeral` are siblings under `Number`; no one is a subtype of another. `NaturalNumeral` and `RadixPointNumeral` lie below `Numeral`. All eight number types convert from `NaturalNumeral`; `QQ`, `RR64` and `RR32` also from `RadixPointNumeral` (F-79). Implicit conversions: each wider integer type from each narrower one; `RR64` from `ZZ32`; `QQ` from the five integer types; `RR64` from `RR32`. `ZZ64` into `RR64` only explicitly (P-74). `NN32` does not convert into `RR64`, though P-75 asks for it. `Number` has no `=`; each type declares `=` against each type it converts from or into (F-324). Under walk `SUM <|1, 2, 3|>` with no static argument is 6 at `ZZ32` (F-344); an empty `SUM` over a non-number additive group dies (R-436).

**Conditions:** The one library. A numeral's type follows each path's own rule (F-342 compiled checker, F-341 walk). `RR32` and the numeral types are not gated by this entry's test.

**Consequence:** Expect no subtyping between number types; rely only on the listed coercions; write `ZZ64`→`RR64` explicitly; do not rely on `NN32`→`RR64`.

**Evidence:** Gated by `tests/FlatTowerRungF.fss` (no subtyping, coercions, `=`) for all but `RR32` and the numeral types; those through F-139 and F-79. Detail: `rung-flat-tower/REPORT.md` 5 and 17. Builds P-43.

**Could not resolve:**
- "each wider integer type converts from each narrower one": "wider" is ambiguous across signedness (is `NN32` narrower than `ZZ64`? is `ZZ32` narrower than `NN64`?). I could settle it only by counting F-324's "14 coercions" against F-131's other conversions: that count works if `NN32`→`ZZ64` is in and `ZZ32`→`NN64` is out, which F-138 also implies. Unclear wording; the list should be explicit.
- "a `ZZ64` goes into `RR64` only when written out": how? The entry does not say. `references/library.md` says "explicitly, by `asFloat`", but F-324 says no type declares `asFloat`, and F-168 says `x.asRR64`. So the skill and the record disagree; I take `z.asRR64`. Conflict between the skill and the record (the skill looks stale).
- "R-575 holds the conflict of that conversion with P-74": what the conflict is, is not stated. Unclear wording.
- `<|1, 2, 3|>`: the list literal syntax is not in the skill; I read it as a list of three numerals. Language concept, guessable.
- "an empty `SUM` over an additive group that is not a number dies": library.md says the case is "with a static argument written that is not a number type", and that a filtered `SUM` also dies, with `CastError`. The entry leaves out the condition. Unclear wording.
- The two `SUM` sentences are off this entry's subject (records.md: one subject per entry).

## F-132 "Fixed-width integer arithmetic raises a catchable `IntegerOverflow` when its result does not fit."

**Established:** Under walk, on `ZZ32`, `ZZ64`, `NN32`, `NN64`, every operation whose result can leave its type raises `IntegerOverflow`, `^`, `CHOOSE` and `LCM` included. Exempt under walk: the wrapping operators (F-130), the low-bits conversions `narrow`, `widen`, `signed`, `unsigned`, `big` (F-331), and `LSHIFT`/`RSHIFT` (F-124). On the compiled path, on `ZZ32` and `ZZ64`: `+`, `-`, `·`, negation, absolute value and `DIV` raise; add/subtract test sign bits, multiply computes the exact product (`Math.multiplyExact` on `ZZ64`, a range-checked 64-bit product on `ZZ32`); negation, absolute value and division overflow only at the minimum value, so `|0|`, `-0`, `0 DIV -1` are 0. Compiled defects: the prelude's ranges raise where no element overflows (range generators split at `lo+hi`, R-453; range `#` computes `lo+sz-1`, R-1208); its powers break the rule (F-263); its `CHOOSE` raises as walk's does (F-305).

**Conditions:** As above, per path and type.

**Consequence:** Tests may catch `IntegerOverflow` from these operations; on the compiled path keep ranges away from the type's limits.

**Evidence:** Walk: `tests/FixedWidthOverflowRungB.fss`, `tests/PowChooseLcmRungE.fss`; compiled: `compiler_tests/IntSemanticsRungB.fss`, and the team's `library_tests/Integer3.fss` for add/subtract. Detail: three reports named. Builds P-73.

**Could not resolve:**
- "On the compiled path it holds on `ZZ32` and `ZZ64`": against the prelude, the one library, or both? Not stated. Unclear wording.
- `NN32` and `NN64` on the compiled path: the entry is silent for `+`, `-`, `·` (only F-263 says the prelude's `NN32`/`NN64` powers overflow without a catchable exception). A worker cannot tell what compiled unsigned addition does on overflow. Unclear wording (gap).
- "P-73, walk's overflow rule": the entry also covers the compiled path, so I cannot tell whether P-73 governs the compiled half too. Unclear wording.
- "so a zero factor answers 0": the reason to state it is not given; harmless.

## F-138 "Each integer type declares its own `MIN`, `MAX`, `MINMAX`, `MAXNUM` and `MINNUM`."

**Established:** The five operations are declared separately on each integer type. So under walk, a mixed pair answers at the narrowest type that both arguments convert into. Under walk an `NN32` with a numeral answers an `NN32` (the numeral converts to `NN32`). On the compiled path an `NN32` with a `ZZ32` or `ZZ64` answers `ZZ`, because the prelude lacks `NN32`→`ZZ64` (R-442).

**Conditions:** Walk, and compiled against the prelude, as stated.

**Consequence:** The result type of a mixed `MIN`/`MAX` depends on the path; a test of `NN32` against a signed type gets a `ZZ` compiled.

**Evidence:** Gated by `tests/IntegerMinMaxRungM.fss`, `tests/IntegerMaxNumMinNum.fss`; also `tests/NumeralWithNN32.fss`. Detail: `rung-integer-minmax/REPORT.md` 1 and 9. Builds P-47.

**Could not resolve:**
- `MINMAX`, `MAXNUM`, `MINNUM`: what they compute is not in the skill (I guess `MINMAX` gives the pair, and `MAXNUM`/`MINNUM` are IEEE-style max/min that ignore a NaN, which on integers equals `MAX`/`MIN`). Language concept I lack.
- What walk answers for an `NN32` with a `ZZ32` (by the stated rule, `ZZ64`) is left for the reader to derive. Readable.
- P-47 has no gloss. Unclear wording (needs a print).

## F-139 "`RR32` is a sibling of `RR64` under `Number`."

**Established:** `RR64` converts from `RR32`; nothing but a numeral converts into `RR32` (F-79). Under walk, two `RR32`s answer an `RR32`; an `RR32` with an `RR64`, a float numeral or a `ZZ32` answers an `RR64`. A typed binding converts an `RR32`; a declared return does not (R-387). Compiled against the prelude: `=` at `RR32` fails (R-528), and two `RR32`s answer an `RR64` (R-529).

**Conditions:** Walk, and compiled against the prelude.

**Consequence:** On the compiled path, bind an `RR32` to an `RR64` before comparing (compiler.md says the same); expect `RR64` results from mixed `RR32` arithmetic under walk.

**Evidence:** Gated by `tests/RR32SiblingRungV.fss`. Detail: `rung-rr32-sibling/REPORT.md` 1 and 11.

**Could not resolve:**
- "an `RR32` with … a float numeral … answers an `RR64`": F-131 says `RR32` converts from `RadixPointNumeral`, and F-138 says an `NN32` with a numeral answers an `NN32`. By that pattern an `RR32` with a float numeral should answer an `RR32`. I cannot tell whether this is intended, a defect, or a different rule for radix-point numerals. Unclear wording (or an unexplained exception).
- "answer": of which operations (arithmetic? `MIN`/`MAX`?) Not stated. Unclear wording.
- "`=` at the prelude's `RR32` fails": "fails" is vague; compiler.md resolves it (refused with 'Ambiguous coercion' against a numeral; stack overflow between two `RR32`s).

## F-263 "Under walk an integer power answers its base's own type, and at a negative exponent raises an error unless the base is 1 or -1."

**Established:** Under walk, `b^e` on an integer type returns the base's type. At a negative exponent: base 1 or -1 gives the exact result; base 0 raises `DivisionByZero`; any other base raises `IntegerOverflow`. Declared on `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ`, with an exponent of any integer type, even a `ZZ` too big for 64 bits (2^70). An unfixed numeral is `ZZ32` (F-74), and the fold leaves an integer base at a negative exponent (F-262), so `2^(-1)` raises `IntegerOverflow`; `2^unsigned(-1)` also raises `IntegerOverflow` (seen once, untested). `QQ`'s power takes any integer exponent. For a fraction write `2.0^(-1)` (0.5) or `(2/3)^(-1)` (3/2). microGPT's one integer power (in `strToInt`) always has a nonnegative exponent.

**Conditions:** Walk. The prelude breaks the rule: `ZZ32` power gives 0 or a raw Java exception at a negative exponent (R-441); `ZZ32`, `NN32`, `NN64` powers overflow without a catchable `IntegerOverflow` (R-523, R-524, R-525).

**Consequence:** Under walk, never expect a fraction from an integer power; use a float or rational base. On the compiled path against the prelude, do not test negative exponents or overflow of powers except as `XXX`.

**Evidence:** `tests/IntegerPowerContractWalk.fss`, `tests/QQPowerExponent.fss`; compiled, the expected failure `compiler_tests/XXXIntegerPowerContractCompiled.test`. Detail: `rung-integer-power/REPORT.md` 1–2; `perf-probes/integer-power/REPORT.md` 1.6; `reviews/integer-power-fable-judgement.md` 8–9. Builds P-153.

**Could not resolve:**
- What a 2^70 exponent gives (overflow for any base but 0, 1, -1, I assume). Not stated; minor.
- The prelude's `ZZ64` power is not mentioned among the defects: correct, or absent? Unclear wording.
- The compiled path under the one library is not covered. Unclear wording (gap in scope).

## F-280 "The library's `=/=` over `Any` and its three-argument `assert` reach a type's own `=` only through a `FortressLibrary` trait's `=`."

**Established:** Under walk, `=/=(a: Any, b: Any)` and `assert(x, y, msg)` call `=` as seen from `FortressLibrary`'s scope. A type whose `=` does not implement a `FortressLibrary` trait's `=` falls to `a SEQV b` there, identity for a reference object (R-807). A type that extends `Equality` reaches `Equality`'s own `=/=` (the negation of its `=`) before the one over `Any`. So `List` extends `Equality[\List[\E\]\]` unconditionally (unlike `LexicographicOrder`, which needs `E` totally ordered), and a list's `=`, `=/=` and three-argument `assert` compare elementwise whatever the element type.

**Conditions:** Walk.

**Consequence:** A type with its own `=` must extend `Equality[\T\]` (or the test must write `assert(x = y, msg)`), or `assert`/`=/=` silently compare by identity. tests-writing.md says the same.

**Evidence:** `XXXNotEqualOwnEquality`, `ListEqualityElementwise` (folders not given). Detail: `rung-slices-list-equality/REPORT.md` 1 and 2.

**Could not resolve:**
- The title has no path; the body says "Under walk". What the compiled path does is not stated. Unclear wording.
- `XXXNotEqualOwnEquality` is an expected failure: which answer it asserts (presumably that `=/=` should reach a type's own `=` without `Equality`, i.e. R-807 is a defect against the specification) is not stated, so I cannot tell whether the described behaviour is accepted or a gap. Unclear wording.
- "compare element by element, at element types totally ordered or not": does the element comparison itself obey this same rule (an element type with its own `=` but no `Equality` compares by identity)? Not stated.

## F-305 "`CHOOSE` on `ZZ32` and `ZZ64` names an exact helper on both paths."

**Established:** The one library binds `ZZ32`'s and `ZZ64`'s `CHOOSE` to `simpleIntArith.intOverflowingChoose` and `simpleLongArith.longOverflowingChoose`; the prelude binds the same, and the prelude's `NN32` `CHOOSE` goes through the `ZZ64` helper. The one library's `NN32` `CHOOSE` binds `simpleUnsignedIntArith.unsignedIntOverflowingChoose` through the `NN32` transfer. Results that do not fit raise `IntegerOverflow`; the smallest such are `34 CHOOSE 17` (`ZZ32`) and `68 CHOOSE 34` (`ZZ64`). The helpers are safe in parallel. Over 64,649,240 `ZZ64` pairs and 6,023,925 `ZZ32` pairs they give the exact value, matching walk's glue.

**Conditions:** Both paths, the types named.

**Consequence:** `CHOOSE` gives exact values or raises `IntegerOverflow`; calls can run in parallel.

**Evidence:** `tests/ChooseHelperWalk.fss`, `tests/ChooseHelperZZ64Walk.fss`, `compiler_tests/ChooseHelperCompiled`, `ChooseHelperZZ64Compiled`, `ChooseTableCompiledRungE`; guards `tests/ChooseZZ32Walk.fss`, `tests/ChooseZZ64Walk.fss`; the exhaustive comparison above. Detail: `rung-natives-choose/REPORT.md` 1, 2, 5. Builds P-73.

**Could not resolve:**
- "Every coefficient whose `k` lies past the end of a helper's safe-bound table overflows": "safe-bound table" and "past the end" are not defined; I cannot tell what the table is indexed by or what "the smallest" is smallest in (by `n`, I assume). The consequence (overflow raises) is clear; the mechanism is not. Unclear wording.
- "slow-path": not defined. Unclear wording, harmless.
- "the guards": what makes these tests guards (older regression tests?) is not said. Unclear wording.
- "walk's glue arithmetic gives the same": if walk now runs the helpers, which glue is meant (the old glue classes)? Unclear wording.
- `NN64` and `ZZ` `CHOOSE` are not covered; the pairs' ranges are not given.

## F-316 "Under walk, `GCD` and `LCM` are nonnegative and `CHOOSE` answers 0 outside its range, on the five integer types."

**Established:** Under walk, `GCD` and `LCM` never return a negative; `0 LCM 0` is 0. `n CHOOSE k` is 0 for `k < 0`, and for `k > n` when `n` is natural. A result that does not fit, as `MIN GCD 0` on a fixed width, raises `IntegerOverflow`. `LCM` carries no sign; code needing a signed least common multiple computes it, as the team's `tests/RangePrototype.fss` does with `(a DIV (a GCD b)) DOT b`. The library's ranges do not depend on that sign.

**Conditions:** Walk; `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`.

**Consequence:** Do not take a direction from `LCM`; compute the sign yourself.

**Evidence:** `tests/IntSemanticsRungI.fss` (`GCD`, `LCM`), `tests/PowChooseLcmRungE.fss` (`CHOOSE`), `tests/ChooseZZOutOfRangeWalk.fss` (`ZZ`). Detail: `rung-int-semantics-walk/REPORT.md` 4.2 and 7.

**Could not resolve:**
- "outside its range" for a negative `n`: the entry gives `k > n` only "at a natural `n`". What `(-3) CHOOSE 2` gives (0, the generalized coefficient, or an error) is not stated. Unclear wording.

## F-324 "The one library's `Number` declares no member: each number type declares its own getter `asRR64`, and an `=` at each number type that it converts from or into."

**Established:** In the one library, `Number` lost its `comprises` clause, `asFloat`, `=` and `exactValue`. Each of the eight number types declares `getter asRR64(): RR64` in its api (abstract in `QQ`); no type declares `asFloat`. 28 `=` declarations give both directions for each of the 14 coercions, so numbers of different types compare by value where a coercion joins them; otherwise they compare by `a SEQV b` (always false for different types, per F-326) unless the program writes `x.asRR64 = y`. A program's own number type compares by its own `=` or the fallback. The vector norm is declared at each of the eight types. `ReflectiveQuickCheck`'s `genType` picks a `Number` among `RR64`, `RR32`, `QQ`, `AnyIntegral`, `ZZ32`.

**Conditions:** The one library.

**Consequence:** Comparing, say, a `ZZ64` with an `RR64` by `=` is silently false; write `.asRR64` on one side. Do not use `asFloat`. `Number` is open to a program's own types.

**Evidence:** `tests/AsRR64GetterWalk`, `one_library_tests/OneLibraryAsRR64Getter`, `tests/NumberOwnTypeNoAsFloatWalk`, `NumberEqualityOwnTypeWalk`, `NumberMixedEqualityWalk`, `VectorNormElementTypesWalk`, `NumberOwnTypeArrayWalk`, `NumberOpenTraitPlusBesideArrayWalk`, team's `ReflectiveQuickCheckTest`. Detail: `rung-number-open/REPORT.md`; `rung-as-rr64-getter/REPORT.md`, "What changed and why". Builds P-160 (second step, the open `Number`) and P-165.

**Could not resolve:**
- Conflict with the skill: `references/library.md` ("The curator's decisions on the library") says "`ZZ64` converts into `RR64` only explicitly, by `asFloat`". This entry says no type declares `asFloat`. One of them is stale; I take the entry. Conflict between the skill and the record.
- `AnyIntegral`: not among F-131's siblings under `Number`, and not in the skill. What it is and where it sits is unknown. Language/library concept I lack.
- "the vector norm": which function (`norm`? `||v||`?) is not named, and why it is in this entry is not said. Unclear wording.
- "the open `Number`": read as "`Number` with no `comprises` clause, so programs may extend it". One reading.

## F-326 "Both paths answer `SEQV` by the specification's rule."

**Established:** `SEQV` (strict equivalence): values of different types are never equivalent; value objects of one type compare field by field; floats by bits; reference objects and strings only to themselves. Walk does it in its value classes and `FTypeObject`'s field list; the compiled path in `equality.sEquiv`, which recognises a value object by `ValueObjectMark` and compares tuples elementwise. Until the switch-over, a compiled `===` reaches the prelude's `===` family first, which agrees with the rule on `ZZ32`, `ZZ64` and booleans but compares floats and strings by `=` (R-908). Under walk a float numeral bound to `RR64` converts, so it is `SEQV` a computed `RR64` of the same bits (F-341); two string literals of the same text are one object on both paths (F-343). The library's `=` on a tuple of four or more elements falls back to `SEQV` (R-923).

**Conditions:** Both paths, with the prelude exception for `===` on floats and strings.

**Consequence:** On the compiled path against the prelude, `===` on floats or strings does not give strict equivalence. Do not compare tuples of four or more elements with `=` and expect elementwise `=`.

**Evidence:** `tests/StrictEquivalenceRuleWalk.fss`, `tests/ValueObjectCC64Walk.fss`, `compiler_tests/StrictEquivalenceRuleCompiled.fss`. Detail: `rung-seqv-meaning/REPORT.md`.

**Could not resolve:**
- `SEQV` versus `===`: the entry uses both and does not say whether `===` is `SEQV`'s spelling. If it is, the title ("Both paths answer `SEQV` by the specification's rule") is contradicted by the body for floats and strings against the prelude. If it is not, I do not know what `===` is. compiler.md uses `===` for "strictly equivalent", so I lean to "same operator". Language concept I lack, and the title over-claims.
- compiler.md (R-112): on the compiled path, two value objects with a `var` field built alike are not strictly equivalent. The entry says value objects compare field by field on both paths, without this limit. Unclear wording (missing limit).
- The `=`-on-long-tuples sentence is off the entry's subject.

## F-331 "The integer types convert by checked `as…` getters, by `bitsAs…` getters and by the low-bits names `narrow`, `widen`, `signed`, `unsigned` and `big`."

**Established:** On the five integer types, the getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64`, `asZZ` return the same value or raise `IntegerOverflow`. Of the 25 (5×5): 5 identities, 7 equal to the coercions, 13 can raise (8 Fortress bodies or compositions, 5 bare helper bindings). `bitsAsNN32` of `ZZ32` and `bitsAsNN64` of `ZZ64` equal `unsigned`; `bitsAsZZ32` of `NN32` and `bitsAsZZ64` of `NN64` equal `signed`. The low-bits names keep the bits; on a value already of the result type they return it. `ZZ` has only `big`, and under walk converts out only by its getters (`narrow(z)` finds no declaration; write `z.asZZ32`). No call of a low-bits name reaches a declaration through a coercion. Until the switch-over the prelude has 8 of the 25 getters and no `big` (R-349); its `narrow` of a `ZZ64` or `NN64` keeps the low 32 bits, and its `asZZ32` raises out of range.

**Conditions:** Walk and the one library in full; the prelude partly.

**Consequence:** Use `asX` for a checked conversion, `bitsAs…`/`signed`/`unsigned`/`narrow` for bit reinterpretation; from `ZZ` use the getters. On the compiled path against the prelude, only some getters exist.

**Evidence:** `tests/IntegerConversionsWalk`, `compiler_tests/IntegerConversionHelpersCompiled`, `compiler_tests/XXXZZNarrowRungP`; `compiler_tests/IntSemanticsRungB.fss` for the prelude. Detail: `rung-integer-conversions/REPORT.md`, "What changed and why"; `rung-int-semantics-compiled/REPORT.md` 1. Builds P-161 and P-72.

**Could not resolve:**
- "each on every type where it applies": which types each low-bits name is declared on is not listed (F-172 gives `narrow`'s; `widen` on a `ZZ64` exists, per the example). Unclear wording.
- Which 8 getters the prelude has is not stated. Unclear wording.
- `XXXZZNarrowRungP`: what defect it records is not stated (perhaps that `narrow` of a `ZZ` should be refused on the compiled path?). Unclear wording.

## F-388 "The compiler's prelude declares its seven number types as value objects, whose classes the code generator writes over the run time's payload classes."

**Established:** In `CompilerBuiltin`, `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32`, `RR64` are `value object`s; each object's class extends the abstract payload class `F<T>`, which holds the JVM value. Descriptors, stamped instances and the RTTI's `className()` name the payload class, while the RTTI's class is the object's, so the type sits below its traits at run time. A dotted call casts its receiver to the object's class. `F<T>.make` reaches the object class's `make` by `LibraryNames`: its first set for the prelude's seven, and, with `FORTRESS_LIBRARY=one`, its second set for the one library's seven over the same payload classes (F-396). Consequences: a program's object extending a number type is refused at compile; overloads at `ZZ32` and at a program's trait are valid (they exclude); a `typecase` clause at such a trait over a number is refused as unreachable, an error the specification's `typecase` section does not name (R-1081); a number type named as a value does not compile (R-1082). The team first wrote these types as objects, later as traits; P-178 decides the object form.

**Conditions:** Compiled path, both libraries.

**Consequence:** Do not extend a number type; delete `typecase` clauses at traits a number type does not extend; do not use a number type as a value in compiled code.

**Evidence:** `compiler_tests/NumberObjectsCompiled.test`, `XXXNumberTypeExtendRefusedCompiled.test`, `ComprisesMeetGenericTrait.test`. Detail: `rung-number-payload-objects/REPORT.md` and `rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; `reviews/carriers-ways-2026-11-13.md`.

**Could not resolve:**
- "stamped instances": not defined in the skill. Unclear wording (implementation term).
- "RTTI" and "descriptors": not defined, but I read them as run-time type-information objects and JVM type descriptors. Readable to a Java reader.
- "to nest them and to hold the literal objects": what "nest" means (a subtype tower?) and what "the literal objects" are (numeral objects?) is unclear, though only history. Unclear wording.
- `XXXNumberTypeExtendRefusedCompiled.test` is an expected failure, yet the body says such an extension "is refused at the compile". If the refusal works, why is the test `XXX`? Perhaps the message or the phase differs from the specification's. Unclear wording.

## F-403 "The one library declares `EQV` (`≡`) and `NEQV` (`≢`) over two booleans as top-level operators."

**Established:** The one library has top-level `EQV` (`if a then b else NOT b end`, no `=`) and `NEQV` (`NOT (a EQV b)`), over booleans. Walk and the compiled path under the one library run them. On a program's own objects each is a type error: walk stops at the call ('Unification error: …'), and the compiler refuses ('Could not check call to operator EQV'). The specification and the prelude make them methods of `Boolean`; the one library keeps its boolean operators top-level beside `<->`, a worker's choice. Under walk, importing the APL experiments' `AplCore` puts its infix `≡` and prefix `≢` (over `RR64` and arrays) in one overload set with the library's two; each keeps its values, and `t ≡ f` and `t ≢ f` print `false` and `true`. Nothing gated and no model line imports `AplCore`. The single overload set is what P-181 asks.

**Conditions:** The one library; walk and compiled under `FORTRESS_LIBRARY=one`. Not the prelude.

**Consequence:** Use `≡`/`≢` only on booleans; expect a type error otherwise.

**Evidence:** `tests/BooleanEquivalenceWalk.fss` (walk, and compiled under the one library via `compile-ladder/gate/suite-compiled.tsv`); `one_library_tests/OneLibraryBooleanEquivalence.test` (compile only). Detail: `rung-boolean-equivalence/REPORT.md`, "What changed and why", "R-184's own program, and the other programs".

**Could not resolve:**
- "a worker's choice, since P-37 adds nothing to the compiler's prelude": compiler.md tells me P-37 forbids adding to the prelude, but I cannot see why that decides the one library's form (top-level versus methods of `Boolean`). The causal link is missing. Unclear wording.
- `t` and `f`: read as variables holding `true` and `false`. Not stated; one likely reading.
- Whether the choice is a standing rule for future boolean operators or only an observed precedent is not said (F-411 suggests precedent). Unclear wording.

## F-411 "The one library declares `OPLUS` (`⊕`), `NAND` (`⊼`) and `NOR` (`⊽`) over two booleans, and `majority` over three, as top-level declarations."

**Established:** Top-level in the one library: `OPLUS` (body as `XOR`'s), `NAND` (`NOT` of `AND`), `NOR` (`NOT` of `OR`), and `majority(a, b, c)`, true when at least two are true. Walk and the compiled path under the one library run them. The specification makes the four methods of `Boolean`, the prelude the three operators; the one library keeps its top-level form, as F-403. `NOR` follows the trait's property `(a NOR b) = NOT (a OR b)`; the specification's method entry for `NOR` wrongly describes `OR`. The prelude has no `majority`, so a program calling it compiles only under the one library.

**Conditions:** The one library; walk and compiled under `FORTRESS_LIBRARY=one`.

**Consequence:** Do not call `majority` in a test compiled against the prelude.

**Evidence:** `tests/BooleanOplusNandNorMajorityWalk.fss` (walk, and compiled under the one library via the gate's suite list); `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test` (compile only). Detail: `rung-boolean-operators-one-library/REPORT.md`, "What changed and why", "What the specification settles".

**Could not resolve:**
- "(R-?1)": not a row number. A placeholder left in the text; the citation cannot be followed. Unclear wording (broken citation).
- "`NAND` and `NOR` are `NOT` of `AND` and `OR`, properties of the specification's trait `Boolean`": I cannot tell whether "properties" means the bodies were taken from the trait's declared `property` laws, or that these identities are properties stated there. Same outcome. Slightly unclear wording.

## F-379 "The one library and walk declare `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` each as one value object, and a program's object below one is refused at load."

**Established:** In the one library each of those five is a single value object; walk makes their native values from the glue classes of the same names (`interpreter/glue/prim/ZZ32.java` etc.), found by `NATIVE_NUMBER_OBJECTS` in `BuildEnvironments.java`. The old names `Int`, `Long`, `Float`, `BigNum`, `UnsignedLong` are gone; a `typecase` arm at one is refused on both paths ('Int is undefined.', F-382). `asif` at one of the five is the identity. `object Mine extends ZZ32` is refused ('Attempt to extend object type ZZ32'). Walk's load check treats pairs over these types as over objects: a valid generic-beside-plain pair at `ZZ64` loads, and so do two invalid kinds (a plain declaration with no return type beside a generic one, R-1044; two plain lists where the more specific returns a type not below the other's, as `f(x: Number): ZZ32` beside `f(x: ZZ64): String`, R-697). With `NN32` and `RR32` already value objects, seven of the eight are objects, `QQ` a trait; the prelude has the same seven (F-388).

**Conditions:** Walk and the one library.

**Consequence:** Do not extend a number type; do not use the old type names; under walk, write return types on overloads beside generics, since walk will not catch the error.

**Evidence:** `tests/NumberTypesAreObjectsWalk.fss`, `tests/NumberTypeExtendRefusedWalk.fss`. Detail: `rung-number-objects/REPORT.md`, two sections; `compile-ladder/plan-31/probes/number-object-merge.md`. Builds P-178's one-library half.

**Could not resolve:**
- "against the Subtype Rule": not in the skill. interpreter.md files R-697 under the Return Type Rule. I cannot tell whether "Subtype Rule" is another rule or a slip for the Return Type Rule. Unclear wording (or a language rule I lack).
- "So `asif` at one of the five is the identity": what follows from what is unclear. I read it as "`e asif ZZ32` for a `ZZ32` value changes nothing because no type lies below `ZZ32`", but the "So" links it to the removal of the old names, which does not explain it. Unclear wording.
- "The one library and walk declare": walk is a path, not a library; I read "the one library declares, and walk builds". Unclear wording, one likely reading.

## F-168 "The specification's number chapters describe the flat library."

**Established:** The specification's basic number chapters now match the flat library; its advanced chapter is kept word for word under a callout marking it superseded. The eight number types are siblings under `Number` (F-131), convert by the library's coercions (P-74), and convert otherwise only explicitly (e.g. `x.asRR64`). The sign-refined types (such as positive ℚ) are removed; programs test a sign at run time (P-80). ℚ includes +∞, −∞ and 0/0, and is neither a field nor totally ordered. `QQ` extends `StandardPartialOrder`, `StandardMinMax`, `AdditiveGroup` and `MultiplicativeRing`, whose laws hold for finite rationals. F-172 gives the integer rules.

**Conditions:** The specification as edited; the advanced chapter is superseded.

**Consequence:** Cite the basic number chapters as agreeing with the library; do not cite the advanced chapter as current. Do not look for sign-refined types.

**Evidence:** No test (a specification edit). Detail: `compile-ladder/rung-spec-numbers/decision-record.md` section 3; `Specification/basic-lib/numbers.tex`, "Rational Numbers"; the callout at the head of `Specification/advanced-lib/numbers-advanced.tex`.

**Could not resolve:**
- "Its advanced chapter on rational quantities": "rational quantities" reads two ways (rational numbers, or quantities in the dimensions-and-units sense). The callout's location says the chapter is "Numbers" in `numbers-advanced.tex`. Unclear wording.

## F-172 "The specification's integer chapter and its overview of operators state the library's integer rules."

**Established:** The specification states: `asZZ32`/`asZZ64`/`asNN32`/`asNN64`/`asZZ` keep the value or throw `IntegerOverflow`; `narrow`, `widen`, `signed`, `unsigned`, `big` keep the bits and throw nothing (`narrow` takes `ZZ64`→`ZZ32` and `NN64`→`NN32` by the low 32 bits, wrapping a value that does not fit); `ZZ` has neither `narrow` nor `widen`. `LSHIFT`/`RSHIFT` on the five integer types; on `ZZ` they are `shift`, ⌊x·2^k⌋ at any count (walk's limit in F-124); on fixed-size types `LSHIFT` loses shifted-out bits without throwing. `GCD`/`LCM` are nonnegative, and throw `IntegerOverflow` when the type cannot hold the result. Negative powers: base 1 and -1 exact, 0 throws `DivisionByZero`, others `IntegerOverflow`. The library follows this power rule under walk; the prelude does not (F-263).

**Conditions:** The specification's text; implementation agreement as F-124, F-263, F-331 say.

**Consequence:** A worker can cite these chapters as the integer rules.

**Evidence:** No test (a specification edit). Detail: `rung-spec-integer-rules/decision-record.md` section 2; `Specification/basic-lib/basic-integers.tex`, "Integers"; `Specification/basic/operators/opr-overview.tex`, "GCD, LCM, and CHOOSE Operators".

**Could not resolve:** Nothing. (`RSHIFT` on fixed sizes is not described here, but F-124 covers it.)
